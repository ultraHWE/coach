"""Feedback built from the grader's marks alone, by code.

Used when the tutor model cannot write the feedback (it failed, or `session.feedback` is set to
`marks`): the order and the cap of coach/feedback.md, with nothing in it that the grader did not
mark. Every line is either a quote from the learner or a criterion the grader found absent or
partial, so it cannot misread the answer. It is plainer than a model's feedback: it says what was
missing and what was right, not why in fresh words; the criterion text carries the reasoning.
"""

from __future__ import annotations

import re

SLOT_ORDER = {"problem": 0, "mechanism": 1, "limits": 2, "connection": 3}
_LINK = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")


def _plain(text: str, limit: int = 260) -> str:
    """A criterion as a sentence to read: wikilinks unwrapped, cut at a sentence end."""
    text = " ".join(_LINK.sub(r"\1", str(text or "")).split())
    if len(text) <= limit:
        return text
    cut = text[:limit]
    for mark in ("; ", ". ", ": ", ", "):
        i = cut.rfind(mark)
        if i > limit * 0.5:
            return cut[:i].rstrip(",;:") + "…"
    return cut.rstrip() + "…"


def build(criteria: list[dict], block: dict, second: bool = False) -> dict:
    """{"top": [...], "sections": {...}, "source": "marks"} from one graded attempt block."""
    grading = block.get("grading") or {}
    by_id = {str(c.get("id")): c for c in criteria or []}
    marks = grading.get("marks") or []

    def order(m: dict) -> tuple:
        c = by_id.get(str(m.get("id")), {})
        return (SLOT_ORDER.get(c.get("slot"), 9), str(m.get("id")))

    wrong = []
    for h in grading.get("must_not_hits") or []:
        belief = _plain(by_id.get(str(h.get("id")), {}).get("text", ""), 200).strip("'\"")
        wrong.append(
            f'You said "{h.get("quote")}". That is the misconception to drop'
            + (f": {belief}." if belief else ".")
        )
    absent = [m for m in sorted(marks, key=order) if m.get("mark") == "absent"]
    partial = [m for m in sorted(marks, key=order) if m.get("mark") == "partial"]
    present = [m for m in sorted(marks, key=order) if m.get("mark") == "present"]

    missing = [
        f"Missing ({m['id']}): {_plain(by_id.get(str(m['id']), {}).get('text'))}" for m in absent
    ]
    half = [
        f'Partly there ({m["id"]}): you said "{m.get("quote")}"; the full point is: '
        f"{_plain(by_id.get(str(m['id']), {}).get('text'))}"
        for m in partial
    ]
    right = [f'Right ({m["id"]}): "{m.get("quote")}"' for m in present if m.get("quote")]
    gaps = [
        f"The gap on {g.get('criterion')} belongs to {g.get('attributed_to')}, not to this concept."
        for g in grading.get("gaps") or []
        if g.get("attributed_to")
    ]
    top = (wrong + missing + half)[:3]
    if not top:
        top = ["Every point the question asked for was marked present."] + right[:2]
    if second:
        top = [t.replace("Missing (", "Still missing (", 1) for t in top]
    return {
        "top": top[:3],
        "sections": {
            "missing_or_wrong": wrong + missing + half,
            "assumptions": [],
            "stronger_answer": [
                _plain(by_id.get(str(m["id"]), {}).get("text")) for m in (absent + partial)[:4]
            ],
            "connections": gaps,
            "right": right,
            "communication": [],
            "follow_up": "It comes back on the schedule; say the missing points next time.",
        },
        "source": "marks",
    }
