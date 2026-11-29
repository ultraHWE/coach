"""coach queue: due items in order, interleaving, the learning frontier with gates, backlog
recovery after a gap, and the one-item session."""

from __future__ import annotations

import json
from datetime import UTC, datetime, timedelta

from conftest import attempt_for, write_concept, write_links
from test_scheduler import C, graded

from coachkit import queue, scheduler

NOW = datetime(2026, 10, 12, 9, 0, tzinfo=UTC)


def many_concepts(workspace, n: int):
    rows = []
    for i in range(n):
        write_concept(
            workspace,
            f"c{i}",
            f"Concept {i}",
            C,
            subjects=["s1" if i % 2 else "s2"],
            kind="mechanism" if i % 3 else "protocol",
        )
        if i:
            rows.append((f"c{i}", "requires", f"c{i - 1}"))
    write_links(workspace, rows)


def test_empty_schedule_fills_with_new_concepts_within_the_cap(workspace):
    write_concept(workspace, "a", "A", C)
    write_concept(workspace, "b", "B", C, requires=["A"])
    write_concept(workspace, "c", "C", C)
    write_links(workspace, [("b", "requires", "a")])
    q = queue.build_queue(workspace, now=NOW)
    keys = [it["key"] for it in q["items"]]
    assert (
        keys == ["a"] and q["items"][0]["new"] is True and q["minutes"] == 8
    )  # b waits for a; c does not fit in 15
    assert (workspace.inbox / "queue.json").is_file()
    q = queue.build_queue(workspace, minutes=30, now=NOW)
    assert [it["key"] for it in q["items"]] == ["a", "c"]  # a first: a dependent, then alphabetical


def test_new_concept_with_an_introduced_prerequisite_gets_a_gate(workspace):
    write_concept(workspace, "a", "A", C)
    write_concept(workspace, "b", "B", C, requires=["A"])
    write_links(workspace, [("b", "requires", "a")])
    scheduler.update_from_attempt(
        workspace, attempt_for("a", "x", criteria_ids=["c1"], cold=False), NOW - timedelta(days=5)
    )  # a introduced, due in the past
    q = queue.build_queue(workspace, minutes=30, now=NOW)
    due = [it for it in q["items"] if not it["new"]]
    new = [it for it in q["items"] if it["new"]]
    assert due[0]["key"] == "a"
    assert new and new[0]["key"] == "b" and new[0]["gate"][0]["slug"] == "a"


def test_five_day_gap_enters_recovery_under_the_cap_with_a_cleared_by_date(workspace):
    many_concepts(workspace, 10)
    for i in range(10):
        scheduler.update_from_attempt(
            workspace,
            graded(attempt_for(f"c{i}", "key point one", criteria_ids=["c1"]), "solid", "good"),
            NOW - timedelta(days=30),
        )
    # bring every item due five days ago
    data = scheduler.load_schedule(workspace)
    for it in data["items"]:
        it["due"] = (NOW - timedelta(days=5)).isoformat()
        it["card"]["due"] = it["due"]
    data["items"][0]["cold_passes"] = 5  # one mature item
    scheduler.save_schedule(workspace, data)
    q = queue.build_queue(workspace, now=NOW)
    assert q["recovery"] and q["recovery"]["new_concepts_frozen"] is True
    import math

    days = math.ceil(q["recovery"]["overdue_minutes"] / q["minutes_cap"])
    assert q["recovery"]["overdue_minutes"] > q["minutes_cap"]
    assert q["cleared_by"] == (NOW + timedelta(days=days)).date().isoformat()
    assert q["minutes"] <= q["minutes_cap"] and q["deferred"] > 0
    assert len(q["items"]) + q["deferred"] == 19  # 10 concepts + 9 links are due
    assert all(not it["new"] for it in q["items"])
    assert all(it["key"] != "c0" for it in q["items"])  # the mature item waits
    assert (
        json.loads(workspace.schedule.read_text(encoding="utf-8"))["recovery"]["cleared_by"]
        == q["cleared_by"]
    )
    lines = queue.summary_lines(q, {})
    assert "Backlog recovery" in lines[0] and "cleared by" in lines[0]


def test_recovery_clears_once_under_the_cap(workspace):
    many_concepts(workspace, 2)
    scheduler.update_from_attempt(
        workspace,
        graded(attempt_for("c0", "key point one", criteria_ids=["c1"]), "solid", "good"),
        NOW - timedelta(days=30),
    )
    data = scheduler.load_schedule(workspace)
    data["recovery"] = {
        "started": "2026-10-01",
        "cleared_by": "2026-10-05",
        "overdue_minutes": 99,
        "new_concepts_frozen": True,
    }
    data["items"][0]["due"] = (NOW - timedelta(days=1)).isoformat()
    scheduler.save_schedule(workspace, data)
    q = queue.build_queue(workspace, now=NOW)
    assert q["recovery"] is None and "recovery" not in json.loads(
        workspace.schedule.read_text(encoding="utf-8")
    )


def test_interleaving_keeps_prerequisites_apart(workspace):
    many_concepts(workspace, 3)  # c2 requires c1 requires c0
    for i in range(3):
        scheduler.update_from_attempt(
            workspace,
            graded(attempt_for(f"c{i}", "key point one", criteria_ids=["c1"]), "solid", "good"),
            NOW - timedelta(days=30),
        )
    data = scheduler.load_schedule(workspace)
    for it in data["items"]:
        it["due"] = (NOW - timedelta(days=1)).isoformat()
    scheduler.save_schedule(workspace, data)
    q = queue.build_queue(workspace, minutes=30, now=NOW)
    items = [it for it in q["items"] if not it["new"]]
    assert {it["key"] for it in items if it["item_type"] == "concept"} == {"c0", "c1", "c2"}
    for a, b in zip(items, items[1:], strict=False):
        if a["item_type"] == "concept" and b["item_type"] == "concept":
            assert {a["key"], b["key"]} not in ({"c0", "c1"}, {"c1", "c2"})


def test_one_item_session(workspace):
    many_concepts(workspace, 3)
    for i in range(3):
        scheduler.update_from_attempt(
            workspace,
            graded(attempt_for(f"c{i}", "key point one", criteria_ids=["c1"]), "solid", "good"),
            NOW - timedelta(days=30),
        )
    q = queue.build_queue(workspace, one=True, now=NOW)
    assert len(q["items"]) == 1 and q["one"] is True and not q["items"][0]["new"]
    assert q["deferred"] == 4  # two concepts and two links roll forward
