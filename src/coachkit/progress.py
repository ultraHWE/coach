"""The three progress tiles, computed by code from the files (brief section 12).

  retention   cold review attempts in the last 30 days that passed, against the desired retention
  forecast    minutes of reviews due in the next 7 and 30 days, from schedule.json
  retained    confirmed concepts whose state is retained (the one figure that predicts exams)

Exposure, understanding and retention stay apart: a learn-step attempt is not a review, and a
second attempt never counts.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta

from . import records
from .config import load_coach, setting
from .paths import Paths

WINDOW_DAYS = 30


def tiles(paths: Paths, now: datetime | None = None) -> dict:
    now = now or datetime.now(UTC)
    try:
        cfg = load_coach(paths)
    except Exception:  # noqa: BLE001 - a broken config shows a banner elsewhere; tiles use defaults
        cfg = {}
    schedule = records.load_schedule(paths)
    concepts = records.list_concepts(paths)
    from .durations import minutes_table

    minutes_for = minutes_table(paths, cfg)

    since = now - timedelta(days=WINDOW_DAYS)
    reviews = passed = 0
    for a in records.list_attempts(paths):
        when = records.parse_when(a.timestamp)
        if when is None or when < since or not a.cold or not a.scores:
            continue
        if a.mode == "learn" or a.data.get("assisted_reason"):
            continue
        reviews += 1
        if a.outcome in ("pass_with_gaps", "solid", "complete"):
            passed += 1
    target = float(
        schedule.get("desired_retention") or setting(cfg, "scheduler.desired_retention", 0.87)
    )
    measured = round(passed / reviews, 3) if reviews else None

    per_day = [0.0] * 30
    items7 = items30 = 0
    for it in schedule.get("items") or []:
        if it.get("state") in ("leech", "retired"):
            continue
        due = records.parse_when(it.get("due"))
        if due is None:
            continue
        day = (max(due, now) - now).days
        if day < 30:
            per_day[day] += float(minutes_for.get(it.get("item_type"), 5))
            items30 += 1
            if day < 7:
                items7 += 1
    next7 = round(sum(per_day[:7]), 1)
    next30 = round(sum(per_day), 1)

    by_state: dict[str, int] = {"unseen": 0, "introduced": 0, "demonstrated": 0, "retained": 0}
    for c in concepts:
        if c.confirmed:
            by_state[c.state] = by_state.get(c.state, 0) + 1

    return {
        "retention": {
            "measured": measured,
            "target": target,
            "reviews": reviews,
            "passed": passed,
            "window_days": WINDOW_DAYS,
        },
        "forecast": {
            "next7_minutes": next7,
            "next30_minutes": next30,
            "next7_items": items7,
            "next30_items": items30,
            "per_day": [round(m, 1) for m in per_day],
        },
        "retained": {
            "count": by_state["retained"],
            "demonstrated": by_state["demonstrated"],
            "introduced": by_state["introduced"],
            "unseen": by_state["unseen"],
            "confirmed": sum(by_state.values()),
        },
    }


def subjects(paths: Paths) -> list[dict]:
    """Per subject: concept counts by state, the target share of retained concepts, the gap, and
    how many confirmed links join it to other subjects (and how many of those were explained)."""
    try:
        cfg = load_coach(paths)
    except Exception:  # noqa: BLE001 - a broken config shows a banner elsewhere; defaults here
        cfg = {}
    targets = setting(cfg, "targets", {}) or {}
    default = float(targets.get("default", 0.8))
    concepts = [c for c in records.list_concepts(paths) if c.confirmed]
    subject_of = {c.slug: set(c.subjects) for c in concepts}
    names = sorted({s for c in concepts for s in c.subjects})
    links = records.load_links(paths)
    schedule = records.load_schedule(paths)
    link_items = {
        it["key"]: it for it in schedule.get("items") or [] if it.get("item_type") == "link"
    }
    out = []
    for name in names:
        mine = [c for c in concepts if name in c.subjects]
        counts = {"unseen": 0, "introduced": 0, "demonstrated": 0, "retained": 0}
        for c in mine:
            counts[c.state] = counts.get(c.state, 0) + 1
        total = len(mine)
        retained_share = counts["retained"] / total if total else 0.0
        target = float(targets.get(name, default))
        cross = [
            lk
            for lk in links
            if lk.get("confirmed")
            and name in subject_of.get(str(lk.get("from")), set())
            and not (
                subject_of.get(str(lk.get("to")), set())
                & subject_of.get(str(lk.get("from")), set())
            )
        ]
        explained = sum(
            1 for lk in cross if link_items.get(str(lk.get("id")), {}).get("cold_passes", 0) >= 1
        )
        out.append(
            {
                "subject": name,
                "concepts": total,
                "counts": counts,
                "retained_share": round(retained_share, 3),
                "target": target,
                "gap": max(0, round(target * total) - counts["retained"]),
                "cross_links": len(cross),
                "cross_explained": explained,
            }
        )
    return out
