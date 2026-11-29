"""Re-grade an attempt from the app: a disputed grade or a low-confidence one.

The grader adapter runs again on the same transcript and the same criteria; the previous grading
is kept in `grading_history` so nothing is lost, and the scores are recomputed. The schedule is
not touched again: it already moved on the first grade, and a re-grade must not count twice.
"""

from __future__ import annotations

from datetime import UTC, datetime

from . import attemptfile, records
from .grade import INLINE_MODES, GradeError, grade_attempt
from .paths import Paths
from .score import score_attempt


def concept_for(paths: Paths, attempt: dict):
    """The attempt's concept, or None for attempts that carry their own criteria."""
    slug = str(attempt.get("slug") or "")
    concept = records.concept_index(records.list_concepts(paths)).get(slug)
    if concept is None and attempt.get("mode") in INLINE_MODES:
        return None
    if concept is None:
        raise GradeError(f"no concept file for slug '{slug}' in concepts/")
    return concept


def regrade_attempt(paths: Paths, attempt_id: str, provider=None) -> list[str]:
    """Grade again and rescore; return lines for the job's progress."""
    found = records.find_attempt(paths, attempt_id)
    if found is None:
        raise GradeError(f"no attempt {attempt_id}")
    file, attempt = attemptfile.load(paths, found.rel)
    concept = concept_for(paths, attempt)
    old = attempt.get("grading")
    if old:
        kept = {k: v for k, v in old.items() if k != "samples"}
        kept["replaced"] = datetime.now(UTC).replace(microsecond=0).isoformat()
        attempt.setdefault("grading_history", []).append(kept)
    grading = grade_attempt(paths, attempt, concept, provider=provider)
    if old and old.get("disputed"):
        grading["disputed"] = True
        grading["dispute_note"] = old.get("dispute_note", "")
        if old.get("dispute_marks"):
            grading["dispute_marks"] = old["dispute_marks"]
    scores = score_attempt(paths, attempt, concept)
    attemptfile.save(paths, file, attempt)
    lines = [f"{m['id']}: {m['mark']}" for m in grading["marks"]]
    lines.append(
        f"overall {scores.get('overall')} ({scores.get('outcome', '').replace('_', ' ')})"
        + ("; the samples still disagree" if grading.get("low_confidence") else "")
    )
    return lines
