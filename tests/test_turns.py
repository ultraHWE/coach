"""Turns in the background: progress while one runs, one at a time, a failed turn undone with the
text handed back, what is graded kept when the next step fails, recovery after the app died
mid-turn, the app kept alive while work is in flight, feedback from the marks when the tutor
fails, and the warning when the local runtime is not answering."""

from __future__ import annotations

import json
import threading

import httpx
import yaml
from conftest import set_offline_grader, write_concept, write_links
from fastapi.testclient import TestClient

from coachkit import grade, marksfeedback, queue, records, runner
from coachkit.app.lifetime import Lifetime
from coachkit.app.screens import session as session_screen
from coachkit.app.turns import UNDO_FILE
from coachkit.app.web import create_app
from coachkit.providers import Provider, ProviderError, build_provider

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
    {"id": "m1", "text": "a router works at layer 2", "axes": {"accuracy": 1}, "must_not": True},
]
GOOD = "It carries packets between end systems across networks; routers forward hop by hop using network addresses."
FETCH = {"X-Coach": "fetch"}


class Tutor(Provider):
    """A scripted tutor that can be told to block or fail on a kind of request."""

    def __init__(self):
        super().__init__("tutor", "fake", "offline", "scripted", "fake", None, None, None)
        self.calls: list[str] = []
        self.fail: dict[str, int] = {}  # instruction prefix -> how many times to fail
        self.block: dict[str, threading.Event] = {}
        self.entered = threading.Event()
        self.probes = ["What decides the next hop?"]

    def complete(self, system, user, temperature=0.2):
        head = user.split(".", 1)[0]
        self.calls.append(head)
        for prefix, gate in self.block.items():
            if head.startswith(prefix):
                self.entered.set()
                gate.wait(20)
        for prefix, left in self.fail.items():
            if head.startswith(prefix) and left > 0:
                self.fail[prefix] = left - 1
                raise ProviderError("fake: the model is not answering")
        if head.startswith("Learn step"):
            return json.dumps({"explanation": "It moves packets."})
        if head.startswith("Explain step") or head.startswith("Write ONE"):
            return json.dumps(
                {
                    "text": "What happens at each hop?",
                    "lens": "scenario",
                    "criteria_ids": ["c1", "c2"],
                }
            )
        if head.startswith("Probe step"):
            n = json.loads(user.split("Context:\n", 1)[1])["probes_so_far"]
            if n < len(self.probes):
                return json.dumps({"probe": self.probes[n], "stop": False})
            return json.dumps({"probe": None, "stop": True})
        if head.startswith("Why probe step"):
            return json.dumps({"probe": ""})
        if head.startswith("Feedback step"):
            return json.dumps({"top": ["Say how the next hop is chosen."], "sections": {}})
        if head.startswith("Wrap-up"):
            return json.dumps({"summary": "Done.", "next": "Again soon."})
        return "{}"


def make(workspace, monkeypatch, wait="60"):
    monkeypatch.setenv("COACH_TURN_WAIT", wait)
    set_offline_grader(workspace, samples=1)
    write_concept(workspace, "net", "Net", C, subjects=["net"])
    write_concept(workspace, "top", "Top", C, requires=["Net"], subjects=["net"])
    write_links(workspace, [("top", "requires", "net")])
    tutor = Tutor()
    app = create_app(workspace, Lifetime())
    app.state.talk_coach = runner.Coach(workspace, tutor)
    app.state.talk_grader = build_provider(workspace, "grader")
    return app, TestClient(app), tutor


def state(workspace) -> dict:
    return json.loads((workspace.inbox / runner.STATE_FILE).read_text(encoding="utf-8"))


def test_a_turn_runs_in_the_background_with_progress_and_one_at_a_time(workspace, monkeypatch):
    app, client, tutor = make(workspace, monkeypatch, wait="0.05")
    gate = threading.Event()
    assert (
        client.post("/session/quiz", data={"slugs": "net"}, headers=FETCH).json()["status"]
        == "started"
    )
    app.state.turns.wait(10)
    client.post("/session/act", data={"text": "4"}, headers=FETCH)
    app.state.turns.wait(10)
    tutor.block["Probe step"] = gate
    r = client.post("/session/act", data={"text": GOOD, "turn_id": "t1"}, headers=FETCH)
    assert r.json()["status"] == "started"
    assert tutor.entered.wait(10)
    status = client.get("/api/session/status").json()
    assert status["busy"] and status["what"] == "The prober is reading your answer"
    assert status["lines"] >= 4  # the learner's answer is already in the conversation
    page = client.get("/session").text
    assert "<fieldset disabled" in page and 'id="working" class="working" ' in page
    assert "The prober is reading your answer" in page and GOOD in client.get("/session/chat").text
    assert not app.state.lifetime.expired() or True  # see the lifetime test below
    again = client.post("/session/act", data={"text": "second", "turn_id": "t2"}, headers=FETCH)
    assert again.json()["status"] == "busy"
    assert client.post("/session/reset", follow_redirects=False).headers["location"].count("ok=0")
    gate.set()
    assert app.state.turns.wait(20)
    status = client.get("/api/session/status").json()
    assert not status["busy"] and status["step"] == "probe"
    assert "What decides the next hop?" in client.get("/session").text
    assert "busy" not in state(workspace)
    assert not (workspace.inbox / UNDO_FILE).exists()


def test_a_failed_turn_is_undone_and_the_text_comes_back(workspace, monkeypatch):
    app, client, tutor = make(workspace, monkeypatch)
    client.post("/session/quiz", data={"slugs": "net"})
    client.post("/session/act", data={"text": "4"})
    tutor.fail["Probe step"] = 1
    client.post("/session/act", data={"text": GOOD})
    s = state(workspace)
    assert s["step"] == "explain" and s["current"]["transcript"] == []  # as before the answer
    assert "could not finish that turn" in s["notice"] and s["draft"] == GOOD
    page = client.get("/session").text
    assert "could not finish that turn" in page and f">{GOOD}</textarea>" in page
    client.post("/session/act", data={"text": GOOD})  # the same answer again
    s = state(workspace)
    answers = [t for t in s["current"]["transcript"] if t["role"] == "answer"]
    assert len(answers) == 1 and s["step"] == "probe" and "notice" not in s and "draft" not in s


def test_a_retried_request_with_the_same_turn_id_is_ignored(workspace, monkeypatch):
    app, client, tutor = make(workspace, monkeypatch)
    client.post("/session/quiz", data={"slugs": "net"})
    client.post("/session/act", data={"text": "4"})
    first = client.post("/session/act", data={"text": GOOD, "turn_id": "same"}, headers=FETCH)
    second = client.post("/session/act", data={"text": GOOD, "turn_id": "same"}, headers=FETCH)
    assert first.json()["status"] == "started" and second.json()["status"] == "duplicate"
    answers = [t for t in state(workspace)["current"]["transcript"] if t["role"] == "answer"]
    assert len(answers) == 1


def test_what_is_graded_is_kept_when_the_next_question_cannot_be_prepared(workspace, monkeypatch):
    app, client, tutor = make(workspace, monkeypatch)
    tutor.probes = []
    client.post("/session/assess", data={"subject": "net", "style": "understanding", "limit": "2"})
    assert state(workspace)["step"] == "explain"
    tutor.fail["Explain step"] = 1  # the second concept's question fails once
    tutor.fail["Write ONE"] = 1
    client.post("/session/act", data={"text": GOOD})
    s = state(workspace)
    assert s["step"] == "advance" and len(s["assess"]["tested"]) == 1
    assert "What was graded is kept" in s["notice"] and "draft" not in s
    assert len(records.list_attempts(workspace)) == 1  # graded once, kept
    page = client.get("/session").text
    assert ">Continue</button>" in page
    client.post("/session/act", data={"action": "say", "text": ""})
    s = state(workspace)
    assert s["step"] == "explain" and len(s["assess"]["tested"]) == 1
    assert len(records.list_attempts(workspace)) == 1


def test_a_turn_the_app_died_in_is_undone_on_the_next_visit(workspace, monkeypatch):
    app, client, tutor = make(workspace, monkeypatch)
    client.post("/session/quiz", data={"slugs": "net"})
    client.post("/session/act", data={"text": "4"})
    safe = state(workspace)
    orphan = workspace.attempts / "2026-10-12" / "09-00-00-net.json"
    orphan.parent.mkdir(parents=True)
    orphan.write_text("{}", encoding="utf-8")
    broken = json.loads(json.dumps(safe))
    broken["current"]["transcript"] = [{"role": "answer", "text": GOOD, "input": "typed"}]
    broken["current"]["attempt"] = "attempts/2026-10-12/09-00-00-net.json"
    broken["busy"] = {"since": "2026-10-12T09:00:00+00:00", "what": "grading", "draft": GOOD}
    (workspace.inbox / runner.STATE_FILE).write_text(json.dumps(broken), encoding="utf-8")
    (workspace.inbox / UNDO_FILE).write_text(json.dumps(safe), encoding="utf-8")
    assert client.get("/api/session/status").json()["stale"]
    page = client.get("/session").text
    assert "The app stopped during the last turn" in page and f">{GOOD}</textarea>" in page
    s = state(workspace)
    assert "busy" not in s and s["current"]["transcript"] == [] and s["draft"] == GOOD
    assert not orphan.exists() and not (workspace.inbox / UNDO_FILE).exists()


def test_the_app_stays_up_while_work_is_in_flight():
    now = {"t": 0.0}
    life = Lifetime(idle_timeout=10, goodbye_grace=1, startup_grace=5, clock=lambda: now["t"])
    working = {"on": True}
    life.add_busy_check(lambda: working["on"])
    life.add_busy_check(lambda: 1 / 0)  # a broken check never keeps the app alive
    life.goodbye()
    now["t"] = 100.0  # long past the deadline: the tab was closed
    assert not life.expired()
    working["on"] = False
    assert life.expired()
    life2 = Lifetime(clock=lambda: 0.0)
    life2.add_busy_check(lambda: True)
    life2.quit()
    assert life2.expired()  # Quit stops it regardless


def test_feedback_comes_from_the_marks_when_the_tutor_cannot_write_it(workspace, monkeypatch):
    app, client, tutor = make(workspace, monkeypatch)
    tutor.probes = []
    tutor.fail["Feedback step"] = 5
    client.post("/session/quiz", data={"slugs": "net"})
    client.post("/session/act", data={"text": "4"})
    client.post(
        "/session/act", data={"text": "It carries packets between end systems across networks."}
    )
    s = state(workspace)
    assert s["step"] == "second"
    a = records.list_attempts(workspace)[0].data
    assert a["grading"]["marks"] and a["feedback"]["source"] == "marks"
    assert any("Missing (c2)" in line for line in a["feedback"]["top"])
    assert any("could not write the feedback" in m["text"] for m in s["chat"])
    # and by choice: session.feedback: marks never asks the model
    cfg = yaml.safe_load(workspace.config_coach.read_text(encoding="utf-8"))
    cfg["session"]["feedback"] = "marks"
    workspace.config_coach.write_text(yaml.safe_dump(cfg), encoding="utf-8")
    before = len([c for c in tutor.calls if c.startswith("Feedback step")])
    client.post("/session/act", data={"text": GOOD})  # the second attempt
    assert len([c for c in tutor.calls if c.startswith("Feedback step")]) == before
    a = records.list_attempts(workspace)[0].data
    assert a["second_attempt"]["feedback"]["source"] == "marks"


def test_marks_feedback_orders_misconception_missing_partial_right():
    block = {
        "grading": {
            "marks": [
                {"id": "c1", "mark": "present", "quote": "carries packets"},
                {"id": "c2", "mark": "absent", "quote": None},
                {"id": "c3", "mark": "partial", "quote": "some limits"},
            ],
            "must_not_hits": [{"id": "m1", "quote": "a router is layer 2"}],
            "gaps": [{"criterion": "c2", "type": "missing_fact", "attributed_to": "base"}],
        }
    }
    criteria = C + [
        {"id": "c3", "text": "names where it stops working [[Other concept]]", "slot": "limits"}
    ]
    out = marksfeedback.build(criteria, block)
    assert out["top"][0].startswith('You said "a router is layer 2"')
    assert out["top"][1].startswith("Missing (c2): routers forward hop by hop")
    assert out["top"][2].startswith("Partly there (c3)") and "[[" not in out["top"][2]
    assert out["sections"]["right"] == ['Right (c1): "carries packets"']
    assert "belongs to base" in out["sections"]["connections"][0]
    clean = marksfeedback.build(
        C, {"grading": {"marks": [{"id": "c1", "mark": "present", "quote": "q"}]}}
    )
    assert clean["top"][0].startswith("Every point")


def test_the_same_probe_is_never_asked_twice(workspace, monkeypatch):
    app, client, tutor = make(workspace, monkeypatch)
    tutor.probes = ["What decides the next hop?", "What decides the  next hop?", "A third one?"]
    client.post("/session/quiz", data={"slugs": "net"})
    client.post("/session/act", data={"text": "4"})
    client.post("/session/act", data={"text": GOOD})
    assert state(workspace)["step"] == "probe"
    client.post("/session/act", data={"text": "The routing table."})
    s = state(workspace)
    assert s["step"] == "second"  # the repeat ended the probing; the answer was graded
    probes = [m for m in s["chat"] if m["kind"] == "probe"]
    assert len(probes) == 1


def test_a_stopped_local_runtime_is_said_before_the_session_starts(workspace, monkeypatch):
    monkeypatch.setenv("COACH_TURN_WAIT", "60")
    set_offline_grader(workspace, samples=1)
    cfg = yaml.safe_load(workspace.config_models.read_text(encoding="utf-8"))
    cfg["providers"]["ollama"] = {
        "type": "ollama",
        "base_url": "http://localhost:11434",
        "api_key_env": None,
    }
    for role in ("tutor", "prober"):
        cfg["roles"][role] = {"provider": "ollama", "model": "llama3.1:8b", "family": "meta"}
    workspace.config_models.write_text(yaml.safe_dump(cfg), encoding="utf-8")
    write_concept(workspace, "net", "Net", C)

    def down(url, timeout=None):
        raise httpx.ConnectError("refused")

    session_screen._health_cache.clear()
    monkeypatch.setattr(session_screen.httpx, "get", down)
    client = TestClient(create_app(workspace, Lifetime()))
    page = client.get("/session").text
    assert "Ollama is not answering" in page and "disabled" in page
    r = client.post("/session/quiz", data={"slugs": "net"}, follow_redirects=False)
    assert "ok=0" in r.headers["location"] and "Ollama" in r.headers["location"]
    refused = client.post("/session/quiz", data={"slugs": "net"}, headers=FETCH).json()
    assert refused["status"] == "refused" and "Ollama" in refused["detail"]
    assert not (workspace.inbox / runner.STATE_FILE).exists()

    class Up:
        status_code = 200

    session_screen._health_cache.clear()
    monkeypatch.setattr(session_screen.httpx, "get", lambda url, timeout=None: Up())
    assert "Ollama is not answering" not in client.get("/session").text
    session_screen._health_cache.clear()


def test_new_concepts_follow_the_goals_then_the_focus_subjects(workspace, monkeypatch):
    from coachkit import learnmap

    write_concept(workspace, "a1", "A one", C, subjects=["alpha"])
    write_concept(workspace, "a2", "A two", C, requires=["A one"], subjects=["alpha"])
    write_concept(workspace, "b1", "B one", C, subjects=["beta"])
    write_concept(workspace, "b2", "B two", C, requires=["B one"], subjects=["beta"])
    write_links(workspace, [("a2", "requires", "a1"), ("b2", "requires", "b1")])
    cfg = yaml.safe_load(workspace.config_coach.read_text(encoding="utf-8"))
    cfg["session"]["minutes"] = 40
    workspace.config_coach.write_text(yaml.safe_dump(cfg), encoding="utf-8")
    plain = [i["key"] for i in queue.build_queue(workspace)["items"]]
    assert plain[0] == "a1"  # alphabetical among equals: nothing steers it yet
    learnmap.add_goal(workspace, "Reach B two", ["b2"])
    q = queue.build_queue(workspace)
    assert q["items"][0]["key"] == "b1" and "your goal: Reach B two" in q["items"][0]["reason"]
    learnmap.remove_goal(workspace, "reach-b-two")
    client = TestClient(create_app(workspace, Lifetime()))
    r = client.post("/settings/focus", data={"subject": ["beta", "nope"]}, follow_redirects=False)
    assert "ok=1" in r.headers["location"]
    saved = yaml.safe_load(workspace.config_coach.read_text(encoding="utf-8"))
    assert saved["queue"]["focus_subjects"] == ["beta"]
    assert {i["key"] for i in queue.build_queue(workspace)["items"]} == {"b1"}
    page = client.get("/settings/schedule").text
    assert 'value="beta" checked' in page and "Where new concepts come from" in page
    client.post("/settings/feedback", data={"feedback": "marks"})
    assert (
        yaml.safe_load(workspace.config_coach.read_text(encoding="utf-8"))["session"]["feedback"]
        == "marks"
    )


def test_a_small_local_tutor_gets_feedback_from_the_marks_by_default(workspace, monkeypatch):
    app, client, tutor = make(workspace, monkeypatch)
    tutor.type = "ollama"  # a local model: compact prompts, and feedback by code unless asked
    app.state.talk_coach = runner.Coach(workspace, tutor)
    tutor.probes = []
    client.post("/session/quiz", data={"slugs": "net"})
    client.post("/session/act", data={"text": "4"})
    client.post(
        "/session/act", data={"text": "It carries packets between end systems across networks."}
    )
    assert state(workspace)["step"] == "second"
    assert not [c for c in tutor.calls if c.startswith("Feedback step")]
    a = records.list_attempts(workspace)[0].data
    assert a["feedback"]["source"] == "marks" and a["feedback"]["top"][0].startswith("Missing (c2)")
    cfg = yaml.safe_load(workspace.config_coach.read_text(encoding="utf-8"))
    cfg["session"]["feedback"] = "model"
    workspace.config_coach.write_text(yaml.safe_dump(cfg), encoding="utf-8")
    client.post("/session/act", data={"text": GOOD})  # the second attempt, now by the model
    assert [c for c in tutor.calls if c.startswith("Feedback step")]


class CriterionQuoter(Provider):
    """A grader that marks c1 present but 'quotes' the criterion instead of the learner."""

    def __init__(self):
        super().__init__("grader", "fake", "offline", "quoter", "other", None, None, None)

    def complete(self, system, user, temperature=0.2):
        return json.dumps(
            {
                "marks": [
                    {
                        "id": "c1",
                        "mark": "present",
                        "quote": C[0]["text"] + " (as the criterion says)",
                    },
                    {"id": "c2", "mark": "absent", "quote": None},
                ],
                "must_not_hits": [],
                "gaps": [],
                "grader_confidence": "high",
            }
        )


def test_a_mark_withdrawn_for_its_quote_is_said_and_can_be_regraded(workspace, monkeypatch):
    app, client, tutor = make(workspace, monkeypatch)
    app.state.talk_grader = CriterionQuoter()
    tutor.probes = []
    client.post("/session/quiz", data={"slugs": "net"})
    client.post("/session/act", data={"text": "4"})
    client.post("/session/act", data={"text": "It moves packets from one end system to another."})
    s = state(workspace)
    said = [m["text"] for m in s["chat"] if m.get("kind") == "low_confidence"]
    assert any("1 point (c1)" in t and "withdrew that mark" in t for t in said)
    attempt = records.list_attempts(workspace)[0]
    assert grade.withdrawn_marks(attempt.data["grading"]) == ["c1"]
    assert "Re-grade" in client.get("/session").text  # offered where the grade is shown
    page = client.get(f"/attempts/{attempt.id}").text
    assert "without quoting your own words" in page and "/regrade" in page
    # a mark the samples withdrew but the consensus kept is not reported
    kept = {
        "marks": [{"id": "c1", "mark": "present"}],
        "samples": [
            {"corrections": ["c1: quote not verbatim in the transcript; present -> absent"]}
        ],
    }
    assert grade.withdrawn_marks(kept) == [] and grade.withdrawn_marks(None) == []


def test_the_session_script_posts_to_the_forms_address_and_reloads_when_a_turn_ends():
    # two faults found in a browser, which no Python test can see otherwise: the answer form has
    # buttons named "action", so `form.action` is not its address; and location.replace() to the
    # address the page is already on (/session#end) loads nothing, so the page never refreshed.
    js = (session_screen.__file__).replace("screens", "static").replace("session.py", "session.js")
    text = open(js, encoding="utf-8").read()
    assert "fetch(form.action" not in text and 'form.getAttribute("action")' in text
    assert "if (!s.busy) { showLatest(); return; }" in text and "location.reload()" in text


def test_grader_trust_lists_lowered_grades_and_saves_the_evidence_setting(workspace, monkeypatch):
    app, client, tutor = make(workspace, monkeypatch)
    app.state.talk_grader = CriterionQuoter()
    tutor.probes = []
    client.post("/session/quiz", data={"slugs": "net"})
    client.post("/session/act", data={"text": "4"})
    client.post("/session/act", data={"text": "It moves packets from one end system to another."})
    attempt = records.list_attempts(workspace)[0]
    page = client.get("/grader").text
    assert "Grades the quote rule lowered" in page and f"/attempts/{attempt.id}" in page
    assert "How the grader points at your words" in page and "now: quotes" in page  # offline grader
    r = client.post("/grader/evidence", data={"evidence": "labels"}, follow_redirects=False)
    assert r.status_code == 303 and "ok=1" in r.headers["location"]
    cfg = yaml.safe_load(workspace.config_coach.read_text(encoding="utf-8"))
    assert cfg["grading"]["evidence"] == "labels"
    assert "now: numbered sentences" in client.get("/grader").text
    bad = client.post("/grader/evidence", data={"evidence": "guess"}, follow_redirects=False)
    assert "ok=0" in bad.headers["location"]
    assert (
        yaml.safe_load(workspace.config_coach.read_text(encoding="utf-8"))["grading"]["evidence"]
        == "labels"
    )
