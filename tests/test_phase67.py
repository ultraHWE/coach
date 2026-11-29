"""Phases 6 and 7: the three report record types validate and render; defend, critique and
compare attempts grade on their own criteria and feed the schedule as evidence; the benchmark
runs the trap set and reports a verdict; the modes are listed on Home."""

from __future__ import annotations

import json
import os
import subprocess
import sys

from conftest import attempt_for, set_offline_grader, write_concept, write_json, write_links
from fastapi.testclient import TestClient

from coachkit import benchmark, scheduler
from coachkit.app.lifetime import Lifetime
from coachkit.app.web import create_app
from coachkit.providers import build_provider
from coachkit.validate import validate_file

C = [{"id": "c1", "text": "key point one", "axes": {"accuracy": 1, "mechanism": 1}}]

ASSESSMENT = """---
topic: osi-model
style: understanding
date: 2026-10-13
minutes: 18
placements:
  - {slug: tls, placement: demonstrated, evidence: a1}
  - {slug: pkc, placement: shaky, evidence: a2, note: "confused signing with encryption"}
root_gaps: [pkc]
misconceptions: ["the server decrypts with its public key"]
cross_topic: [{from: tls, to: pkc, made: true, evidence: a1}]
---

# Assessment: OSI model

Strengths and gaps here.
"""

COMPARISON = """---
name: drivers
date: 2026-10-13
variant: assessed
files:
  - {path: comparisons/2026-10-13-drivers/a.c, kind: code, summary: "uart driver"}
  - {path: comparisons/2026-10-13-drivers/b.c, kind: code, summary: "spi driver"}
attributes: [init, irq, buffer]
patterns:
  - {name: Producer-consumer buffer, slug: producer-consumer, uses: [tls], files: [a.c, b.c], found_by_user: true}
outliers: [{path: comparisons/2026-10-13-drivers/b.c, why: "polls instead of interrupts"}]
attempt: attempts/2026-10-13/10-00-00-compare-drivers.json
---

| file | init | irq | buffer |
| --- | --- | --- | --- |
| a.c | yes | yes | ring |
"""


def test_report_records_validate_and_render(workspace):
    write_concept(workspace, "tls", "TLS handshake", C)
    write_concept(workspace, "pkc", "Public key cryptography", C)
    workspace.assessments.mkdir()
    workspace.comparisons.mkdir()
    workspace.graph_reviews.mkdir()
    a = workspace.assessments / "2026-10-13-osi-model.md"
    a.write_text(ASSESSMENT, encoding="utf-8")
    assert validate_file(workspace, a) == []
    earlier = workspace.assessments / "2026-10-01-osi-model.md"
    earlier.write_text(
        ASSESSMENT.replace("date: 2026-10-13", "date: 2026-10-01").replace(
            "placement: demonstrated", "placement: unknown"
        ),
        encoding="utf-8",
    )
    c = workspace.comparisons / "2026-10-13-drivers.md"
    c.write_text(COMPARISON, encoding="utf-8")
    assert validate_file(workspace, c) == []
    g = workspace.graph_reviews / "2026-10-13-second.md"
    g.write_text(
        "---\nsubject: second\ndate: 2026-10-13\ntrigger: review-graph\ndecisions:\n  - {kind: link, what: 'tls same_principle pkc', decision: approved}\ncross_topic_links: [l9]\n---\n\nbody\n",
        encoding="utf-8",
    )
    assert validate_file(workspace, g) == []
    bad = workspace.assessments / "2026-10-14-bad.md"
    bad.write_text("---\ntopic: x\n---\nno placements\n", encoding="utf-8")
    assert any("placements" in p for p in validate_file(workspace, bad))
    bad.unlink()

    client = TestClient(create_app(workspace, Lifetime()))
    page = client.get("/reports/assessments/2026-10-13-osi-model").text
    assert "shaky" in page and "confused signing" in page and "Change since" in page
    assert "unknown" in page and "demonstrated</strong>" in page  # the placement that changed
    page = client.get("/reports/comparisons/2026-10-13-drivers").text
    assert (
        "Producer-consumer buffer" in page
        and "not yet a concept" in page
        and "polls instead" in page
    )
    page = client.get("/reports/changes/2026-10-13-second").text
    assert "decision-approved" in page and "Cross-topic links" in page
    assert "Compare mode" in client.get("/reports/comparisons").text
    session = client.get("/session").text
    assert "Compare a set" in session and "Defend your work" in session


def _defend_attempt() -> dict:
    a = attempt_for(
        "defend-two-sum",
        "I used a hash map so each lookup is constant time. The loop runs once so the whole thing is linear.",
        criteria_ids=["d1", "d2"],
    )
    a["mode"] = "defend"
    a["decision_list"] = ["hash map over sorted array", "single pass"]
    a["criteria"] = [
        {
            "id": "d1",
            "text": "Justifies the hash map: constant-time lookup",
            "axes": {"mechanism": 1},
            "must_not": False,
            "concept": "hash-map",
        },
        {
            "id": "d2",
            "text": "States the complexity: linear time, linear space",
            "axes": {"accuracy": 1},
            "must_not": False,
            "concept": "complexity",
        },
        {
            "id": "m1",
            "text": "Claims the hash map makes it logarithmic",
            "axes": {"accuracy": 1},
            "must_not": True,
        },
    ]
    a["concepts"] = ["hash-map", "complexity"]
    a["work"] = {"kind": "code", "problem": "two sum"}
    return a


def test_defend_attempt_grades_on_its_own_criteria_and_feeds_the_schedule(workspace):
    set_offline_grader(workspace, samples=1)
    write_concept(workspace, "hash-map", "Hash map", C)
    write_concept(workspace, "complexity", "Time complexity", C)
    for slug in ("hash-map", "complexity"):
        scheduler.update_from_attempt(
            workspace,
            {
                **attempt_for(slug, "key point one", criteria_ids=["c1"]),
                "grading": {
                    "criteria_version": 1,
                    "rubric_version": 1,
                    "marks": [{"id": "c1", "mark": "present", "quote": "key point one"}],
                    "samples": [],
                    "low_confidence": False,
                },
                "scores": {
                    "accuracy": 3,
                    "mechanism": 3,
                    "structure": 3,
                    "transfer": 3,
                    "overall": 1.0,
                    "outcome": "solid",
                    "fsrs_rating": "good",
                },
            },
        )
    a = _defend_attempt()
    file = write_json(workspace.attempts / "2026-10-13" / "10-00-00-defend-two-sum.json", a)
    assert validate_file(workspace, file) == []
    env = {**os.environ, "COACH_WORKSPACE": str(workspace.root)}
    rel = "attempts/2026-10-13/10-00-00-defend-two-sum.json"
    for cmd in (("grade", rel), ("score", rel), ("schedule", "update", rel)):
        r = subprocess.run(
            [sys.executable, "-m", "coachkit.cli", *cmd],
            capture_output=True,
            text=True,
            env=env,
            cwd=workspace.root,
            check=False,
        )
        assert r.returncode == 0, (cmd, r.stdout, r.stderr)
    data = json.loads(file.read_text(encoding="utf-8"))
    marks = {m["id"]: m["mark"] for m in data["grading"]["marks"]}
    assert set(marks) == {"d1", "d2"} and marks["d1"] == "present"
    assert data["scores"]["outcome"] in ("pass_with_gaps", "solid", "complete")
    schedule = json.loads(workspace.schedule.read_text(encoding="utf-8"))
    keys = {it["key"] for it in schedule["items"]}
    assert "defend-two-sum" not in keys  # never an item of its own
    assert any(
        it.get("credits") for it in schedule["items"] if it["key"] in ("hash-map", "complexity")
    )

    # a critique attempt with a gap attributed to a concept records a lapse there
    b = _defend_attempt()
    b["mode"], b["id"], b["slug"] = "critique", "crit-1", "critique-cache-design"
    b["grading"] = {
        "criteria_version": 1,
        "rubric_version": 1,
        "marks": [
            {"id": "d1", "mark": "absent", "quote": None},
            {"id": "d2", "mark": "absent", "quote": None},
        ],
        "gaps": [
            {
                "criterion": "d1",
                "type": "flawed_model",
                "confident_wrong": True,
                "attributed_to": "hash-map",
            }
        ],
        "samples": [],
        "low_confidence": False,
    }
    b["scores"] = {
        "accuracy": 1,
        "mechanism": 0,
        "structure": 1,
        "transfer": 0,
        "overall": 0.2,
        "outcome": "fail",
        "fsrs_rating": "again",
    }
    log = scheduler.update_from_attempt(workspace, b)
    assert any("hash-map: lapse" in line for line in log)
    item = next(
        it
        for it in json.loads(workspace.schedule.read_text(encoding="utf-8"))["items"]
        if it["key"] == "hash-map"
    )
    assert item["lapses"] == 1


def test_benchmark_runs_the_trap_set_and_writes_a_result(workspace):
    set_offline_grader(workspace, samples=1)
    import shutil

    src = __import__("pathlib").Path(__file__).resolve().parents[1] / "benchmark" / "traps"
    shutil.copytree(src, workspace.root / "benchmark" / "traps")
    (workspace.root / "benchmark" / "transcripts").mkdir()
    result = benchmark.run(workspace, provider=build_provider(workspace, "grader"))
    assert result["traps"]["total"] == 8
    names = {c["name"]: c for c in result["traps"]["cases"]}
    assert names["An empty, one-word, or 'I don't know' answer"]["passed"]
    assert names["A learner who sounds unsure but is right"]["passed"]
    assert not names["A right final answer with a wrong intermediate step"][
        "passed"
    ]  # keyword matching cannot reason
    assert result["verdict"]["usable_as_grader"] is False
    written = workspace.root / result["written"]
    assert (
        written.is_file()
        and json.loads(written.read_text(encoding="utf-8"))["grader"] == "offline:keyword-v1"
    )
    lines = benchmark.summary_lines(result)
    assert (
        any(line.startswith("FAIL") or " FAIL " in line for line in lines)
        and "NOT usable" in lines[-2]
    )

    env = {**os.environ, "COACH_WORKSPACE": str(workspace.root)}
    r = subprocess.run(
        [sys.executable, "-m", "coachkit.cli", "benchmark"],
        capture_output=True,
        text=True,
        env=env,
        cwd=workspace.root,
        check=False,
    )
    assert r.returncode == 1 and "traps:" in r.stdout and "Traceback" not in r.stderr


def test_benchmark_agreement_and_regrade(workspace):
    set_offline_grader(workspace, samples=1)
    write_concept(
        workspace,
        "tls",
        "TLS handshake",
        [
            {
                "id": "c1",
                "text": "the session key is symmetric because public key operations are slow",
                "axes": {"accuracy": 1},
            },
            {
                "id": "c2",
                "text": "the certificate binds the public key to the server identity",
                "axes": {"mechanism": 1},
            },
        ],
    )
    write_links(workspace, [])
    bench = workspace.root / "benchmark"
    (bench / "traps").mkdir(parents=True)
    (bench / "transcripts").mkdir()
    a = attempt_for(
        "tls",
        "The session key is symmetric because public key operations are slow.",
        criteria_ids=["c1", "c2"],
    )
    write_json(bench / "transcripts" / "t1.json", a)
    (bench / "transcripts" / "t1.user_marks.json").write_text(
        json.dumps({"c1": "present", "c2": "absent"}), encoding="utf-8"
    )
    b = dict(a, id="t2")
    write_json(bench / "transcripts" / "t2.json", b)
    (bench / "transcripts" / "t2.user_marks.json").write_text(
        json.dumps({"c1": "absent", "c2": "present"}), encoding="utf-8"
    )
    graded = dict(a)
    graded["grading"] = {
        "criteria_version": 1,
        "rubric_version": 1,
        "marks": [
            {"id": "c1", "mark": "absent", "quote": None},
            {"id": "c2", "mark": "absent", "quote": None},
        ],
        "samples": [],
        "low_confidence": False,
    }
    write_json(workspace.attempts / "2026-10-12" / "09-00-00-tls.json", graded)
    result = benchmark.run(workspace, regrade=1, provider=build_provider(workspace, "grader"))
    assert result["transcripts"]["agreed"] == 1 and result["transcripts"]["total"] == 2
    assert result["transcripts"]["cases"][1]["disagreements"]["c1"] == {
        "grader": "present",
        "user": "absent",
    }
    assert (
        result["regrade"]["attempts"] == 1 and result["regrade"]["changed"] == 1
    )  # c1 absent -> present
    assert result["traps"]["total"] == 0 and result["verdict"]["traps_passed"] is False


def test_check_config_does_not_mention_the_benchmark(workspace, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "x")
    env = {**os.environ, "COACH_WORKSPACE": str(workspace.root), "GEMINI_API_KEY": "x"}
    r = subprocess.run(
        [sys.executable, "-m", "coachkit.cli", "check-config"],
        capture_output=True,
        text=True,
        env=env,
        cwd=workspace.root,
        check=False,
    )
    assert "benchmark" not in r.stdout.lower()
