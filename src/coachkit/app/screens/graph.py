"""Graph: the clickable local view (one or two links around a concept, filtered by link type,
coloured by mastery state, stable layout), the subjects, orphans, and the links as tables."""

from __future__ import annotations

from collections import defaultdict

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from ... import comfort as comfort_mod
from ... import records, svggraph
from ...records import LINK_TYPES
from .common import paths_of, render

router = APIRouter()


def _requested(paths) -> set[str]:
    data = records.load_json(paths.inbox / "requests.json")
    items = data.get("requests") if isinstance(data, dict) else data
    return {str(r.get("slug")) for r in items or [] if isinstance(r, dict)}


@router.get("/graph", response_class=HTMLResponse)
def graph(
    request: Request,
    center: str = "",
    hops: int = 1,
    types: str = "",
    proposed: str = "",
    view: str = "ladder",
    tables: str = "",
) -> HTMLResponse:
    paths = paths_of(request)
    concepts = records.list_concepts(paths)
    index = records.concept_index(concepts)
    links = records.load_links(paths)
    hops = 2 if hops >= 2 else 1
    wanted = {t for t in types.split(",") if t in LINK_TYPES} if types else set(LINK_TYPES)
    by_slug = {c.slug: c for c in concepts}
    if center not in by_slug:
        center = svggraph.default_center(by_slug, links) or ""
    by_type: dict[str, list[dict]] = defaultdict(list)
    linked: set[str] = set()
    for link in links:
        by_type[str(link.get("type"))].append(link)
        if link.get("confirmed"):
            linked.add(str(link.get("from")))
            linked.add(str(link.get("to")))
    for c in concepts:  # a file naming a confirmed prerequisite is not an orphan
        if c.confirmed:
            for t in LINK_TYPES:
                for target in c.links(t):
                    hit = index.get(target) or index.get(records.slugify(target))
                    if hit is not None:
                        linked.add(c.slug)
                        linked.add(hit.slug)
    orphans = [c for c in concepts if c.slug not in linked]
    nodes, edges, folded, chains = [], [], [], []
    svg = ""
    view = view if view in ("ladder", "path", "all") else "ladder"
    if center:
        if view == "all":
            nodes, edges = svggraph.neighbourhood(
                by_slug, links, center, hops, wanted, include_proposed=proposed == "1"
            )
        elif view == "ladder":
            nodes, edges, folded = svggraph.ladder(by_slug, links, center, hops)
        else:
            chains = svggraph.path_to(by_slug, links, center)
        if view != "path":
            bands = {k: v["band"] for k, v in comfort_mod.comfort_map(paths).items()}
            svg = svggraph.render(
                nodes, edges, center, {o.slug for o in orphans}, _requested(paths), bands
            )
    subjects: dict[str, int] = defaultdict(int)
    for c in concepts:
        for s in c.subjects:
            subjects[s] += 1
    return render(
        request,
        "graph.html",
        concepts=sorted(concepts, key=lambda c: c.name.lower()),
        index=index,
        links=links,
        by_type={t: by_type.get(t, []) for t in LINK_TYPES} if tables == "1" else {},
        tables=tables == "1",
        orphans=orphans,
        subjects=dict(sorted(subjects.items())),
        unconfirmed=sum(1 for lk in links if not lk.get("confirmed")),
        center=center,
        center_concept=by_slug.get(center),
        hops=hops,
        wanted=wanted,
        proposed=proposed == "1",
        link_types=LINK_TYPES,
        svg=svg,
        view=view,
        folded=folded,
        chains=chains,
        shown=len(nodes),
        shown_edges=len(edges),
    )
