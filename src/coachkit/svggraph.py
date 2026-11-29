"""The clickable local concept graph as inline SVG, laid out in Python.

A local view: the concepts within one or two confirmed links of a centre concept, hierarchical
by `requires` (prerequisites below, dependents above), filtered by link type and coloured by
mastery state. The layout is a pure function of the files, so the same graph gives the same
picture on every visit: rank by longest prerequisite chain, order within a row by the
barycentre of the neighbours in the row below, ties by name. No JavaScript library, no CDN,
nothing random.
"""

from __future__ import annotations

from collections import defaultdict
from html import escape

from .records import LINK_TYPES, Concept

NODE_H = 34
ROW_H = 92
WIDTH = 920
MARGIN_X = 24
MARGIN_Y = 28
CHAR_W = 7.2


def neighbourhood(
    index: dict[str, Concept],
    links: list[dict],
    center: str,
    hops: int = 1,
    types: set[str] | None = None,
    include_proposed: bool = False,
) -> tuple[list[Concept], list[dict]]:
    """Concepts within `hops` links of the centre, and the links among them."""
    usable = [
        lk
        for lk in links
        if (lk.get("confirmed") or include_proposed)
        and lk.get("type") in (types or set(LINK_TYPES))
        and lk.get("from") in index
        and lk.get("to") in index
    ]
    adjacent: dict[str, set[str]] = defaultdict(set)
    for lk in usable:
        adjacent[str(lk["from"])].add(str(lk["to"]))
        adjacent[str(lk["to"])].add(str(lk["from"]))
    reached = {center}
    frontier = {center}
    for _ in range(max(0, hops)):
        nxt = set()
        for n in frontier:
            nxt |= adjacent.get(n, set()) - reached
        reached |= nxt
        frontier = nxt
    nodes = sorted((index[s] for s in reached if s in index), key=lambda c: c.slug)
    slugs = {c.slug for c in nodes}
    edges = [lk for lk in usable if lk["from"] in slugs and lk["to"] in slugs]
    edges.sort(key=lambda lk: (str(lk["from"]), str(lk["type"]), str(lk["to"])))
    return nodes, edges


def ranks(nodes: list[Concept], edges: list[dict]) -> dict[str, int]:
    """Longest confirmed `requires` chain below each node; prerequisites get the lower rank."""
    requires: dict[str, set[str]] = defaultdict(set)
    for e in edges:
        if e.get("type") == "requires" and e.get("confirmed", True):
            requires[str(e["from"])].add(str(e["to"]))
    memo: dict[str, int] = {}

    def rank(slug: str, trail: tuple = ()) -> int:
        if slug in memo:
            return memo[slug]
        if slug in trail:  # a cycle (the graph check reports it); stop here
            return 0
        below = [rank(t, (*trail, slug)) for t in sorted(requires.get(slug, ()))]
        memo[slug] = 1 + max(below) if below else 0
        return memo[slug]

    return {c.slug: rank(c.slug) for c in nodes}


def layout(nodes: list[Concept], edges: list[dict]) -> dict[str, dict]:
    """Positions: rows by rank (highest rank on top), order by barycentre, ties by name."""
    if not nodes:
        return {}
    r = ranks(nodes, edges)
    rows: dict[int, list[str]] = defaultdict(list)
    for c in nodes:
        rows[r[c.slug]].append(c.slug)
    for slugs in rows.values():
        slugs.sort()
    neighbours: dict[str, set[str]] = defaultdict(set)
    for e in edges:
        neighbours[str(e["from"])].add(str(e["to"]))
        neighbours[str(e["to"])].add(str(e["from"]))
    order = sorted(rows)  # rank 0 first
    # two barycentre sweeps: up (using the row below), then down (using the row above)
    upward = order[1:]
    for sweep, step in ((upward, -1), (list(reversed(order))[1:], 1)):
        for rk in sweep:
            ref = {s: i for i, s in enumerate(rows.get(rk + step, []))}
            if not ref:
                continue
            rows[rk].sort(key=lambda slug, ref=ref: _barycentre(slug, neighbours, ref))
    positions: dict[str, dict] = {}
    n_rows = len(order)
    for row_i, rk in enumerate(reversed(order)):  # top row = highest rank
        slugs = rows[rk]
        slot_w = (WIDTH - 2 * MARGIN_X) / max(1, len(slugs))
        y = MARGIN_Y + row_i * ROW_H
        for col, slug in enumerate(slugs):
            name = next(c.name for c in nodes if c.slug == slug)
            w = min(slot_w - 8, max(96, CHAR_W * len(name) + 18))
            x = MARGIN_X + slot_w * (col + 0.5) - w / 2
            positions[slug] = {"x": round(x, 1), "y": y, "w": round(w, 1), "h": NODE_H, "rank": rk}
    positions["__height__"] = {"h": MARGIN_Y * 2 + (n_rows - 1) * ROW_H + NODE_H}  # type: ignore[assignment]
    return positions


def _barycentre(slug: str, neighbours: dict[str, set[str]], ref: dict[str, int]) -> tuple:
    pos = [ref[n] for n in neighbours[slug] if n in ref]
    return (sum(pos) / len(pos) if pos else len(ref) / 2, slug)


def _label(name: str, w: float) -> str:
    max_chars = int((w - 14) / CHAR_W)
    return name if len(name) <= max_chars else name[: max(1, max_chars - 1)] + "…"


def render(
    nodes: list[Concept],
    edges: list[dict],
    center: str,
    orphans: set[str] | None = None,
    requested: set[str] | None = None,
    comfort: dict[str, str] | None = None,
) -> str:
    """The SVG. Nodes link to the concept page and carry the definition as a tooltip."""
    if not nodes:
        return '<svg class="graph" viewBox="0 0 920 80" role="img" aria-label="empty graph"></svg>'
    pos = layout(nodes, edges)
    height = pos.pop("__height__")["h"]
    orphans = orphans or set()
    requested = requested or set()
    out = [
        f'<svg class="graph" viewBox="0 0 {WIDTH} {height}" width="100%" role="img" '
        f'aria-label="concepts around {escape(center)}">',
        "<defs>"
        + "".join(
            f'<marker id="arrow-{t}" viewBox="0 0 10 10" refX="9" refY="5" '
            'markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="arrow {t}"/></marker>'
            for t in LINK_TYPES
        )
        + "</defs>",
    ]
    for e in edges:
        a, b = pos[str(e["from"])], pos[str(e["to"])]
        t = str(e["type"])
        x1, x2 = a["x"] + a["w"] / 2, b["x"] + b["w"] / 2
        if a["y"] > b["y"]:  # a is below b: leave from a's top, arrive at b's bottom
            y1, y2 = a["y"], b["y"] + b["h"]
        elif a["y"] < b["y"]:
            y1, y2 = a["y"] + a["h"], b["y"]
        else:  # same row: side to side
            y1 = y2 = a["y"] + a["h"] / 2
            if x1 < x2:
                x1, x2 = a["x"] + a["w"], b["x"]
            else:
                x1, x2 = a["x"], b["x"] + b["w"]
        proposed = "" if e.get("confirmed", True) else " proposed"
        if e.get("from_answer"):  # a link you drew in your own answer: drawn heavier
            proposed += " yours"
        out.append(
            f'<line class="edge {t}{proposed}" x1="{x1:.1f}" y1="{y1:.1f}" '
            f'x2="{x2:.1f}" y2="{y2:.1f}" marker-end="url(#arrow-{t})">'
            f"<title>{escape(e['from'])} {t.replace('_', ' ')} {escape(e['to'])}: "
            f"{escape(str(e.get('justification', '')))}</title></line>"
        )
    for c in nodes:
        p = pos[c.slug]
        classes = f"node state-{c.state}"
        if comfort and comfort.get(c.slug) and comfort[c.slug] != "none":
            classes += f" band-{comfort[c.slug]}"
        if c.slug == center:
            classes += " center"
        if c.slug in orphans:
            classes += " orphan"
        if not c.confirmed:
            classes += " proposed"
        if c.slug in requested:
            classes += " requested"
        tip = escape(c.definition or c.name)
        out.append(
            f'<a href="/concepts/{escape(c.slug)}" class="{classes}">'
            f"<title>{escape(c.name)}: {tip}</title>"
            f'<rect x="{p["x"]}" y="{p["y"]}" width="{p["w"]}" height="{p["h"]}" rx="9"/>'
            f'<text x="{p["x"] + p["w"] / 2:.1f}" y="{p["y"] + p["h"] / 2 + 4.5:.1f}" '
            'text-anchor="middle">'
            f"{escape(_label(c.name, p['w']))}</text></a>"
        )
    out.append("</svg>")
    return "".join(out)


def default_center(index: dict[str, Concept], links: list[dict]) -> str | None:
    """The most connected confirmed concept, ties by name: the first thing to open on."""
    degree: dict[str, int] = defaultdict(int)
    for lk in links:
        if lk.get("confirmed"):
            degree[str(lk["from"])] += 1
            degree[str(lk["to"])] += 1
    confirmed = [c for c in index.values() if c.confirmed]
    if not confirmed:
        return None
    seen = {}
    for c in confirmed:
        seen[c.slug] = c
    return (
        max(seen.values(), key=lambda c: (degree.get(c.slug, 0), -ord(c.slug[0]), c.slug)).slug
        if seen
        else None
    )


# --- the simple views: ladder and path -----------------------------------------------------------

LADDER_CAP = 8


def ladder(
    index: dict[str, Concept], links: list[dict], center: str, hops: int = 1, cap: int = LADDER_CAP
) -> tuple[list[Concept], list[dict], list[Concept]]:
    """`requires` only: what the centre needs first (below) and what builds on it (above).
    At most `cap` nodes; the rest are returned separately so the page can fold them."""
    nodes, edges = neighbourhood(index, links, center, hops, {"requires"})
    if len(nodes) <= cap:
        return nodes, edges, []
    direct = {center}
    for e in edges:
        if e["from"] == center:
            direct.add(str(e["to"]))
        if e["to"] == center:
            direct.add(str(e["from"]))
    keep = [c for c in nodes if c.slug in direct]
    rest = [c for c in nodes if c.slug not in direct]
    keep = keep[:cap]
    folded = rest + [c for c in nodes if c.slug in direct and c not in keep]
    kept = {c.slug for c in keep}
    return keep, [e for e in edges if e["from"] in kept and e["to"] in kept], folded


def path_to(index: dict[str, Concept], links: list[dict], center: str) -> list[list[str]]:
    """Every prerequisite chain from a root to the centre, longest first: the steps you must
    own before you can explain the centre. Cycles are cut; at most six chains."""
    requires: dict[str, list[str]] = {}
    for lk in links:
        if lk.get("confirmed") and lk.get("type") == "requires":
            requires.setdefault(str(lk["from"]), []).append(str(lk["to"]))
    chains: list[list[str]] = []

    def walk(slug: str, trail: list[str]) -> None:
        if len(chains) >= 6:
            return
        below = sorted(t for t in requires.get(slug, []) if t in index and t not in trail)
        if not below:
            chains.append(list(reversed(trail)))
            return
        for t in below:
            walk(t, [*trail, t])

    if center in index:
        walk(center, [center])
    chains.sort(key=lambda c: (-len(c), c))
    return chains
