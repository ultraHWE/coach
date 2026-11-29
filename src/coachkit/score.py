"""`coach score`: the four axis scores, the overall grade, the outcome and the FSRS rating,
computed from the grader's criterion-level marks exactly as coach/rubric.md says.

The grader never scores an axis. This module never looks at the transcript.
"""

from __future__ import annotations

import math

from .config import load_coach, setting
from .paths import Paths
from .records import Concept

AXES = ("accuracy", "mechanism", "structure", "transfer")
MARK_VALUE = {"present": 1.0, "partial": 0.5, "absent": 0.0}
RATING_FOR = {"fail": "again", "pass_with_gaps": "hard", "solid": "good", "complete": "easy"}


class ScoreError(Exception):
    pass


def _round3(fraction: float) -> int:
    return max(0, min(3, int(math.floor(3 * fraction + 0.5))))


def axis_fractions(marks: list[dict], criteria: list[dict], style: str) -> tuple[dict, list[str]]:
    """Weighted fraction per axis over the non-must_not criteria that carry a weight on it."""
    weight_sum = dict.fromkeys(AXES, 0.0)
    value_sum = dict.fromkeys(AXES, 0.0)
    by_id = {str(c.get("id")): c for c in criteria if not c.get("must_not")}
    notes: list[str] = []
    for m in marks:
        crit = by_id.get(str(m.get("id")))
        if crit is None:
            continue
        value = MARK_VALUE.get(str(m.get("mark")), 0.0)
        if style == "first_principles" and "recited" in str(m.get("note", "")).lower():
            value = min(value, 0.5)
        for axis, w in (crit.get("axes") or {}).items():
            if axis in AXES and w:
                weight_sum[axis] += float(w)
                value_sum[axis] += value * float(w)
    fractions: dict[str, float | None] = {}
    for axis in AXES:
        fractions[axis] = value_sum[axis] / weight_sum[axis] if weight_sum[axis] else None
    known = [f for f in fractions.values() if f is not None]
    neutral = sum(known) / len(known) if known else 0.0
    for axis in AXES:
        if fractions[axis] is None:
            fractions[axis] = neutral
            notes.append(f"no criterion weighs on {axis}; it takes the mean of the other axes")
    return fractions, notes


def score_grading(
    grading: dict, criteria: list[dict], *, cold: bool, style: str, cfg: dict
) -> dict:
    marks = grading.get("marks") or []
    if not marks:
        raise ScoreError("no marks in the attempt; run coach grade first")
    fractions, notes = axis_fractions(marks, criteria, style)
    scores = {axis: _round3(fractions[axis]) for axis in AXES}

    gaps = grading.get("gaps") or []
    must_not_hits = grading.get("must_not_hits") or []
    if must_not_hits:
        scores["accuracy"] = min(scores["accuracy"], 1)
        notes.append("accuracy capped at 1: a must-not misconception was stated")
    if any(g.get("confident_wrong") for g in gaps):
        scores["accuracy"] = min(scores["accuracy"], 1)
        notes.append("accuracy capped at 1: a confident wrong statement")
    if any(g.get("type") == "communication" for g in gaps):
        scores["structure"] = min(scores["structure"], 2)
        notes.append("structure capped at 2: a communication gap")

    a, m, s, t = (scores[x] for x in AXES)
    if style == "first_principles":
        overall = (2 * a + 2 * m + s + 2 * t) / 21
    elif style == "interview":
        overall = (a + m + 2 * s + 2 * t) / 18
    else:
        overall = (2 * a + m + s + t) / 15
    overall = round(overall, 4)

    again_below = float(setting(cfg, "scheduler.rating_thresholds.again_below", 0.45))
    hard_below = float(setting(cfg, "scheduler.rating_thresholds.hard_below", 0.70))
    good_below = float(setting(cfg, "scheduler.rating_thresholds.good_below", 0.90))
    if overall < again_below or scores["accuracy"] <= 1:
        outcome = "fail"
    elif overall < hard_below:
        outcome = "pass_with_gaps"
    elif overall < good_below:
        outcome = "solid"
    elif not gaps and not must_not_hits:
        outcome = "complete"
    else:
        outcome = "solid"
        notes.append("overall was in the complete band, but a probe revealed a gap: solid")

    result = {
        **scores,
        "overall": overall,
        "outcome": outcome,
        "fsrs_rating": RATING_FOR[outcome] if cold else None,
        "style": style,
        "low_confidence": bool(grading.get("low_confidence")),
        "notes": notes,
    }
    if style == "interview":
        result["signals"] = {
            axis: ("strong" if scores[axis] == 3 else "mixed" if scores[axis] == 2 else "weak")
            for axis in AXES
        }
    return result


def score_attempt(
    paths: Paths, attempt: dict, concept: Concept | None, second: bool = False
) -> dict:
    cfg = load_coach(paths)
    block = attempt.get("second_attempt") if second else attempt
    if not isinstance(block, dict) or not block.get("grading"):
        raise ScoreError(
            "second attempt has no grading yet"
            if second
            else "no grading in the attempt; run coach grade first"
        )
    style = str(attempt.get("assess_style") or "understanding")
    cold = bool(attempt.get("cold")) and not second  # a second attempt never counts for retention
    from .grade import attempt_criteria

    scores = score_grading(
        block["grading"], attempt_criteria(attempt, concept), cold=cold, style=style, cfg=cfg
    )
    block["scores"] = scores
    return scores
