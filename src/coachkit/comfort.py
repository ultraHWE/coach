"""Comfort: how at ease the learner is with a concept, read from graded attempts only.

The number is the latest graded attempt's overall score (computed by code from the grader's
marks, 0 to 1); an assisted attempt counts only until a cold one exists. Bands: none (never
graded), low (below the scheduler's again threshold), mid (below the good threshold), high.
Nothing here is fed back to the grader; it is shown, and it colours the graph.
"""

from __future__ import annotations

from .config import load_coach, setting
from .paths import Paths
from .records import Attempt, list_attempts

BANDS = ("none", "low", "mid", "high")


def thresholds(paths: Paths) -> tuple[float, float]:
    try:
        cfg = load_coach(paths)
    except Exception:  # noqa: BLE001 - a broken config shows a banner elsewhere
        cfg = {}
    return (
        float(setting(cfg, "scheduler.rating_thresholds.again_below", 0.45)),
        float(setting(cfg, "scheduler.rating_thresholds.hard_below", 0.70)),
    )


def band(value: float | None, low: float = 0.45, mid: float = 0.70) -> str:
    if value is None:
        return "none"
    if value < low:
        return "low"
    if value < mid:
        return "mid"
    return "high"


def _overall(a: Attempt) -> float | None:
    v = a.scores.get("overall")
    try:
        return float(v) if v is not None else None
    except (TypeError, ValueError):
        return None


def series(attempts: list[Attempt]) -> dict:
    """Oldest first: one point per graded attempt, split into cold and assisted series, for
    the comfort chart on a concept page."""
    graded = [a for a in attempts if _overall(a) is not None]
    graded.sort(key=lambda a: a.timestamp)
    labels = [a.timestamp[:10] for a in graded]
    cold = [_overall(a) if a.cold else None for a in graded]
    assisted = [_overall(a) if not a.cold else None for a in graded]
    out = {"labels": labels, "cold": cold, "assisted": assisted, "count": len(graded)}
    latest_cold = next((v for v in reversed(cold) if v is not None), None)
    latest_any = next((v for v in reversed([_overall(a) for a in graded]) if v is not None), None)
    out["now"] = latest_cold if latest_cold is not None else latest_any
    out["from_cold"] = latest_cold is not None
    first = next((v for v in cold if v is not None), None)
    out["change"] = (
        round(latest_cold - first, 3) if latest_cold is not None and first is not None else None
    )
    return out


def comfort_map(paths: Paths, attempts: list[Attempt] | None = None) -> dict[str, dict]:
    """slug -> {"value": float | None, "band": str, "from_cold": bool, "attempts": int}."""
    low, mid = thresholds(paths)
    by_slug: dict[str, list[Attempt]] = {}
    for a in attempts if attempts is not None else list_attempts(paths):
        if a.data.get("item_type", "concept") == "concept" and a.slug:
            by_slug.setdefault(a.slug, []).append(a)
    out: dict[str, dict] = {}
    for slug, items in by_slug.items():
        s = series(items)
        out[slug] = {
            "value": s["now"],
            "band": band(s["now"], low, mid),
            "from_cold": s["from_cold"],
            "attempts": s["count"],
            "change": s["change"],
        }
    return out
