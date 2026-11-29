"""How long each kind of item really takes, measured from the attempts.

Every attempt the runner writes carries `duration_seconds` (from the moment the item opened to the
grade). The median of the last 20 of a kind replaces the guess in `queue.minutes_per_item` once
there are at least three, so "about N minutes" on Today and the workload simulator use your
pace, not a default."""

from __future__ import annotations

from statistics import median

from . import records
from .config import setting
from .paths import Paths

DEFAULTS = {"concept": 5.0, "link": 3.0, "misconception": 2.0, "new_concept": 8.0}
MIN_SAMPLES = 3
WINDOW = 20


def measured(paths: Paths) -> dict[str, dict]:
    """{kind: {"minutes": median, "samples": n}} for kinds with enough samples."""
    by_kind: dict[str, list[float]] = {}
    for a in records.list_attempts(paths):  # newest first
        secs = a.data.get("duration_seconds")
        if not isinstance(secs, int | float) or secs <= 0:
            continue
        kind = (
            "new_concept" if a.data.get("mode") == "learn" else a.data.get("item_type", "concept")
        )
        if kind not in DEFAULTS:
            continue
        bucket = by_kind.setdefault(kind, [])
        if len(bucket) < WINDOW:
            bucket.append(min(max(secs / 60, 0.5), 45.0))
    return {
        k: {"minutes": round(median(v), 1), "samples": len(v)}
        for k, v in by_kind.items()
        if len(v) >= MIN_SAMPLES
    }


def minutes_table(paths: Paths, cfg: dict) -> dict[str, float]:
    """Minutes per kind: measured where there is enough data, else config, else the default."""
    table = dict(DEFAULTS)
    table.update(
        {k: float(v) for k, v in (setting(cfg, "queue.minutes_per_item", {}) or {}).items()}
    )
    try:
        for k, m in measured(paths).items():
            table[k] = m["minutes"]
    except Exception:  # noqa: BLE001 - an unreadable attempt never blocks the queue
        pass
    return table
