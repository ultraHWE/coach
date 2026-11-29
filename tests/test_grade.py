"""The grader adapter: JSON extraction, the quote rule, source-limited caps, consensus, and the
end-to-end run with the offline provider."""

from __future__ import annotations

import pytest
from conftest import attempt_for, set_offline_grader, write_concept

from coachkit import records
from coachkit.grade import GradeError, consensus, extract_json, grade_attempt, normalise_sample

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
