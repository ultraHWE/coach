"""`coach app`: the read-only local web UI.

Same shape as the Health Tracker and Finance Tracker apps on this PC: one process serving pages
to the local browser on 127.0.0.1, kept alive by heartbeats from the page and stopped when the
browser window closes or Quit is pressed. It reads the workspace files and calls no model. The
one thing it ever writes is inbox/requests.json: the "go one layer deeper" request from a
concept page.
"""

from pathlib import Path

APP_NAME = "Coach"
PING_ID = "coach"
HERE = Path(__file__).resolve().parent
TEMPLATES = HERE / "templates"
STATIC = HERE / "static"
