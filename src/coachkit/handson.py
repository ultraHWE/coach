"""`coach handson`: run a command and keep its output for a hands-on check (brief, after version
1: "run a command on an embedded Linux board or in an emulator, then explain the output").

The command runs locally, or on a target over ssh when `--target name` names an entry in
config/coach.yaml -> handson.targets (host, user, optional key and port). Output goes to
inbox/handson.json for the session: the coach shows it to the user, who explains what it means,
and the explanation is graded like any attempt. Nothing here interprets the output.
"""

from __future__ import annotations

import json
import shlex
import subprocess
import time
from datetime import UTC, datetime

from .config import load_coach, setting
from .paths import Paths


class HandsOnError(Exception):
    pass


def _argv_for(paths: Paths, command: str, target: str | None) -> tuple[list[str], str]:
    if not target:
        tokens = shlex.split(command, posix=False)
        # non-posix splitting keeps the quotes around a path; strip a matching pair
        tokens = [t[1:-1] if len(t) > 1 and t[0] == t[-1] and t[0] in "\"'" else t for t in tokens]
        return tokens, "local"
    cfg = load_coach(paths)
    targets = setting(cfg, "handson.targets", {}) or {}
    t = targets.get(target)
    if not t:
        raise HandsOnError(f"no hands-on target '{target}' in config/coach.yaml -> handson.targets")
    host = f"{t['user']}@{t['host']}" if t.get("user") else str(t["host"])
    argv = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10"]
    if t.get("key"):
        argv += ["-i", str(t["key"])]
    if t.get("port"):
        argv += ["-p", str(t["port"])]
    argv += [host, command]
    return argv, f"ssh {host}"


def run_command(
    paths: Paths, command: str, *, target: str | None = None, timeout: float = 60.0
) -> dict:
    if not command.strip():
        raise HandsOnError("no command given")
    argv, where = _argv_for(paths, command, target)
    t0 = time.time()
    try:
        proc = subprocess.run(
            argv,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
            cwd=str(paths.root),
            shell=False,
        )
        out = {
            "exit": proc.returncode,
            "stdout": proc.stdout[-20000:],
            "stderr": proc.stderr[-5000:],
            "timed_out": False,
        }
    except subprocess.TimeoutExpired as e:
        partial = e.stdout or ""
        if isinstance(partial, bytes):
            partial = partial.decode(errors="replace")
        out = {"exit": None, "stdout": partial[-20000:], "stderr": "", "timed_out": True}
    except FileNotFoundError as e:
        raise HandsOnError(f"command not found: {e.filename or argv[0]}") from e
    record = {
        "command": command,
        "where": where,
        "ran_at": datetime.now(UTC).replace(microsecond=0).isoformat(),
        "seconds": round(time.time() - t0, 2),
        **out,
    }
    paths.inbox.mkdir(exist_ok=True)
    (paths.inbox / "handson.json").write_text(
        json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return record
