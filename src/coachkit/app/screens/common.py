"""Shared pieces for the screens: the workspace paths and template rendering."""

from __future__ import annotations

from typing import Any

from fastapi import Request
from fastapi.responses import HTMLResponse

from ...paths import Paths


def paths_of(request: Request) -> Paths:
    return request.app.state.paths


def _has_math(context: dict) -> bool:
    """True when any string in the context holds a $…$ or $$…$$ equation."""
    import json as _json

    try:
        skip = {"request", "index", "concepts", "subjects", "nav"}
        blob = _json.dumps({k: v for k, v in context.items() if k not in skip}, default=str)
    except (TypeError, ValueError):
        return False
    return "$" in blob and (
        "$$" in blob or any(ch.isalpha() or ch == "\\" for ch in blob.split("$", 2)[1][:1])
    )


def _has_mermaid(context: dict) -> bool:
    import json as _json

    try:
        blob = _json.dumps({k: v for k, v in context.items() if k not in ("request",)}, default=str)
    except (TypeError, ValueError):
        return False
    return "```mermaid" in blob


def render(request: Request, template: str, status_code: int = 200, **context: Any) -> HTMLResponse:
    context.setdefault("has_math", _has_math(context))
    context.setdefault("has_mermaid", _has_mermaid(context))
    return request.app.state.templates.TemplateResponse(
        request, template, context, status_code=status_code
    )
