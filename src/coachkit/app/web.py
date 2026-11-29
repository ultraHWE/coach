"""The web app: the screens and the small local API behind them.

Screens live in `screens/` as routers; this file assembles them. Everything is read from the
workspace files on each request, so the pages always show what the files say right now.
"""

from __future__ import annotations

import logging
import re
from typing import Any

import markdown as md
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, PlainTextResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException

from .. import __version__, access
from ..config import load_coach
from ..paths import Paths
from ..records import WIKILINK, slugify
from . import APP_NAME, PING_ID, STATIC, TEMPLATES, nav
from .lifetime import Lifetime
from .screens import (
    actions,
    attempts,
    concepts,
    graph,
    home,
    jobs,
    learnmap,
    misconceptions,
    proposals,
    reports,
    session,
    sessions,
    threads,
    trends,
    trust,
    voice,
)
from .screens import (
    search as search_screen,
)
from .screens import (
    settings as settings_screen,
)
from .turns import Turns

log = logging.getLogger("coachkit.app.web")

MERMAID = re.compile(r'<pre><code class="language-mermaid">(.*?)</code></pre>', re.S)


def render_markdown(text: str) -> str:
    """Markdown to HTML, with [[wikilinks]] turned into links to the concept page."""
    linked = WIKILINK.sub(
        lambda m: (
            f'<a class="wl" data-slug="{slugify(m.group(1))}" '
            f'href="/concepts/{slugify(m.group(1))}">{m.group(1).strip()}</a>'
        ),
        text or "",
    )
    html = md.markdown(linked, extensions=["tables", "fenced_code", "sane_lists"])
    return MERMAID.sub(lambda m: f'<pre class="mermaid">{m.group(1)}</pre>', html)


class PhoneAccess:
    """Another device on the network needs the access token; this PC never does.

    Plain ASGI rather than `@app.middleware("http")`: that helper runs each request in a
    separate task, and a Quit or goodbye that stops the server could cut its reply off."""

    def __init__(self, app, paths: Paths) -> None:
        self.app = app
        self.paths = paths

    async def __call__(self, scope, receive, send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        request = Request(scope)
        ok, set_cookie = access.allowed(request, self.paths)
        if ok and not set_cookie:
            await self.app(scope, receive, send)
            return
        if not ok:
            response = PlainTextResponse(
                "This Coach app needs its access link. On the PC that runs it, open "
                "Settings > Phone access.",
                status_code=401,
            )
        else:
            response = RedirectResponse(request.url.path or "/", status_code=303)
            response.set_cookie(
                access.COOKIE,
                access.token(self.paths),
                max_age=90 * 86400,
                httponly=True,
                samesite="strict",
            )
        await response(scope, receive, send)


def create_app(
    paths: Paths,
    lifetime: Lifetime,
    settings: dict[str, Any] | None = None,
    config_error: str | None = None,
) -> FastAPI:
    if settings is None:
        try:
            settings = load_coach(paths)
        except Exception as e:  # noqa: BLE001 - any unreadable config shows as a banner, not a crash
            settings, config_error = (
                {},
                f"config/coach.yaml could not be read ({e}); using defaults",
            )

    app = FastAPI(
        title=APP_NAME, version=__version__, docs_url=None, redoc_url=None, openapi_url=None
    )
    app.state.paths = paths
    app.state.lifetime = lifetime
    app.state.settings = settings
    app.state.config_error = config_error
    app.state.turns = Turns(paths)
    # closing the tab never cuts off a turn being graded or a research job
    lifetime.add_busy_check(app.state.turns.busy)
    lifetime.add_busy_check(
        lambda: bool(getattr(app.state, "jobs", None) and app.state.jobs.active())
    )

    templates = Jinja2Templates(directory=str(TEMPLATES))
    templates.env.globals.update(
        app_name=APP_NAME,
        app_version=__version__,
        sections=nav.SECTIONS,
        tabs=nav.TABS,
        section_for=nav.section_for,
        tab_active=nav.tab_active,
        workspace=str(paths.root),
        config_error=config_error,
    )
    templates.env.globals["ui"] = templates.env.get_template("_icons.html").module
    templates.env.filters["markdown"] = render_markdown
    templates.env.filters["slugify"] = slugify
    templates.env.filters["short"] = lambda s, n=80: s if len(s) <= n else s[: n - 1] + "…"
    templates.env.filters["day"] = lambda s: str(s or "")[:10]
    templates.env.filters["stem"] = lambda s: re.sub(
        r"\.json$", "", str(s or "").rsplit("/", 1)[-1]
    )
    templates.env.globals["slots"] = ("problem", "mechanism", "limits", "connection")
    templates.env.globals["slot_titles"] = {
        "problem": "Why it exists",
        "mechanism": "How it works",
        "limits": "Where it breaks",
        "connection": "What it needs and enables",
    }
    templates.env.filters["clock"] = lambda s: re.sub(r"^.*T(\d\d:\d\d).*$", r"\1", str(s or ""))
    app.state.templates = templates

    app.mount("/static", StaticFiles(directory=str(STATIC)), name="static")
    for module in (
        actions,
        home,
        graph,
        concepts,
        attempts,
        jobs,
        learnmap,
        misconceptions,
        proposals,
        reports,
        search_screen,
        session,
        sessions,
        settings_screen,
        threads,
        trends,
        trust,
        voice,
    ):
        app.include_router(module.router)

    app.add_middleware(PhoneAccess, paths=paths)

    @app.exception_handler(HTTPException)
    async def on_error(request: Request, error: HTTPException):
        if request.url.path.startswith("/api/"):
            return JSONResponse({"detail": error.detail}, status_code=error.status_code)
        return templates.TemplateResponse(
            request,
            "error.html",
            {"status": error.status_code, "detail": error.detail},
            status_code=error.status_code,
        )

    @app.exception_handler(Exception)
    async def on_crash(request: Request, error: Exception):
        """A broken record or a bug shows an error page with the message, never a bare 500."""
        log.exception("Page %s failed", request.url.path)
        detail = f"{type(error).__name__}: {error}. The details are in logs/app.log."
        if request.url.path.startswith("/api/"):
            return JSONResponse({"detail": detail}, status_code=500)
        return templates.TemplateResponse(
            request, "error.html", {"status": 500, "detail": detail}, status_code=500
        )

    @app.get("/api/ping")
    def ping() -> dict:
        return {"id": PING_ID, "app": APP_NAME, "version": __version__}

    @app.post("/api/heartbeat")
    def heartbeat() -> dict:
        lifetime.heartbeat()
        return {"ok": True}

    @app.post("/api/goodbye")
    def goodbye() -> dict:
        lifetime.goodbye()
        return {"ok": True}

    @app.post("/api/quit")
    def quit_app() -> JSONResponse:
        lifetime.quit()
        return JSONResponse({"ok": True, "stopping": True})

    return app
