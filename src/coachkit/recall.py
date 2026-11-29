"""Predicted recall: the scheduler's own forgetting curve, read for display.

For every scheduled concept: the probability of recalling it now (FSRS retrievability), the next
review date and, for the advanced view, stability and difficulty. Computed by the scheduler's
code from schedule.json; nothing here writes anything or calls a model.
"""

from __future__ import annotations

from datetime import datetime

from . import scheduler
from .config import load_coach
from .paths import Paths


def predicted(paths: Paths, now: datetime | None = None) -> dict[str, dict]:
    """{concept slug: {recall, due, days_to_due, stability, difficulty, state, reps, lapses}}."""
    now = now or scheduler.now_utc()
    try:
        cfg = load_coach(paths)
        data = scheduler.load_schedule(paths, cfg)
        sched = scheduler.make_scheduler(cfg, data)
    except Exception:  # noqa: BLE001 - a broken config or schedule shows elsewhere; no figures here
        return {}
    out: dict[str, dict] = {}
    for it in data.get("items") or []:
        if it.get("item_type") != "concept":
            continue
        due = scheduler.parse_when(it.get("due"))
        out[str(it["key"])] = {
            "recall": scheduler.retrievability(sched, it, now),
            "due": due.isoformat() if due else None,
            "days_to_due": round((due - now).total_seconds() / 86400, 1) if due else None,
            "stability": it.get("stability"),
            "difficulty": it.get("difficulty"),
            "state": it.get("state"),
            "reps": it.get("reps", 0),
            "lapses": it.get("lapses", 0),
            "cold_passes": it.get("cold_passes", 0),
        }
    return out


def plain(entry: dict | None) -> str:
    """'predicted recall 82% · next review in 6 days', or why there is no figure yet."""
    if not entry:
        return "not scheduled yet: the first graded answer starts its forgetting curve"
    days = entry.get("days_to_due")
    if days is None:
        when = "no review date"
    elif days < -0.5:
        when = f"review overdue by {round(-days)} day{'s' if round(-days) != 1 else ''}"
    elif days < 1:
        when = "review due today"
    else:
        when = f"next review in {round(days)} day{'s' if round(days) != 1 else ''}"
    if entry.get("recall") is None:
        return f"no recall figure yet (never reviewed) · {when}"
    return f"predicted recall {entry['recall']:.0%} · {when}"
