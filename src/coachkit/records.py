"""Read-only access to the workspace records.

Everything the app shows, and most of what the scripts read, comes through here: concept files,
links, the schedule, attempts, sessions, misconceptions, proposals, reports. Nothing in this
module writes a file. Parsing is tolerant: a record that fails to parse is reported with its
problem instead of taking the page down, because the validator (not the app) is the gate.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any

import yaml

from .paths import Paths

# Parsed files are cached by (size, mtime); a changed file is re-read, an unchanged one is not.
_CACHE: dict[str, tuple[tuple[int, int], Any]] = {}
YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def _stamp(path: Path) -> tuple[int, int] | None:
    try:
        st = path.stat()
    except OSError:
        return None
    return (st.st_size, st.st_mtime_ns)


def cached(path: Path, build):
    """build(path) once per file version; the result is shared across requests."""
    key = str(path)
    stamp = _stamp(path)
    hit = _CACHE.get(key)
    if hit and hit[0] == stamp:
        return hit[1]
    value = build(path)
    if stamp is not None:
        _CACHE[key] = (stamp, value)
    return value


def yaml_load(text: str):
    return yaml.load(text, Loader=YAML_LOADER)


WIKILINK = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]*)?\]\]")
LINK_TYPES = ("requires", "is_a", "part_of", "causes", "neighbour", "same_principle", "analogy")


class RecordError(Exception):
    pass


# --- frontmatter -------------------------------------------------------------------------------


def split_frontmatter(text: str) -> tuple[dict, str]:
    """(frontmatter, body). Raises RecordError when the frontmatter is missing or malformed.
    Unquoted YAML dates become ISO strings, which is what the schemas expect."""
    if not text.startswith("---"):
        raise RecordError("no YAML frontmatter (file must start with ---)")
    parts = text.split("\n---", 2)
    if len(parts) < 2:
        raise RecordError("unterminated frontmatter")
    data = yaml_load(parts[0][3:]) or {}
    if not isinstance(data, dict):
        raise RecordError("frontmatter is not a mapping")
    body = "\n---".join(parts[1:]) if len(parts) > 1 else ""  # a later --- stays in the body
    return dates_to_strings(data), body.lstrip("\n")


def dates_to_strings(node: Any) -> Any:
    if isinstance(node, dict):
        return {k: dates_to_strings(v) for k, v in node.items()}
    if isinstance(node, list):
        return [dates_to_strings(v) for v in node]
    if isinstance(node, (date, datetime)):
        return node.isoformat()
    return node


def slugify(name: str) -> str:
    """'Public key cryptography' -> 'public-key-cryptography', the way concept files are named."""
    return re.sub(r"[^a-z0-9]+", "-", name.strip().lower()).strip("-")


def wikilink_targets(values: list[str] | None) -> list[str]:
    """['[[Public key cryptography]]'] -> ['Public key cryptography']"""
    out: list[str] = []
    for v in values or []:
        m = WIKILINK.search(str(v))
        out.append(m.group(1).strip() if m else str(v))
    return out


# --- concepts ----------------------------------------------------------------------------------


@dataclass
class Concept:
    slug: str
    path: Path
    front: dict
    body: str
    problem: str | None = None

    @property
    def name(self) -> str:
        return str(self.front.get("name") or self.slug)

    @property
    def subjects(self) -> list[str]:
        return [str(s) for s in self.front.get("subjects") or []]

    @property
    def kind(self) -> str:
        return str(self.front.get("kind") or "")

    @property
    def layer(self) -> str:
        return str(self.front.get("layer") or "")

    @property
    def state(self) -> str:
        return str(self.front.get("state") or "unseen")

    @property
    def confirmed(self) -> bool:
        return bool(self.front.get("confirmed"))

    @property
    def source_confidence(self) -> str:
        return str(self.front.get("source_confidence") or "")

    @property
    def tags(self) -> list[str]:
        return [str(t) for t in self.front.get("tags") or []]

    @property
    def criteria(self) -> list[dict]:
        return [c for c in self.front.get("criteria") or [] if isinstance(c, dict)]

    def links(self, link_type: str) -> list[str]:
        """Target names for a frontmatter link type (analogy returns its targets too)."""
        if link_type == "analogy":
            return [
                str(a.get("target", ""))
                for a in self.front.get("analogy") or []
                if isinstance(a, dict)
            ]
        return wikilink_targets(self.front.get(link_type))

    @property
    def definition(self) -> str:
        """The first paragraph of the body after the title, as plain text."""
        lines = [ln.strip() for ln in self.body.splitlines()]
        paragraph: list[str] = []
        for ln in lines:
            if ln.startswith("#"):
                if paragraph:
                    break
                continue
            if not ln:
                if paragraph:
                    break
                continue
            paragraph.append(ln)
        return " ".join(paragraph)


def load_concept(path: Path) -> Concept:
    return cached(path, _load_concept)


def _load_concept(path: Path) -> Concept:
    slug = path.stem
    try:
        front, body = split_frontmatter(path.read_text(encoding="utf-8"))
    except (RecordError, yaml.YAMLError, OSError) as e:
        return Concept(slug=slug, path=path, front={"name": slug}, body="", problem=str(e))
    return Concept(slug=slug, path=path, front=front, body=body)


def list_concepts(paths: Paths) -> list[Concept]:
    if not paths.concepts.is_dir():
        return []
    files = sorted(p for p in paths.concepts.glob("*.md") if not p.name.startswith("_"))
    return [load_concept(p) for p in files]


def concept_index(concepts: list[Concept]) -> dict[str, Concept]:
    """Look up by slug, by name, or by the slug of the name, so wikilinks resolve."""
    index: dict[str, Concept] = {}
    for c in concepts:
        index[c.slug] = c
        index[c.name] = c
        index[slugify(c.name)] = c
    return index


# --- yaml and json records ----------------------------------------------------------------------


def _yaml_list(path: Path, key: str) -> list[dict]:
    if not path.is_file():
        return []

    def build(p: Path) -> list[dict]:
        try:
            data = yaml_load(p.read_text(encoding="utf-8")) or {}
        except (yaml.YAMLError, OSError):
            return []
        items = data.get(key) if isinstance(data, dict) else None
        return [dates_to_strings(i) for i in items or [] if isinstance(i, dict)]

    return [dict(i) for i in cached(path, build)]


def load_links(paths: Paths) -> list[dict]:
    return _yaml_list(paths.links, "links")


def load_misconceptions(paths: Paths) -> list[dict]:
    return _yaml_list(paths.misconceptions, "misconceptions")


def load_json(path: Path) -> Any:
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None


def load_schedule(paths: Paths) -> dict:
    data = load_json(paths.schedule)
    return data if isinstance(data, dict) else {"items": []}


def parse_when(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        when = datetime.fromisoformat(str(value))
    except ValueError:
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=UTC)
    return when


def due_summary(schedule: dict, now: datetime | None = None) -> dict:
    """Counts of items overdue, due today, and due in the next 7 days. Plain date arithmetic
    on the scheduler's output; the queue itself (order, cap, 'cleared by') is coach queue's."""
    now = now or datetime.now(UTC)
    today = now.date()
    overdue = due_today = next7 = 0
    for item in schedule.get("items") or []:
        if item.get("state") in ("retired", "leech"):
            continue
        when = parse_when(item.get("due"))
        if when is None:
            continue
        d = when.date()
        if d < today:
            overdue += 1
        elif d == today:
            due_today += 1
        elif (d - today).days <= 7:
            next7 += 1
    return {
        "overdue": overdue,
        "today": due_today,
        "next7": next7,
        "total": len(schedule.get("items") or []),
    }


# --- attempts ----------------------------------------------------------------------------------


@dataclass
class Attempt:
    path: Path
    data: dict
    problem: str | None = None

    @property
    def id(self) -> str:
        return str(self.data.get("id") or self.path.stem)

    @property
    def timestamp(self) -> str:
        return str(self.data.get("timestamp") or "")

    @property
    def slug(self) -> str:
        return str(self.data.get("slug") or "")

    @property
    def mode(self) -> str:
        return str(self.data.get("mode") or "")

    @property
    def cold(self) -> bool:
        return bool(self.data.get("cold", True))

    @property
    def scores(self) -> dict:
        return self.data.get("scores") or {}

    @property
    def grading(self) -> dict:
        return self.data.get("grading") or {}

    @property
    def outcome(self) -> str:
        if not self.cold:
            return "assisted"
        return str(self.scores.get("outcome") or "ungraded")

    @property
    def grader(self) -> str:
        return str((self.data.get("models") or {}).get("grader") or "")

    @property
    def rel(self) -> str:
        return self.path.as_posix()


def list_attempts(paths: Paths, slug: str | None = None) -> list[Attempt]:
    """Newest first. `slug` filters to one concept."""
    if not paths.attempts.is_dir():
        return []
    out: list[Attempt] = []
    for p in sorted(paths.attempts.glob("*/*.json"), reverse=True):
        data = load_json(p)
        if not isinstance(data, dict):
            out.append(Attempt(path=p.relative_to(paths.root), data={}, problem="unreadable JSON"))
            continue
        if slug and data.get("slug") != slug:
            continue
        out.append(Attempt(path=p.relative_to(paths.root), data=data))
    out.sort(key=lambda a: a.timestamp, reverse=True)
    return out


def find_attempt(paths: Paths, attempt_id: str) -> Attempt | None:
    for a in list_attempts(paths):
        if a.id == attempt_id or a.path.stem == attempt_id:
            return a
    return None


# --- markdown records: sessions, assessments, graph reviews, comparisons, proposals -------------


@dataclass
class MarkdownRecord:
    path: Path  # relative to the workspace root
    name: str
    front: dict = field(default_factory=dict)
    body: str = ""
    problem: str | None = None

    @property
    def date(self) -> str:
        return str(self.front.get("date") or self.name[:10])


def load_markdown(paths: Paths, path: Path, require_frontmatter: bool = False) -> MarkdownRecord:
    rel = path.relative_to(paths.root) if path.is_absolute() else path
    try:
        text = (paths.root / rel).read_text(encoding="utf-8")
    except OSError as e:
        return MarkdownRecord(path=rel, name=path.stem, problem=str(e))
    if text.startswith("---"):
        try:
            front, body = split_frontmatter(text)
            return MarkdownRecord(path=rel, name=path.stem, front=front, body=body)
        except (RecordError, yaml.YAMLError) as e:
            if require_frontmatter:
                return MarkdownRecord(path=rel, name=path.stem, body=text, problem=str(e))
    if require_frontmatter:
        return MarkdownRecord(path=rel, name=path.stem, body=text, problem="no frontmatter")
    return MarkdownRecord(path=rel, name=path.stem, body=text)


def list_markdown(
    paths: Paths, folder: Path, pattern: str = "*.md", require_frontmatter: bool = False
) -> list[MarkdownRecord]:
    """Newest first by file name (the names start with the date)."""
    if not folder.is_dir():
        return []
    files = sorted((p for p in folder.glob(pattern) if not p.name.startswith("_")), reverse=True)
    return [load_markdown(paths, p, require_frontmatter) for p in files]


def list_sessions(paths: Paths) -> list[MarkdownRecord]:
    return list_markdown(paths, paths.sessions, require_frontmatter=True)


def list_assessments(paths: Paths) -> list[MarkdownRecord]:
    return list_markdown(paths, paths.assessments, require_frontmatter=True)


def list_graph_reviews(paths: Paths) -> list[MarkdownRecord]:
    return list_markdown(paths, paths.graph_reviews, require_frontmatter=True)


def list_comparisons(paths: Paths) -> list[MarkdownRecord]:
    return list_markdown(paths, paths.comparisons, require_frontmatter=True)


def list_proposals(paths: Paths) -> list[MarkdownRecord]:
    return list_markdown(paths, paths.inbox, "proposal-*.md")


def find_markdown(records: list[MarkdownRecord], name: str) -> MarkdownRecord | None:
    for r in records:
        if r.name == name:
            return r
    return None


def proposed_links(paths: Paths) -> list[dict]:
    """Links proposed by the researcher and not yet moved into links.yaml."""
    out: list[dict] = []
    if paths.inbox.is_dir():
        for p in sorted(paths.inbox.glob("links-*.yaml")):
            for link in _yaml_list(p, "links"):
                link = dict(link)
                link["proposed_in"] = (
                    link.get("proposed_in") or p.relative_to(paths.root).as_posix()
                )
                out.append(link)
    return out
