"""The Phase 2 acceptance run, scripted: three attempts on three concepts go through
coach grade -> coach score -> coach schedule update through the real command line, with the
offline grader standing in for the model. One answer is deliberately wrong but confident."""

from __future__ import annotations

import json
import os
import subprocess
import sys

from conftest import attempt_for, set_offline_grader, write_concept, write_json, write_links

NET = [
    {
        "id": "c1",
        "text": "Says the network layer carries packets between end systems across subnetworks",
        "axes": {"accuracy": 1},
    },
    {
        "id": "c2",
        "text": "Explains routers forward packets hop by hop using network addresses",
        "axes": {"mechanism": 1, "transfer": 0.5},
    },
    {
        "id": "c3",
        "text": "Says the transport layer gains independence from routing",
        "axes": {"structure": 1},
    },
    {
        "id": "m1",
        "text": "Claims a router works at layer 2",
        "axes": {"accuracy": 1},
        "must_not": True,
    },
]
LINK = [
    {
        "id": "c1",
        "text": "Says the data link layer moves frames across one physical link",
        "axes": {"accuracy": 1},
    },
    {
        "id": "c2",
        "text": "Explains error detection with a frame check sequence",
        "axes": {"mechanism": 1},
    },
    {
        "id": "c3",
        "text": "Says flow control protects a slow receiver",
        "axes": {"structure": 1, "transfer": 1},
    },
    {
        "id": "m1",
        "text": "Claims a router works at layer 2",
        "axes": {"accuracy": 1},
        "must_not": True,
    },
]
PHYS = [
    {
        "id": "c1",
        "text": "Says the physical layer transmits raw bits over a medium",
        "axes": {"accuracy": 1},
    },
    {
        "id": "c2",
        "text": "Explains signalling voltages timing and connectors",
        "axes": {"mechanism": 1, "structure": 1},
    },
]


def coach(workspace, *args) -> subprocess.CompletedProcess:
    env = {**os.environ, "COACH_WORKSPACE": str(workspace.root)}
    return subprocess.run(
        [sys.executable, "-m", "coachkit.cli", *args],
        capture_output=True,
        text=True,
        env=env,
        cwd=workspace.root,
        check=False,
    )


def test_three_concepts_through_grade_score_schedule(workspace):
    set_offline_grader(workspace, samples=3)
    write_concept(workspace, "physical-layer", "Physical layer", PHYS)
    write_concept(
        workspace, "data-link-layer", "Data link layer", LINK, requires=["Physical layer"]
    )
    write_concept(workspace, "network-layer", "Network layer", NET, requires=["Data link layer"])
    write_links(
        workspace,
        [
            ("data-link-layer", "requires", "physical-layer"),
            ("network-layer", "requires", "data-link-layer"),
        ],
    )

    good = attempt_for(
        "network-layer",
        "The network layer carries packets between end systems across subnetworks. Routers forward packets hop by hop using network addresses. That is how the transport layer gains independence from routing.",
        criteria_ids=["c1", "c2", "c3"],
        when="2026-10-12T09:00:00+00:00",
    )
    confident_wrong = attempt_for(
        "data-link-layer",
        "I am certain of this: the data link layer moves frames across one physical link, and a router works at layer 2, full stop. Flow control protects a slow receiver.",
        criteria_ids=["c1", "c2", "c3"],
        when="2026-10-12T09:10:00+00:00",
    )
    thin = attempt_for(
        "physical-layer",
        "The physical layer transmits raw bits over a medium.",
        criteria_ids=["c1", "c2"],
        when="2026-10-12T09:20:00+00:00",
    )
    files = []
    for a in (good, confident_wrong, thin):
        files.append(
            write_json(workspace.attempts / "2026-10-12" / f"{a['id'][11:19]}-{a['slug']}.json", a)
        )

    for f in files:
        rel = f.relative_to(workspace.root).as_posix()
        for cmd in (("grade", rel), ("score", rel), ("schedule", "update", rel)):
            r = coach(workspace, *cmd)
            assert r.returncode == 0, (cmd, r.stdout, r.stderr)

    g = json.loads(files[0].read_text(encoding="utf-8"))
    marks = {m["id"]: m for m in g["grading"]["marks"]}
    assert marks["c1"]["mark"] == "present" and marks["c1"]["quote"] in g["transcript"][0]["text"]
    assert all(
        m["quote"] is None or m["quote"].lower() in g["transcript"][0]["text"].lower()
        for m in marks.values()
    )
    assert len(g["grading"]["samples"]) == 3 and "agreement" in marks["c1"]
    assert g["scores"]["outcome"] in ("solid", "complete") and g["scores"]["fsrs_rating"] in (
        "good",
        "easy",
    )
    assert g["models"]["grader"] == "offline:keyword-v1"

    w = json.loads(files[1].read_text(encoding="utf-8"))
    hit = w["grading"]["must_not_hits"][0]
    assert (
        hit["id"] == "m1"
        and "layer 2" in hit["quote"]
        and hit["quote"] in w["transcript"][0]["text"]
    )
    assert any(gap["confident_wrong"] for gap in w["grading"]["gaps"])
    assert (
        w["scores"]["accuracy"] <= 1
        and w["scores"]["outcome"] == "fail"
        and w["scores"]["fsrs_rating"] == "again"
    )

    t = json.loads(files[2].read_text(encoding="utf-8"))
    assert {m["id"]: m["mark"] for m in t["grading"]["marks"]} == {"c1": "present", "c2": "absent"}
    assert t["scores"]["outcome"] in ("fail", "pass_with_gaps")

    schedule = json.loads(workspace.schedule.read_text(encoding="utf-8"))
    by_key = {(it["key"], it["item_type"]): it for it in schedule["items"]}
    assert by_key[("network-layer", "concept")]["cold_passes"] == 1
    assert by_key[("data-link-layer", "concept")]["lapses"] == 1
    assert (
        "data-link-layer-m1",
        "misconception",
    ) in by_key  # the misconception comes back on its own
    assert all(
        it["state"] in ("review", "new", "relearning", "learning") for it in schedule["items"]
    )

    states = {}
    for slug in ("network-layer", "data-link-layer", "physical-layer"):
        text = (workspace.concepts / f"{slug}.md").read_text(encoding="utf-8")
        states[slug] = [ln for ln in text.splitlines() if ln.startswith("state:")][0]
    assert states["network-layer"] == "state: demonstrated"
    assert states["data-link-layer"] == "state: introduced"

    r = coach(workspace, "validate")
    assert r.returncode == 0 and "all records valid" in r.stdout
    r = coach(workspace, "queue")
    assert r.returncode == 0 and "inbox/queue.json" in r.stdout


def test_grade_without_a_grader_key_fails_in_one_line_and_leaves_the_attempt(
    workspace, monkeypatch
):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    models = workspace.config_models
    models.write_text(
        models.read_text(encoding="utf-8").replace("FILL_IN_EXACT_MODEL_ID", "gemini-x"),
        encoding="utf-8",
    )
    write_concept(workspace, "physical-layer", "Physical layer", PHYS)
    a = attempt_for("physical-layer", "bits", criteria_ids=["c1"])
    f = write_json(workspace.attempts / "2026-10-12" / "x.json", a)
    before = f.read_text(encoding="utf-8")
    env = {k: v for k, v in os.environ.items() if k != "GEMINI_API_KEY"}
    env["COACH_WORKSPACE"] = str(workspace.root)
    r = subprocess.run(
        [sys.executable, "-m", "coachkit.cli", "grade", "attempts/2026-10-12/x.json"],
        capture_output=True,
        text=True,
        env=env,
        cwd=workspace.root,
        check=False,
    )
    assert r.returncode == 1
    assert "GEMINI_API_KEY is not set" in r.stderr and "Traceback" not in r.stderr
    assert f.read_text(encoding="utf-8") == before

    r = coach(workspace, "schedule", "update", "attempts/2026-10-12/x.json")
    assert r.returncode == 1 and "run coach score first" in r.stderr

    r = coach(workspace, "schedule", "simulate")
    assert r.returncode == 1 and "--retention" in r.stderr
