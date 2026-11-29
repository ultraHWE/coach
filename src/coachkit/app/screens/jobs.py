"""Inbox > Research jobs: start research in the background, watch it, stop it. Every job writes
proposals that wait on the Proposals page; nothing a job writes is used until approved."""

from __future__ import annotations

import re
from urllib.parse import quote

from fastapi import APIRouter, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse

from ... import decisions, jobs, records
from ...claudecli import auth_status
from .common import paths_of, render

router = APIRouter()

# what each pending request from the app becomes as a job: kind and the field holding the argument
REQUEST_JOBS = {
    "deeper": ("open-layer", "slug"),
    "thread": ("thread", "question"),
    "graph-from-attempt": ("absorb", "attempt"),
    "leech": ("revise", "key"),
    "leech-rewrite": ("revise", "slug"),
    "leech-split": ("revise", "slug"),
    "leech-prerequisite": ("revise", "slug"),
    "criteria": ("revise", "slug"),
    "regrade": ("regrade", "attempt"),
}


def manager(request: Request) -> jobs.Manager:
    """The app's job runner, started on first use."""
    m = getattr(request.app.state, "jobs", None)
    if m is None:
        m = jobs.Manager(paths_of(request), exe=getattr(request.app.state, "claude_exe", None))
        request.app.state.jobs = m
    return m


def start_job(request: Request, kind: str, arg: str = "", text: str = "", files=()) -> dict:
    return manager(request).submit(kind, arg, text, files)


def job_for_request(request: Request, r: dict) -> dict | None:
    """Start the job that handles one pending request, and mark the request with it."""
    spec = REQUEST_JOBS.get(str(r.get("kind")))
    if spec is None:
        return None
    kind, field = spec
    arg = str(r.get(field) or r.get("slug") or r.get("key") or "")
    paths = paths_of(request)
    if kind == "revise" and r.get("item_type") == "misconception":
        arg = re.sub(r"-[a-z]+[0-9]+$", "", arg)  # {slug}-{criterion id} -> the concept
    elif kind == "revise" and r.get("item_type") == "link":
        link = next((lk for lk in records.load_links(paths) if lk.get("id") == arg), None)
        arg = str(link.get("from")) if link else arg
    job = start_job(request, kind, arg)
    items = decisions.load_requests(paths)
    for item in items:
        if item == r:
            item["job"] = job["id"]
    decisions.save_requests(paths, items)
    return job


def _back(to: str, msg: str, ok: bool = True) -> RedirectResponse:
    sep = "&" if "?" in to else "?"
    return RedirectResponse(f"{to}{sep}msg={quote(msg)}&ok={'1' if ok else '0'}", status_code=303)


@router.get("/jobs", response_class=HTMLResponse)
def job_list(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    m = manager(request)
    waiting = [
        (i, r)
        for i, r in enumerate(decisions.load_requests(paths))
        if r.get("kind") in REQUEST_JOBS and not r.get("job")
    ]
    confirmed = sorted(
        (c for c in records.list_concepts(paths) if c.confirmed), key=lambda c: c.name.lower()
    )
    return render(
        request,
        "jobs.html",
        jobs=jobs.list_jobs(paths),
        kinds=jobs.KINDS,
        waiting=waiting,
        login=auth_status(m.exe) if request.query_params.get("check") else None,
        exe=m.exe,
        concepts=confirmed,
        subjects=sorted({s for c in confirmed for s in c.subjects}),
        preset_kind=request.query_params.get("kind", ""),
        preset_arg=request.query_params.get("arg", ""),
    )


@router.post("/jobs/start")
async def job_start(
    request: Request,
    kind: str = Form(...),
    arg: str = Form(""),
    text: str = Form(""),
    files: list[UploadFile] = File(default=[]),  # noqa: B008
) -> RedirectResponse:
    pieces = []
    for f in files or []:
        if f.filename:
            data = await f.read()
            if data:
                pieces.append((f.filename, data))
    try:
        job = start_job(request, kind, arg, text, pieces)
    except jobs.JobError as e:
        return _back("/jobs", str(e), ok=False)
    return _back(f"/jobs/{job['id']}", f"{job['label']} queued")


@router.post("/jobs/request/{index}")
def job_from_request(request: Request, index: int) -> RedirectResponse:
    items = decisions.load_requests(paths_of(request))
    if not 0 <= index < len(items):
        return _back("/jobs", "That request is gone.", ok=False)
    try:
        job = job_for_request(request, items[index])
    except jobs.JobError as e:
        return _back("/jobs", str(e), ok=False)
    if job is None:
        return _back("/jobs", "No job handles that request.", ok=False)
    return _back(f"/jobs/{job['id']}", f"{job['label']} queued")


@router.get("/jobs/{job_id}", response_class=HTMLResponse)
def job_detail(request: Request, job_id: str) -> HTMLResponse:
    paths = paths_of(request)
    job = next((j for j in jobs.list_jobs(paths) if j["id"] == job_id), None)
    if job is None:
        raise HTTPException(status_code=404, detail=f"No job {job_id}.")
    return render(request, "job.html", job=job, kinds=jobs.KINDS)


@router.post("/jobs/{job_id}/kill")
def job_kill(request: Request, job_id: str) -> RedirectResponse:
    try:
        msg = manager(request).kill(job_id)
    except jobs.JobError as e:
        return _back(f"/jobs/{job_id}", str(e), ok=False)
    return _back(f"/jobs/{job_id}", msg)


@router.get("/api/jobs")
def api_jobs(request: Request) -> JSONResponse:
    paths = paths_of(request)
    summary = jobs.status_summary(paths)
    pending = len(decisions.list_revisions(paths)) + sum(
        1 for c in records.list_concepts(paths) if not c.confirmed
    )
    summary["pending"] = pending + len(records.proposed_links(paths))
    return JSONResponse(summary)


@router.get("/api/jobs/{job_id}")
def api_job(request: Request, job_id: str) -> JSONResponse:
    job = next((j for j in jobs.list_jobs(paths_of(request)) if j["id"] == job_id), None)
    if job is None:
        raise HTTPException(status_code=404, detail="no such job")
    return JSONResponse(
        {k: job.get(k) for k in ("id", "status", "last_line", "progress", "error", "pending")}
    )
