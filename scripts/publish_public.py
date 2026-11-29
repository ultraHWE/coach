"""Refresh the public showcase repository from this private workspace.

Usage (from the workspace root):
    .venv/Scripts/python.exe scripts/publish_public.py <path to a clone of the public repository>

Copies only what is meant to be public: the app's code, tests, schemas, coach instructions,
docs (not docs/history), the concept graph (concepts, links, threads, graph reviews) and the
benchmark traps. Leaves out every personal record (attempts, sessions, schedule, inbox,
misconceptions, goals, assessments, comparisons, material), the cached third-party pages under
sources/, and the local config secrets. Then it scans the result for anything that looks like a
key or a personal path and refuses to continue if it finds one. It never commits or pushes:
review with `git status` in the clone, then commit and push yourself (or ask the maintainer).
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PUBLIC = [
    "src",
    "tests",
    "schema",
    "coach",
    "config",
    "scripts",
    "concepts",
    "threads",
    "graph-reviews",
    "benchmark/traps",
    "benchmark/README.md",
    "docs/ARCHITECTURE.md",
    "docs/CHANGELOG.md",
    "docs/DECISIONS.md",
    "docs/HOW-TO.md",
    "docs/STATUS.md",
    "docs/brief.md",
    "docs/model-providers-credentials.md",
    "links.yaml",
    "AGENTS.md",
    "CLAUDE.md",
    "README.md",
    "pyproject.toml",
    ".env.example",
    ".gitignore",
    ".claude/settings.json",
    ".claude/launch.json",
    ".github",
    "Start Coach App.cmd",
    "start-coach.sh",
]
SKIP_PARTS = {"__pycache__", ".pytest_cache", ".ruff_cache"}
SKIP_FILES = {".app-token", "deadlines.yaml"}
# empty record folders the app expects, kept with a placeholder
EMPTY_DIRS = ["attempts", "sessions", "inbox", "sources", "assessments", "comparisons", "material"]

SECRET = re.compile(
    r"(sk-[A-Za-z0-9_-]{24,}|sk-ant-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{30,}|ghp_[A-Za-z0-9]{30,}"
    r"|github_pat_[A-Za-z0-9_]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY)"
)
PERSONAL = re.compile(r"(?i)(C:[\\/]+Users[\\/]+[a-z0-9._-]+|/home/[a-z0-9._-]+/)")
TEXT = {
    ".py",
    ".md",
    ".yaml",
    ".yml",
    ".json",
    ".html",
    ".css",
    ".js",
    ".toml",
    ".txt",
    ".sh",
    ".cmd",
}


def copy(dest: Path) -> int:
    count = 0
    for rel in PUBLIC:
        src = ROOT / rel
        if not src.exists():
            continue
        files = [src] if src.is_file() else [p for p in src.rglob("*") if p.is_file()]
        for f in files:
            if SKIP_PARTS & set(f.parts) or f.name in SKIP_FILES:
                continue
            target = dest / f.relative_to(ROOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            if f.parent == ROOT / "concepts" and f.suffix == ".md":
                # your progress is personal: every concept goes out as unseen
                text = f.read_text(encoding="utf-8")
                text = re.sub(r"(?m)^state: \w+", "state: unseen", text, count=1)
                target.write_text(text, encoding="utf-8")
            else:
                shutil.copy2(f, target)
            count += 1
    for d in EMPTY_DIRS:
        (dest / d).mkdir(exist_ok=True)
        keep = dest / d / ".gitkeep"
        if not any((dest / d).iterdir()):
            keep.write_text("", encoding="utf-8")
    empty = {"version": 1, "desired_retention": 0.87, "items": []}  # valid against the schema
    (dest / "schedule.json").write_text(json.dumps(empty, indent=2) + "\n", encoding="utf-8")
    readme = dest / "README.md"
    if readme.is_file():
        text = readme.read_text(encoding="utf-8")
        title, _, rest = text.partition("\n")
        readme.write_text(title + "\n" + PUBLIC_NOTE + rest, encoding="utf-8")
    return count


PUBLIC_NOTE = """
> **About this repository.** This is the public copy of a tool I build and use every day. It holds
> the whole app, its tests and docs, and the concept graph it teaches from (13 subjects, every
> concept reset to "unseen"). My own learning records (answers, grades, schedule) and the cached
> third-party pages that the criteria cite under `sources/` stay in a private repository, so those
> citations point at files that are not here. Tests run on every push (see Actions).
"""


def scan(dest: Path) -> list[str]:
    problems = []
    for f in dest.rglob("*"):
        if not f.is_file() or ".git" in f.parts or f.suffix not in TEXT:
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        rel = f.relative_to(dest).as_posix()
        if SECRET.search(text):
            problems.append(f"{rel}: looks like a key or token")
        hit = PERSONAL.search(text)
        if hit and rel != "scripts/publish_public.py":
            problems.append(f"{rel}: personal path {hit.group(0)!r}")
    return problems


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    dest = Path(sys.argv[1]).resolve()
    if not (dest / ".git").is_dir():
        print(f"{dest} is not a git clone")
        return 2
    if dest == ROOT:
        print("the destination must be the public clone, not this workspace")
        return 2
    for child in dest.iterdir():  # start clean so deletions carry over; keep the clone's .git
        if child.name == ".git":
            continue
        shutil.rmtree(child) if child.is_dir() else child.unlink()
    n = copy(dest)
    problems = scan(dest)
    print(f"copied {n} files to {dest}")
    if problems:
        print("STOP: fix these before committing:")
        for p in problems:
            print("  " + p)
        return 1
    print("scan clean: review with `git status` there, then commit and push")
    return 0


if __name__ == "__main__":
    sys.exit(main())
