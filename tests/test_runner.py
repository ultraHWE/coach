"""The second runner: a whole session through the state machine with a scripted tutor and the
offline grader, from the Talk page and from the machine directly."""

from __future__ import annotations

import json

from conftest import set_offline_grader, write_concept, write_links
from fastapi.testclient import TestClient

from coachkit import records, runner, scheduler
from coachkit.app.lifetime import Lifetime
from coachkit.app.web import create_app
from coachkit.providers import Provider, build_provider

C = [
    {
        "id": "c1",
        "text": "States that the network layer carries packets between end systems across subnetworks",
        "axes": {"accuracy": 1},
    },
    {
        "id": "c2",
        "text": "Explains that routers forward hop by hop using network addresses",
        "axes": {"mechanism": 1},
    },
    {"id": "m1", "text": "a router works at layer 2", "axes": {"accuracy": 1}, "must_not": True},
]


class ScriptedTutor(Provider):
    """Answers each kind of request with a fixed JSON reply, keyed by a word in the instruction."""

    def __init__(self):
        super().__init__("tutor", "fake", "offline", "scripted", "fake", None, None, None)
        self.calls = []

    def complete(self, system, user, temperature=0.2):
        self.calls.append(user[:40])
        if user.startswith("Learn step"):
            return json.dumps(
                {
                    "explanation": "The network layer carries packets across subnetworks.",
                    "uncertainty_note": None,
                }
            )
        if user.startswith("Explain step"):
            return json.dumps(
                {
                    "text": "A packet crosses three networks. What does this layer do at each hop?",
                    "lens": "scenario",
                    "audience": "peer",
                    "criteria_ids": ["c1", "c2"],
                    "gate_passed": True,
                }
            )
        if user.startswith("Probe step"):
            probes = json.loads(user.split("Context:\n", 1)[1])["probes_so_far"]
            if probes == 0:
                return json.dumps(
                    {
                        "probe": "What decides the next hop?",
                        "stop": False,
                        "acknowledgement": "Noted.",
                    }
                )
            return json.dumps({"probe": None, "stop": True, "acknowledgement": None})
        if user.startswith("The learner said"):
            return json.dumps({"key_points": "It carries packets hop by hop using addresses."})
        if user.startswith("Feedback step"):
            return json.dumps(
                {
                    "top": ["You did not say how the next hop is chosen."],
                    "sections": {"missing_or_wrong": ["c2 absent"]},
                }
            )
        if user.startswith("Wrap-up"):
            return json.dumps(
                {"summary": "One concept reviewed.", "next": "Network layer again soon."}
            )
        return "{}"


def setup(workspace):
    set_offline_grader(workspace, samples=1)
    write_concept(workspace, "network-layer", "Network layer", C)
    write_links(workspace, [])
    return ScriptedTutor(), build_provider(workspace, "grader")


def test_full_session_on_a_new_concept(workspace):
    tutor, grader = setup(workspace)
    sess = runner.Session(workspace, coach=runner.Coach(workspace, tutor), grader=grader)
    state = sess.start()
    assert state["step"] == "learn_guess" and "Network layer" in state["chat"][-1]["text"]
    sess.act("say", "something about packets")
    assert sess.state["step"] == "learn_classify" and any(
        m["kind"] == "explanation" for m in sess.state["chat"]
    )
    sess.act("say", "a component, part of the OSI model")
    assert sess.state["step"] == "confidence"
    sess.act("say", "3")
    assert sess.state["step"] == "explain" and "three networks" in sess.state["chat"][-1]["text"]
    sess.act("say", "The network layer carries packets between end systems across subnetworks.")
    assert sess.state["step"] == "probe" and "next hop" in sess.state["chat"][-1]["text"]
    sess.act("say", "Routers forward hop by hop using network addresses.")
    assert sess.state["step"] == "second"
    assert any(m["kind"] == "grade" for m in sess.state["chat"]) and any(
        m["kind"] == "feedback" for m in sess.state["chat"]
    )
    attempt = records.list_attempts(workspace)[0]
    assert (
        attempt.data["mode"] == "learn"
        and attempt.cold is False
        and attempt.data["assisted_reason"] == "learn_step"
    )
    assert attempt.data["guess"] == "something about packets" and attempt.data["classification"]
    marks = {m["id"]: m["mark"] for m in attempt.grading["marks"]}
    assert marks["c1"] == "present" and attempt.scores["fsrs_rating"] is None
    assert (
        attempt.data["models"]["tutor"] == "fake:scripted"
        and attempt.data["models"]["grader"] == "offline:keyword-v1"
    )
    sess.act("skip")  # no second attempt
    assert sess.state["step"] == "done"
    item = scheduler.find_item(scheduler.load_schedule(workspace), "network-layer", "concept")
    assert item and item["due"] > sess.state["started"]
    sessions = records.list_sessions(workspace)
    assert (
        sessions
        and sessions[0].front["items"][0]["outcome"] == "assisted"
        and "Network layer again" in sessions[0].front["next"]
    )
    assert (workspace.inbox / runner.STATE_FILE).is_file()


def test_review_show_me_and_stop(workspace):
    tutor, grader = setup(workspace)
    text = (
        (workspace.concepts / "network-layer.md")
        .read_text(encoding="utf-8")
        .replace("state: unseen", "state: demonstrated")
    )
    (workspace.concepts / "network-layer.md").write_text(text, encoding="utf-8")
    data = scheduler.load_schedule(workspace)
    item = scheduler.new_item("network-layer", "concept", scheduler.now_utc())
    item["reps"], item["cold_passes"], item["state"] = 1, 1, "review"
    data["items"].append(item)
    scheduler.save_schedule(workspace, data)
    sess = runner.Session(workspace, coach=runner.Coach(workspace, tutor), grader=grader)
    sess.start()
    assert sess.state["step"] == "confidence" and "Review" in sess.state["chat"][-1]["text"]
    sess.act("say", "four")
    assert sess.state["step"] == "explain"
    sess.act("say", "show me the answer")
    assert sess.state["step"] == "second"
    attempt = records.list_attempts(workspace)[0]
    assert attempt.data["assisted_reason"] == "show_me" and attempt.cold is False
    assert attempt.data["transcript"][-1]["role"] == "show_me"
    sess.act("stop")
    assert sess.state["step"] == "done"


def test_session_page_says_when_the_tutor_cannot_be_reached(workspace):
    client = TestClient(create_app(workspace, Lifetime()))
    page = client.get("/talk").text  # the old address lands on the Session page
    assert "Session" in page and "cannot be reached" in page and "disabled" in page
    assert "Settings &gt; Models" in page
    r = client.post("/talk/start", follow_redirects=False)
    assert r.status_code == 303 and "ok=0" in r.headers["location"]


def test_talk_page_drives_a_session(workspace):
    tutor, grader = setup(workspace)
    app = create_app(workspace, Lifetime())
    app.state.talk_coach = runner.Coach(workspace, tutor)
    app.state.talk_grader = grader
    client = TestClient(app)
    assert client.post("/talk/start", follow_redirects=False).status_code == 303
    page = client.get("/talk").text
    assert "thirty seconds" in page and "Start recording" in page
    client.post("/talk/act", data={"action": "say", "text": "a guess"})
    client.post("/talk/act", data={"action": "say", "text": "a mechanism"})
    client.post("/talk/act", data={"action": "say", "text": "4"})
    page = client.get("/talk").text
    assert "three networks" in page and "Show me the answer" in page
    client.post(
        "/talk/act",
        data={
            "action": "say",
            "text": "The network layer carries packets between end systems across subnetworks.",
            "words": json.dumps([{"w": "the", "start": 0.3, "end": 0.5}]),
        },
    )
    client.post(
        "/talk/act",
        data={"action": "say", "text": "Routers forward hop by hop using network addresses."},
    )
    page = client.get("/talk").text
    assert "Second attempt" in page
    client.post("/talk/act", data={"action": "skip"})
    page = client.get("/talk").text
    assert "finished" in page and "Clear and start again" in page
    assert records.list_attempts(workspace)[0].data["transcript"][0]["input"] == "voice"
    client.post("/talk/reset")
    assert not (workspace.inbox / runner.STATE_FILE).exists()


def test_stored_sample_prompts_are_used_before_the_model(workspace):
    tutor, grader = setup(workspace)
    f = workspace.concepts / "network-layer.md"
    f.write_text(
        f.read_text(encoding="utf-8").replace(
            "criteria_version: 1",
            'sample_prompts:\n  - lens: scenario\n    text: "A packet crosses three networks."\n'
            '  - lens: why_not\n    text: "Why not route by MAC address?"\ncriteria_version: 1',
        ),
        encoding="utf-8",
    )
    coach = runner.Coach(workspace, tutor)
    concept = records.load_concept(f)
    q = coach.question(concept, [], "concept", {})
    assert q["text"] == "A packet crosses three networks." and q["source"] == "sample_prompt"
    assert q["criteria_ids"] == ["c1", "c2"] and not tutor.calls
    q2 = coach.question(concept, ["A packet crosses three networks."], "concept", {})
    assert q2["text"] == "Why not route by MAC address?" and q2["lens"] == "why_not"
    q3 = coach.question(concept, [q["text"], q2["text"]], "concept", {})
    assert "three networks" in q3["text"] and tutor.calls  # spent: the model is asked


def test_local_model_gets_compact_prompts(workspace):
    """On an ollama tutor the system prompt is only the step's sections and the concept is the
    body paragraphs and criteria text; on any other provider it stays the whole file."""
    tutor, _ = setup(workspace)
    seen = []

    class Local(ScriptedTutor):
        def complete(self, system, user, temperature=0.2):
            seen.append((system, user))
            return super().complete(system, user, temperature)

    full = runner.Coach(workspace, Local())
    local_provider = Local()
    local_provider.type = "ollama"
    local = runner.Coach(workspace, local_provider)
    assert local.compact and not full.compact
    concept = records.load_concept(workspace.concepts / "network-layer.md")
    full.explain(concept, None, "a guess")
    local.explain(concept, None, "a guess")
    (full_sys, full_user), (local_sys, local_user) = seen
    assert "## Explain step" in full_sys and "## Learn step" in full_sys
    assert "## Learn step" in local_sys and "## Explain step" not in local_sys
    assert len(local_sys) < len(full_sys)
    payload = json.loads(local_user.split("Context:\n", 1)[1])["concept"]
    assert set(payload) == {"name", "layer", "source_confidence", "body", "criteria"}
    first = payload["criteria"][0]
    assert first["id"] == "c1" and first["text"] == C[0]["text"] and "axes" not in first
    local.probe(concept, [{"role": "answer", "text": "packets"}], 0)
    assert "## Rules" in seen[-1][0] and "Interview style" not in seen[-1][0]
