"""Starts `coach app`: logging, the local server, the browser, and the watchdog that stops the
server once the browser has gone.

The server listens on 127.0.0.1 only. The one outbound request here goes to that same address,
to find a copy of the app that is already running.
"""

from __future__ import annotations

import json
import logging
import socket
import threading
import time
import urllib.error
import urllib.request
import webbrowser

import uvicorn
import yaml

from .. import __version__
from ..config import load_coach, setting
from ..logsetup import setup_logging
from ..paths import Paths
from . import APP_NAME, PING_ID
from .lifetime import Lifetime
from .web import create_app

HOST = "127.0.0.1"  # the default; app.host in config/coach.yaml can widen it
log = logging.getLogger("coachkit.app")


def run_app(
    paths: Paths,
    *,
    port: int | None = None,
    no_browser: bool = False,
    idle_timeout: float | None = None,
    startup_grace: float = 60.0,
) -> int:
    log_file = setup_logging(paths.logs)
    try:
        settings = load_coach(paths)
        config_error = None
    except (OSError, yaml.YAMLError) as e:
        settings, config_error = {}, f"config/coach.yaml could not be read ({e}); using defaults"
        log.warning(config_error)
    wanted_port = int(setting(settings, "app.port", 8767)) if port is None else port
    idle = idle_timeout or float(setting(settings, "app.idle_timeout_seconds", 90))
    open_browser = not no_browser and bool(setting(settings, "app.open_browser", True))
    host = str(setting(settings, "app.host", HOST) or HOST)
    if host != HOST:
        log.warning("Serving on %s: the app is reachable from your network and has no login.", host)

    log.info("%s %s starting. Workspace: %s. Log: %s", APP_NAME, __version__, paths.root, log_file)

    if wanted_port and already_running(wanted_port):
        url = f"http://{HOST}:{wanted_port}/"
        log.info("The app is already running at %s; opening it.", url)
        print(f"URL: {url}", flush=True)
        if open_browser:
            webbrowser.open(url)
        return 0

    chosen = choose_port(wanted_port)
    url = f"http://{HOST}:{chosen}/"
    lifetime = Lifetime(idle_timeout=idle, startup_grace=startup_grace)
    app = create_app(paths, lifetime, settings, config_error=config_error)

    server = uvicorn.Server(
        uvicorn.Config(
            app,
            host=host,
            port=chosen,
            log_config=None,
            access_log=False,
            timeout_graceful_shutdown=5,
        )
    )
    threading.Thread(target=_watch, args=(server, lifetime), daemon=True, name="lifetime").start()

    log.info("Serving on %s (this PC only). Close the browser tab, or press Quit, to stop.", url)
    print(f"URL: {url}", flush=True)
    if open_browser:
        threading.Timer(0.5, webbrowser.open, args=(url,)).start()

    server.run()
    jobs = getattr(app.state, "jobs", None)
    if jobs is not None:
        jobs.shutdown()
    log.info("%s stopped.", APP_NAME)
    return 0


def _watch(server: uvicorn.Server, lifetime: Lifetime) -> None:
    while not server.should_exit:
        if lifetime.expired():
            log.info(
                "Stopping: %s.",
                "Quit pressed" if lifetime.quit_requested else "browser window closed",
            )
            server.should_exit = True
            return
        time.sleep(0.25)


def already_running(port: int) -> bool:
    """True if a copy of this app answers on the port (localhost only)."""
    try:
        with urllib.request.urlopen(f"http://{HOST}:{port}/api/ping", timeout=5) as reply:
            return json.load(reply).get("id") == PING_ID
    except (urllib.error.URLError, OSError, ValueError):
        return False


def choose_port(wanted: int) -> int:
    """The wanted port if free, otherwise any free port."""
    for candidate in (wanted, 0):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.bind((HOST, candidate))
                return sock.getsockname()[1]
        except OSError:
            if candidate == wanted:
                log.info("Port %s is busy; picking a free one.", wanted)
    raise RuntimeError("no free port")
