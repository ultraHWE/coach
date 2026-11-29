"""Background jobs: the research work the app starts and the user approves later.

A job is one unattended run. Research kinds run Claude Code headless (`claude -p`, restricted,
see `claudecli.py`) with a prompt from `coach/jobs/{kind}.md`; the `regrade` kind runs the grader
adapter in-process. Every job writes proposals in the shapes the Proposals page already decides
(unconfirmed concepts, `inbox/links-*.yaml`, revisions under `inbox/{folder}/`, threads under
`inbox/threads/`) and exits; nothing a job writes is used until the user approves it.

Records: `inbox/jobs/{id}.json` (the job and its progress) and `inbox/jobs/{id}.log` (the raw
stream). Lifecycle: queued -> running -> proposals-ready | done | failed | killed. One job runs at
a time; a timeout and a kill switch stop a stuck one.

The guard: before a research job starts, every confirmed record (confirmed concept files,
links.yaml, schedule.json, misconceptions.yaml, threads/, attempts/) is fingerprinted. After the
job, anything confirmed that changed is restored byte for byte and listed under `reverted`, so a
job can only ever add proposals.
"""

from __future__ import annotations

import hashlib
import json
import logging
import subprocess
import sys
import threading
import time
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from . import records
from .claudecli import child_env, find_claude, print_command
from .config import load_coach, setting
from .paths import Paths

log = logging.getLogger("coachkit.jobs")


@dataclass(frozen=True)
class Kind:
    label: str
    arg: str  # what the argument is, for the form ("" when none)
    research: bool = True  # runs Claude Code; False runs in-process
    arg_required: bool = True


KINDS: dict[str, Kind] = {
    "new-subject": Kind("Research a new subject", "subject name"),
    "open-layer": Kind("Open a concept one layer deeper", "concept slug"),
    "review-graph": Kind("Review the graph", "subject that changed (optional)", arg_required=False),
    "thread": Kind("Propose a thread", "the question"),
    "absorb": Kind("Graph updates from an answer", "attempt id"),
    "ingest": Kind("Ingest material", "title"),
    "revise": Kind("Revise a concept (leech or criteria)", "concept slug"),
    "diagrams": Kind("Propose mechanism diagrams", "subject or concept slug"),
    "regrade": Kind("Re-grade an attempt", "attempt id", research=False),
    "benchmark": Kind("Check the grader", "", research=False, arg_required=False),
}

ACTIVE = ("queued", "running")
# Claude Code tools a research job may use, and the only writes and commands it may make.
TOOLS = "Read,Glob,Grep,Write,Edit,WebSearch,WebFetch,Bash"
ALLOWED = [
    "Read",
    "Glob",
    "Grep",
    "WebSearch",
    "WebFetch",
    "Edit(inbox/**)",
    "Edit(sources/**)",
    "Edit(graph-reviews/**)",
    "Edit(concepts/**)",
    "Bash(.venv/Scripts/python.exe -m coachkit.cli validate *)",
    "Bash(.venv/Scripts/python.exe -m coachkit.cli graph check*)",
    "Bash(.venv/bin/python -m coachkit.cli validate *)",
    "Bash(.venv/bin/python -m coachkit.cli graph check*)",
]
DENIED = ["Read(.env)", "Read(.env.*)", "Read(./.env)", "Read(./.env.*)"]
PROTECTED_FILES = ("links.yaml", "schedule.json", "misconceptions.yaml")
PROTECTED_DIRS = ("threads", "attempts")
WATCHED_FOR_OUTPUT = ("inbox", "concepts", "sources", "graph-reviews")


class JobError(Exception):
    pass


def _now() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def jobs_dir(paths: Paths) -> Path:
    return paths.inbox / "jobs"


def job_file(paths: Paths, job_id: str) -> Path:
    return jobs_dir(paths) / f"{job_id}.json"


def load(paths: Paths, job_id: str) -> dict | None:
    data = records.load_json(job_file(paths, job_id))
    return data if isinstance(data, dict) else None


def save(paths: Paths, job: dict) -> None:
    jobs_dir(paths).mkdir(parents=True, exist_ok=True)
    tmp = job_file(paths, job["id"]).with_suffix(f".{threading.get_ident()}.tmp")
    tmp.write_text(json.dumps(job, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for attempt in range(20):  # Windows refuses the swap while a page is reading the file
        try:
            tmp.replace(job_file(paths, job["id"]))
            return
        except PermissionError:
            time.sleep(0.05 * (attempt + 1))
    tmp.unlink(missing_ok=True)


def list_jobs(paths: Paths) -> list[dict]:
    """Every job, newest first, with `pending` (outputs still waiting for a decision)."""
    out = []
    for file in sorted(jobs_dir(paths).glob("*.json"), reverse=True):
        data = records.load_json(file)
        if isinstance(data, dict) and data.get("id"):
            data["pending"] = pending_outputs(paths, data)
            if data.get("status") == "proposals-ready" and not data["pending"]:
                data["status"] = "done"
            out.append(data)
    return out


def pending_outputs(paths: Paths, job: dict) -> list[str]:
    """Outputs that are still proposals: files under inbox/ (not the job's own records) that
    still exist, and concept files that are still unconfirmed."""
    left = []
    for rel in job.get("outputs") or []:
        file = paths.root / rel
        if not file.is_file():
            continue
        if rel.startswith("inbox/") and not rel.startswith("inbox/jobs/"):
            left.append(rel)
        elif rel.startswith("concepts/"):
            c = records.load_concept(file)
            if not c.confirmed:
                left.append(rel)
    return left


def create(
    paths: Paths, kind: str, arg: str = "", text: str = "", files: list[tuple[str, bytes]] = ()
) -> dict:
    """Queue a job. `text` and `files` are the material for ingest (saved beside the job)."""
    if kind not in KINDS:
        raise JobError(f"unknown job kind '{kind}'")
    arg = " ".join((arg or "").split())
    if KINDS[kind].arg_required and not arg:
        raise JobError(f"{KINDS[kind].label}: give the {KINDS[kind].arg}")
    if kind == "ingest" and not (text.strip() or files):
        raise JobError("Ingest needs pasted text or a file")
    stamp = datetime.now(UTC).strftime("%Y%m%d-%H%M%S")
    job_id = f"{stamp}-{kind}"
    n = 1
    while job_file(paths, job_id).exists():
        n += 1
        job_id = f"{stamp}-{kind}-{n}"
    material = []
    if text.strip() or files:
        folder = jobs_dir(paths) / f"{job_id}-material"
        folder.mkdir(parents=True, exist_ok=True)
        if text.strip():
            (folder / "pasted.md").write_text(text.strip() + "\n", encoding="utf-8")
            material.append((folder / "pasted.md").relative_to(paths.root).as_posix())
        for name, data in files:
            safe = "".join(ch if ch.isalnum() or ch in "-_." else "-" for ch in Path(name).name)
            (folder / (safe or "file")).write_bytes(data)
            material.append((folder / (safe or "file")).relative_to(paths.root).as_posix())
    job = {
        "id": job_id,
        "kind": kind,
        "label": KINDS[kind].label,
        "arg": arg,
        "material": material,
        "status": "queued",
        "created": _now(),
        "started": None,
        "ended": None,
        "progress": [],
        "last_line": "waiting to start",
        "outputs": [],
        "reverted": [],
        "problems": [],
        "error": None,
        "log": f"inbox/jobs/{job_id}.log",
    }
    save(paths, job)
    return job


# --- the prompt -----------------------------------------------------------------------------------


def prompt_for(paths: Paths, job: dict) -> str:
    """The worker preamble plus the kind's template, with the argument and material filled in."""
    folder = paths.coach_dir / "jobs"
    preamble = (folder / "_worker.md").read_text(encoding="utf-8")
    body = (folder / f"{job['kind']}.md").read_text(encoding="utf-8")
    material = "\n".join(f"- {m}" for m in job.get("material") or []) or "(none)"
    known = setting(load_coach_safe(paths), "learner.known_domains", []) or []
    filled = (
        body.replace("{arg}", job.get("arg") or "")
        .replace("{date}", datetime.now(UTC).date().isoformat())
        .replace("{material}", material)
        .replace("{known_domains}", ", ".join(known) or "(not set)")
    )
    return preamble.replace("{job_id}", job["id"]) + "\n\n" + filled


def load_coach_safe(paths: Paths) -> dict:
    try:
        return load_coach(paths)
    except Exception:  # noqa: BLE001 - an unreadable coach.yaml means defaults
        return {}


# --- the guard ------------------------------------------------------------------------------------


def _digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def snapshot(paths: Paths) -> dict[str, bytes]:
    """Every confirmed record, by relative path, byte for byte."""
    snap: dict[str, bytes] = {}
    for c in records.list_concepts(paths):
        if c.confirmed:
            f = paths.concepts / f"{c.slug}.md"
            if f.is_file():
                snap[f.relative_to(paths.root).as_posix()] = f.read_bytes()
    for name in PROTECTED_FILES:
        f = paths.root / name
        if f.is_file():
            snap[name] = f.read_bytes()
    for d in PROTECTED_DIRS:
        for f in (paths.root / d).rglob("*"):
            if f.is_file():
                snap[f.relative_to(paths.root).as_posix()] = f.read_bytes()
    return snap


def restore(paths: Paths, snap: dict[str, bytes]) -> list[str]:
    """Put back every confirmed record a job changed or removed; return what was restored."""
    fixed = []
    for rel, data in snap.items():
        f = paths.root / rel
        if not f.is_file() or _digest(f.read_bytes()) != _digest(data):
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(data)
            fixed.append(rel)
    return fixed


def file_listing(paths: Paths) -> dict[str, float]:
    out = {}
    for d in WATCHED_FOR_OUTPUT:
        for f in (paths.root / d).rglob("*"):
            if f.is_file() and "jobs" not in f.relative_to(paths.root).parts[:2]:
                out[f.relative_to(paths.root).as_posix()] = f.stat().st_mtime
    return out


def outputs_since(paths: Paths, before: dict[str, float]) -> list[str]:
    after = file_listing(paths)
    return sorted(rel for rel, t in after.items() if rel not in before or before[rel] != t)


# --- reading the stream ---------------------------------------------------------------------------


def describe(event: dict) -> list[str]:
    """Human lines from one stream-json event: what the job says and what it is doing."""
    kind = event.get("type")
    lines: list[str] = []
    if kind == "assistant":
        for block in (event.get("message") or {}).get("content") or []:
            if block.get("type") == "text" and block.get("text", "").strip():
                lines.append(" ".join(block["text"].split())[:240])
            elif block.get("type") == "tool_use":
                name = block.get("name", "tool")
                inp = block.get("input") or {}
                target = (
                    inp.get("url")
                    or inp.get("query")
                    or inp.get("file_path")
                    or inp.get("pattern")
                    or inp.get("command")
                    or ""
                )
                lines.append(f"{name}: {str(target)[:160]}")
    elif kind == "result":
        text = " ".join(str(event.get("result") or "").split())
        if text:
            lines.append(("Error: " if event.get("is_error") else "Done: ") + text[:400])
    return lines


# --- running --------------------------------------------------------------------------------------


class Manager:
    """Runs queued jobs one at a time in a background thread inside the app process."""

    def __init__(self, paths: Paths, *, exe: str | None = None, start: bool = True):
        self.paths = paths
        self._exe = exe
        self._lock = threading.Lock()
        self._wake = threading.Event()
        self._proc: subprocess.Popen | None = None
        self._current: str | None = None
        self._kill: dict[str, str] = {}  # job id -> why it was stopped
        self._recover()
        self._thread = None
        if start:
            self._thread = threading.Thread(target=self._loop, name="coach-jobs", daemon=True)
            self._thread.start()

    def _recover(self) -> None:
        """A job that was running when the app stopped did not finish."""
        for job in list_jobs(self.paths):
            if job.get("status") == "running":
                job["status"] = "failed"
                job["error"] = "the app stopped while the job ran"
                job["ended"] = _now()
                job.pop("pending", None)
                save(self.paths, job)

    @property
    def exe(self) -> str | None:
        return self._exe or find_claude(load_coach_safe(self.paths))

    def submit(self, kind: str, arg: str = "", text: str = "", files=()) -> dict:
        job = create(self.paths, kind, arg, text, list(files))
        self._wake.set()
        return job

    def kill(self, job_id: str) -> str:
        job = load(self.paths, job_id)
        if job is None:
            raise JobError(f"no job {job_id}")
        if job.get("status") == "queued":
            job["status"] = "killed"
            job["ended"] = _now()
            job["error"] = "stopped before it started"
            save(self.paths, job)
            return f"{job_id}: removed from the queue"
        if job.get("status") != "running":
            raise JobError(f"{job_id} is not running ({job.get('status')})")
        self._kill[job_id] = "stopped from the app"
        self._terminate()
        return f"{job_id}: stopping"

    def _terminate(self) -> None:
        proc = self._proc
        if proc is None or proc.poll() is not None:
            return
        if sys.platform.startswith("win"):
            subprocess.run(
                ["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True, check=False
            )
        else:
            proc.kill()

    def _loop(self) -> None:
        while True:
            job = self._next_queued()
            if job is None:
                self._wake.wait(timeout=5)
                self._wake.clear()
                continue
            try:
                self.run(job)
            except Exception as e:  # noqa: BLE001 - one broken job never stops the queue
                log.exception("job %s failed", job.get("id"))
                job = load(self.paths, job["id"]) or job
                job.update(status="failed", error=f"{type(e).__name__}: {e}", ended=_now())
                save(self.paths, job)

    def active(self) -> bool:
        """A job is running or waiting to run: the app stays up for it when the tab closes."""
        return self._current is not None or (
            self._thread is not None and self._next_queued() is not None
        )

    def shutdown(self, timeout: float = 20.0) -> None:
        """The app is stopping: end the running job's process and wait for its clean-up (the
        guard that restores confirmed records), so no unattended process is left writing."""
        current = self._current
        if current is None:
            return
        self._kill[current] = "the app was quit while the job ran"
        self._terminate()
        deadline = time.monotonic() + timeout
        while self._current is not None and time.monotonic() < deadline:
            time.sleep(0.1)

    def _next_queued(self) -> dict | None:
        queued = [j for j in list_jobs(self.paths) if j.get("status") == "queued"]
        return min(queued, key=lambda j: j["created"]) if queued else None

    def run(self, job: dict) -> dict:
        """Run one job to the end (used by the loop, and directly by tests)."""
        job.pop("pending", None)
        job.update(status="running", started=_now(), last_line="starting")
        save(self.paths, job)
        self._current = job["id"]
        try:
            if KINDS[job["kind"]].research:
                self._run_research(job)
            else:
                self._run_inprocess(job)
        finally:
            self._current = None
            self._proc = None
        return job

    def _note(self, job: dict, line: str) -> None:
        job["last_line"] = line
        job["progress"] = (job.get("progress") or [])[-60:] + [f"{_now()[11:19]} {line}"]
        save(self.paths, job)

    def _run_inprocess(self, job: dict) -> None:
        if job["kind"] == "regrade":
            from .regrade import regrade_attempt

            self._note(job, f"re-grading {job['arg']}")
            try:
                lines = regrade_attempt(self.paths, job["arg"])
            except Exception as e:  # noqa: BLE001 - shown on the job, never raised to the loop
                job.update(status="failed", error=str(e), ended=_now())
                self._note(job, f"Error: {e}")
                return
            for line in lines:
                self._note(job, line)
            job.update(status="done", ended=_now())
            save(self.paths, job)
        elif job["kind"] == "benchmark":
            from . import benchmark

            self._note(job, "grading the traps and your hand-graded answers")
            try:
                result = benchmark.run(self.paths)
            except Exception as e:  # noqa: BLE001 - shown on the job
                job.update(status="failed", error=str(e), ended=_now())
                self._note(job, f"Error: {e}")
                return
            for line in benchmark.summary_lines(result):
                self._note(job, line)
            job.update(status="done", ended=_now())
            save(self.paths, job)

    def _run_research(self, job: dict) -> None:
        exe = self.exe
        if not exe:
            job.update(
                status="failed",
                ended=_now(),
                error="Claude Code (the claude program) was not found on this PC (looked on PATH, "
                "in the usual install folders and in the Claude desktop app's folders); install "
                "it, or set app.claude_command in config/coach.yaml to its full path.",
            )
            save(self.paths, job)
            return
        settings = load_coach_safe(self.paths)
        timeout = float(setting(settings, "jobs.timeout_minutes", 45)) * 60
        model = None
        try:
            from .config import load_models

            role = (load_models(self.paths).get("roles") or {}).get("researcher") or {}
            model = str(role.get("model") or "") or None
        except Exception:  # noqa: BLE001 - no model override; Claude Code's default
            model = None
        prompt = prompt_for(self.paths, job)
        snap = snapshot(self.paths)
        before = file_listing(self.paths)
        cmd = print_command(exe, model=model, tools=TOOLS, allowed=ALLOWED, stream=True)
        cmd += ["--disallowedTools", *DENIED]
        log_path = self.paths.root / job["log"]
        log_path.parent.mkdir(parents=True, exist_ok=True)
        started = time.monotonic()
        result_error = None
        with open(log_path, "w", encoding="utf-8") as raw:
            try:
                self._proc = subprocess.Popen(
                    cmd,
                    cwd=str(self.paths.root),
                    stdin=subprocess.PIPE,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    env=child_env(),
                )
            except OSError as e:
                job.update(status="failed", ended=_now(), error=f"could not start {exe}: {e}")
                save(self.paths, job)
                return
            job["pid"] = self._proc.pid
            save(self.paths, job)
            assert self._proc.stdin is not None and self._proc.stdout is not None
            self._proc.stdin.write(prompt)
            self._proc.stdin.close()
            watchdog = threading.Timer(timeout, self._timeout, args=(job["id"],))
            watchdog.daemon = True
            watchdog.start()
            try:
                for line in self._proc.stdout:
                    raw.write(line)
                    raw.flush()
                    try:
                        event = json.loads(line)
                    except ValueError:
                        if line.strip():
                            self._note(job, line.strip()[:240])
                        continue
                    if event.get("type") == "result" and event.get("is_error"):
                        result_error = str(event.get("result") or "the job reported an error")
                    for text in describe(event):
                        self._note(job, text)
            finally:
                watchdog.cancel()
            code = self._proc.wait()
        job["exit_code"] = code
        job["seconds"] = round(time.monotonic() - started)
        job["reverted"] = restore(self.paths, snap)
        job["outputs"] = [
            rel for rel in outputs_since(self.paths, before) if rel not in job["reverted"]
        ]
        job["problems"] = self._validate(job["outputs"])
        job["ended"] = _now()
        if job["id"] in self._kill:
            job.update(status="killed", error=self._kill.pop(job["id"]))
        elif result_error or code != 0:
            error = result_error or f"claude exited with code {code}"
            if "not logged in" in error.lower():
                error = (
                    f"Claude Code is not logged in. Log in once from a terminal: {exe} auth login"
                )
            job.update(status="failed", error=error)
        else:
            job["status"] = "proposals-ready" if pending_outputs(self.paths, job) else "done"
        if job["reverted"]:
            self._note(job, f"restored {len(job['reverted'])} confirmed file(s) the job changed")
        save(self.paths, job)

    def _timeout(self, job_id: str) -> None:
        self._kill[job_id] = "timed out (jobs.timeout_minutes in config/coach.yaml)"
        self._terminate()

    def _validate(self, outputs: list[str]) -> list[str]:
        from .validate import validate_file

        problems = []
        for rel in outputs:
            file = self.paths.root / rel
            if file.suffix not in (".md", ".yaml", ".json") or not file.is_file():
                continue
            for p in validate_file(self.paths, file) or []:
                problems.append(f"{rel}: {p}")
        return problems


def status_summary(paths: Paths) -> dict[str, Any]:
    """Counts for the navigation badge and the Today page."""
    jobs = list_jobs(paths)
    return {
        "running": sum(1 for j in jobs if j.get("status") in ACTIVE),
        "ready": sum(1 for j in jobs if j.get("status") == "proposals-ready"),
        "failed": sum(1 for j in jobs if j.get("status") == "failed"),
    }
