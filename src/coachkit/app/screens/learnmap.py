"""Learn > Goals, Territory and From what you know: the graph as a route planner.

Goals: pick target concepts; the page shows the unlock chain (the requires links below them),
where you are on it, what is available next, and fogs the steps too far ahead. Territory: every
subject as a region, concepts coloured by comfort and dimmed as recall decays, with a time-lapse
of the last 90 days. From what you know: each concept's nearest familiar idea and where it breaks,
and the false friends (the same word meaning different things in different fields)."""

from __future__ import annotations

from urllib.parse import quote

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from ... import learnmap, recall, records
from .common import paths_of, render

router = APIRouter()


def _back(to: str, msg: str, ok: bool = True) -> RedirectResponse:
    sep = "&" if "?" in to else "?"
    return RedirectResponse(f"{to}{sep}msg={quote(msg)}&ok={'1' if ok else '0'}", status_code=303)


@router.get("/goals", response_class=HTMLResponse)
def goals(request: Request, target: str = "") -> HTMLResponse:
    paths = paths_of(request)
    predicted = recall.predicted(paths)
    goal_rows = []
    for g in learnmap.load_goals(paths):
        r = learnmap.route(paths, g["targets"], predicted)
        goal_rows.append({"goal": g, "route": r})
    concepts = sorted(
        (c for c in records.list_concepts(paths) if c.confirmed), key=lambda c: c.name.lower()
    )
    index = records.concept_index(concepts)
    return render(
        request,
        "goals.html",
        goals=goal_rows,
        available=learnmap.available_now(paths)[:24],
        concepts=concepts,
        index=index,
        preset=target,
    )


@router.post("/goals/add")
def goal_add(request: Request, title: str = Form(""), targets: str = Form("")) -> RedirectResponse:
    chosen = [t.strip() for t in targets.replace(";", ",").split(",") if t.strip()]
    try:
        goal = learnmap.add_goal(paths_of(request), title, chosen)
    except ValueError as e:
        return _back("/goals", str(e), ok=False)
    return _back(f"/goals#{goal['slug']}", f"Goal added: {goal['title']}")


@router.post("/goals/{slug}/remove")
def goal_remove(request: Request, slug: str) -> RedirectResponse:
    learnmap.remove_goal(paths_of(request), slug)
    return _back("/goals", "Goal removed")


@router.get("/territory", response_class=HTMLResponse)
def territory(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    data = learnmap.territory(paths, recall.predicted(paths))
    return render(request, "territory.html", data=data)


@router.get("/bridges", response_class=HTMLResponse)
def bridges(request: Request, subject: str = "") -> HTMLResponse:
    paths = paths_of(request)
    rows = learnmap.bridges(paths)
    subjects = sorted({s for r in rows for s in r["subjects"]})
    if subject:
        rows = [r for r in rows if subject in r["subjects"]]
    friends = learnmap.false_friends(paths)
    if subject:
        friends = [
            f for f in friends if subject in f["a"]["subjects"] or subject in f["b"]["subjects"]
        ]
    return render(
        request,
        "bridges.html",
        rows=rows,
        friends=friends,
        subjects=subjects,
        subject=subject,
    )
