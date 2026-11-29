"""The graph as a route planner: goals, the unlock chain to a goal, fog of war, what is reachable
now, the bridge lens ("from what you know"), false-friend warnings and the territory time-lapse.

Read-only over the confirmed graph and the attempts, plus `goals.yaml`, the one file this module
writes (the user's own goals, set in the app). Uses `requires` links only for sequencing, the
same edges the queue gates on, so the route and the schedule agree.
"""

from __future__ import annotations

import re
from collections import defaultdict
from datetime import UTC, datetime

import yaml

from . import comfort, records
from .paths import Paths
from .records import Concept

KNOWN = ("demonstrated", "retained")
FOG_STEPS = 2  # locked steps beyond the frontier shown before the fog
_STOP = set(
    # plain English: a shared "between" or "why" is not a shared term
    "the and for with from into over under your what when where which that this these those "
    "why how who between without within versus against about after before through each every "
    "other more most less than then them they their there here also only just both either "
    "choosing choose picking pick using used use uses making make makes does doing done "
    "first second last next new old same different one two three four many much "
    "matters sets keeps gets gives holds turns works runs moves breaks needs means "
    "black box boxes level levels side sides end ends way ways thing things kind kinds "
    # words every field uses for its own scaffolding
    "layer layers model models system systems design data time type types basic basics "
    "principle principles rule rules part parts concept concepts general overview".split()
)


def _confirmed(paths: Paths) -> dict[str, Concept]:
    return {c.slug: c for c in records.list_concepts(paths) if c.confirmed and not c.problem}


def requires_edges(paths: Paths, pool: dict[str, Concept] | None = None) -> dict[str, list[str]]:
    """slug -> the slugs it requires (confirmed links only)."""
    pool = pool if pool is not None else _confirmed(paths)
    needs: dict[str, list[str]] = defaultdict(list)
    for lk in records.load_links(paths):
        if lk.get("confirmed") and lk.get("type") == "requires":
            f, t = str(lk.get("from")), str(lk.get("to"))
            if f in pool and t in pool and t not in needs[f]:
                needs[f].append(t)
    return needs


def chain(paths: Paths, targets: list[str]) -> list[str]:
    """Every prerequisite of the targets (transitively) and the targets, prerequisites first."""
    pool = _confirmed(paths)
    needs = requires_edges(paths, pool)
    seen: set[str] = set()
    order: list[str] = []

    def visit(slug: str, stack: tuple[str, ...]) -> None:
        if slug in seen or slug not in pool or slug in stack:
            return
        for pre in sorted(needs.get(slug, [])):
            visit(pre, stack + (slug,))
        seen.add(slug)
        order.append(slug)

    for t in targets:
        visit(t, ())
    return order


def route(paths: Paths, targets: list[str], recall: dict | None = None) -> dict:
    """The unlock chain with the learner's position: per step its state, whether it is
    available now, how many locked steps lie below it, and the fog beyond FOG_STEPS."""
    pool = _confirmed(paths)
    needs = requires_edges(paths, pool)
    order = chain(paths, targets)
    depth: dict[str, int] = {}
    for slug in order:  # prerequisites come first, so their depth is known
        if pool[slug].state in KNOWN:
            depth[slug] = -1
            continue
        below = [depth.get(p, -1) for p in needs.get(slug, []) if p in depth]
        depth[slug] = 1 + max(below) if below else 0
    steps = []
    for slug in order:
        c = pool[slug]
        d = depth[slug]
        steps.append(
            {
                "slug": slug,
                "name": c.name,
                "subjects": c.subjects,
                "state": c.state,
                "known": c.state in KNOWN,
                "available": d == 0,
                "locked_below": max(d, 0),
                "fogged": d > FOG_STEPS,
                "target": slug in targets,
                "recall": (recall or {}).get(slug, {}).get("recall"),
                "requires": needs.get(slug, []),
            }
        )
    known = sum(1 for s in steps if s["known"])
    return {
        "steps": steps,
        "visible": [s for s in steps if not s["fogged"]],
        "fogged": sum(1 for s in steps if s["fogged"]),
        "known": known,
        "total": len(steps),
        "next": [s for s in steps if s["available"]],
        "done": bool(steps) and known == len(steps),
    }


def available_now(paths: Paths) -> list[Concept]:
    """Forward reachability: concepts not yet known whose every prerequisite is known."""
    pool = _confirmed(paths)
    needs = requires_edges(paths, pool)
    out = [
        c
        for c in pool.values()
        if c.state not in KNOWN and all(pool[p].state in KNOWN for p in needs.get(c.slug, []))
    ]
    return sorted(out, key=lambda c: (-len(needs.get(c.slug, [])), c.name.lower()))


# --- goals.yaml -----------------------------------------------------------------------------------


def goals_file(paths: Paths):
    return paths.root / "goals.yaml"


def load_goals(paths: Paths) -> list[dict]:
    f = goals_file(paths)
    if not f.is_file():
        return []
    data = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
    return [g for g in data.get("goals") or [] if isinstance(g, dict) and g.get("slug")]


def save_goals(paths: Paths, goals: list[dict]) -> None:
    text = (
        "# Your goals: each is a set of target concepts; the route to them is the requires chain.\n"
        "# Written by the app (Learn > Goals). Validated against schema/goals.schema.json.\n"
        + yaml.safe_dump({"goals": goals}, sort_keys=False, allow_unicode=True)
    )
    goals_file(paths).write_text(text, encoding="utf-8")


def add_goal(paths: Paths, title: str, targets: list[str]) -> dict:
    pool = _confirmed(paths)
    targets = [t for t in targets if t in pool]
    title = " ".join(title.split())
    if not title or not targets:
        raise ValueError("a goal needs a title and at least one approved target concept")
    goals = load_goals(paths)
    slug = records.slugify(title)[:60].strip("-") or "goal"
    base, n = slug, 1
    while any(g["slug"] == slug for g in goals):
        n += 1
        slug = f"{base}-{n}"
    goal = {
        "slug": slug,
        "title": title,
        "targets": targets,
        "created": datetime.now(UTC).date().isoformat(),
    }
    save_goals(paths, goals + [goal])
    return goal


def remove_goal(paths: Paths, slug: str) -> None:
    save_goals(paths, [g for g in load_goals(paths) if g["slug"] != slug])


# --- bridges and false friends --------------------------------------------------------------------


_NEAREST = re.compile(r"\*\*Nearest thing you already know\.\*\*\s*(.+?)(?:\n\s*\n|$)", re.S)


def bridges(paths: Paths) -> list[dict]:
    """Per concept: the 'nearest thing you already know' paragraph and its analogy entries, each
    with where it breaks. The lens a newcomer to a field reads first."""
    out = []
    for c in sorted(_confirmed(paths).values(), key=lambda c: c.name.lower()):
        m = _NEAREST.search(c.body)
        analogies = [
            {
                "target": str(a.get("target", "")).strip("[]"),
                "breaks_where": str(a.get("breaks_where") or ""),
            }
            for a in c.front.get("analogy") or []
            if isinstance(a, dict) and a.get("target")
        ]
        if m or analogies:
            out.append(
                {
                    "slug": c.slug,
                    "name": c.name,
                    "subjects": c.subjects,
                    "state": c.state,
                    "nearest": " ".join(m.group(1).split()) if m else "",
                    "analogies": analogies,
                }
            )
    return out


def _terms(name: str) -> set[str]:
    return {
        w
        for w in re.findall(r"[a-z][a-z0-9-]{2,}", name.lower())
        if w not in _STOP and not w.isdigit()
    }


def false_friends(paths: Paths, slug: str | None = None) -> list[dict]:
    """Pairs of concepts in different subjects that share a term in their names and are linked
    as neighbours or analogies: the same word, a different meaning. Strongest warning first."""
    pool = _confirmed(paths)
    out = []
    seen = set()
    for lk in records.load_links(paths):
        if not lk.get("confirmed") or lk.get("type") not in ("neighbour", "analogy"):
            continue
        a, b = pool.get(str(lk.get("from"))), pool.get(str(lk.get("to")))
        if a is None or b is None or set(a.subjects) & set(b.subjects):
            continue
        if slug and slug not in (a.slug, b.slug):
            continue
        shared = _terms(a.name) & _terms(b.name)
        key = tuple(sorted((a.slug, b.slug)))
        if not shared or key in seen:
            continue
        seen.add(key)
        out.append(
            {
                "a": {"slug": a.slug, "name": a.name, "subjects": a.subjects},
                "b": {"slug": b.slug, "name": b.name, "subjects": b.subjects},
                "terms": sorted(shared),
                "why": str(lk.get("justification") or ""),
                "breaks_where": str(lk.get("breaks_where") or ""),
            }
        )
    return sorted(out, key=lambda f: (-len(f["terms"]), f["a"]["name"].lower()))


# --- territory ------------------------------------------------------------------------------------


def territory(paths: Paths, recall: dict | None = None) -> dict:
    """Subjects as regions, concepts as cells: the comfort band now, recall for dimming, and
    the dated comfort events of the last 90 days for the time-lapse."""
    pool = _confirmed(paths)
    attempts = records.list_attempts(paths)
    low, mid = comfort.thresholds(paths)
    now_map = comfort.comfort_map(paths, attempts)
    events: dict[str, list[list]] = defaultdict(list)
    for a in sorted(attempts, key=lambda a: a.timestamp):
        v = (a.scores or {}).get("overall")
        if v is None:
            continue
        events[a.slug].append([str(a.timestamp)[:10], comfort.band(float(v), low, mid)])
    regions: dict[str, list[dict]] = defaultdict(list)
    for c in sorted(pool.values(), key=lambda c: c.name.lower()):
        entry = now_map.get(c.slug) or {}
        regions[c.subjects[0] if c.subjects else "other"].append(
            {
                "slug": c.slug,
                "name": c.name,
                "state": c.state,
                "band": entry.get("band", "none"),
                "recall": (recall or {}).get(c.slug, {}).get("recall"),
                "events": events.get(c.slug, []),
            }
        )
    days = sorted({e[0] for evs in events.values() for e in evs})
    return {
        "regions": [
            {
                "subject": s,
                "cells": cells,
                "known": sum(1 for x in cells if x["state"] in KNOWN),
            }
            for s, cells in sorted(regions.items())
        ],
        "first_day": days[0] if days else None,
        "last_day": days[-1] if days else None,
    }
