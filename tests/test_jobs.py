"""Background jobs: a fake `claude` program stands in for Claude Code. The job writes proposals,
streams its progress, can be killed or time out, may never change an approved record (the guard
restores it), and says plainly when Claude Code is not logged in."""

from __future__ import annotations

import json
import sys
import threading
import time
from pathlib import Path

import pytest
from conftest import set_offline_grader, write_concept, write_json, write_links
from fastapi.testclient import TestClient

from coachkit import jobs, records
from coachkit.app.lifetime import Lifetime
from coachkit.app.web import create_app

C = [{"id": "c1", "text": "carries packets across networks", "axes": {"accuracy": 1}}]

FAKE = r"""
import json, sys, time, pathlib
mode = sys.argv[1]
prompt = sys.stdin.read()
def say(event):
    print(json.dumps(event), flush=True)
if mode == "sleep":
    say({"type": "assistant", "message": {"content": [{"type": "text", "text": "thinking hard"}]}})
    time.sleep(30)
if mode == "login":
    say({"type": "result", "is_error": True, "result": "Not logged in · Please run /login"})
    sys.exit(1)
root = pathlib.Path.cwd()
say({"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "WebFetch",
     "input": {"url": "https://example.org/spec"}}]}})
(root / "concepts" / "new-thing.md").write_text(
    (root / "concepts" / "tls.md").read_text(encoding="utf-8")
    .replace("slug: tls", "slug: new-thing").replace('name: "TLS"', 'name: "New thing"')
    .replace("confirmed: true", "confirmed: false"), encoding="utf-8")
(root / "inbox" / "links-new.yaml").write_text(
    "links:\n  - {from: new-thing, to: tls, type: requires, justification: x, confirmed: false}\n",
    encoding="utf-8")
if mode == "tamper":
    f = root / "concepts" / "tls.md"
    f.write_text(f.read_text(encoding="utf-8").replace("TLS definition", "VANDALISED"), encoding="utf-8")
    (root / "links.yaml").write_text("links: []\n", encoding="utf-8")
say({"type": "result", "is_error": False, "result": "Proposed one concept. " + ("ARG=" + prompt.split("Subject: ")[1].split("\n")[0] if "Subject: " in prompt else "")})
"""


@pytest.fixture
def fake_claude(workspace, monkeypatch, tmp_path):
    script = tmp_path / "fake_claude.py"
    script.write_text(FAKE, encoding="utf-8")
    mode = {"value": "ok"}

    def command(exe, **kwargs):
        return [sys.executable, str(script), mode["value"]]

    monkeypatch.setattr(jobs, "print_command", command)
    write_concept(workspace, "tls", "TLS", C)
    write_links(workspace, [])
    return mode


def test_create_checks_the_kind_the_argument_and_the_material(workspace):
    with pytest.raises(jobs.JobError):
        jobs.create(workspace, "nope", "x")
    with pytest.raises(jobs.JobError, match="subject name"):
        jobs.create(workspace, "new-subject", "")
    with pytest.raises(jobs.JobError, match="pasted text"):
        jobs.create(workspace, "ingest", "a title")
    job = jobs.create(workspace, "ingest", "SPI notes", text="DMA and SPI", files=[("a.txt", b"x")])
    assert job["status"] == "queued" and len(job["material"]) == 2
    assert (workspace.root / job["material"][0]).read_text(encoding="utf-8").startswith("DMA")
    prompt = jobs.prompt_for(workspace, job)
    assert "Background job" in prompt and "SPI notes" in prompt and job["material"][0] in prompt
    assert "{arg}" not in prompt and "{material}" not in prompt
    assert "backend web development" in prompt or "(not set)" in prompt


def test_a_research_job_streams_progress_and_leaves_proposals(workspace, fake_claude):
    m = jobs.Manager(workspace, exe="fake", start=False)
    job = m.run(jobs.create(workspace, "new-subject", "Networking basics"))
    assert job["status"] == "proposals-ready", job.get("error")
    assert any("WebFetch: https://example.org/spec" in p for p in job["progress"])
    assert "ARG=Networking basics" in job["last_line"]
    assert "concepts/new-thing.md" in job["outputs"] and "inbox/links-new.yaml" in job["outputs"]
    assert job["problems"] == [] and job["reverted"] == []
    assert (workspace.root / job["log"]).read_text(encoding="utf-8").count("\n") >= 2
    listed = jobs.list_jobs(workspace)[0]
    assert set(listed["pending"]) == {"concepts/new-thing.md", "inbox/links-new.yaml"}
    # approving the proposals clears the job's pending list: it reads as done
    from coachkit import decisions

    decisions.approve_concept(workspace, "new-thing")
    decisions.approve_all_links(workspace, "links-new.yaml")
    assert jobs.list_jobs(workspace)[0]["status"] == "done"


def test_the_guard_restores_approved_records_a_job_changed(workspace, fake_claude):
    fake_claude["value"] = "tamper"
    before_concept = (workspace.concepts / "tls.md").read_bytes()
    before_links = (workspace.root / "links.yaml").read_bytes()
    job = jobs.Manager(workspace, exe="fake", start=False).run(
        jobs.create(workspace, "review-graph")
    )
    assert (workspace.concepts / "tls.md").read_bytes() == before_concept
    assert (workspace.root / "links.yaml").read_bytes() == before_links
    assert set(job["reverted"]) == {"concepts/tls.md", "links.yaml"}
    assert "concepts/tls.md" not in job["outputs"]
    assert any("restored 2 confirmed file" in p for p in job["progress"])


def test_not_logged_in_is_said_plainly(workspace, fake_claude):
    fake_claude["value"] = "login"
    job = jobs.Manager(workspace, exe="C:/x/claude.exe", start=False).run(
        jobs.create(workspace, "thread", "Why do systems fail?")
    )
    assert job["status"] == "failed" and "auth login" in job["error"]


def test_a_stuck_job_can_be_killed_and_times_out(workspace, fake_claude):
    fake_claude["value"] = "sleep"
    m = jobs.Manager(workspace, exe="fake", start=False)
    job = jobs.create(workspace, "open-layer", "tls")
    worker = threading.Thread(target=m.run, args=(job,))
    worker.start()
    for _ in range(100):
        if (jobs.load(workspace, job["id"]) or {}).get("status") == "running" and m._proc:
            break
        time.sleep(0.05)
    time.sleep(0.5)
    assert "stopping" in m.kill(job["id"])
    worker.join(timeout=20)
    done = jobs.load(workspace, job["id"])
    assert done["status"] == "killed" and done["error"] == "stopped from the app"
    # the timeout: jobs.timeout_minutes is read from config/coach.yaml
    cfg = workspace.config_coach.read_text(encoding="utf-8")
    workspace.config_coach.write_text(
        cfg.replace("timeout_minutes: 45", "timeout_minutes: 0.02"), encoding="utf-8"
    )
    job2 = m.run(jobs.create(workspace, "open-layer", "tls"))
    assert job2["status"] == "killed" and "timed out" in job2["error"]
    # a queued job is simply removed
    job3 = jobs.create(workspace, "open-layer", "tls")
    assert (
        "removed" in m.kill(job3["id"]) and jobs.load(workspace, job3["id"])["status"] == "killed"
    )


def test_a_job_left_running_by_a_stopped_app_is_marked_failed(workspace):
    job = jobs.create(workspace, "thread", "q")
    job["status"] = "running"
    jobs.save(workspace, job)
    jobs.Manager(workspace, exe="fake", start=False)
    assert jobs.load(workspace, job["id"])["status"] == "failed"


def test_regrade_runs_in_process_and_keeps_the_old_grade(workspace):
    from conftest import attempt_for

    set_offline_grader(workspace, samples=1)
    write_concept(workspace, "tls", "TLS", C)
    a = attempt_for("tls", "it carries packets across networks", criteria_ids=["c1"])
    write_json(workspace.attempts / "2026-10-12" / "09-00-00-tls.json", a)
    m = jobs.Manager(workspace, start=False)
    job = m.run(jobs.create(workspace, "regrade", a["id"]))
    assert job["status"] == "done", job.get("error")
    assert "grading_history" not in records.find_attempt(workspace, a["id"]).data
    m.run(jobs.create(workspace, "regrade", a["id"]))  # a second grade keeps the first
    data = records.find_attempt(workspace, a["id"]).data
    assert data["grading_history"] and data["grading"]["marks"][0]["id"] == "c1"
    assert any("overall" in p for p in job["progress"])


def test_jobs_pages_and_api(workspace, fake_claude):
    app = create_app(workspace, Lifetime())
    app.state.jobs = jobs.Manager(workspace, exe="fake", start=False)
    client = TestClient(app)
    page = client.get("/jobs").text
    assert "Research jobs" in page and "Ingest material" in page and "Check the grader" in page
    r = client.post(
        "/jobs/start", data={"kind": "ingest", "arg": "t", "text": ""}, follow_redirects=False
    )
    assert "ok=0" in r.headers["location"]
    r = client.post(
        "/jobs/start",
        data={"kind": "ingest", "arg": "SPI notes", "text": "pasted"},
        files=[("files", ("notes.md", b"# notes", "text/markdown"))],
        follow_redirects=False,
    )
    assert r.status_code == 303 and "/jobs/" in r.headers["location"]
    job_id = r.headers["location"].split("/jobs/")[1].split("?")[0]
    queued = jobs.load(workspace, job_id)
    assert queued["status"] == "queued" and len(queued["material"]) == 2
    app.state.jobs.run(queued)
    detail = client.get(f"/jobs/{job_id}").text
    assert "proposals ready" in detail and "concepts/new-thing.md" in detail
    api = client.get(f"/api/jobs/{job_id}").json()
    assert api["status"] == "proposals-ready" and api["pending"]
    summary = client.get("/api/jobs").json()
    assert summary["ready"] == 1 and summary["pending"] >= 1
    assert Path(workspace.root / queued["log"]).is_file()
    assert (
        json.loads((workspace.inbox / "jobs" / f"{job_id}.json").read_text("utf-8"))["exit_code"]
        == 0
    )


def test_claude_is_found_in_the_desktop_apps_package_folder(tmp_path, monkeypatch):
    """The Claude desktop app is a Store package: outside it, its copy of claude.exe is only
    visible under AppData/Local/Packages/Claude_*/LocalCache/Roaming. The newest wins."""
    from coachkit import claudecli

    home = tmp_path / "home"
    old = home / "AppData" / "Roaming" / "Claude" / "claude-code" / "2.1.9" / "aaa" / "claude.exe"
    new = (
        home
        / "AppData"
        / "Local"
        / "Packages"
        / "Claude_pzs8"
        / "LocalCache"
        / "Roaming"
        / "Claude"
        / "claude-code"
        / "2.1.10"
        / "bbb"
        / "claude.exe"
    )
    for exe in (old, new):
        exe.parent.mkdir(parents=True)
        exe.write_bytes(b"")
    monkeypatch.setattr(claudecli.Path, "home", classmethod(lambda cls: home))
    monkeypatch.setenv("LOCALAPPDATA", str(home / "AppData" / "Local"))
    monkeypatch.setattr(claudecli.shutil, "which", lambda name: None)
    assert claudecli.find_claude({}) == str(new)
    new.unlink()
    assert claudecli.find_claude({}) == str(old)
    old.unlink()
    assert claudecli.find_claude({}) is None
