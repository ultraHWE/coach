"""The scheduler: FSRS state, the custom layer (assisted, credit, propagation, misconceptions,
leech, concept state), postpone with its retention cost, link intake, and the workload simulation."""

from __future__ import annotations

import json
from datetime import UTC, datetime, timedelta

import pytest
from conftest import attempt_for, write_concept, write_links

from coachkit import records, scheduler

NOW = datetime(2026, 10, 12, 9, 0, tzinfo=UTC)
C = [
    {"id": "c1", "text": "key point one", "axes": {"accuracy": 1, "mechanism": 1}},
    {"id": "m1", "text": "wrong belief", "axes": {"accuracy": 1}, "must_not": True},
]


def graded(attempt: dict, outcome: str, rating: str | None, *, marks=None, gaps=(), hits=()):
    attempt["grading"] = {
        "criteria_version": 1,
        "rubric_version": 1,
        "marks": marks
        or [
            {
                "id": "c1",
                "mark": "present" if outcome != "fail" else "absent",
                "quote": "key point one" if outcome != "fail" else None,
            }
        ],
        "must_not_hits": list(hits),
        "gaps": list(gaps),
        "samples": [],
        "low_confidence": False,
    }
    attempt["scores"] = {
        "accuracy": 3,
        "mechanism": 3,
        "structure": 3,
        "transfer": 3,
        "overall": 1.0,
        "outcome": outcome,
        "fsrs_rating": rating,
    }
    return attempt


@pytest.fixture
def graph(workspace):
    write_concept(workspace, "pkc", "Public key cryptography", C)
    write_concept(workspace, "tls", "TLS handshake", C, requires=["Public key cryptography"])
    write_concept(workspace, "ssh", "SSH handshake", C, neighbour=["TLS handshake"])
    write_links(workspace, [("tls", "requires", "pkc"), ("ssh", "neighbour", "tls")])
    return workspace


def state_of(workspace, slug):
    return records.concept_index(records.list_concepts(workspace))[slug].state


def test_cold_pass_creates_a_review_item_and_demonstrates_the_concept(graph):
    log = scheduler.update_from_attempt(
        graph,
        graded(attempt_for("tls", "key point one", criteria_ids=["c1"]), "solid", "good"),
        NOW,
    )
    data = json.loads(graph.schedule.read_text(encoding="utf-8"))
    item = data["items"][0]
    assert (
        item["key"] == "tls"
        and item["state"] == "review"
        and item["cold_passes"] == 1
        and item["reps"] == 1
    )
    assert datetime.fromisoformat(item["due"]) > NOW + timedelta(days=1)
    assert state_of(graph, "tls") == "demonstrated"
    assert any("state unseen -> demonstrated" in line for line in log)


def test_fail_lapses_and_three_failures_make_a_leech(graph):
    for i in range(3):
        a = graded(
            attempt_for(
                "tls", "nothing", criteria_ids=["c1"], when=f"2026-10-1{i + 2}T09:00:00+00:00"
            ),
            "fail",
            "again",
        )
        log = scheduler.update_from_attempt(graph, a, NOW + timedelta(days=i))
    item = json.loads(graph.schedule.read_text(encoding="utf-8"))["items"][0]
    assert item["lapses"] == 3 and item["consecutive_failures"] == 3 and item["state"] == "leech"
    assert any("LEECH" in line for line in log)
    leeches = json.loads((graph.inbox / "leeches.json").read_text(encoding="utf-8"))
    assert leeches[0]["key"] == "tls" and "retire the item" in leeches[0]["options"]
    due_before = item["due"]
    log = scheduler.update_from_attempt(
        graph,
        graded(
            attempt_for(
                "tls", "key point one", criteria_ids=["c1"], when="2026-10-20T09:00:00+00:00"
            ),
            "solid",
            "good",
        ),
        NOW + timedelta(days=8),
    )
    assert any("not rescheduled" in line for line in log)
    assert json.loads(graph.schedule.read_text(encoding="utf-8"))["items"][0]["due"] == due_before


def test_assisted_attempt_comes_back_cold_tomorrow_without_a_rating(graph):
    a = attempt_for("tls", "key point one", criteria_ids=["c1"], cold=False)
    log = scheduler.update_from_attempt(graph, a, NOW)
    item = json.loads(graph.schedule.read_text(encoding="utf-8"))["items"][0]
    assert item["reps"] == 0 and item["state"] == "new" and item["due"].startswith("2026-10-13")
    assert state_of(graph, "tls") == "introduced"
    assert any("assisted" in line for line in log)


def test_must_not_hit_creates_and_renews_a_misconception_item(graph):
    a = graded(
        attempt_for("tls", "wrong belief", criteria_ids=["c1"]),
        "fail",
        "again",
        hits=[{"id": "m1", "quote": "wrong belief"}],
    )
    scheduler.update_from_attempt(graph, a, NOW)
    data = json.loads(graph.schedule.read_text(encoding="utf-8"))
    m = scheduler.find_item(data, "tls-m1", "misconception")
    assert m and m["due"].startswith("2026-10-13") and m["concept"] == "tls"
    a2 = graded(
        attempt_for("tls", "wrong belief", criteria_ids=["c1"], when="2026-10-14T09:00:00+00:00"),
        "fail",
        "again",
        hits=[{"id": "m1", "quote": "wrong belief"}],
    )
    scheduler.update_from_attempt(graph, a2, NOW + timedelta(days=2))
    m = scheduler.find_item(
        json.loads(graph.schedule.read_text(encoding="utf-8")), "tls-m1", "misconception"
    )
    assert m["due"].startswith("2026-10-17")
    # two cold passes on the misconception item retire it
    for i in range(2):
        a3 = graded(
            attempt_for(
                "tls", "key point one", criteria_ids=["c1"], when=f"2026-10-2{i}T09:00:00+00:00"
            ),
            "solid",
            "good",
        )
        a3["item_type"], a3["misconception_id"] = "misconception", "tls-m1"
        scheduler.update_from_attempt(graph, a3, NOW + timedelta(days=8 + i * 5))
    m = scheduler.find_item(
        json.loads(graph.schedule.read_text(encoding="utf-8")), "tls-m1", "misconception"
    )
    assert m["state"] == "retired" and m["cold_passes"] == 2


def test_lapse_propagates_to_the_attributed_prerequisite(graph):
    scheduler.update_from_attempt(
        graph,
        graded(attempt_for("pkc", "key point one", criteria_ids=["c1"]), "solid", "good"),
        NOW - timedelta(days=10),
    )
    assert state_of(graph, "pkc") == "demonstrated"
    a = graded(
        attempt_for("tls", "nothing", criteria_ids=["c1"]),
        "fail",
        "again",
        gaps=[
            {
                "criterion": "c1",
                "type": "flawed_model",
                "confident_wrong": True,
                "attributed_to": "pkc",
            }
        ],
    )
    log = scheduler.update_from_attempt(graph, a, NOW)
    data = json.loads(graph.schedule.read_text(encoding="utf-8"))
    pkc = scheduler.find_item(data, "pkc", "concept")
    assert pkc["lapses"] == 1 and pkc["propagated_lapses"][0]["from"] == "tls"
    assert state_of(graph, "pkc") == "introduced"
    assert any("lapse propagated" in line for line in log)


def test_prerequisite_credit_when_the_answer_quotes_the_prerequisite(graph):
    scheduler.update_from_attempt(
        graph,
        graded(attempt_for("pkc", "key point one", criteria_ids=["c1"]), "solid", "good"),
        NOW - timedelta(days=3),
    )
    before = scheduler.find_item(
        json.loads(graph.schedule.read_text(encoding="utf-8")), "pkc", "concept"
    )
    marks = [
        {
            "id": "c1",
            "mark": "present",
            "quote": "key point one needs public key cryptography first",
        }
    ]
    a = graded(
        attempt_for(
            "tls", "key point one needs public key cryptography first", criteria_ids=["c1"]
        ),
        "solid",
        "good",
        marks=marks,
    )
    log = scheduler.update_from_attempt(graph, a, NOW)
    after = scheduler.find_item(
        json.loads(graph.schedule.read_text(encoding="utf-8")), "pkc", "concept"
    )
    assert datetime.fromisoformat(after["due"]) > datetime.fromisoformat(before["due"])
    assert after["reps"] == before["reps"] and after["credits"][0]["fraction"] == 0.25
    assert any("prerequisite credit" in line for line in log)


def test_retained_after_three_weeks(graph):
    scheduler.update_from_attempt(
        graph,
        graded(attempt_for("tls", "key point one", criteria_ids=["c1"]), "solid", "good"),
        NOW,
    )
    scheduler.update_from_attempt(
        graph,
        graded(
            attempt_for(
                "tls", "key point one", criteria_ids=["c1"], when="2026-10-20T09:00:00+00:00"
            ),
            "solid",
            "good",
        ),
        NOW + timedelta(days=8),
    )
    assert state_of(graph, "tls") == "demonstrated"
    scheduler.update_from_attempt(
        graph,
        graded(
            attempt_for(
                "tls", "key point one", criteria_ids=["c1"], when="2026-11-05T09:00:00+00:00"
            ),
            "solid",
            "good",
        ),
        NOW + timedelta(days=24),
    )
    assert state_of(graph, "tls") == "retained"


def test_postpone_logs_the_retention_cost(graph):
    scheduler.update_from_attempt(
        graph,
        graded(attempt_for("tls", "key point one", criteria_ids=["c1"]), "solid", "good"),
        NOW,
    )
    log = scheduler.postpone(graph, "tls", 7, False, NOW + timedelta(days=1))
    item = json.loads(graph.schedule.read_text(encoding="utf-8"))["items"][0]
    p = item["postponements"][0]
    assert p["days"] == 7 and p["predicted_retention_drop"] > 0
    assert "predicted retention" in log[0]
    with pytest.raises(scheduler.ScheduleError):
        scheduler.postpone(graph, "nope", 1, False, NOW)
    log = scheduler.postpone(graph, None, 1, True, NOW + timedelta(days=30))
    assert "postponed" in log[0]


def test_link_intake_when_one_end_is_demonstrated(graph):
    assert scheduler.intake_links(graph, NOW) == []  # nothing demonstrated yet
    scheduler.update_from_attempt(
        graph,
        graded(attempt_for("tls", "key point one", criteria_ids=["c1"]), "solid", "good"),
        NOW,
    )
    log = scheduler.intake_links(graph, NOW)
    data = json.loads(graph.schedule.read_text(encoding="utf-8"))
    keys = {(it["key"], it["item_type"]) for it in data["items"]}
    assert ("l1", "link") in keys and ("l2", "link") in keys
    assert all("enters the queue" in line for line in log)
    assert scheduler.intake_links(graph, NOW) == []  # idempotent


def test_simulation_differs_by_retention_and_rejects_below_floor(graph):
    for slug in ("tls", "pkc", "ssh"):
        scheduler.update_from_attempt(
            graph,
            graded(attempt_for(slug, "key point one", criteria_ids=["c1"]), "solid", "good"),
            NOW,
        )
    low = scheduler.simulate(graph, 0.80, days=90, now=NOW)
    high = scheduler.simulate(graph, 0.90, days=90, now=NOW)
    assert high["reviews"] > low["reviews"] and high["minutes_total"] > low["minutes_total"]
    assert len(low["weekly_minutes"]) == 13 and len(low["per_day"]) == 90
    assert scheduler.sparkline(low["per_day"])
    with pytest.raises(scheduler.ScheduleError):
        scheduler.simulate(graph, 0.5, now=NOW)


def test_schedule_file_is_never_written_invalid(graph, monkeypatch):
    data = scheduler.load_schedule(graph)
    data["desired_retention"] = 5  # out of range
    with pytest.raises(scheduler.ScheduleError):
        scheduler.save_schedule(graph, data)
    assert not graph.schedule.exists()
