"""Threads: a question answered across subjects as a grid of stages × columns, with the links
that exist among its concepts, the comfort per concept, and the gaps."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse

from ... import records, threads
from .common import paths_of, render

router = APIRouter()


@router.get("/threads", response_class=HTMLResponse)
def thread_list(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    items = threads.list_threads(paths)
    concepts = records.list_concepts(paths)
    rows = []
    for t in items:
        view = threads.build_view(paths, t, concepts) if not t.problem else None
        rows.append({"thread": t, "view": view})
    return render(request, "threads.html", rows=rows)


@router.get("/threads/{slug}", response_class=HTMLResponse)
def thread_page(request: Request, slug: str) -> HTMLResponse:
    paths = paths_of(request)
    t = threads.find_thread(paths, slug)
    if t is None:
        raise HTTPException(status_code=404, detail=f"No thread called {slug}.")
    view = threads.build_view(paths, t) if not t.problem else None
    return render(request, "thread.html", thread=t, view=view)
