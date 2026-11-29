"""Workspace paths. The workspace root is the folder that contains CLAUDE.md."""

from __future__ import annotations

import os
from pathlib import Path


def workspace_root(start: Path | None = None) -> Path:
    """Walk up from `start` (default: cwd) to the folder that holds CLAUDE.md and config/."""
    env = os.environ.get("COACH_WORKSPACE")
    if env:
        return Path(env).resolve()
    here = (start or Path.cwd()).resolve()
    for candidate in [here, *here.parents]:
        if (candidate / "CLAUDE.md").exists() and (candidate / "config").is_dir():
            return candidate
    raise SystemExit("coach: not inside a coach workspace (no CLAUDE.md + config/ found above cwd)")


class Paths:
    def __init__(self, root: Path | None = None):
        self.root = root or workspace_root()
        self.config_models = self.root / "config" / "models.yaml"
        self.config_coach = self.root / "config" / "coach.yaml"
        self.config_dir = self.root / "config"
        self.coach_dir = self.root / "coach"
        self.schema_dir = self.root / "schema"
        self.concepts = self.root / "concepts"
        self.links = self.root / "links.yaml"
        self.misconceptions = self.root / "misconceptions.yaml"
        self.schedule = self.root / "schedule.json"
        self.attempts = self.root / "attempts"
        self.sessions = self.root / "sessions"
        self.sources = self.root / "sources"
        self.graph_reviews = self.root / "graph-reviews"
        self.threads = self.root / "threads"
        self.comparisons = self.root / "comparisons"
        self.inbox = self.root / "inbox"
        self.assessments = self.root / "assessments"
        self.logs = self.root / "logs"
        self.dotenv = self.root / ".env"
