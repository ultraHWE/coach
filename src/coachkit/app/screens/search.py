"""Search everything, and the preview API behind hover previews."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse

from ... import records, search
from .common import paths_of, render

router = APIRouter()


@router.get("/search", response_class=HTMLResponse)
def search_page(request: Request, q: str = "") -> HTMLResponse:
    hits = search.search(paths_of(request), q) if q.strip() else []
    return render(request, "search.html", q=q, hits=hits)


@router.get("/api/concepts/{slug}/preview")
def preview(request: Request, slug: str) -> JSONResponse:
    index = records.concept_index(records.list_concepts(paths_of(request)))
    c = index.get(slug)
    if c is None:
        raise HTTPException(status_code=404, detail="no such concept")
    return JSONResponse(
        {
            "slug": c.slug,
            "name": c.name,
            "state": c.state,
            "kind": c.kind,
            "subjects": c.subjects,
            "definition": c.definition,
            "href": f"/concepts/{c.slug}",
        }
    )
