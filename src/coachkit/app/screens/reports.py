"""Reports: assessment reports, what each graph review changed, and Compare-mode tables.
Three tabs on one page, each a folder of Markdown records."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from ... import records
from .common import paths_of, render

router = APIRouter()

KINDS = {
    "assessments": ("Assessments", "assessments/", records.list_assessments),
    "changes": ("Graph changes", "graph-reviews/", records.list_graph_reviews),
    "comparisons": ("Comparisons", "comparisons/", records.list_comparisons),
}


def _kind(kind: str):
    if kind not in KINDS:
        raise HTTPException(status_code=404, detail=f"No report tab called {kind}.")
    return KINDS[kind]


@router.get("/reports")
def reports_root() -> RedirectResponse:
    return RedirectResponse("/reports/assessments", status_code=303)


@router.get("/reports/{kind}", response_class=HTMLResponse)
def report_list(request: Request, kind: str) -> HTMLResponse:
    title, folder, lister = _kind(kind)
    items = lister(paths_of(request))
    return render(
        request, "reports.html", kind=kind, kinds=KINDS, title=title, folder=folder, items=items
    )


@router.get("/reports/{kind}/{name}", response_class=HTMLResponse)
def report_detail(request: Request, kind: str, name: str) -> HTMLResponse:
    title, folder, lister = _kind(kind)
    items = lister(paths_of(request))
    item = records.find_markdown(items, name)
    if item is None:
        raise HTTPException(status_code=404, detail=f"No file {name}.md in {folder}.")
    index = records.concept_index(records.list_concepts(paths_of(request)))
    previous = None
    if kind == "assessments":
        later = [
            r
            for r in items
            if r.front.get("topic") == item.front.get("topic")
            and r.front.get("style") == item.front.get("style")
            and r.name < item.name
        ]
        previous = later[0] if later else None
    return render(
        request,
        "report.html",
        kind=kind,
        kinds=KINDS,
        title=title,
        folder=folder,
        item=item,
        index=index,
        previous=previous,
        changes=_placement_changes(item, previous) if previous else [],
    )


def _placement_changes(item, previous) -> list[dict]:
    before = {p.get("slug"): p.get("placement") for p in previous.front.get("placements") or []}
    out = []
    for p in item.front.get("placements") or []:
        slug = p.get("slug")
        if slug in before and before[slug] != p.get("placement"):
            out.append({"slug": slug, "before": before[slug], "after": p.get("placement")})
    return out
