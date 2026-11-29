"""Session: every coaching mode in the browser, driven by runner.Session.

Modes: today's session, one item, learn a concept, quiz (from concept and goal pages), assess a
subject, and a challenge (defend, compare, diagnose, decide, hands-on) on the user's material.
Voice lives here: record, transcribe on this PC, edit the transcript, send.

Every turn runs in the background (`turns.Turns`): the request that starts it returns at once,
the page shows what the coach is doing and for how long, and polls until it is done. A turn that
fails is undone and the text handed back, so nothing is recorded twice."""

from __future__ import annotations

import json
import time
from urllib.parse import quote

import httpx
from fastapi import APIRouter, File, Form, Request, UploadFile
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse

from ... import modes, records, runner
from ...config import check_config, load_models, setting
from ...providers import ProviderError, build_provider
from ..turns import Turns, default_wait
from .common import paths_of, render

router = APIRouter()
_health_cache: dict[str, tuple[float, str | None]] = {}


def _session(request: Request) -> runner.Session:
    paths = paths_of(request)
    coach = getattr(request.app.state, "talk_coach", None)
    grader = getattr(request.app.state, "talk_grader", None)
    return runner.Session(paths, coach=coach, grader=grader)


def _turns(request: Request) -> Turns:
    return request.app.state.turns


def privacy_lines(paths) -> list[dict]:
    """Where each role runs, in plain words, for the one-line summary and the Models page."""
    out = []
    try:
        roles = (load_models(paths).get("roles") or {}).keys()
    except Exception:  # noqa: BLE001 - a broken config shows as a problem elsewhere
        roles = []
    for role in ("tutor", "prober", "grader"):
        if role not in roles:
            continue
        try:
            p = build_provider(paths, role)
        except ProviderError as e:
            out.append({"role": role, "local": None, "where": f"not usable: {e}", "label": ""})
            continue
        where = (
            "on this PC"
            if p.local
            else ("via your Claude Code login" if p.type == "claude-cli" else f"via {p.name}")
        )
        out.append({"role": role, "local": p.local, "where": where, "label": p.label})
    out.append(
        {"role": "transcription", "local": True, "where": "on this PC", "label": "faster-whisper"}
    )
    return out


def local_runtime_problem(paths) -> str | None:
    """A plain sentence when a role runs on Ollama and Ollama is not answering, else None.
    Asked before a session starts, so nobody types an answer into a session that cannot grade.
    The answer is remembered for a few seconds; two tries, because one dropped local connection
    is not a stopped server."""
    bases = set()
    for role in ("tutor", "prober", "grader"):
        try:
            p = build_provider(paths, role)
        except ProviderError:
            continue
        if p.type == "ollama":
            bases.add(p.base_url or "http://localhost:11434")
    for base in bases:
        cached = _health_cache.get(base)
        if cached and time.monotonic() - cached[0] < 5:
            problem = cached[1]
        else:
            problem = "not answering"
            for _ in range(2):
                try:
                    if httpx.get(f"{base}/api/version", timeout=1.5).status_code < 500:
                        problem = None
                        break
                except httpx.HTTPError:
                    continue
            _health_cache[base] = (time.monotonic(), problem)
        if problem:
            return (
                f"Ollama is not answering at {base}, so the local models cannot run. Start the "
                "Ollama app (or run `ollama serve` in a terminal), then reload this page."
            )
    return None


def _preflight(request: Request) -> str | None:
    """Why a session cannot start right now, or None. Skipped when a test injects its own coach."""
    if getattr(request.app.state, "talk_coach", None) is not None:
        return None
    paths = paths_of(request)
    try:
        runner.tutor_provider(paths)
    except ProviderError as e:
        return f"The tutor cannot be reached: {e}"
    return local_runtime_problem(paths)


def _back(msg: str, ok: bool = False) -> RedirectResponse:
    return RedirectResponse(f"/session?msg={quote(msg)}&ok={'1' if ok else '0'}", status_code=303)


def _wants_json(request: Request) -> bool:
    return request.headers.get("x-coach") == "fetch"


def _submit(request: Request, call, *, draft: str = "", turn_id: str = "", check: bool = False):
    """Start a turn in the background and answer at once (JSON for the page's own fetch, a
    redirect for a plain form post). A fast turn is waited for briefly so its result shows."""
    if check:
        problem = _preflight(request)
        if problem:
            if _wants_json(request):
                return JSONResponse({"status": "refused", "detail": problem})
            return _back(problem)
    turns = _turns(request)
    sess = _session(request)
    turns.recover(sess)  # a turn the app died in is undone before a new one starts
    status = turns.submit(sess, call, draft=draft, turn_id=turn_id)
    if status == "started":
        turns.wait(default_wait())
    if _wants_json(request):
        return JSONResponse({"status": status})
    if status == "busy":
        return _back("The coach is still working on the last turn.")
    return RedirectResponse("/session#end", status_code=303)


@router.get("/talk")
def talk_redirect() -> RedirectResponse:
    return RedirectResponse("/session", status_code=301)


@router.get("/session", response_class=HTMLResponse)
def session_page(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    sess = _session(request)
    _turns(request).recover(sess)
    concepts = records.list_concepts(paths)
    index = records.concept_index(concepts)
    cur = sess.state.get("current") or {}
    concept = index.get(cur.get("slug", ""))
    problem = _preflight(request)
    statuses, config_problems = check_config(paths)
    confirmed = sorted((c for c in concepts if c.confirmed), key=lambda c: c.name.lower())
    subjects = sorted({s for c in confirmed for s in c.subjects})
    settings = request.app.state.settings
    return render(
        request,
        "run.html",
        state=sess.state,
        current=cur,
        concept=concept,
        problem=problem,
        config_problems=config_problems,
        remaining=len(sess.state.get("items") or []),
        concepts=confirmed,
        subjects=subjects,
        flavors=modes.FLAVORS,
        styles=modes.STYLES,
        privacy=privacy_lines(paths),
        keep_default=bool(setting(settings, "session.keep_audio_default", False)),
        read_questions=bool(setting(settings, "session.read_questions_aloud", False)),
        read_feedback=bool(setting(settings, "session.read_feedback_aloud", False)),
        preset=request.query_params.get("mode", ""),
        preset_slug=request.query_params.get("slug", ""),
    )


@router.get("/session/chat", response_class=HTMLResponse)
def session_chat(request: Request) -> HTMLResponse:
    """The conversation alone, for the page to swap in while a turn runs."""
    return render(request, "_chat.html", state=_session(request).state)


@router.get("/api/session/status")
def session_status(request: Request) -> JSONResponse:
    state = _session(request).state
    busy = state.get("busy") if isinstance(state.get("busy"), dict) else None
    return JSONResponse(
        {
            "busy": bool(busy) and _turns(request).busy(),
            "stale": bool(busy) and not _turns(request).busy(),
            "what": (busy or {}).get("what"),
            "since": (busy or {}).get("since"),
            "lines": len(state.get("chat") or []),
            "step": state.get("step", "idle"),
        }
    )


@router.post("/session/start")
def start(request: Request, minutes: str = Form(""), one: str = Form(""), turn_id: str = Form("")):
    cap = float(minutes) if minutes else None
    return _submit(
        request, lambda s: s.start(minutes=cap, one=one == "1"), turn_id=turn_id, check=True
    )


@router.post("/session/learn")
def learn(request: Request, slug: str = Form(...), turn_id: str = Form("")):
    return _submit(request, lambda s: s.start_learn(slug.strip()), turn_id=turn_id, check=True)


@router.post("/session/quiz")
def quiz(request: Request, slugs: str = Form(...), label: str = Form(""), turn_id: str = Form("")):
    chosen = [s for s in (x.strip() for x in slugs.split(",")) if s]
    return _submit(request, lambda s: s.start_quiz(chosen, label), turn_id=turn_id, check=True)


@router.post("/session/assess")
def assess(
    request: Request,
    subject: str = Form(...),
    style: str = Form("understanding"),
    limit: int = Form(6),
    turn_id: str = Form(""),
):
    count = max(1, min(limit, 20))
    return _submit(
        request, lambda s: s.start_assess(subject, style, count), turn_id=turn_id, check=True
    )


@router.post("/session/challenge")
async def challenge(
    request: Request,
    flavor: str = Form(...),
    text: str = Form(""),
    topic: str = Form(""),
    turn_id: str = Form(""),
    files: list[UploadFile] = File(default=[]),  # noqa: B008
):
    pieces = []
    for f in files or []:
        if f.filename:
            data = await f.read()
            if data:
                pieces.append((f.filename, data))
    return _submit(
        request,
        lambda s: s.start_challenge(flavor, text=text, files=pieces, topic=topic),
        turn_id=turn_id,
        check=True,
    )


@router.post("/session/act")
def act(
    request: Request,
    action: str = Form("say"),
    text: str = Form(""),
    words: str = Form(""),
    audio: str = Form(""),
    turn_id: str = Form(""),
):
    timings = None
    if words:
        try:
            timings = json.loads(words)
        except json.JSONDecodeError:
            timings = None
    return _submit(
        request,
        lambda s: s.act(action, text, timings, audio=audio or None),
        draft=text if action == "say" else "",
        turn_id=turn_id,
    )


@router.post("/session/reset")
def reset(request: Request) -> RedirectResponse:
    if _turns(request).busy():
        return _back("The coach is still working; wait for the turn to end, then clear.")
    sess = _session(request)
    if sess.file.exists():
        sess.file.unlink()
    return RedirectResponse("/session", status_code=303)


# the old Talk form posts keep working
@router.post("/talk/start")
def talk_start(request: Request, minutes: str = Form(""), one: str = Form("")):
    return start(request, minutes, one, "")


@router.post("/talk/act")
def talk_act(
    request: Request, action: str = Form("say"), text: str = Form(""), words: str = Form("")
):
    return act(request, action, text, words, "", "")


@router.post("/talk/reset")
def talk_reset(request: Request) -> RedirectResponse:
    return reset(request)
