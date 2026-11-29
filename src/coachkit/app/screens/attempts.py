"""Attempts: every answer, with its grade, quotes, feedback, speech metrics and the models used."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse

from ... import records
from ...grade import INLINE_MODES, withdrawn_marks
from .common import paths_of, render

router = APIRouter()


@router.get("/attempts", response_class=HTMLResponse)
def attempt_list(request: Request, slug: str = "", cold: str = "") -> HTMLResponse:
    paths = paths_of(request)
    attempts = records.list_attempts(paths)
    if slug:
        attempts = [a for a in attempts if a.slug == slug]
    if cold == "yes":
        attempts = [a for a in attempts if a.cold]
    elif cold == "no":
        attempts = [a for a in attempts if not a.cold]
    index = records.concept_index(records.list_concepts(paths))
    return render(request, "attempts.html", attempts=attempts, index=index, slug=slug, cold=cold)


@router.get("/attempts/{attempt_id}", response_class=HTMLResponse)
def attempt_detail(request: Request, attempt_id: str) -> HTMLResponse:
    paths = paths_of(request)
    attempt = records.find_attempt(paths, attempt_id)
    if attempt is None:
        raise HTTPException(
            status_code=404, detail=f"No attempt with id {attempt_id} under attempts/."
        )
    index = records.concept_index(records.list_concepts(paths))
    concept = index.get(attempt.slug)
    inline = attempt.data.get("criteria") if attempt.data.get("mode") in INLINE_MODES else None
    criteria = {c.get("id"): c for c in (inline or (concept.criteria if concept else []))}
    return render(
        request,
        "attempt.html",
        attempt=attempt,
        a=attempt.data,
        concept=concept,
        criteria=criteria,
        withdrawn=withdrawn_marks(attempt.data.get("grading")),
    )
