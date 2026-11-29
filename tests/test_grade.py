"""The grader adapter: JSON extraction, the quote rule, source-limited caps, consensus, evidence
by label for a small local grader, and the end-to-end run with the offline provider."""

from __future__ import annotations

import json

import pytest
import yaml
from conftest import attempt_for, set_offline_grader, write_concept

from coachkit import grade, records
from coachkit.grade import GradeError, consensus, extract_json, grade_attempt, normalise_sample
from coachkit.providers import Provider

CRITERIA = [
    {
        "id": "c1",
        "text": "Says the layer carries packets between end systems across subnetworks",
        "axes": {"accuracy": 1},
    },
    {
        "id": "c2",
        "text": "Explains that routers forward hop by hop using addresses",
        "axes": {"mechanism": 1},
        "source_confidence": "thin",
    },
    {
        "id": "m1",
        "text": "Claims a router works at layer 2",
        "axes": {"accuracy": 1},
        "must_not": True,
    },
]
LEARNER = "The network layer carries packets between end systems across subnetworks. Routers forward hop by hop using addresses."


def test_extract_json_tolerates_fences_and_prose():
    assert extract_json('```json\n{"a": 1}\n```')["a"] == 1
    assert extract_json('Here you go: {"a": {"b": 2}} thanks')["a"]["b"] == 2
    assert extract_json('{"a": 1}')["a"] == 1
    with pytest.raises(GradeError):
        extract_json("no json here")


def test_normalise_enforces_quote_rule_source_cap_and_missing_marks():
    sample = {
        "marks": [
            {
                "id": "c1",
                "mark": "present",
                "quote": "carries packets between end systems",
                "note": "ok",
            },
            {
                "id": "c2",
                "mark": "present",
                "quote": "routers forward hop by hop using addresses",
                "note": "ok",
            },
        ],
        "must_not_hits": [{"id": "m1", "quote": "a router works at layer 2", "note": "not said"}],
        "gaps": [{"criterion": "c2", "type": "weak_reasoning"}],
        "grader_confidence": "high",
    }
    out = normalise_sample(sample, CRITERIA, LEARNER)
    marks = {m["id"]: m for m in out["marks"]}
    assert marks["c1"]["mark"] == "present"
    assert marks["c2"]["mark"] == "partial" and "source-limited" in marks["c2"]["note"]
    assert out["must_not_hits"] == []  # the quote is not in the transcript
    assert any("dropped" in c for c in out["corrections"])

    sample["marks"][0]["quote"] = "words the learner never said"
    out = normalise_sample(sample, CRITERIA, LEARNER)
    assert {m["id"]: m["mark"] for m in out["marks"]}["c1"] == "absent"
    assert any("not verbatim" in c for c in out["corrections"])

    out = normalise_sample({"marks": [], "grader_confidence": "weird"}, CRITERIA, LEARNER)
    assert all(m["mark"] == "absent" for m in out["marks"]) and out["grader_confidence"] == "low"


def test_quote_matching_ignores_whitespace_and_case():
    sample = {
        "marks": [{"id": "c1", "mark": "present", "quote": "Carries   packets between END systems"}]
    }
    out = normalise_sample(sample, CRITERIA, LEARNER)
    assert out["marks"][0]["mark"] == "present"


def _sample(marks: dict[str, str], hits=(), conf="high"):
    return {
        "marks": [
            {"id": k, "mark": v, "quote": "q" if v != "absent" else None, "note": ""}
            for k, v in marks.items()
        ],
        "must_not_hits": [{"id": h, "quote": "q", "note": ""} for h in hits],
        "gaps": [
            {"criterion": k, "type": "missing_fact", "confident_wrong": False}
            for k, v in marks.items()
            if v == "absent"
        ],
        "unverifiable_claims": [],
        "grader_confidence": conf,
    }


def test_consensus_majority_ties_and_low_confidence():
    s = [
        _sample({"c1": "present", "c2": "absent"}),
        _sample({"c1": "present", "c2": "partial"}),
        _sample({"c1": "partial", "c2": "partial"}, hits=["m1"], conf="low"),
    ]
    out = consensus(s, 0.67)
    marks = {m["id"]: m for m in out["marks"]}
    assert marks["c1"]["mark"] == "present" and marks["c1"]["agreement"] == pytest.approx(0.667)
    assert marks["c2"]["mark"] == "partial"
    assert (
        out["low_confidence"] is True
    )  # 2 of 3 is below the 0.67 threshold: the samples disagreed
    assert out["must_not_hits"] == []  # one of three is not half
    assert out["grader_confidence"] == "low"

    s = [_sample({"c1": "present"}), _sample({"c1": "absent"}), _sample({"c1": "partial"})]
    out = consensus(s, 0.67)
    assert (
        out["marks"][0]["mark"] == "absent" and out["low_confidence"] is True
    )  # three-way tie -> conservative

    s = [
        _sample({"c1": "present"}, hits=["m1"]),
        _sample({"c1": "present"}, hits=["m1"]),
        _sample({"c1": "present"}),
    ]
    out = consensus(s, 0.67)
    assert out["must_not_hits"][0]["id"] == "m1" and out["low_confidence"] is False


def test_grade_attempt_with_offline_provider(workspace):
    set_offline_grader(workspace, samples=2)
    write_concept(workspace, "network-layer", "Network layer", CRITERIA)
    concept = records.concept_index(records.list_concepts(workspace))["network-layer"]
    attempt = attempt_for(
        "network-layer",
        LEARNER + " A router works at layer 2 of the model.",
        criteria_ids=["c1", "c2"],
    )
    grading = grade_attempt(workspace, attempt, concept)
    marks = {m["id"]: m for m in grading["marks"]}
    assert marks["c1"]["mark"] == "present" and marks["c1"]["quote"] in LEARNER
    assert marks["c2"]["mark"] == "partial"  # thin source caps a present mark
    assert (
        grading["must_not_hits"][0]["id"] == "m1"
        and "layer 2" in grading["must_not_hits"][0]["quote"]
    )
    assert any(g["confident_wrong"] for g in grading["gaps"])
    assert len(grading["samples"]) == 2 and grading["samples"][0]["raw"].startswith("{")
    assert grading["criteria_version"] == 1 and grading["rubric_version"] == 1
    assert attempt["models"]["grader"] == "offline:keyword-v1"
    assert "not a real grade" in attempt["models"]["grader_note"]


def test_grade_errors_leave_the_attempt_alone(workspace):
    set_offline_grader(workspace)
    write_concept(workspace, "network-layer", "Network layer", CRITERIA)
    concept = records.concept_index(records.list_concepts(workspace))["network-layer"]
    attempt = attempt_for("network-layer", "x", criteria_ids=["c1"])
    attempt["transcript"] = []
    with pytest.raises(GradeError):
        grade_attempt(workspace, attempt, concept)
    assert "grading" not in attempt
    attempt = attempt_for("network-layer", "x", criteria_ids=["c1"])
    with pytest.raises(GradeError):
        grade_attempt(workspace, attempt, concept, second=True)


# --- evidence by label ----------------------------------------------------------------------------

SPOKEN = (
    "The network layer carries packets between end systems across subnetworks. "
    "Routers forward hop by hop using addresses. An L2 switch only sees frames."
)


def test_learner_sentences_are_labelled_and_a_cited_label_becomes_the_sentence():
    turns = [
        {"role": "answer", "text": SPOKEN},
        {"role": "probe", "text": "What decides the next hop?"},
        {"role": "answer", "text": "The destination address does."},
    ]
    labelled, sentences = grade.label_transcript(turns)
    assert len(sentences) == 4 and sentences[3] == "The destination address does."
    assert (
        labelled[0]["text"].startswith("[L1] The network layer")
        and "[L3] An L2" in labelled[0]["text"]
    )
    assert labelled[1] == turns[1] and labelled[2]["text"] == "[L4] The destination address does."
    learner = SPOKEN + "\nThe destination address does."
    for cited in (
        "L2",
        "[L2]",
        "l2",
        "[L2], [L4]",
        "L2 and L4",
        "[L2] Routers forward packets",
        "L2: routers do it",
    ):
        assert grade.resolve_quote(cited, sentences, learner) == sentences[1], cited
    # the learner's own words stay as they are, even when they look like a label
    assert grade.resolve_quote("An L2 switch only sees frames", sentences, learner).startswith(
        "An L2"
    )
    # a label that names no sentence, a paraphrase, and criterion text are left to fail the check
    for bad in ("L9", "[L0]", "L3 routing is done by routers", CRITERIA[0]["text"]):
        assert grade.resolve_quote(bad, sentences, learner) == bad
        assert not grade.quote_is_verbatim(grade.resolve_quote(bad, sentences, learner), learner)
    # without labels nothing is resolved
    assert grade.resolve_quote("L2", None, learner) == "L2"


def test_a_long_unpunctuated_answer_is_cut_into_citable_pieces_of_the_learners_words():
    spoken = " ".join(f"word{i}," if i % 9 == 0 else f"word{i}" for i in range(1, 131))
    pieces = grade.split_sentences(spoken)
    assert len(pieces) > 2 and all(len(p.split()) <= grade.MAX_WORDS for p in pieces)
    assert " ".join(pieces) == spoken and all(grade.quote_is_verbatim(p, spoken) for p in pieces)
    assert grade.split_sentences("  ") == [] and grade.split_sentences("One. Two? Three!") == [
        "One.",
        "Two?",
        "Three!",
    ]


def test_normalise_with_labels_keeps_the_quote_rule():
    _, sentences = grade.label_transcript([{"role": "answer", "text": LEARNER}])
    sample = {
        "marks": [
            {"id": "c1", "mark": "present", "quote": "L1", "note": "ok"},
            {"id": "c2", "mark": "present", "quote": "L7", "note": "names no sentence"},
        ],
        "must_not_hits": [{"id": "m1", "quote": CRITERIA[2]["text"], "note": "criterion text"}],
        "grader_confidence": "high",
    }
    out = normalise_sample(sample, CRITERIA, LEARNER, sentences)
    marks = {m["id"]: m for m in out["marks"]}
    assert marks["c1"]["mark"] == "present" and marks["c1"]["quote"] == sentences[0]
    assert marks["c2"]["mark"] == "absent" and marks["c2"]["quote"] is None
    assert out["must_not_hits"] == [] and any(
        "c2: quote not verbatim" in c for c in out["corrections"]
    )
    hit = normalise_sample(
        {"marks": [], "must_not_hits": [{"id": "m1", "quote": "[L2]"}]},
        CRITERIA,
        LEARNER,
        sentences,
    )
    assert hit["must_not_hits"][0]["quote"] == sentences[1]


class Citing(Provider):
    """A grader that cites labels when it is shown labels, and criterion text when it is not."""

    def __init__(self, kind: str):
        super().__init__("grader", "fake", kind, "citing", "other", None, None, None)
        self.seen: list[str] = []

    def complete(self, system, user, temperature=0.2):
        self.seen.append(user)
        labelled = "[L1]" in user
        return json.dumps(
            {
                "marks": [
                    {
                        "id": "c1",
                        "mark": "present",
                        "quote": "L1" if labelled else CRITERIA[0]["text"],
                    },
                    {
                        "id": "c2",
                        "mark": "partial",
                        "quote": "L2" if labelled else CRITERIA[1]["text"],
                    },
                ],
                "must_not_hits": [],
                "gaps": [],
                "grader_confidence": "high",
            }
        )


def test_a_local_grader_is_asked_for_labels_and_any_other_for_quotes(workspace):
    set_offline_grader(workspace, samples=1)
    write_concept(workspace, "network-layer", "Network layer", CRITERIA)
    concept = records.concept_index(records.list_concepts(workspace))["network-layer"]

    def run(provider):
        attempt = attempt_for("network-layer", LEARNER, criteria_ids=["c1", "c2"])
        return attempt, grade_attempt(workspace, attempt, concept, provider=provider)

    local = Citing("ollama")
    attempt, grading = run(local)
    assert "Evidence by label" in local.seen[0] and "[L2] Routers forward" in local.seen[0]
    marks = {m["id"]: m for m in grading["marks"]}
    assert marks["c1"]["mark"] == "present" and marks["c1"]["quote"] == LEARNER.split(". ")[0] + "."
    assert marks["c2"]["mark"] == "partial" and marks["c2"]["quote"].startswith("Routers forward")
    assert grading["samples"][0]["evidence"] == "labels" and grade.withdrawn_marks(grading) == []
    assert attempt["transcript"][0]["text"] == LEARNER  # the record keeps the words as said

    remote = Citing("anthropic")
    _, grading = run(remote)
    assert "Evidence by label" not in remote.seen[0] and "[L1]" not in remote.seen[0]
    assert "evidence" not in grading["samples"][0]
    assert grade.withdrawn_marks(grading) == [
        "c1",
        "c2",
    ]  # criterion text is not the learner's words

    cfg = yaml.safe_load(workspace.config_coach.read_text(encoding="utf-8"))
    cfg["grading"]["evidence"] = "labels"
    workspace.config_coach.write_text(yaml.safe_dump(cfg), encoding="utf-8")
    forced = Citing("anthropic")
    run(forced)
    assert "Evidence by label" in forced.seen[0]
    cfg["grading"]["evidence"] = "quotes"
    workspace.config_coach.write_text(yaml.safe_dump(cfg), encoding="utf-8")
    plain = Citing("ollama")
    run(plain)
    assert "Evidence by label" not in plain.seen[0]
