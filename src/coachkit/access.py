"""Phone access: when the app listens on the network (`app.host: 0.0.0.0`), every request from
another device must carry the access token, once through the link (`?token=...`, which sets a
cookie) and then through the cookie. Requests from this PC never need it.

The token comes from the environment (`COACH_APP_TOKEN`, e.g. in .env) or, if that is not set,
from `config/.app-token`, generated on first use and kept out of git. It is never logged and never
shown to another device: only the PC itself can open Settings > Phone access to read it.
"""

from __future__ import annotations

import hmac
import os
import secrets
import socket

from .paths import Paths

COOKIE = "coach_token"
LOCAL_HOSTS = {"127.0.0.1", "::1", "localhost", "testclient"}


def _file(paths: Paths):
    return paths.root / "config" / ".app-token"


def token(paths: Paths) -> str:
    env = os.environ.get("COACH_APP_TOKEN", "").strip()
    if env:
        return env
    f = _file(paths)
    if f.is_file():
        value = f.read_text(encoding="utf-8").strip()
        if value:
            return value
    return new_token(paths)


def existing_token(paths: Paths) -> str | None:
    """The token if one is set, without creating one (pages must not write on a GET)."""
    env = os.environ.get("COACH_APP_TOKEN", "").strip()
    if env:
        return env
    f = _file(paths)
    value = f.read_text(encoding="utf-8").strip() if f.is_file() else ""
    return value or None


def new_token(paths: Paths) -> str:
    value = secrets.token_urlsafe(24)
    f = _file(paths)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(value + "\n", encoding="utf-8")
    return value


def is_local_client(request) -> bool:
    host = request.client.host if request.client else ""
    return host in LOCAL_HOSTS


def allowed(request, paths: Paths) -> tuple[bool, bool]:
    """(allowed, set_cookie): set_cookie when the token arrived in the link."""
    if is_local_client(request):
        return True, False
    expected = token(paths)
    supplied = request.query_params.get("token")
    if supplied and hmac.compare_digest(supplied, expected):
        return True, True
    cookie = request.cookies.get(COOKIE, "")
    return bool(cookie) and hmac.compare_digest(cookie, expected), False


def lan_addresses() -> list[str]:
    """This PC's addresses on the local network, for the link to type on the phone."""
    found = set()
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            addr = info[4][0]
            if not addr.startswith("127."):
                found.add(addr)
    except OSError:
        pass
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(
            ("10.255.255.255", 1)
        )  # no packet is sent; this only picks the outgoing interface
        found.add(s.getsockname()[0])
        s.close()
    except OSError:
        pass
    return sorted(a for a in found if not a.startswith("127."))
