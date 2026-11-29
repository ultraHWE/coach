"""Progress > Weak spots: each wrong belief seen in an answer, and whether it stayed corrected."""

from __future__ import annotations

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from ... import records
from .common import paths_of, render

router = APIRouter()


@router.get("/misconceptions")
def old_address() -> RedirectResponse:
    return RedirectResponse("/weak-spots", status_code=301)


@router.get("/weak-spots", response_class=HTMLResponse)
def misconception_list(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    items = records.load_misconceptions(paths)
    index = records.concept_index(records.list_concepts(paths))
    open_items = [m for m in items if not m.get("corrected")]
    corrected = [m for m in items if m.get("corrected")]
    return render(
        request, "misconceptions.html", open_items=open_items, corrected=corrected, index=index
    )
