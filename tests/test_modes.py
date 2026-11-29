"""Every mode on the one runner, with a scripted tutor and the offline grader: learn, quiz,
assess (adaptive, report, schedule seeded) and challenge (mapping, inline criteria, evidence-only
scheduling, the comparison record); the 'why' probe after a clean answer; re-grade in session."""

from __future__ import annotations

import json

from conftest import set_offline_grader, write_concept, write_links

from coachkit import modes, records, runner, scheduler
from coachkit.providers import Provider, build_provider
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


class Tutor(Provider):
    """Answers by the instruction's first words; records every call."""

    def __init__(self, probe_first=True, criteria=None):
        super().__init__("tutor", "fake", "offline", "scripted", "fake", None, None, None)
        self.calls: list[str] = []
        self.probe_first = probe_first
        self.criteria = criteria

    def complete(self, system, user, temperature=0.2):
        self.calls.append(user.split(".", 1)[0])
        if user.startswith("Learn step"):
            return json.dumps({"explanation": "It moves packets.", "uncertainty_note": None})
        if user.startswith("Explain step"):
            return json.dumps(
                {
                    "text": "What happens at each hop?",
                    "lens": "scenario",
                    "criteria_ids": ["c1", "c2"],
                }
            )
        if user.startswith("Probe step"):
            n = json.loads(user.split("Context:\n", 1)[1])["probes_so_far"]
            if self.probe_first and n == 0:
                return json.dumps({"probe": "What decides the next hop?", "stop": False})
            return json.dumps({"probe": None, "stop": True})
        if user.startswith("Why probe step"):
            return json.dumps({"probe": "Why is that true rather than the alternative?"})
        if user.startswith("Challenge step"):
            return json.dumps(
                {
                    "title": "Two sum with a hash map",
                    "show_user": "",
                    "opening": "Walk me through it.",
                    "criteria": self.criteria
                    or [
                        {
                            "id": "d1",
                            "slot": "mechanism",
                            "text": "uses a hash map for constant lookups",
                            "axes": {"mechanism": 1},
                            "concept": "net",
                        },
                        {
                            "id": "d2",
                            "slot": "limits",
                            "text": "states linear time and linear space",
                            "axes": {"accuracy": 1},
                        },
                        {
                            "id": "d3",
                            "text": "a sorted array is faster here",
                            "axes": {"accuracy": 1},
                            "must_not": True,
                        },
                    ],
                    "concepts": ["net", "ghost"],
                    "private": {
                        "patterns": ["lookup table"],
                        "commonalities": ["both store"],
                        "differences": ["one sorts"],
                    },
                }
            )
        if user.startswith("The learner said"):
            return json.dumps({"key_points": "It routes packets."})
        if user.startswith("Feedback step"):
            return json.dumps({"top": ["Say how the next hop is chosen."], "sections": {}})
        if user.startswith("Wrap-up"):
            return json.dumps({"summary": "Done.", "next": "Again soon."})
        return "{}"


def graph(workspace):
    set_offline_grader(workspace, samples=1)
    write_concept(workspace, "base", "Base", C, subjects=["net"])
    write_concept(workspace, "net", "Net", C, requires=["Base"], subjects=["net"])
    write_concept(workspace, "top", "Top", C, requires=["Net"], subjects=["net"])
    write_concept(workspace, "side", "Side", C, requires=["Net"], subjects=["net"])
    write_links(
        workspace,
        [("net", "requires", "base"), ("top", "requires", "net"), ("side", "requires", "net")],
    )
    return build_provider(workspace, "grader")


def session(workspace, tutor):
    return runner.Session(
        workspace, coach=runner.Coach(workspace, tutor), grader=build_provider(workspace, "grader")
    )


def answer_until(
    sess,
    text="It carries packets between end systems across networks; routers forward hop by hop using network addresses.",
):
    for _ in range(8):
        if sess.state["step"] in ("explain", "probe"):
            sess.act("say", text)
        else:
            return


def test_next_assess_concept_goes_up_after_a_pass_and_down_after_a_miss(workspace):
    graph(workspace)
    first = modes.next_assess_concept(workspace, "net", {}, None)
    assert first == "net"  # the concept most others depend on
    up = modes.next_assess_concept(
        workspace, "net", {"net": "demonstrated"}, ("net", "demonstrated")
    )
    assert up in ("top", "side")
    down = modes.next_assess_concept(workspace, "net", {"net": "unknown"}, ("net", "unknown"))
    assert down == "base"
    assert modes.root_gaps(workspace, {"net": "unknown", "base": "unknown"}) == ["base"]


def test_assess_runs_cold_writes_a_valid_report_and_seeds_the_schedule(workspace):
    graph(workspace)
    tutor = Tutor(probe_first=False)
    sess = session(workspace, tutor)
    sess.start_assess("net", "interview", limit=2)
    assert sess.state["mode"] == "assess" and sess.state["step"] == "explain"
    assert not any("Learn step" in c for c in tutor.calls)  # no teaching
    answer_until(sess)
    answer_until(sess)
    assert sess.state["step"] == "done"
    report = workspace.root / sess.state["assess"]["report"]
    assert validate_file(workspace, report) == []
    text = report.read_text(encoding="utf-8")
    assert "style: interview" in text and "placements:" in text
    attempts = records.list_attempts(workspace)
    assert len(attempts) == 2 and all(a.mode == "assess" for a in attempts)
    assert all(a.data["assess_style"] == "interview" for a in attempts)
    assert all(validate_file(workspace, workspace.root / a.rel) == [] for a in attempts)
    assert all("duration_seconds" in a.data for a in attempts)
    assert not any(a.data.get("feedback") for a in attempts)  # feedback waits for the end
    items = scheduler.load_schedule(workspace)["items"]
    assert {it["key"] for it in items} >= {a.slug for a in attempts}


def test_a_clean_answer_gets_one_why_probe(workspace):
    graph(workspace)
    tutor = Tutor(probe_first=False)
    sess = session(workspace, tutor)
    sess.start_quiz(["net"])
    sess.act("say", "4")
    sess.act("say", "It carries packets between end systems across networks.")
    assert sess.state["step"] == "probe" and "Why is that true" in sess.state["chat"][-1]["text"]
    sess.act("say", "Because only the network layer sees the whole path.")
    assert sess.state["step"] == "second"


def test_learn_and_quiz_start_from_a_concept(workspace):
    graph(workspace)
    sess = session(workspace, Tutor())
    sess.start_learn("top")
    assert sess.state["mode"] == "learn" and sess.state["step"] == "learn_guess"
    assert sess.state["current"]["gate"] == [{"slug": "net"}]
    sess = session(workspace, Tutor())
    sess.start_quiz(["base", "net"], "the path")
    assert sess.state["mode"] == "quiz" and len(sess.state["items"]) == 1
    try:
        session(workspace, Tutor()).start_learn("ghost")
        raise AssertionError("expected RunnerError")
    except runner.RunnerError:
        pass


def test_a_challenge_maps_privately_grades_inline_and_schedules_by_evidence(workspace):
    graph(workspace)
    sess = session(workspace, Tutor())
    sess.start_challenge("defend", text="def two_sum(nums, t): seen = {} ...")
    cur = sess.state["current"]
    assert cur["challenge"]["mode"] == "defend" and cur["challenge"]["concepts"] == ["net"]
    assert [c["id"] for c in cur["challenge"]["criteria"]] == ["d1", "d2", "d3"]
    assert "constant lookups" not in json.dumps(sess.state["chat"])  # the criteria stay private
    answer_until(sess, "I use a hash map for constant lookups; it is linear time and linear space.")
    assert sess.state["step"] == "second"
    sess.act("skip")
    attempts = records.list_attempts(workspace)
    a = attempts[0].data
    assert a["mode"] == "defend" and a["criteria"][0]["id"] == "d1" and a["concepts"] == ["net"]
    assert a["decision_list"] and a["challenge"]["flavor"] == "defend"
    assert (workspace.root / a["work"]["path"]).is_file() and "material/" in a["work"]["path"]
    assert validate_file(workspace, workspace.root / attempts[0].rel) == []
    keys = {it["key"] for it in scheduler.load_schedule(workspace)["items"]}
    assert a["slug"] not in keys  # never a review item itself


def test_compare_needs_two_pieces_and_writes_the_comparison(workspace):
    graph(workspace)
    sess = session(workspace, Tutor())
    try:
        sess.start_challenge("compare", text="only one piece")
        raise AssertionError("expected RunnerError")
    except runner.RunnerError as e:
        assert "two or more" in str(e)
    sess.start_challenge("compare", text="file one\n---\nfile two")
    answer_until(sess, "I use a hash map for constant lookups; linear time and linear space.")
    sess.act("skip")
    comp = next((workspace.root / "comparisons").glob("*.md"))
    assert validate_file(workspace, comp) == []
    assert "lookup table" in comp.read_text(encoding="utf-8")


def test_a_challenge_the_tutor_cannot_map_is_refused_plainly(workspace):
    graph(workspace)
    sess = session(
        workspace, Tutor(criteria=[{"id": "d1", "text": "one point", "axes": {"accuracy": 1}}])
    )
    try:
        sess.start_challenge("decide", text="mutex or lock-free queue for this ISR")
        raise AssertionError("expected ChallengeError")
    except modes.ChallengeError as e:
        assert "two gradable points" in str(e)


def test_regrade_in_session_when_the_grader_was_unsure(workspace, monkeypatch):
    graph(workspace)
    sess = session(workspace, Tutor(probe_first=False))
    sess.start_quiz(["net"])
    sess.act("say", "3")
    answer_until(sess)
    assert sess.state["step"] == "second"
    sess.state["current"]["low_confidence"] = True
    sess.act("regrade")
    texts = [m["text"] for m in sess.state["chat"]]
    assert "Re-graded." in texts and sess.state["step"] == "second"
    a = records.list_attempts(workspace)[0].data
    assert a.get("grading_history")
