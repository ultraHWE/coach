"""The route planner, settings, deadlines, measured durations, phone access, disputes as the
grader-agreement set, grounding excerpts and the `personal` source confidence."""

from __future__ import annotations

import json
from datetime import UTC, datetime, timedelta

import yaml
from conftest import attempt_for, set_offline_grader, write_concept, write_json, write_links
from fastapi.testclient import TestClient

from coachkit import (
    access,
    configedit,
    decisions,
    durations,
    excerpts,
    learnmap,
    queue,
    records,
    scheduler,
)
from coachkit.app.lifetime import Lifetime
from coachkit.app.web import create_app
from coachkit.grade import normalise_sample
from coachkit.validate import validate_file

C = [
    {
        "id": "c1",
        "text": "carries packets between end systems across networks",
        "axes": {"accuracy": 1},
    },
    {
        "id": "c2",
        "text": "routers forward hop by hop using network addresses",
        "axes": {"mechanism": 1},
    },
]


def chain(workspace):
    write_concept(workspace, "a", "Real-time web updates", C, subjects=["web"])
    write_concept(
        workspace, "b", "Interrupts", C, requires=["Real-time web updates"], subjects=["fw"]
    )
    write_concept(
        workspace, "c", "Real-time scheduling", C, requires=["Interrupts"], subjects=["fw"]
    )
    write_concept(
        workspace, "d", "Deadline monotonic", C, requires=["Real-time scheduling"], subjects=["fw"]
    )
    write_concept(
        workspace, "e", "Worst-case timing", C, requires=["Deadline monotonic"], subjects=["fw"]
    )
    write_links(
        workspace,
        [
            ("b", "requires", "a"),
            ("c", "requires", "b"),
            ("d", "requires", "c"),
            ("e", "requires", "d"),
            ("c", "neighbour", "a"),
        ],
    )
    return workspace


def known(workspace, slug):
    f = workspace.concepts / f"{slug}.md"
    f.write_text(
        f.read_text(encoding="utf-8").replace("state: unseen", "state: demonstrated"),
        encoding="utf-8",
    )


def test_route_orders_prerequisites_and_fogs_what_is_far(workspace):
    chain(workspace)
    assert learnmap.chain(workspace, ["e"]) == ["a", "b", "c", "d", "e"]
    known(workspace, "a")
    r = learnmap.route(workspace, ["e"])
    steps = {s["slug"]: s for s in r["steps"]}
    assert steps["a"]["known"] and steps["b"]["available"] and r["next"][0]["slug"] == "b"
    assert steps["e"]["locked_below"] == 3 and steps["e"]["fogged"]
    assert [s["slug"] for s in r["visible"]] == ["a", "b", "c", "d"] and r["fogged"] == 1
    assert [c.slug for c in learnmap.available_now(workspace)] == ["b"]


def test_goals_are_validated_and_shown(workspace):
    chain(workspace)
    goal = learnmap.add_goal(workspace, "Write a driver", ["e", "ghost"])
    assert (
        goal["targets"] == ["e"] and validate_file(workspace, workspace.root / "goals.yaml") == []
    )
    client = TestClient(create_app(workspace, Lifetime()))
    page = client.get("/goals").text
    assert "Write a driver" in page and "in the fog" in page and "Available now" in page
    assert "Write a driver" in client.get("/").text
    r = client.post("/goals/add", data={"title": "", "targets": "e"}, follow_redirects=False)
    assert "ok=0" in r.headers["location"]
    client.post(f"/goals/{goal['slug']}/remove")
    assert learnmap.load_goals(workspace) == []


def test_bridges_false_friends_and_territory(workspace):
    chain(workspace)
    f = workspace.concepts / "c.md"
    f.write_text(
        f.read_text(encoding="utf-8").replace(
            "Real-time scheduling definition.",
            "**Nearest thing you already know.** Like a job queue; it breaks at hard deadlines.",
        ),
        encoding="utf-8",
    )
    rows = learnmap.bridges(workspace)
    assert rows[0]["slug"] == "c" and "job queue" in rows[0]["nearest"]
    friends = learnmap.false_friends(workspace)
    assert friends and friends[0]["terms"] == ["real-time"]
    write_json(
        workspace.attempts / "2026-10-12" / "09-00-00-a.json",
        {**attempt_for("a", "carries packets", criteria_ids=["c1"]), "scores": {"overall": 0.8}},
    )
    t = learnmap.territory(workspace)
    cells = {c["slug"]: c for r in t["regions"] for c in r["cells"]}
    assert cells["a"]["events"] == [["2026-10-12", "high"]] and t["first_day"] == "2026-10-12"
    client = TestClient(create_app(workspace, Lifetime()))
    assert "Same word, two fields" in client.get("/bridges").text
    assert "job queue" in client.get("/bridges?subject=fw").text
    assert "Replay" in client.get("/territory").text
    assert "Same word, another field" in client.get("/concepts/c").text


def test_concept_page_hides_criteria_until_a_cold_attempt_and_offers_actions(workspace):
    chain(workspace)
    client = TestClient(create_app(workspace, Lifetime()))
    page = client.get("/concepts/c").text
    assert "Hidden until your first cold attempt" in page and "carries packets" not in page
    assert "Learn this" in page and "Quiz me on the path to this (3)" in page
    assert "not scheduled yet" in page
    a = attempt_for("c", "carries packets between end systems across networks", criteria_ids=["c1"])
    a["grading"] = {
        "criteria_version": 1,
        "rubric_version": 1,
        "low_confidence": False,
        "samples": [],
        "marks": [{"id": "c1", "mark": "present", "quote": "carries packets"}],
    }
    write_json(workspace.attempts / "2026-10-12" / "09-00-00-c.json", a)
    assert "carries packets between end systems" in client.get("/concepts/c").text


def test_config_edits_keep_comments_and_the_models_page_guards_the_family(workspace):
    configedit.set_value(workspace.config_coach, "session.minutes", 25)
    text = workspace.config_coach.read_text(encoding="utf-8")
    assert yaml.safe_load(text)["session"]["minutes"] == 25
    client = TestClient(create_app(workspace, Lifetime()))
    page = client.get("/settings/models").text
    assert "Tutor" in page and "Grader" in page and "remote" in page
    # a grader on the tutor's family is refused and the file is left as it was
    before = workspace.config_models.read_text(encoding="utf-8")
    r = client.post(
        "/settings/models/grader",
        data={"provider": "claude-code", "model": "sonnet", "confirm_remote": "1"},
        follow_redirects=False,
    )
    assert "ok=0" in r.headers["location"] and "family" in r.headers["location"]
    assert workspace.config_models.read_text(encoding="utf-8") == before
    # local to remote needs the box ticked
    set_offline_grader(workspace)
    cfg = yaml.safe_load(workspace.config_models.read_text(encoding="utf-8"))
    cfg["roles"]["tutor"] = {"provider": "ollama", "model": "llama3.2:3b", "family": "meta"}
    workspace.config_models.write_text(yaml.safe_dump(cfg), encoding="utf-8")
    r = client.post(
        "/settings/models/tutor",
        data={"provider": "anthropic", "model": "claude-sonnet-5-5"},
        follow_redirects=False,
    )
    assert "ok=0" in r.headers["location"] and "Tick" in r.headers["location"]
    r = client.post(
        "/settings/models/tutor",
        data={"provider": "anthropic", "model": "claude-sonnet-5-5", "confirm_remote": "1"},
        follow_redirects=False,
    )
    roles = yaml.safe_load(workspace.config_models.read_text(encoding="utf-8"))["roles"]
    assert (
        roles["tutor"]["provider"] == "anthropic"
        and "COACH_ANTHROPIC_API_KEY" in r.headers["location"]
    )


def test_deadlines_bring_items_forward_without_touching_the_schedule(workspace):
    chain(workspace)
    now = datetime.now(UTC).replace(microsecond=0)
    data = scheduler.load_schedule(workspace)
    item = scheduler.new_item("a", "concept", now)
    from fsrs import Rating

    sched = scheduler.make_scheduler({}, data)
    card, _ = sched.review_card(
        scheduler.card_of(item), Rating.Good, review_datetime=now - timedelta(days=1)
    )
    card, _ = sched.review_card(card, Rating.Good, review_datetime=card.due)
    scheduler.set_card(item, card)
    data["items"].append(item)
    scheduler.save_schedule(workspace, data)
    due = scheduler.parse_when(item["due"])
    # a deadline after the normal review needs nothing: FSRS reviews it in time anyway
    scheduler.save_deadlines(
        workspace, [{"subject": "web", "retention": 0.9, "date": (due + timedelta(days=3)).date()}]
    )
    assert scheduler.deadline_plan(workspace, now=now)[0]["earlier"] == []
    # a deadline before it, with a high bar, brings the review forward
    target = (due - timedelta(days=2)).date()
    scheduler.save_deadlines(workspace, [{"subject": "web", "retention": 0.97, "date": target}])
    before = (workspace.root / "schedule.json").read_text(encoding="utf-8")
    plan = scheduler.deadline_plan(workspace, now=now)
    assert plan[0]["subject"] == "web" and len(plan[0]["earlier"]) == 1
    early = plan[0]["earlier"][0]["due"]
    assert early <= target.isoformat()
    when = datetime.fromisoformat(early + "T12:00:00+00:00")
    q = queue.build_queue(workspace, now=when)
    assert any("to hold web" in it["reason"] for it in q["items"])
    assert (workspace.root / "schedule.json").read_text(encoding="utf-8") == before
    client = TestClient(create_app(workspace, Lifetime()))
    assert "Coming up earlier" in client.get("/settings/schedule").text


def test_measured_minutes_replace_the_guess_after_three_attempts(workspace):
    for i in range(3):
        a = attempt_for("a", "x", criteria_ids=["c1"], when=f"2026-10-1{i}T09:00:00+00:00")
        a["duration_seconds"] = 120 + 60 * i
        write_json(workspace.attempts / f"2026-10-1{i}" / "09-00-00-a.json", a)
    assert durations.measured(workspace)["concept"] == {"minutes": 3.0, "samples": 3}
    assert durations.minutes_table(workspace, {})["concept"] == 3.0
    assert durations.minutes_table(workspace, {})["link"] == 3.0  # the default, unmeasured


def test_phone_access_needs_the_token_and_this_pc_never_does(workspace):
    app = create_app(workspace, Lifetime())
    assert TestClient(app).get("/").status_code == 200
    phone = TestClient(app, client=("192.168.1.20", 50000))
    assert phone.get("/").status_code == 401
    token = access.token(workspace)
    r = phone.get(f"/?token={token}", follow_redirects=False)
    assert r.status_code == 303 and access.COOKIE in r.headers.get("set-cookie", "")
    assert phone.get("/").status_code == 200  # the cookie carries it from now on
    assert TestClient(app, client=("192.168.1.21", 1)).get("/?token=wrong").status_code == 401
    page = phone.get("/settings/access").text
    assert "Open this page on the PC" in page and token not in page


def test_a_dispute_with_marks_joins_the_agreement_set(workspace):
    set_offline_grader(workspace, samples=1)
    write_concept(workspace, "a", "A", C)
    a = attempt_for("a", "carries packets", criteria_ids=["c1", "c2"])
    a["grading"] = {
        "criteria_version": 1,
        "rubric_version": 1,
        "low_confidence": True,
        "samples": [],
        "marks": [
            {"id": "c1", "mark": "present", "quote": "carries packets"},
            {"id": "c2", "mark": "absent"},
        ],
    }
    write_json(workspace.attempts / "2026-10-12" / "09-00-00-a.json", a)
    msg = decisions.dispute(workspace, a["id"], "c2 was there", {"c1": "present", "c2": "partial"})
    assert "differ on 1 mark" in msg
    case = workspace.root / "benchmark" / "transcripts" / f"{a['id']}.json"
    marks = json.loads(case.with_name(f"{a['id']}.user_marks.json").read_text(encoding="utf-8"))
    assert marks == {"c1": "present", "c2": "partial"}
    assert json.loads(case.read_text(encoding="utf-8"))["criteria"][0]["id"] == "c1"
    assert decisions.load_requests(workspace)[-1]["kind"] == "regrade"
    client = TestClient(create_app(workspace, Lifetime()))
    page = client.get("/grader").text
    assert "1 dispute" in page and "50%" in page and "hand-graded" in page
    attempt_page = client.get(f"/attempts/{a['id']}").text
    assert "grader-agreement set" in attempt_page


def test_grounding_excerpts_and_personal_criteria(workspace):
    src = workspace.root / "sources" / "test"
    src.mkdir(parents=True)
    (src / "source.md").write_text(
        "---\nurl: x\n---\n\nUnrelated opening paragraph about something else entirely here.\n\n"
        "The network layer carries packets between end systems across many networks, "
        "and routers forward each packet hop by hop.\n",
        encoding="utf-8",
    )
    write_concept(workspace, "a", "A", C)
    found = excerpts.for_concept(workspace, records.load_concept(workspace.concepts / "a.md"))
    assert found and "carries packets between end systems" in found[0]["excerpt"]
    crit = [
        {"id": "p1", "text": "my point", "axes": {"accuracy": 1}, "source_confidence": "personal"},
        {"id": "t1", "text": "thin point", "axes": {"accuracy": 1}, "source_confidence": "thin"},
    ]
    sample = {
        "marks": [
            {"id": "p1", "mark": "present", "quote": "my point"},
            {"id": "t1", "mark": "present", "quote": "thin point"},
        ]
    }
    out = normalise_sample(sample, crit, "my point and thin point")
    marks = {m["id"]: m["mark"] for m in out["marks"]}
    assert marks == {
        "p1": "present",
        "t1": "partial",
    }  # personal is trusted; thin is source-limited
    write_concept(workspace, "p", "P", [{**C[0], "source_confidence": "personal"}, C[1]])
    assert validate_file(workspace, workspace.concepts / "p.md") == []
    page = TestClient(create_app(workspace, Lifetime())).get("/concepts/p").text
    assert "from your own material" in page


def test_models_page_lists_local_first_with_the_installed_models(workspace, monkeypatch):
    import httpx

    class Tags:
        def json(self):
            return {
                "models": [
                    {
                        "name": "llama3.2:3b",
                        "size": 2.0e9,
                        "details": {"family": "llama", "parameter_size": "3.2B"},
                    },
                    {
                        "name": "qwen2.5:7b",
                        "size": 4.7e9,
                        "details": {"family": "qwen2", "parameter_size": "7.6B"},
                    },
                ]
            }

    monkeypatch.setattr(httpx, "get", lambda url, timeout=None: Tags())
    client = TestClient(create_app(workspace, Lifetime()))
    page = client.get("/settings/models").text
    assert '<option value="llama3.2:3b" data-family="llama">' in page
    assert "ollama (local, the default)" in page
    assert page.index("ollama (local, the default)") < page.index("claude-code (remote)")
    r = client.post(
        "/settings/models/tutor",
        data={"provider": "ollama", "model": "llama3.2:3b", "family": ""},
        follow_redirects=False,
    )
    assert "ok=0" in r.headers["location"] and "family" in r.headers["location"]

    def down(url, timeout=None):
        raise httpx.ConnectError("refused")

    monkeypatch.setattr(httpx, "get", down)
    assert "Ollama is not answering" in client.get("/settings/models").text
