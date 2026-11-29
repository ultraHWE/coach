"""The buttons: decisions applied through coachkit.decisions; work that needs research starts a
background job (Inbox > Research jobs). Every action redirects back with a one-line message."""

from __future__ import annotations

from urllib.parse import quote

from fastapi import APIRouter, Form, Request
from fastapi.responses import RedirectResponse

from ... import decisions, records
from ...decisions import DecisionError
from ...scheduler import ScheduleError
from .common import paths_of
from .jobs import job_for_request

router = APIRouter()


def _back(to: str, msg: str, ok: bool = True) -> RedirectResponse:
    sep = "&" if "?" in to else "?"
    return RedirectResponse(f"{to}{sep}msg={quote(msg)}&ok={'1' if ok else '0'}", status_code=303)


def _run_request(request: Request, kind: str) -> str:
    """Start the job for the newest pending request of this kind; the message for the user."""
    pending = [r for r in decisions.load_requests(paths_of(request)) if r.get("kind") == kind]
    pending = [r for r in pending if not r.get("job")]
    if not pending:
        return ""
    try:
        job = job_for_request(request, pending[-1])
    except Exception as e:  # noqa: BLE001 - the request stays queued; the jobs page can retry
        return f" The job could not start ({e}); it waits under Inbox > Research jobs."
    return f" Research job started: {job['label']} (Inbox > Research jobs)." if job else ""


def _apply(to: str, fn, *args) -> RedirectResponse:
    try:
        result = fn(*args)
    except (DecisionError, ScheduleError, FileNotFoundError, ValueError) as e:
        return _back(to, str(e), ok=False)
    text = " ".join(result) if isinstance(result, list) else str(result)
    return _back(to, text)


@router.post("/actions/concept/{slug}/delete")
def concept_delete(request: Request, slug: str, confirm: str = Form("")) -> RedirectResponse:
    """Remove a confirmed concept from the graph after the user typed its slug to confirm."""
    if confirm.strip() != slug:
        return _back(
            f"/concepts/{slug}", "Type the concept's slug to confirm the deletion.", ok=False
        )
    return _apply("/concepts", decisions.delete_concept, paths_of(request), slug)


@router.post("/actions/concept/{slug}/{verb}")
def concept_decision(request: Request, slug: str, verb: str) -> RedirectResponse:
    paths = paths_of(request)
    fn = decisions.approve_concept if verb == "approve" else decisions.reject_concept
    return _apply("/proposals", fn, paths, slug)


@router.post("/actions/revision/{folder}/{slug}/{verb}")
def revision_decision(request: Request, folder: str, slug: str, verb: str) -> RedirectResponse:
    paths = paths_of(request)
    fn = decisions.apply_revision if verb == "apply" else decisions.reject_revision
    return _apply("/proposals", fn, paths, folder, slug)


@router.post("/actions/revision/{folder}/apply-all")
def revision_apply_all(request: Request, folder: str) -> RedirectResponse:
    paths = paths_of(request)
    done, failed = [], []
    for rev in decisions.list_revisions(paths):
        if rev["folder"] != folder:
            continue
        try:
            decisions.apply_revision(paths, folder, rev["slug"])
            done.append(rev["slug"])
        except DecisionError as e:
            failed.append(f"{rev['slug']}: {e}")
    msg = f"applied {len(done)} revision(s)" + (f"; failed: {'; '.join(failed)}" if failed else "")
    return _back("/proposals", msg, ok=not failed)


@router.post("/actions/concepts/approve-all")
def concepts_approve_all(request: Request, subject: str = Form("")) -> RedirectResponse:
    return _apply("/proposals", decisions.approve_all_concepts, paths_of(request), subject or None)


@router.post("/actions/links/approve-all")
def links_approve_all(request: Request, file: str = Form(...)) -> RedirectResponse:
    return _apply("/proposals", decisions.approve_all_links, paths_of(request), file)


@router.post("/actions/link/{verb}")
def link_decision(request: Request, verb: str, key: str = Form(...)) -> RedirectResponse:
    paths = paths_of(request)
    fn = decisions.approve_link if verb == "approve" else decisions.reject_link
    return _apply("/proposals", fn, paths, key)


@router.post("/actions/leech/{key}")
def leech_decision(request: Request, key: str, choice: str = Form(...)) -> RedirectResponse:
    try:
        msg = decisions.decide_leech(paths_of(request), key, choice)
    except (DecisionError, ScheduleError) as e:
        return _back("/proposals", str(e), ok=False)
    return _back("/proposals", msg + (_run_request(request, "leech") if choice != "retire" else ""))


@router.post("/actions/thread/{slug}/{verb}")
def thread_decision(request: Request, slug: str, verb: str) -> RedirectResponse:
    fn = decisions.approve_thread if verb == "approve" else decisions.reject_thread
    to = f"/threads/{slug}" if verb == "approve" else "/threads"
    return _apply(to, fn, paths_of(request), slug)


@router.post("/actions/thread-request")
def thread_request(request: Request, question: str = Form(...)) -> RedirectResponse:
    """Ask for a thread: the question is recorded and a research job proposes it."""
    q = question.strip()
    if not q:
        return _back("/threads", "Write the question first.", ok=False)
    decisions.request(paths_of(request), "thread", question=q, key=q[:60])
    return _back("/threads", "Thread requested." + _run_request(request, "thread"))


@router.post("/actions/attempt/{attempt_id}/absorb")
def absorb(request: Request, attempt_id: str) -> RedirectResponse:
    """Ask the agent to propose graph updates from this answer; nothing changes until
    the proposals are approved."""
    paths = paths_of(request)
    attempt = records.find_attempt(paths, attempt_id)
    if attempt is None:
        return _back("/attempts", f"No attempt {attempt_id}.", ok=False)
    decisions.request(
        paths, "graph-from-attempt", slug=attempt.slug, key=attempt.id, attempt=attempt.id
    )
    return _back(
        f"/attempts/{attempt_id}",
        "Requested: links, notes or criteria from this answer, as proposals."
        + _run_request(request, "graph-from-attempt"),
    )


@router.post("/actions/attempt/{attempt_id}/dispute")
async def dispute(request: Request, attempt_id: str) -> RedirectResponse:
    """Per-criterion disagreement: each mark the user would give instead. The marks join the
    grader-agreement set; a re-grade runs in the background."""
    form = await request.form()
    note = str(form.get("note") or "")
    marks = {
        k[len("mark_") :]: str(v)
        for k, v in form.items()
        if k.startswith("mark_") and str(v) in ("present", "partial", "absent")
    }
    try:
        msg = decisions.dispute(paths_of(request), attempt_id, note, marks or None)
    except (DecisionError, FileNotFoundError, ValueError) as e:
        return _back(f"/attempts/{attempt_id}", str(e), ok=False)
    return _back(f"/attempts/{attempt_id}", msg + _run_request(request, "regrade"))


@router.post("/actions/attempt/{attempt_id}/regrade")
def regrade(request: Request, attempt_id: str) -> RedirectResponse:
    from .jobs import start_job

    job = start_job(request, "regrade", attempt_id)
    return _back(f"/jobs/{job['id']}", "Re-grade queued; it runs in the background.")


@router.post("/actions/attempt/{attempt_id}/dismiss/{number}")
def dismiss(request: Request, attempt_id: str, number: int) -> RedirectResponse:
    return _apply(
        f"/attempts/{attempt_id}", decisions.dismiss_flag, paths_of(request), attempt_id, number
    )


@router.post("/actions/postpone")
def postpone(
    request: Request, key: str = Form(""), days: int = Form(1), day: str = Form("")
) -> RedirectResponse:
    return _apply("/", decisions.postpone, paths_of(request), key or None, days, day == "1")
