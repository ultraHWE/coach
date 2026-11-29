"""Session: every coaching mode in the browser, driven by runner.Session.

Modes: today's session, one item, learn a concept, quiz (from concept and goal pages), assess a
subject, and a challenge (defend, compare, diagnose, decide, hands-on) on the user's material.
Voice lives here: record, transcribe on this PC, edit the transcript, send."""

from __future__ import annotations

import json

from fastapi import APIRouter, File, Form, Request, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse

from ... import modes, records, runner
from ...config import check_config, load_models
from ...providers import ProviderError, build_provider
from .common import paths_of, render

router = APIRouter()


def _session(request: Request) -> runner.Session:
    paths = paths_of(request)
    coach = getattr(request.app.state, "talk_coach", None)
    grader = getattr(request.app.state, "talk_grader", None)
    return runner.Session(paths, coach=coach, grader=grader)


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


def _back(msg: str, ok: bool = False) -> RedirectResponse:
    from urllib.parse import quote

    return RedirectResponse(f"/session?msg={quote(msg)}&ok={'1' if ok else '0'}", status_code=303)


@router.get("/talk")
def talk_redirect() -> RedirectResponse:
    return RedirectResponse("/session", status_code=301)


@router.get("/session", response_class=HTMLResponse)
def session_page(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    sess = _session(request)
    concepts = records.list_concepts(paths)
    index = records.concept_index(concepts)
    cur = sess.state.get("current") or {}
    concept = index.get(cur.get("slug", ""))
    problem = None
    if getattr(request.app.state, "talk_coach", None) is None:
        try:
            runner.tutor_provider(paths)
        except ProviderError as e:
            problem = str(e)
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
        keep_default=bool((settings.get("session") or {}).get("keep_audio_default", False)),
        preset=request.query_params.get("mode", ""),
        preset_slug=request.query_params.get("slug", ""),
    )


def _start(request: Request, fn, *args, **kwargs) -> RedirectResponse:
    try:
        fn(*args, **kwargs)
    except (ProviderError, runner.RunnerError, modes.ChallengeError) as e:
        return _back(str(e))
    return RedirectResponse("/session", status_code=303)


@router.post("/session/start")
def start(request: Request, minutes: str = Form(""), one: str = Form("")) -> RedirectResponse:
    sess = _session(request)
    return _start(request, sess.start, minutes=float(minutes) if minutes else None, one=one == "1")


@router.post("/session/learn")
def learn(request: Request, slug: str = Form(...)) -> RedirectResponse:
    return _start(request, _session(request).start_learn, slug.strip())


@router.post("/session/quiz")
def quiz(request: Request, slugs: str = Form(...), label: str = Form("")) -> RedirectResponse:
    chosen = [s for s in (x.strip() for x in slugs.split(",")) if s]
    return _start(request, _session(request).start_quiz, chosen, label)


@router.post("/session/assess")
def assess(
    request: Request,
    subject: str = Form(...),
    style: str = Form("understanding"),
    limit: int = Form(6),
) -> RedirectResponse:
    return _start(request, _session(request).start_assess, subject, style, max(1, min(limit, 20)))


@router.post("/session/challenge")
async def challenge(
    request: Request,
    flavor: str = Form(...),
    text: str = Form(""),
    topic: str = Form(""),
    files: list[UploadFile] = File(default=[]),  # noqa: B008
) -> RedirectResponse:
    pieces = []
    for f in files or []:
        if f.filename:
            data = await f.read()
            if data:
                pieces.append((f.filename, data))
    return _start(
        request, _session(request).start_challenge, flavor, text=text, files=pieces, topic=topic
    )


@router.post("/session/act")
def act(
    request: Request,
    action: str = Form("say"),
    text: str = Form(""),
    words: str = Form(""),
    audio: str = Form(""),
) -> RedirectResponse:
    sess = _session(request)
    timings = None
    if words:
        try:
            timings = json.loads(words)
        except json.JSONDecodeError:
            timings = None
    try:
        sess.act(action, text, timings, audio=audio or None)
    except (ProviderError, runner.RunnerError) as e:
        sess.say("coach", f"The coach model could not be reached: {e}", "error")
        sess.save()
    return RedirectResponse("/session#end", status_code=303)


@router.post("/session/reset")
def reset(request: Request) -> RedirectResponse:
    sess = _session(request)
    if sess.file.exists():
        sess.file.unlink()
    return RedirectResponse("/session", status_code=303)


# the old Talk form posts keep working
@router.post("/talk/start")
def talk_start(request: Request, minutes: str = Form(""), one: str = Form("")) -> RedirectResponse:
    return start(request, minutes, one)


@router.post("/talk/act")
def talk_act(
    request: Request, action: str = Form("say"), text: str = Form(""), words: str = Form("")
) -> RedirectResponse:
    act(request, action, text, words, "")
    return RedirectResponse("/session", status_code=303)


@router.post("/talk/reset")
def talk_reset(request: Request) -> RedirectResponse:
    return reset(request)
