"""coach score: axis fractions, the overrides, the thresholds, the style weights, cold-only ratings."""

from __future__ import annotations

import pytest

from coachkit.config import load_coach
from coachkit.score import ScoreError, score_grading

CRITERIA = [
    {"id": "c1", "text": "a", "axes": {"accuracy": 1, "mechanism": 0.5}, "must_not": False},
    {"id": "c2", "text": "b", "axes": {"mechanism": 1}, "must_not": False},
    {"id": "c3", "text": "c", "axes": {"structure": 1, "transfer": 1}, "must_not": False},
    {"id": "m1", "text": "wrong", "axes": {"accuracy": 1}, "must_not": True},
]


def grading(marks: dict[str, str], gaps=(), hits=(), low=False):
    return {
        "marks": [
            {"id": k, "mark": v, "quote": "q" if v != "absent" else None} for k, v in marks.items()
        ],
        "gaps": list(gaps),
        "must_not_hits": list(hits),
        "low_confidence": low,
    }


@pytest.fixture
def cfg(workspace):
    return load_coach(workspace)


def test_all_present_is_complete_and_easy(cfg):
    s = score_grading(
        grading({"c1": "present", "c2": "present", "c3": "present"}),
        CRITERIA,
        cold=True,
        style="understanding",
        cfg=cfg,
    )
    assert (s["accuracy"], s["mechanism"], s["structure"], s["transfer"]) == (3, 3, 3, 3)
    assert s["overall"] == 1.0 and s["outcome"] == "complete" and s["fsrs_rating"] == "easy"


def test_partial_marks_and_thresholds(cfg):
    # accuracy: c1 partial -> 0.5 -> 2 ; mechanism: (0.5*0.5 + 1*1)/1.5 = 0.833 -> 3 (rounds 2.5 up) ; structure/transfer absent -> 0
    s = score_grading(
        grading({"c1": "partial", "c2": "present", "c3": "absent"}),
        CRITERIA,
        cold=True,
        style="understanding",
        cfg=cfg,
    )
    assert (s["accuracy"], s["mechanism"], s["structure"], s["transfer"]) == (2, 3, 0, 0)
    assert s["overall"] == pytest.approx((4 + 3 + 0 + 0) / 15, abs=1e-4)
    assert s["outcome"] == "pass_with_gaps" and s["fsrs_rating"] == "hard"


def test_must_not_hit_and_confident_wrong_cap_accuracy_and_fail(cfg):
    g = grading(
        {"c1": "present", "c2": "present", "c3": "present"}, hits=[{"id": "m1", "quote": "q"}]
    )
    s = score_grading(g, CRITERIA, cold=True, style="understanding", cfg=cfg)
    assert s["accuracy"] == 1 and s["outcome"] == "fail" and s["fsrs_rating"] == "again"
    g = grading(
        {"c1": "present", "c2": "present", "c3": "present"},
        gaps=[{"criterion": "c2", "type": "flawed_model", "confident_wrong": True}],
    )
    s = score_grading(g, CRITERIA, cold=True, style="understanding", cfg=cfg)
    assert s["accuracy"] == 1 and s["outcome"] == "fail"


def test_communication_gap_caps_structure_and_blocks_complete(cfg):
    g = grading(
        {"c1": "present", "c2": "present", "c3": "present"},
        gaps=[{"criterion": "c3", "type": "communication"}],
    )
    s = score_grading(g, CRITERIA, cold=True, style="understanding", cfg=cfg)
    assert s["structure"] == 2 and s["outcome"] == "solid" and s["fsrs_rating"] == "good"


def test_assisted_attempt_has_no_rating(cfg):
    s = score_grading(
        grading({"c1": "present", "c2": "present", "c3": "present"}),
        CRITERIA,
        cold=False,
        style="understanding",
        cfg=cfg,
    )
    assert s["outcome"] == "complete" and s["fsrs_rating"] is None


def test_style_weights(cfg):
    g = grading({"c1": "present", "c2": "absent", "c3": "present"})
    u = score_grading(g, CRITERIA, cold=True, style="understanding", cfg=cfg)
    fp = score_grading(g, CRITERIA, cold=True, style="first_principles", cfg=cfg)
    iv = score_grading(g, CRITERIA, cold=True, style="interview", cfg=cfg)
    a, m, s, t = u["accuracy"], u["mechanism"], u["structure"], u["transfer"]
    assert u["overall"] == pytest.approx((2 * a + m + s + t) / 15, abs=1e-4)
    assert fp["overall"] == pytest.approx((2 * a + 2 * m + s + 2 * t) / 21, abs=1e-4)
    assert iv["overall"] == pytest.approx((a + m + 2 * s + 2 * t) / 18, abs=1e-4)
    assert iv["signals"]["accuracy"] == "strong" and iv["signals"]["mechanism"] in ("weak", "mixed")


def test_recited_note_caps_a_mark_in_first_principles(cfg):
    g = grading({"c1": "present", "c2": "present", "c3": "present"})
    g["marks"][1]["note"] = "fluent but recited"
    assert score_grading(g, CRITERIA, cold=True, style="first_principles", cfg=cfg)["mechanism"] < 3
    assert score_grading(g, CRITERIA, cold=True, style="understanding", cfg=cfg)["mechanism"] == 3


def test_missing_axis_takes_the_mean_and_says_so(cfg):
    crit = [{"id": "c1", "text": "a", "axes": {"accuracy": 1}, "must_not": False}]
    s = score_grading(grading({"c1": "present"}), crit, cold=True, style="understanding", cfg=cfg)
    assert s["transfer"] == 3 and any("no criterion weighs on transfer" in n for n in s["notes"])


def test_no_marks_is_an_error(cfg):
    with pytest.raises(ScoreError):
        score_grading({"marks": []}, CRITERIA, cold=True, style="understanding", cfg=cfg)
