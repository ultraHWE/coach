"""Concepts: the list with states, the classification tree (part_of and is_a), and one
concept's panel: definition, links grouped by type, criteria, last grade with quotes,
open misconceptions, attempts."""

from __future__ import annotations

import json
from collections import defaultdict
from datetime import UTC, datetime

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from ... import charts, comfort, learnmap, recall, records, search
from ...records import LINK_TYPES, Concept
from .common import paths_of, render

router = APIRouter()


def _tree(concepts: list[Concept], index: dict[str, Concept]) -> list[dict]:
    """Nest concepts under their part_of (else is_a) parent; roots have no resolvable parent."""
    children: dict[str, list[Concept]] = defaultdict(list)
    has_parent: set[str] = set()
    for c in concepts:
        parents = c.links("part_of") or c.links("is_a")
        for target in parents:
            parent = index.get(target) or index.get(records.slugify(target))
            if parent is not None and parent.slug != c.slug:
                children[parent.slug].append(c)
                has_parent.add(c.slug)
                break

    def node(c: Concept, depth: int) -> dict:
        kids = sorted(children.get(c.slug, []), key=lambda k: k.name.lower()) if depth < 8 else []
        return {"concept": c, "children": [node(k, depth + 1) for k in kids]}

    roots = sorted((c for c in concepts if c.slug not in has_parent), key=lambda k: k.name.lower())
    return [node(r, 0) for r in roots]


@router.get("/concepts", response_class=HTMLResponse)
def concept_list(
    request: Request, subject: str = "", state: str = "", tag: str = ""
) -> HTMLResponse:
    paths = paths_of(request)
    concepts = records.list_concepts(paths)
    index = records.concept_index(concepts)
    subjects = sorted({s for c in concepts for s in c.subjects})
    shown = [
        c
        for c in concepts
        if (not subject or subject in c.subjects)
        and (not state or c.state == state)
        and (not tag or tag in c.tags)
    ]
    counts = defaultdict(int)
    for c in concepts:
        counts[c.state] += 1
    return render(
        request,
        "concepts.html",
        concepts=sorted(shown, key=lambda c: c.name.lower()),
        total=len(concepts),
        subjects=subjects,
        subject=subject,
        tag=tag,
        tags=sorted({t for c in concepts for t in c.tags}),
        state=state,
        counts=dict(counts),
        tree=_tree(shown, index),
    )


def _requests(paths) -> list[dict]:
    data = records.load_json(paths.inbox / "requests.json")
    items = data.get("requests") if isinstance(data, dict) else data
    return [r for r in items or [] if isinstance(r, dict)]


@router.post("/concepts/{slug}/deeper")
def request_deeper(request: Request, slug: str) -> RedirectResponse:
    """Open the concept one layer deeper: the request is recorded (inbox/requests.json) and a
    background research job proposes the parts and mechanisms for approval."""
    paths = paths_of(request)
    index = records.concept_index(records.list_concepts(paths))
    if slug not in index:
        raise HTTPException(status_code=404, detail=f"There is no concept file named {slug}.md.")
    items = [r for r in _requests(paths) if r.get("slug") != slug]
    items.append(
        {
            "slug": slug,
            "kind": "deeper",
            "requested": datetime.now(UTC).replace(microsecond=0).isoformat(),
            "from": "app",
        }
    )
    paths.inbox.mkdir(exist_ok=True)
    (paths.inbox / "requests.json").write_text(
        json.dumps({"requests": items}, indent=2) + chr(10), encoding="utf-8"
    )
    from .jobs import job_for_request

    try:
        job_for_request(request, items[-1])
    except Exception:  # noqa: BLE001 - the request stays; Inbox > Research jobs can start it
        pass
    return RedirectResponse(f"/concepts/{slug}?requested=1", status_code=303)


@router.get("/concepts/{slug}", response_class=HTMLResponse)
def concept_detail(
    request: Request, slug: str, requested: str = "", reveal: str = ""
) -> HTMLResponse:
    paths = paths_of(request)
    concepts = records.list_concepts(paths)
    index = records.concept_index(concepts)
    concept = index.get(slug)
    if concept is None:
        raise HTTPException(
            status_code=404, detail=f"There is no concept file named {slug}.md in concepts/."
        )
    links_out = {}
    for t in LINK_TYPES:
        targets = []
        for target in concept.links(t):
            hit = index.get(target) or index.get(records.slugify(target))
            targets.append(
                {
                    "name": target,
                    "slug": hit.slug if hit else None,
                    "state": hit.state if hit else None,
                }
            )
        if targets:
            links_out[t] = targets
    yaml_links = [
        lk
        for lk in records.load_links(paths)
        if lk.get("from") == concept.slug or lk.get("to") == concept.slug
    ]
    attempts = records.list_attempts(paths, slug=concept.slug)
    graded = [a for a in attempts if a.grading.get("marks")]
    misconceptions = [
        m for m in records.load_misconceptions(paths) if m.get("concept") == concept.slug
    ]
    schedule_item = next(
        (
            it
            for it in records.load_schedule(paths).get("items") or []
            if it.get("key") == concept.slug and it.get("item_type") == "concept"
        ),
        None,
    )
    links_back = search.backlinks(paths, concept, concepts)
    curve = comfort.series(attempts)
    low, mid = comfort.thresholds(paths)
    comfort_chart = (
        charts.line_chart(
            [
                {"name": "cold", "slot": 1, "values": curve["cold"]},
                {"name": "assisted", "slot": 2, "values": curve["assisted"]},
            ],
            y_max=1.0,
            x_labels=curve["labels"],
            y_ticks=[0, low, mid, 1.0],
            title="comfort over time (overall score per graded attempt)",
        )
        if curve["count"]
        else ""
    )
    comfort_band = comfort.band(curve["now"], low, mid)
    predicted = recall.predicted(paths).get(concept.slug)
    cold_done = any(a.cold and a.grading.get("marks") for a in attempts)
    path = [s for s in learnmap.chain(paths, [concept.slug]) if s != concept.slug]
    return render(
        request,
        "concept.html",
        concept=concept,
        backlinks=links_back,
        deeper_requested=any(r.get("slug") == concept.slug for r in _requests(paths)),
        just_requested=requested == "1",
        links_out=links_out,
        yaml_links=yaml_links,
        index=index,
        attempts=attempts,
        last_graded=graded[0] if graded else None,
        misconceptions=misconceptions,
        schedule_item=schedule_item,
        curve=curve,
        comfort_chart=comfort_chart,
        comfort_band=comfort_band,
        recall_line=recall.plain(predicted),
        predicted=predicted,
        show_criteria=cold_done or reveal == "1" or not concept.confirmed,
        cold_done=cold_done,
        path=path,
        false_friends=learnmap.false_friends(paths, concept.slug),
        personal=[c for c in concept.criteria if c.get("source_confidence") == "personal"],
    )
