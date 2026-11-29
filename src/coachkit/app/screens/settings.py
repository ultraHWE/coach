"""Settings: Models (where each role runs), Schedule (retention, daily minutes, deadlines), Voice,
Library (subjects and research) and Phone access. Every change goes into the config files through
`configedit` (comments kept) and is checked by the same rules as `coach check-config`."""

from __future__ import annotations

import time
from datetime import date
from urllib.parse import quote

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from ... import access, configedit, durations, records, scheduler
from ...config import check_config, load_coach, load_models, setting
from ...providers import ProviderError, build_provider
from .common import paths_of, render
from .session import privacy_lines

router = APIRouter()
ROLES = ("tutor", "prober", "grader")
LOCAL_TYPES = ("ollama", "offline")


def _back(to: str, msg: str, ok: bool = True) -> RedirectResponse:
    sep = "&" if "?" in to else "?"
    return RedirectResponse(f"{to}{sep}msg={quote(msg)}&ok={'1' if ok else '0'}", status_code=303)


def _reload(request: Request) -> None:
    """The app keeps coach.yaml in memory; re-read it after an edit."""
    try:
        request.app.state.settings = load_coach(paths_of(request))
    except Exception:  # noqa: BLE001 - the banner on every page reports a broken config
        pass


def _is_local(provider: dict) -> bool:
    url = str(provider.get("base_url") or "").lower()
    return provider.get("type") in LOCAL_TYPES or (
        provider.get("type") == "openai-compatible" and ("localhost" in url or "127.0.0.1" in url)
    )


@router.get("/settings")
def settings_home() -> RedirectResponse:
    return RedirectResponse("/settings/models", status_code=303)


@router.get("/settings/models", response_class=HTMLResponse)
def models_page(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    cfg = load_models(paths)
    providers = cfg.get("providers") or {}
    roles = cfg.get("roles") or {}
    statuses, problems = check_config(paths)
    by_role = {s.role: s for s in statuses}
    rows = []
    for role in ROLES:
        r = roles.get(role) or {}
        p = providers.get(r.get("provider")) or {}
        status = by_role.get(role)
        rows.append(
            {
                "role": role,
                "provider": r.get("provider"),
                "model": r.get("model"),
                "family": status.family if status else "",
                "local": _is_local(p),
                "key_env": status.key_env if status else None,
                "key_set": status.key_set if status else None,
                "fields": r,
            }
        )
    listed = {k: {**v, "local": _is_local(v)} for k, v in providers.items() if k != "offline"}
    ordered = dict(sorted(listed.items(), key=lambda kv: (not kv[1]["local"], kv[0])))
    ollama = next((v for v in providers.values() if v.get("type") == "ollama"), None)
    return render(
        request,
        "settings_models.html",
        rows=rows,
        providers=ordered,
        installed=installed_local_models(ollama),
        problems=problems,
        privacy=privacy_lines(paths),
        tested=request.query_params.get("tested", ""),
    )


def installed_local_models(provider: dict | None) -> list[dict] | None:
    """The models Ollama has pulled on this PC ({name, size_gb, family}), or None when Ollama is
    not running. Read-only: GET /api/tags, two seconds at most."""
    if not provider:
        return None
    import httpx

    base = str(provider.get("base_url") or "http://localhost:11434").rstrip("/")
    base = base[: -len("/v1")] if base.endswith("/v1") else base
    try:
        data = httpx.get(f"{base}/api/tags", timeout=2).json()
    except (httpx.HTTPError, ValueError):
        return None
    out = []
    for m in data.get("models") or []:
        details = m.get("details") or {}
        out.append(
            {
                "name": m.get("name"),
                "size_gb": round((m.get("size") or 0) / 1e9, 1),
                "family": str(details.get("family") or "").lower(),
                "parameters": details.get("parameter_size") or "",
            }
        )
    return sorted(out, key=lambda m: m["name"] or "")


@router.post("/settings/models/{role}")
def models_save(
    request: Request,
    role: str,
    provider: str = Form(...),
    model: str = Form(...),
    family: str = Form(""),
    confirm_remote: str = Form(""),
) -> RedirectResponse:
    paths = paths_of(request)
    if role not in ROLES:
        return _back("/settings/models", f"unknown role {role}", ok=False)
    cfg = load_models(paths)
    providers = cfg.get("providers") or {}
    if provider not in providers:
        return _back("/settings/models", f"unknown provider {provider}", ok=False)
    old = (cfg.get("roles") or {}).get(role) or {}
    old_local = _is_local(providers.get(old.get("provider")) or {})
    new_local = _is_local(providers[provider])
    if old_local and not new_local and confirm_remote != "1":
        what = (
            "your answers and the concepts' criteria"
            if role == "grader"
            else "your answers, the concept notes and the criteria"
        )
        return _back(
            "/settings/models",
            f"Not changed: {role} on {provider} sends {what} to {provider} for every turn. "
            "Tick the box to confirm.",
            ok=False,
        )
    fields = {"provider": provider, "model": model.strip()}
    # only local and gateway providers take a family from the role; the others carry their own
    takes_family = providers[provider].get("type") in ("ollama", "openai-compatible")
    if takes_family and not family.strip() and not providers[provider].get("family"):
        return _back(
            "/settings/models",
            f"Not changed: say which family {model.strip() or 'the model'} is (meta, qwen, "
            "google, mistral…); picking it from the list fills this in.",
            ok=False,
        )
    if family.strip() and takes_family:
        fields["family"] = family.strip()
    for key in ("temperature", "samples", "timeout_seconds", "context_length"):
        if key in old and (provider == old.get("provider") or key in ("temperature", "samples")):
            fields[key] = old[key]
    before = paths.config_models.read_text(encoding="utf-8")
    try:
        configedit.set_role(paths.config_models, role, fields)
    except configedit.ConfigEditError as e:
        return _back("/settings/models", str(e), ok=False)
    _, problems = check_config(paths)
    blocking = [
        p for p in problems if "family" in p or "unknown provider" in p or "not filled" in p
    ]
    if blocking:
        paths.config_models.write_text(before, encoding="utf-8")
        return _back("/settings/models", "Not changed: " + "; ".join(blocking), ok=False)
    warn = [p for p in problems if "environment variable" in p]
    msg = f"{role}: now {provider} {model.strip()}" + (f". Note: {warn[0]}" if warn else "")
    return _back("/settings/models", msg, ok=not warn)


@router.post("/settings/models/{role}/test")
def models_test(request: Request, role: str) -> RedirectResponse:
    paths = paths_of(request)
    started = time.monotonic()
    try:
        p = build_provider(paths, role)
        reply = p.complete("Reply with one JSON object only.", 'Return exactly {"ok": true}.', 0.0)
    except ProviderError as e:
        return _back("/settings/models", f"{role}: {e}", ok=False)
    seconds = time.monotonic() - started
    ok = '"ok"' in reply
    return _back(
        "/settings/models",
        f"{role} ({p.label}) answered in {seconds:.1f} s"
        + ("" if ok else f", but not with the JSON asked for: {reply[:120]}"),
        ok=ok,
    )


# --- schedule -------------------------------------------------------------------------------------


@router.get("/settings/schedule", response_class=HTMLResponse)
def schedule_page(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    cfg = load_coach(paths)
    subjects = sorted({s for c in records.list_concepts(paths) if c.confirmed for s in c.subjects})
    try:
        sim = scheduler.simulate(
            paths, float(setting(cfg, "scheduler.desired_retention", 0.87)), days=30
        )
    except scheduler.ScheduleError:
        sim = None
    return render(
        request,
        "settings_schedule.html",
        minutes=setting(cfg, "session.minutes", 15),
        retention=setting(cfg, "scheduler.desired_retention", 0.87),
        floor=setting(cfg, "scheduler.retention_floor", 0.70),
        plan=scheduler.deadline_plan(paths),
        subjects=subjects,
        focus=[str(s) for s in setting(cfg, "queue.focus_subjects", []) or []],
        feedback=str(setting(cfg, "session.feedback", "auto")),
        sim=sim,
        measured=durations.measured(paths),
        table=durations.minutes_table(paths, cfg),
        today=date.today().isoformat(),
    )


@router.post("/settings/schedule")
def schedule_save(
    request: Request, minutes: float = Form(...), retention: float = Form(...)
) -> RedirectResponse:
    paths = paths_of(request)
    cfg = load_coach(paths)
    floor = float(setting(cfg, "scheduler.retention_floor", 0.70))
    if not (floor <= retention <= 0.99) or not (5 <= minutes <= 180):
        return _back(
            "/settings/schedule",
            f"Retention must be {floor}-0.99 and minutes 5-180.",
            ok=False,
        )
    try:
        configedit.set_value(paths.config_coach, "session.minutes", int(minutes))
        configedit.set_value(paths.config_coach, "scheduler.desired_retention", round(retention, 2))
    except configedit.ConfigEditError as e:
        return _back("/settings/schedule", str(e), ok=False)
    _reload(request)
    return _back("/settings/schedule", "Saved.")


@router.post("/settings/focus")
async def focus_save(request: Request) -> RedirectResponse:
    """Which subjects new concepts come from (none ticked means all of them)."""
    paths = paths_of(request)
    form = await request.form()
    known = {s for c in records.list_concepts(paths) if c.confirmed for s in c.subjects}
    chosen = sorted(str(v) for v in form.getlist("subject") if str(v) in known)
    try:
        configedit.set_value(paths.config_coach, "queue.focus_subjects", chosen)
    except configedit.ConfigEditError as e:
        return _back("/settings/schedule", str(e), ok=False)
    _reload(request)
    msg = "New concepts now come from " + (", ".join(chosen) if chosen else "every subject") + "."
    return _back("/settings/schedule", msg)


@router.post("/settings/feedback")
def feedback_save(request: Request, feedback: str = Form("auto")) -> RedirectResponse:
    paths = paths_of(request)
    if feedback not in ("auto", "model", "marks"):
        return _back("/settings/schedule", "Unknown feedback setting.", ok=False)
    try:
        configedit.set_value(paths.config_coach, "session.feedback", feedback)
    except configedit.ConfigEditError as e:
        return _back("/settings/schedule", str(e), ok=False)
    _reload(request)
    return _back("/settings/schedule", "Saved.")


@router.post("/settings/deadlines/add")
def deadline_add(
    request: Request,
    subject: str = Form(...),
    retention: float = Form(0.9),
    day: str = Form(...),
) -> RedirectResponse:
    paths = paths_of(request)
    try:
        when = date.fromisoformat(day)
    except ValueError:
        return _back("/settings/schedule", "Pick a date.", ok=False)
    if when <= date.today() or not (0.5 <= retention <= 0.99):
        return _back(
            "/settings/schedule", "The date must be ahead and retention 0.5-0.99.", ok=False
        )
    items = [
        {"subject": d["subject"], "retention": d["retention"], "date": d["date"].date()}
        for d in scheduler.load_deadlines(paths)
        if d["subject"] != subject
    ]
    items.append({"subject": subject, "retention": retention, "date": when})
    scheduler.save_deadlines(paths, items)
    return _back("/settings/schedule", f"Deadline set: {subject} at {retention:.0%} by {when}.")


@router.post("/settings/deadlines/remove")
def deadline_remove(request: Request, subject: str = Form(...)) -> RedirectResponse:
    paths = paths_of(request)
    items = [
        {"subject": d["subject"], "retention": d["retention"], "date": d["date"].date()}
        for d in scheduler.load_deadlines(paths)
        if d["subject"] != subject
    ]
    scheduler.save_deadlines(paths, items)
    return _back("/settings/schedule", f"Deadline removed: {subject}.")


# --- voice ----------------------------------------------------------------------------------------


@router.get("/settings/voice", response_class=HTMLResponse)
def voice_page(request: Request) -> HTMLResponse:
    cfg = load_coach(paths_of(request))
    return render(
        request,
        "settings_voice.html",
        model=setting(cfg, "app.voice_model", "small"),
        keep=bool(setting(cfg, "session.keep_audio_default", False)),
        read_feedback=bool(setting(cfg, "session.read_feedback_aloud", False)),
        read_questions=bool(setting(cfg, "session.read_questions_aloud", False)),
    )


@router.post("/settings/voice")
def voice_save(
    request: Request,
    model: str = Form("small"),
    keep: str = Form(""),
    read_feedback: str = Form(""),
    read_questions: str = Form(""),
) -> RedirectResponse:
    paths = paths_of(request)
    if model not in ("tiny", "base", "small", "medium"):
        return _back("/settings/voice", "Unknown model.", ok=False)
    try:
        configedit.set_value(paths.config_coach, "app.voice_model", model)
        configedit.set_value(paths.config_coach, "session.keep_audio_default", keep == "1")
        configedit.set_value(
            paths.config_coach, "session.read_feedback_aloud", read_feedback == "1"
        )
        configedit.set_value(
            paths.config_coach, "session.read_questions_aloud", read_questions == "1"
        )
    except configedit.ConfigEditError as e:
        return _back("/settings/voice", str(e), ok=False)
    _reload(request)
    return _back("/settings/voice", "Saved.")


# --- library --------------------------------------------------------------------------------------


@router.get("/settings/library", response_class=HTMLResponse)
def library_page(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    concepts = records.list_concepts(paths)
    subjects: dict[str, dict] = {}
    for c in concepts:
        for s in c.subjects:
            row = subjects.setdefault(s, {"subject": s, "confirmed": 0, "proposed": 0})
            row["confirmed" if c.confirmed else "proposed"] += 1
    cfg = load_coach(paths)
    return render(
        request,
        "settings_library.html",
        subjects=sorted(subjects.values(), key=lambda r: r["subject"]),
        known=setting(cfg, "learner.known_domains", []) or [],
    )


@router.post("/settings/library/known")
def library_known(request: Request, known: str = Form("")) -> RedirectResponse:
    paths = paths_of(request)
    domains = [d.strip() for d in known.split(",") if d.strip()]
    try:
        configedit.set_value(paths.config_coach, "learner.known_domains", domains)
    except configedit.ConfigEditError as e:
        return _back("/settings/library", str(e), ok=False)
    _reload(request)
    return _back(
        "/settings/library", "Saved: research and bridges start from " + ", ".join(domains)
    )


# --- phone access ---------------------------------------------------------------------------------


@router.get("/settings/access", response_class=HTMLResponse)
def access_page(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    cfg = load_coach(paths)
    host = str(setting(cfg, "app.host", "127.0.0.1"))
    local = access.is_local_client(request)
    token = access.existing_token(paths) if local else None
    return render(
        request,
        "settings_access.html",
        host=host,
        open_to_network=host not in ("127.0.0.1", "localhost", "::1"),
        token=token,
        local=local,
        addresses=access.lan_addresses() if local else [],
        port=request.url.port or setting(cfg, "app.port", 8767),
    )


@router.post("/settings/access")
def access_save(
    request: Request, open_network: str = Form(""), new_token: str = Form("")
) -> RedirectResponse:
    paths = paths_of(request)
    if not access.is_local_client(request):
        return _back("/settings/access", "Change phone access from the PC itself.", ok=False)
    if new_token == "1":
        access.new_token(paths)
    try:
        configedit.set_value(
            paths.config_coach, "app.host", "0.0.0.0" if open_network == "1" else "127.0.0.1"
        )
    except configedit.ConfigEditError as e:
        return _back("/settings/access", str(e), ok=False)
    access.token(paths)  # make sure one exists before the network can reach the app
    _reload(request)
    return _back("/settings/access", "Saved. Restart the app (Quit, then start it again) to apply.")
