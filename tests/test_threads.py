"""Threads (a question answered across subjects), comfort (from graded attempts only) and the
answer-to-graph bridge."""

from __future__ import annotations

import json

import yaml
from conftest import attempt_for, write_concept, write_json, write_links
from fastapi.testclient import TestClient

from coachkit import comfort, decisions, records, threads, validate
from coachkit.app.lifetime import Lifetime
from coachkit.app.web import create_app

C = [{"id": "c1", "text": "States the point", "axes": {"accuracy": 1}}]


def _thread_text(confirmed: bool = False) -> str:
    front = {
        "slug": "failure",
        "name": "A failure",
        "question": "How is a failure noticed and survived?",
        "columns": [
            {"id": "fw", "name": "Firmware", "subjects": ["firmware"]},
            {"id": "net", "name": "Networking", "subjects": ["net"]},
        ],
        "stages": [
            {"id": "cause", "name": "What goes wrong"},
            {"id": "detect", "name": "How it is noticed"},
        ],
        "cells": [
            {"stage": "cause", "column": "fw", "concepts": ["[[Stack overflow]]"]},
            {"stage": "detect", "column": "fw", "concepts": ["[[Watchdog]]"]},
            {"stage": "detect", "column": "net", "concepts": ["[[Retransmission timeout]]"]},
            {"stage": "cause", "column": "net", "concepts": ["[[Packet loss]]", "[[Nowhere]]"]},
        ],
        "principles": ["[[Timeout]]"],
        "confirmed": confirmed,
        "created": "2026-10-13",
    }
    return "---\n" + yaml.safe_dump(front, sort_keys=False) + "---\n\n## Why\n\nBecause.\n"


def _graph(workspace):
    write_concept(workspace, "stack-overflow", "Stack overflow", C, subjects=["firmware"])
    write_concept(workspace, "watchdog", "Watchdog", C, subjects=["firmware"])
    write_concept(
        workspace, "retransmission-timeout", "Retransmission timeout", C, subjects=["net"]
    )
    write_concept(workspace, "packet-loss", "Packet loss", C, subjects=["net"])
    write_concept(workspace, "timeout", "Timeout", C, subjects=["firmware", "net"])
    write_links(
        workspace,
        [
            ("packet-loss", "causes", "retransmission-timeout"),
            ("watchdog", "same_principle", "timeout"),
            ("retransmission-timeout", "same_principle", "timeout"),
        ],
    )


def _scored(workspace, slug, overall, when, cold=True):
    a = attempt_for(slug, "words", criteria_ids=["c1"], when=when, cold=cold)
    a["grading"] = {"marks": [{"id": "c1", "mark": "present", "quote": "words"}]}
    a["scores"] = {"overall": overall, "outcome": "solid"}
    write_json(workspace.attempts / when[:10] / f"{when[11:13]}-{slug}.json", a)


def test_thread_record_validates_and_the_view_finds_links_and_gaps(workspace):
    _graph(workspace)
    (workspace.inbox / "threads").mkdir()
    f = workspace.inbox / "threads" / "failure.md"
    f.write_text(_thread_text(), encoding="utf-8")
    assert validate.classify(workspace, f) == "thread"
    assert validate.validate_file(workspace, f) == []
    t = threads.find_thread(workspace, "failure")
    assert t and t.proposed and t.question.startswith("How")
    view = threads.build_view(workspace, t)
    assert view.coverage["concepts"] == 4 and view.coverage["cells"] == 4
    assert [n["slug"] for n in view.grid["cause"]["fw"]] == ["stack-overflow"]
    assert "Nowhere" in " ".join(view.unresolved)
    # firmware: stack overflow and watchdog are unlinked -> a gap; net: packet loss causes RTO -> none
    assert any("Firmware" in g and "unconnected" in g for g in view.gaps)
    assert not any("Networking: nothing links" in g for g in view.gaps)
    assert view.principles[0]["instances"] == ["retransmission-timeout", "watchdog"]
    assert sorted(view.links) == ["causes"]


def test_comfort_comes_from_graded_attempts_only(workspace):
    _graph(workspace)
    _scored(workspace, "watchdog", 0.3, "2026-10-01T09:00:00+00:00", cold=False)
    _scored(workspace, "watchdog", 0.5, "2026-10-05T09:00:00+00:00")
    _scored(workspace, "watchdog", 0.8, "2026-10-09T09:00:00+00:00")
    s = comfort.series(records.list_attempts(workspace, slug="watchdog"))
    assert s["labels"] == ["2026-10-01", "2026-10-05", "2026-10-09"]
    assert s["cold"] == [None, 0.5, 0.8] and s["assisted"] == [0.3, None, None]
    assert s["now"] == 0.8 and s["from_cold"] and s["change"] == 0.3
    m = comfort.comfort_map(workspace)
    assert m["watchdog"]["band"] == "high" and "stack-overflow" not in m
    assert (
        comfort.band(None) == "none" and comfort.band(0.1) == "low" and comfort.band(0.6) == "mid"
    )


def test_approve_and_reject_thread(workspace):
    _graph(workspace)
    (workspace.inbox / "threads").mkdir()
    (workspace.inbox / "threads" / "failure.md").write_text(_thread_text(), encoding="utf-8")
    assert "approved" in decisions.approve_thread(workspace, "failure")
    live = workspace.threads / "failure.md"
    assert live.is_file() and "confirmed: true" in live.read_text(encoding="utf-8")
    assert validate.validate_file(workspace, live) == []
    t = threads.find_thread(workspace, "failure")
    assert t and not t.proposed and t.confirmed
    (workspace.inbox / "threads" / "other.md").write_text(
        _thread_text().replace("slug: failure", "slug: other"), encoding="utf-8"
    )
    assert "rejected" in decisions.reject_thread(workspace, "other")
    assert (workspace.inbox / "rejected" / "thread-other.md").is_file()
    assert decisions.list_revisions(workspace) == []  # threads are not criteria revisions


def test_thread_pages_concept_curve_and_bridge(workspace):
    _graph(workspace)
    (workspace.inbox / "threads").mkdir()
    (workspace.inbox / "threads" / "failure.md").write_text(_thread_text(), encoding="utf-8")
    _scored(workspace, "watchdog", 0.5, "2026-10-05T09:00:00+00:00")
    _scored(workspace, "watchdog", 0.8, "2026-10-09T09:00:00+00:00")
    client = TestClient(create_app(workspace, Lifetime()))
    page = client.get("/threads").text
    assert "A failure" in page and "proposed" in page and "Ask for a thread" in page
    page = client.get("/threads/failure").text
    assert "What goes wrong" in page and "band-high" in page and "Gaps" in page
    assert client.get("/threads/nope").status_code == 404
    # proposals page lists it; approving through the app moves it
    assert "Threads waiting for approval" in client.get("/proposals").text
    r = client.post("/actions/thread/failure/approve", follow_redirects=False)
    assert r.status_code == 303 and (workspace.threads / "failure.md").is_file()
    assert "proposed" not in client.get("/threads/failure").text.split("<h1>")[1].split("</h1>")[0]
    # the concept page shows the comfort curve; the graph colours the node
    page = client.get("/concepts/watchdog").text
    assert "Comfort over time" in page and "80%" in page and "+30 points" in page
    assert (
        'class="node state-unseen band-high' in client.get("/graph?center=watchdog&view=all").text
    )
    # a thread request and the answer-to-graph bridge land in requests.json
    client.post("/actions/thread-request", data={"question": "How does a bus recover?"})
    attempt_id = records.list_attempts(workspace, slug="watchdog")[0].id
    assert "Propose graph updates from this answer" in client.get(f"/attempts/{attempt_id}").text
    r = client.post(f"/actions/attempt/{attempt_id}/absorb", follow_redirects=False)
    assert r.status_code == 303 and "ok=1" in r.headers["location"]
    reqs = json.loads((workspace.inbox / "requests.json").read_text(encoding="utf-8"))
    reqs = reqs.get("requests") if isinstance(reqs, dict) else reqs
    kinds = {r["kind"] for r in reqs}
    assert kinds == {"thread", "graph-from-attempt"}
    page = client.get("/proposals").text
    assert "Thread: <strong>How does a bus recover?" in page and "Graph updates from" in page
