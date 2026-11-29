"""Inbox > Proposals: concepts, links, revisions, threads and leech decisions waiting for the user.
Research jobs write them; the buttons here apply the decisions through coachkit.decisions."""

from __future__ import annotations

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from ... import decisions, records
from ... import threads as threads_mod
from .common import paths_of, render

router = APIRouter()


@router.get("/proposals", response_class=HTMLResponse)
def proposal_list(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    concepts = records.list_concepts(paths)
    unconfirmed_concepts = [c for c in concepts if not c.confirmed]
    unconfirmed_links = [lk for lk in records.load_links(paths) if not lk.get("confirmed")]
    proposed_links = records.proposed_links(paths)
    docs = records.list_proposals(paths)
    revisions = decisions.list_revisions(paths)
    proposed_threads = [t for t in threads_mod.list_threads(paths) if t.proposed]
    link_files = sorted(p.name for p in paths.inbox.glob("links-*.yaml"))
    subjects = sorted({s for c in unconfirmed_concepts for s in c.subjects})
    subject_counts = {s: sum(1 for c in unconfirmed_concepts if s in c.subjects) for s in subjects}
    leeches = records.load_json(paths.inbox / "leeches.json")
    requests_file = records.load_json(paths.inbox / "requests.json")
    requests_list = (
        requests_file.get("requests") if isinstance(requests_file, dict) else requests_file
    )
    return render(
        request,
        "proposals.html",
        unconfirmed_concepts=unconfirmed_concepts,
        unconfirmed_links=unconfirmed_links,
        proposed_links=proposed_links,
        docs=docs,
        revisions=revisions,
        proposed_threads=proposed_threads,
        link_files=link_files,
        subjects=subjects,
        subject_counts=subject_counts,
        leeches=leeches if isinstance(leeches, list) else [],
        requests=requests_list if isinstance(requests_list, list) else [],
    )
