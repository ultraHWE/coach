"""Deleting a concept from the app: links, frontmatter mentions, thread cells, schedule items,
misconceptions and requests go; attempts stay; the file is parked in inbox/deleted/."""

from __future__ import annotations

import json
import subprocess
import sys

import yaml
from conftest import attempt_for, write_concept, write_json, write_links
from fastapi.testclient import TestClient

from coachkit import decisions, graph, records, scheduler, validate
from coachkit.app.lifetime import Lifetime
from coachkit.app.web import create_app

C = [{"id": "c1", "text": "States the point", "axes": {"accuracy": 1}}]


def _setup(workspace):
    write_concept(workspace, "watchdog", "Watchdog", C)
    write_concept(workspace, "timers", "Timers", C)
    write_concept(workspace, "reset", "Reset chain", C, requires=["Watchdog"], neighbour=["Timers"])
    f = workspace.concepts / "reset.md"
    text = f.read_text(encoding="utf-8").replace(
        "criteria_version: 1",
        'analogy:\n  - target: "[[Watchdog]]"\n    breaks_where: "it is not one"\ncriteria_version: 1',
    )
    f.write_text(text, encoding="utf-8")
    write_links(
        workspace,
        [
            ("reset", "requires", "watchdog"),
            ("reset", "neighbour", "timers"),
            ("watchdog", "neighbour", "timers"),
        ],
    )
    data = scheduler.load_schedule(workspace)
    now = scheduler.now_utc()
    for key, typ in (
        ("watchdog", "concept"),
        ("timers", "concept"),
        ("watchdog-m1", "misconception"),
    ):
        data["items"].append(scheduler.new_item(key, typ, now))
    link_item = scheduler.new_item("l1", "link", now)
    link_item.update({"from": "reset", "to": "watchdog", "link_type": "requires"})
    data["items"].append(link_item)
    scheduler.save_schedule(workspace, data)
    workspace.misconceptions.write_text(
        yaml.safe_dump(
            {
                "misconceptions": [
                    {
                        "id": "m-1",
                        "concept": "watchdog",
                        "statement": "x",
                        "status": "open",
                        "first_seen": "2026-10-01",
                        "times_seen": 1,
                        "corrected": False,
                    },
                    {
                        "id": "m-2",
                        "concept": "timers",
                        "statement": "y",
                        "status": "open",
                        "first_seen": "2026-10-01",
                        "times_seen": 1,
                        "corrected": False,
                    },
                ]
            }
        ),
        encoding="utf-8",
    )
    decisions.request(workspace, "deeper", slug="watchdog", key="watchdog")
    (workspace.inbox / "threads").mkdir(exist_ok=True)
    (workspace.inbox / "threads" / "t.md").write_text(
        "---\n"
        + yaml.safe_dump(
            {
                "slug": "t",
                "name": "T",
                "question": "Q?",
                "columns": [{"id": "a", "name": "A", "subjects": ["osi-model"]}],
                "stages": [{"id": "s1", "name": "S1"}, {"id": "s2", "name": "S2"}],
                "cells": [
                    {"stage": "s1", "column": "a", "concepts": ["[[Watchdog]]", "[[Timers]]"]}
                ],
                "confirmed": False,
            },
            sort_keys=False,
        )
        + "---\n\nbody\n",
        encoding="utf-8",
    )
    a = attempt_for("watchdog", "words", criteria_ids=["c1"])
    write_json(workspace.attempts / "2026-10-12" / "x.json", a)


def test_delete_concept_removes_every_trace_but_the_attempts(workspace):
    _setup(workspace)
    msg = decisions.delete_concept(workspace, "watchdog")
    assert "Watchdog deleted" in msg and "1 link(s)" not in msg  # two links named it
    assert not (workspace.concepts / "watchdog.md").is_file()
    assert (workspace.inbox / "deleted" / "watchdog.md").is_file()
    links = records.load_links(workspace)
    assert {(lk["from"], lk["to"]) for lk in links} == {("reset", "timers")}
    reset = records.load_concept(workspace.concepts / "reset.md")
    assert reset.links("requires") == [] and reset.links("neighbour") == ["Timers"]
    assert not reset.front.get("analogy")
    assert validate.validate_file(workspace, workspace.concepts / "reset.md") == []
    thread = (workspace.inbox / "threads" / "t.md").read_text(encoding="utf-8")
    assert "[[Watchdog]]" not in thread and "[[Timers]]" in thread
    assert validate.validate_file(workspace, workspace.inbox / "threads" / "t.md") == []
    keys = {(it["key"], it["item_type"]) for it in scheduler.load_schedule(workspace)["items"]}
    assert keys == {("timers", "concept")}
    mis = yaml.safe_load(workspace.misconceptions.read_text(encoding="utf-8"))["misconceptions"]
    assert [m["concept"] for m in mis] == ["timers"]
    assert decisions.load_requests(workspace) == []
    assert records.list_attempts(workspace, slug="watchdog")  # history stays
    assert graph.graph_check(workspace).ok
    assert validate.validate_all(workspace) == {}


def test_delete_from_the_app_needs_the_slug_typed(workspace):
    _setup(workspace)
    client = TestClient(create_app(workspace, Lifetime()))
    assert "Delete this concept" in client.get("/concepts/watchdog").text
    r = client.post(
        "/actions/concept/watchdog/delete", data={"confirm": "nope"}, follow_redirects=False
    )
    assert "ok=0" in r.headers["location"] and (workspace.concepts / "watchdog.md").is_file()
    r = client.post(
        "/actions/concept/watchdog/delete", data={"confirm": "watchdog"}, follow_redirects=False
    )
    assert r.status_code == 303 and r.headers["location"].startswith("/concepts?msg=")
    assert not (workspace.concepts / "watchdog.md").is_file()
    assert client.get("/concepts/watchdog").status_code == 404
    log = (workspace.inbox / "decisions.log.jsonl").read_text(encoding="utf-8")
    assert any(json.loads(line).get("decision") == "delete_concept" for line in log.splitlines())


def test_delete_concept_cli(workspace):
    _setup(workspace)
    r = subprocess.run(
        [sys.executable, "-m", "coachkit.cli", "delete-concept", "timers"],
        capture_output=True,
        text=True,
        cwd=workspace.root,
        env={"COACH_WORKSPACE": str(workspace.root), "PATH": "", "SYSTEMROOT": ""},
        check=False,
    )
    assert r.returncode == 0 and "Timers deleted" in r.stdout
    r = subprocess.run(
        [sys.executable, "-m", "coachkit.cli", "delete-concept", "timers"],
        capture_output=True,
        text=True,
        cwd=workspace.root,
        env={"COACH_WORKSPACE": str(workspace.root), "PATH": "", "SYSTEMROOT": ""},
        check=False,
    )
    assert r.returncode == 1 and "no concept file" in r.stderr
