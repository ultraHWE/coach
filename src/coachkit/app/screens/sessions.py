"""Sessions: the summaries the agent writes at the end of each session and reads at the start
of the next."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse

from ... import records
from .common import paths_of, render

router = APIRouter()


@router.get("/sessions", response_class=HTMLResponse)
def session_list(request: Request) -> HTMLResponse:
    return render(request, "sessions.html", items=records.list_sessions(paths_of(request)))


@router.get("/sessions/{name}", response_class=HTMLResponse)
def session_detail(request: Request, name: str) -> HTMLResponse:
    item = records.find_markdown(records.list_sessions(paths_of(request)), name)
    if item is None:
        raise HTTPException(status_code=404, detail=f"No file {name}.md in sessions/.")
    return render(request, "session.html", item=item)
