"""What to practise next, with reasons, computed from the files (brief section 12, "later").

No model. The reasons are the graph and the schedule: a weak prerequisite that many concepts
depend on, an open misconception, a leech waiting for a decision, a concept introduced but never
demonstrated, a demonstrated concept whose retention is about to fall under the target, a root
on the learning frontier.
"""

from __future__ import annotations

from collections import defaultdict
from datetime import UTC, datetime, timedelta

from . import records, scheduler
from .config import load_coach, setting
from .paths import Paths


def recommendations(paths: Paths, now: datetime | None = None, limit: int = 5) -> list[dict]:
    now = now or datetime.now(UTC)
    cfg = load_coach(paths)
    concepts = records.list_concepts(paths)
    index = {c.slug: c for c in concepts if c.confirmed}
    links = records.load_links(paths)
    schedule = records.load_schedule(paths)
    items = {(it["key"], it["item_type"]): it for it in schedule.get("items") or []}
    dependents: dict[str, int] = defaultdict(int)
    requires_of: dict[str, list[str]] = defaultdict(list)
    for lk in links:
        if lk.get("confirmed") and lk.get("type") == "requires":
            dependents[str(lk["to"])] += 1
            requires_of[str(lk["from"])].append(str(lk["to"]))
    out: list[dict] = []

    # 1. weak prerequisites that many concepts depend on
    for slug, c in index.items():
        n = dependents.get(slug, 0)
        if n >= 2 and c.state in ("unseen", "introduced"):
            out.append(
                {
                    "slug": slug,
                    "name": c.name,
                    "score": 10 + n,
                    "why": f"{n} concepts build on it and it is still {c.state}",
                    "kind": "prerequisite",
                }
            )

    # 2. open misconceptions
    for m in records.load_misconceptions(paths):
        if not m.get("corrected") and m.get("concept") in index:
            out.append(
                {
                    "slug": m["concept"],
                    "name": index[m["concept"]].name,
                    "score": 9 + int(m.get("times_seen", 1)),
                    "why": f"an open misconception: “{m.get('statement')}”",
                    "kind": "misconception",
                }
            )

    # 3. leeches waiting for a decision
    leeches = records.load_json(paths.inbox / "leeches.json")
    for lc in leeches if isinstance(leeches, list) else []:
        key = str(lc.get("key"))
        if key in index:
            out.append(
                {
                    "slug": key,
                    "name": index[key].name,
                    "score": 8,
                    "why": "a leech: decide rewrite, split, prerequisite or retire under Proposals",
                    "kind": "leech",
                }
            )

    # 4. introduced but never demonstrated
    for slug, c in index.items():
        if c.state == "introduced":
            out.append(
                {
                    "slug": slug,
                    "name": c.name,
                    "score": 6,
                    "why": "introduced but not yet explained cold",
                    "kind": "demonstrate",
                }
            )

    # 5. demonstrated concepts whose predicted retention is about to drop below the target
    target = float(
        schedule.get("desired_retention") or setting(cfg, "scheduler.desired_retention", 0.87)
    )
    sched = scheduler.make_scheduler(cfg, schedule)
    for (key, item_type), it in items.items():
        if (
            item_type != "concept"
            or key not in index
            or it.get("state") in ("leech", "retired", "new")
        ):
            continue
        r = scheduler.retrievability(sched, it, now + timedelta(days=3))
        if r is not None and r < target:
            out.append(
                {
                    "slug": key,
                    "name": index[key].name,
                    "score": 5 + round((target - r) * 10, 1),
                    "why": (
                        f"predicted retention {r:.0%} within three days, "
                        f"under the {target:.0%} target"
                    ),
                    "kind": "fading",
                }
            )

    # 6. the learning frontier: unseen concepts whose prerequisites are all demonstrated
    for slug, c in index.items():
        if c.state != "unseen":
            continue
        pres = requires_of.get(slug, [])
        if all(index.get(p) and index[p].state in ("demonstrated", "retained") for p in pres):
            out.append(
                {
                    "slug": slug,
                    "name": c.name,
                    "score": 3 + dependents.get(slug, 0) * 0.5,
                    "why": "ready to learn: every prerequisite is demonstrated"
                    if pres
                    else "a root: nothing to learn first",
                    "kind": "frontier",
                }
            )

    best: dict[str, dict] = {}
    for r in out:
        if r["slug"] not in best or r["score"] > best[r["slug"]]["score"]:
            best[r["slug"]] = r
    return sorted(best.values(), key=lambda r: (-r["score"], r["name"]))[:limit]
