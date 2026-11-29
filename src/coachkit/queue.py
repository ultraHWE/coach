"""`coach queue`: today's queue, bounded by minutes, from schedule.json and the graph.

Order: overdue age and how many concepts depend on the item, then interleaved by subject and
kind so that no item sits next to its direct prerequisite or neighbour. When the overdue work
exceeds the daily cap the queue enters backlog recovery: new concepts freeze, young items (few
cold passes) go first, and the queue carries a "cleared by" date instead of a raw count. Time
left after the due items goes to new concepts from the learning frontier (every confirmed
prerequisite demonstrated), each with its prerequisite gate.

Writes inbox/queue.json for the session and the app, and the recovery block in schedule.json.
"""

from __future__ import annotations

import json
import math
from collections import defaultdict
from datetime import datetime, timedelta

from . import records, scheduler
from .config import load_coach, setting
from .durations import minutes_table
from .paths import Paths
from .records import Concept

DEFAULT_MINUTES = {"concept": 5, "link": 3, "misconception": 2, "new_concept": 8}


def _minutes(cfg: dict, kind: str) -> float:
    table = cfg.get("_measured_minutes") or setting(cfg, "queue.minutes_per_item", {}) or {}
    return float(table.get(kind, DEFAULT_MINUTES.get(kind, 5)))


def goal_routes(paths: Paths) -> dict[str, tuple[int, str]]:
    """{concept slug: (position, goal title)} for every concept on the route to a goal
    (goals.yaml), prerequisites first, the first goal first. Empty when there are no goals."""
    from . import learnmap

    out: dict[str, tuple[int, str]] = {}
    try:
        goals = learnmap.load_goals(paths)
        position = 0
        for goal in goals:
            for slug in learnmap.chain(paths, goal.get("targets") or []):
                if slug not in out:
                    out[slug] = (position, str(goal.get("title") or goal.get("slug")))
                    position += 1
    except Exception:  # noqa: BLE001 - a broken goals file never blocks the queue
        return {}
    return out


def _dependents(links: list[dict]) -> dict[str, int]:
    out: dict[str, int] = defaultdict(int)
    for lk in links:
        if lk.get("confirmed") and lk.get("type") == "requires":
            out[str(lk.get("to"))] += 1
    return out


def _adjacent_pairs(links: list[dict]) -> set[frozenset]:
    """Concept pairs that must not sit next to each other in a session."""
    out: set[frozenset] = set()
    for lk in links:
        if lk.get("confirmed") and lk.get("type") in ("requires", "neighbour"):
            out.add(frozenset((str(lk.get("from")), str(lk.get("to")))))
    return out


def _concepts_of(item: dict) -> set[str]:
    if item["item_type"] == "concept":
        return {item["key"]}
    if item["item_type"] == "link":
        return {str(item.get("from")), str(item.get("to"))}
    return {str(item.get("concept") or item["key"].rsplit("-m", 1)[0])}


def _penalty(prev: dict, it: dict, pairs: set[frozenset], index: dict[str, Concept]) -> tuple:
    """Lower is better: two concepts never sit next to their prerequisite or neighbour; then
    an item avoids sharing a concept with the previous one; then a change of subject and kind."""
    prev_concepts = _concepts_of(prev)
    mine = _concepts_of(it)
    both_concepts = prev["item_type"] == "concept" and it["item_type"] == "concept"
    adjacent = both_concepts and any(
        frozenset((a, b)) in pairs for a in prev_concepts for b in mine
    )
    shares = bool(prev_concepts & mine)  # a link or misconception next to one of its own concepts
    prev_subjects = {s for c in prev_concepts if c in index for s in index[c].subjects}
    prev_kinds = {index[c].kind for c in prev_concepts if c in index}
    subjects = {s for c in mine if c in index for s in index[c].subjects}
    kinds = {index[c].kind for c in mine if c in index}
    same_subject = bool(subjects & prev_subjects)
    same_kind = bool(kinds & prev_kinds)
    return (adjacent, shares, same_subject and same_kind, same_subject)


def _interleave(items: list[dict], pairs: set[frozenset], index: dict[str, Concept]) -> list[dict]:
    """Greedy: keep the priority order but avoid putting an item next to its prerequisite or
    neighbour, and prefer a change of subject or kind over the previous item."""
    remaining = list(items)
    out: list[dict] = []
    while remaining:
        prev = out[-1] if out else None
        best_i = 0
        if prev is not None:
            scored = [(_penalty(prev, it, pairs, index), i) for i, it in enumerate(remaining[:6])]
            scored.sort(key=lambda x: (x[0], x[1]))
            best_i = scored[0][1]
        out.append(remaining.pop(best_i))
    return out


def build_queue(
    paths: Paths, *, minutes: float | None = None, one: bool = False, now: datetime | None = None
) -> dict:
    now = now or scheduler.now_utc()
    cfg = dict(load_coach(paths))
    cfg["_measured_minutes"] = minutes_table(paths, cfg)
    intake_log = scheduler.intake_links(paths, now)
    data = scheduler.load_schedule(paths, cfg)
    deadlines = scheduler.load_deadlines(paths)
    sched = scheduler.make_scheduler(cfg, data) if deadlines else None
    concepts = records.list_concepts(paths)
    index = records.concept_index(concepts)
    links = records.load_links(paths)
    dependents = _dependents(links)
    pairs = _adjacent_pairs(links)
    cap = float(minutes or setting(cfg, "session.minutes", 15))
    if one:
        cap = float(setting(cfg, "session.one_item_minutes", 5))
    end_of_today = now.replace(hour=23, minute=59, second=59)
    young_max = int(setting(cfg, "scheduler.backlog_recovery.young_first_max_cold_passes", 2))

    due: list[dict] = []
    for it in data["items"]:
        if it.get("state") in ("leech", "retired"):
            continue
        when = scheduler.parse_when(it.get("due"))
        held = None
        if sched is not None and when is not None:
            hit = scheduler.deadline_due(
                sched, it, scheduler.item_subjects(it, index), deadlines, now
            )
            if hit and hit[0] < when:
                when, held = hit[0], hit[1]
        if when is None or when > end_of_today:
            continue
        overdue_days = max(0.0, (now - when).total_seconds() / 86400)
        concepts_of = _concepts_of(it)
        deps = sum(dependents.get(c, 0) for c in concepts_of)
        due.append(
            {
                "key": it["key"],
                "item_type": it["item_type"],
                "concepts": sorted(concepts_of),
                "minutes": _minutes(cfg, it["item_type"]),
                "overdue_days": round(overdue_days, 1),
                "dependents": deps,
                "cold_passes": int(it.get("cold_passes", 0)),
                "state": it.get("state"),
                "from": it.get("from"),
                "to": it.get("to"),
                "link_type": it.get("link_type"),
                "new": False,
                "reason": f"due {when.date().isoformat()}"
                + (f", {overdue_days:.0f} days overdue" if overdue_days >= 1 else "")
                + (
                    f"; early, to hold {held['subject']} at {held['retention']:.0%} by "
                    f"{held['date'].date().isoformat()}"
                    if held
                    else ""
                ),
            }
        )

    overdue_minutes = sum(d["minutes"] for d in due)
    recovery = None
    if overdue_minutes > cap:
        days_needed = max(1, math.ceil(overdue_minutes / cap))
        started = (data.get("recovery") or {}).get("started") or now.date().isoformat()
        recovery = {
            "started": started,
            "cleared_by": (now + timedelta(days=days_needed)).date().isoformat(),
            "overdue_minutes": round(overdue_minutes, 1),
            "new_concepts_frozen": bool(
                setting(cfg, "scheduler.backlog_recovery.freeze_new_concepts", True)
            ),
        }
        data["recovery"] = recovery
        due.sort(
            key=lambda d: (
                0 if d["cold_passes"] <= young_max else 1,
                -d["overdue_days"],
                -d["dependents"],
            )
        )
    else:
        data.pop("recovery", None)
        due.sort(key=lambda d: (-d["overdue_days"], -d["dependents"]))
    scheduler.save_schedule(paths, data)

    ordered = _interleave(due, pairs, index)
    chosen: list[dict] = []
    used = 0.0
    deferred = 0
    for it in ordered:
        if used + it["minutes"] <= cap or not chosen:
            chosen.append(it)
            used += it["minutes"]
        else:
            deferred += 1
        if one and chosen:
            deferred = len(ordered) - 1
            break

    # learning frontier: new concepts, unless recovery froze them or --one
    frontier: list[dict] = []
    frozen = bool(recovery and recovery["new_concepts_frozen"])
    if not frozen and not one:
        scheduled = {(it["key"], it["item_type"]) for it in data["items"]}
        requires_of: dict[str, list[str]] = defaultdict(list)
        for lk in links:
            if lk.get("confirmed") and lk.get("type") == "requires":
                requires_of[str(lk.get("from"))].append(str(lk.get("to")))
        candidates = []
        on_route = goal_routes(paths)
        focus = {str(s) for s in setting(cfg, "queue.focus_subjects", []) or []}
        for c in concepts:
            if not c.confirmed or c.state != "unseen" or (c.slug, "concept") in scheduled:
                continue
            if focus and c.slug not in on_route and not focus & set(c.subjects):
                continue  # outside the subjects the user is focusing on
            pres = requires_of.get(c.slug, [])
            weak = [
                p for p in pres if p in index and index[p].state not in ("demonstrated", "retained")
            ]
            ready = not weak or all(
                index[p].state != "unseen" for p in pres
            )  # introduced prerequisites may be gated
            if not ready:
                continue
            gate = []
            for p in pres:
                p_item = scheduler.find_item(data, p, "concept")
                p_due = scheduler.parse_when(p_item.get("due")) if p_item else None
                if p in index and (
                    index[p].state in ("unseen", "introduced") or (p_due and p_due <= end_of_today)
                ):
                    gate.append(
                        {
                            "slug": p,
                            "why": "unseen"
                            if index[p].state == "unseen"
                            else (
                                "overdue"
                                if p_due and p_due <= end_of_today
                                else "not yet demonstrated"
                            ),
                        }
                    )
            candidates.append((len(pres) - len(weak), dependents.get(c.slug, 0), c, gate))
        # a concept on the way to a goal comes first, in route order; then the frontier
        candidates.sort(
            key=lambda x: (
                on_route.get(x[2].slug, (10**6, ""))[0],
                -x[0],
                -x[1],
                x[2].name.lower(),
            )
        )
        for _, _, c, gate in candidates:
            minutes_needed = _minutes(cfg, "new_concept") + sum(
                _minutes(cfg, "concept") for _ in gate
            )
            if used + minutes_needed > cap:
                continue
            frontier.append(
                {
                    "key": c.slug,
                    "item_type": "concept",
                    "concepts": [c.slug],
                    "minutes": minutes_needed,
                    "new": True,
                    "gate": gate,
                    "reason": (
                        f"new concept on the route to your goal: {on_route[c.slug][1]}"
                        if c.slug in on_route
                        else "new concept from the learning frontier"
                    )
                    + (f"; gate: {', '.join(g['slug'] for g in gate)}" if gate else ""),
                }
            )
            used += minutes_needed

    queue = {
        "generated": now.isoformat(),
        "minutes_cap": cap,
        "minutes": round(used, 1),
        "one": one,
        "items": chosen + frontier,
        "deferred": deferred,
        "recovery": recovery,
        "cleared_by": recovery["cleared_by"] if recovery else None,
        "new_concepts_frozen": frozen,
        "link_intake": intake_log,
    }
    paths.inbox.mkdir(exist_ok=True)
    (paths.inbox / "queue.json").write_text(
        json.dumps(queue, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return queue


def summary_lines(queue: dict, index: dict[str, Concept]) -> list[str]:
    lines = []
    if queue["recovery"]:
        r = queue["recovery"]
        lines.append(
            f"Backlog recovery: {r['overdue_minutes']:.0f} minutes of overdue work; "
            f"cleared by {r['cleared_by']} at {queue['minutes_cap']:.0f} minutes a day; "
            f"new concepts {'frozen' if r['new_concepts_frozen'] else 'allowed'}."
        )
    n = len(queue["items"])
    lines.append(
        f"{n} item{'' if n == 1 else 's'}, "
        f"about {queue['minutes']:.0f} of {queue['minutes_cap']:.0f} minutes"
        + (f"; {queue['deferred']} due items roll forward" if queue["deferred"] else "")
    )
    for i, it in enumerate(queue["items"], 1):
        names = ", ".join(index[c].name if c in index else c for c in it["concepts"])
        kind = it["item_type"] if not it.get("new") else "new concept"
        extra = f" ({it['from']} {it['link_type']} {it['to']})" if it["item_type"] == "link" else ""
        lines.append(f"  {i}. [{kind}] {names}{extra} — {it['reason']} — {it['minutes']:.0f} min")
    for line in queue.get("link_intake") or []:
        lines.append(f"  + {line}")
    if n == 0:
        lines.append(
            "  nothing due; nothing new fits"
            if queue["new_concepts_frozen"]
            else "  nothing due and no new concept is ready: add a subject or check the gates"
        )
    return lines
