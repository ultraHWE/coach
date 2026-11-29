"""Difficulty calibration (brief section 12, later): questions differ in difficulty, so scores
from easy and hard questions are not compared directly.

Difficulty is estimated from outcomes, by code: for every question lens (scenario, what_if,
why_not, …) and for every concept, the share of cold attempts that passed. A lens whose pass rate
is low is hard. `coach score` stamps each scored cold attempt with the lens's difficulty band at
that moment (`prompt.difficulty`: easy, medium, hard, unknown), and the Trends page groups axis
scores by band so the trend lines compare like with like.
"""

from __future__ import annotations

from collections import defaultdict

from . import records
from .paths import Paths

MIN_SAMPLES = 3
PASS = ("pass_with_gaps", "solid", "complete")


def _rates(groups: dict[str, list[bool]]) -> dict:
    return {
        k: {"attempts": len(v), "pass_rate": round(sum(v) / len(v), 3)} for k, v in groups.items()
    }


def pass_rates(paths: Paths) -> dict:
    by_lens: dict[str, list[bool]] = defaultdict(list)
    by_concept: dict[str, list[bool]] = defaultdict(list)
    for a in records.list_attempts(paths):
        if not a.cold or not a.scores:
            continue
        passed = a.outcome in PASS
        lens = str((a.data.get("prompt") or {}).get("lens") or "unknown")
        by_lens[lens].append(passed)
        by_concept[a.slug].append(passed)
    return {"lens": _rates(by_lens), "concept": _rates(by_concept)}


def band_for(rate: float | None, samples: int) -> str:
    if rate is None or samples < MIN_SAMPLES:
        return "unknown"
    if rate >= 0.8:
        return "easy"
    if rate >= 0.5:
        return "medium"
    return "hard"


def difficulty_of(paths: Paths, lens: str) -> str:
    stats = pass_rates(paths)["lens"].get(lens)
    if not stats:
        return "unknown"
    return band_for(stats["pass_rate"], stats["attempts"])


def stamp(paths: Paths, attempt: dict) -> str:
    """Record the lens difficulty on the attempt (cold attempts only). Returns the band."""
    prompt = attempt.setdefault("prompt", {})
    if attempt.get("cold", True):
        band = difficulty_of(paths, str(prompt.get("lens") or "unknown"))
    else:
        band = "unknown"
    prompt["difficulty"] = band
    return band
