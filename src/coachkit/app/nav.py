"""The app's six sections and the pages inside each: Today, Session, Learn, Inbox, Progress,
Settings. Every page belongs to exactly one section; the section's tabs show under the top bar."""

from __future__ import annotations

# (key, href, label, icon, path prefixes that belong to the section)
SECTIONS = [
    ("today", "/", "Today", "home", ("/",)),
    ("session", "/session", "Session", "mic", ("/session", "/talk")),
    (
        "learn",
        "/concepts",
        "Learn",
        "list",
        ("/concepts", "/goals", "/graph", "/territory", "/bridges", "/threads", "/search"),
    ),
    ("inbox", "/proposals", "Inbox", "inbox", ("/proposals", "/jobs")),
    (
        "progress",
        "/trends",
        "Progress",
        "chart",
        ("/trends", "/weak-spots", "/attempts", "/reports", "/sessions", "/grader", "/advanced"),
    ),
    ("settings", "/settings", "Settings", "gear", ("/settings",)),
]

TABS = {
    "learn": [
        ("/concepts", "Concepts"),
        ("/goals", "Goals"),
        ("/graph", "Graph"),
        ("/territory", "Territory"),
        ("/bridges", "From what you know"),
        ("/threads", "Threads"),
    ],
    "inbox": [("/proposals", "Proposals"), ("/jobs", "Research jobs")],
    "progress": [
        ("/trends", "Trends"),
        ("/weak-spots", "Weak spots"),
        ("/attempts", "Attempts"),
        ("/reports", "Reports"),
        ("/sessions", "Sessions"),
        ("/grader", "Grader trust"),
        ("/advanced", "Scheduler internals"),
    ],
    "settings": [
        ("/settings/models", "Models"),
        ("/settings/schedule", "Schedule"),
        ("/settings/voice", "Voice"),
        ("/settings/library", "Library"),
        ("/settings/access", "Phone access"),
    ],
}


def _under(path: str, prefix: str) -> bool:
    if prefix == "/":
        return path == "/"
    return path == prefix or path.startswith(prefix + "/")


def section_for(path: str) -> str:
    for key, _href, _label, _icon, prefixes in SECTIONS:
        if any(_under(path, p) for p in prefixes):
            return key
    return ""


def tab_active(path: str, href: str) -> bool:
    return _under(path, href)
