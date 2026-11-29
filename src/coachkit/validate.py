"""Schema validation for every record type.

Which schema applies is decided by path:
  concepts/*.md               -> concept.schema.json (frontmatter), kind in coach/concept-kinds.yaml
  links.yaml                  -> links.schema.json
  misconceptions.yaml         -> misconceptions.schema.json
  schedule.json               -> schedule.schema.json
  goals.yaml                  -> goals.schema.json
  attempts/**/*.json          -> attempt.schema.json
  sessions/*.md               -> session.schema.json (frontmatter)
  assessments/*.md            -> assessment.schema.json (frontmatter)
  comparisons/*.md            -> comparison.schema.json (frontmatter)
  graph-reviews/*.md          -> graph-review.schema.json (frontmatter)
  threads/*.md, inbox/threads/*.md -> thread.schema.json (frontmatter)
Anything else is ignored (returns None), so the hook can run on every Write/Edit safely.

After the schema, a few cross-field rules that JSON Schema cannot express cleanly are checked in
`_extra_checks`: unique ids, slug and date matching the filename, every criterion asked has a mark.
"""

from __future__ import annotations

import json
from datetime import date, datetime
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

from .paths import Paths


class ValidationError(Exception):
    pass


_format_checker = FormatChecker()


@_format_checker.checks("date-time", raises=ValueError)
def _check_date_time(value) -> bool:
    if isinstance(value, str):
        datetime.fromisoformat(value)
    return True


@_format_checker.checks("date", raises=ValueError)
def _check_date(value) -> bool:
    if isinstance(value, str):
        date.fromisoformat(value)
    return True


_schema_cache: dict[Path, Draft202012Validator] = {}


def _load_schema(paths: Paths, name: str) -> Draft202012Validator:
    file = paths.schema_dir / name
    if file not in _schema_cache:
        with open(file, encoding="utf-8") as f:
            _schema_cache[file] = Draft202012Validator(json.load(f), format_checker=_format_checker)
    return _schema_cache[file]


def _frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        raise ValidationError("no YAML frontmatter (file must start with ---)")
    parts = text.split("\n---", 2)
    if len(parts) < 2:
        raise ValidationError("unterminated frontmatter")
    data = yaml.safe_load(parts[0][3:]) or {}
    if not isinstance(data, dict):
        raise ValidationError("frontmatter is not a mapping")
    return _dates_to_strings(data)


def _dates_to_strings(node):
    """YAML turns an unquoted `date: 2026-10-12` into a date object; schemas want ISO strings."""
    if isinstance(node, dict):
        return {k: _dates_to_strings(v) for k, v in node.items()}
    if isinstance(node, list):
        return [_dates_to_strings(v) for v in node]
    if isinstance(node, (date, datetime)):
        return node.isoformat()
    return node


def _errors(validator: Draft202012Validator, data) -> list[str]:
    return [
        f"{'/'.join(str(p) for p in e.absolute_path) or '<root>'}: {e.message}"
        for e in sorted(validator.iter_errors(data), key=lambda e: list(map(str, e.absolute_path)))
    ]


def _kinds(paths: Paths) -> set[str]:
    with open(paths.coach_dir / "concept-kinds.yaml", encoding="utf-8") as f:
        return set((yaml.safe_load(f) or {}).get("kinds", []))


def _duplicates(values: list) -> list:
    seen: set = set()
    out: list = []
    for v in values:
        if v in seen and v not in out:
            out.append(v)
        seen.add(v)
    return out


def _extra_checks(kind: str, data: dict, paths: Paths, file: Path) -> list[str]:
    problems: list[str] = []
    if kind == "concept":
        if data.get("kind") not in _kinds(paths):
            problems.append(f"kind: {data.get('kind')!r} is not in coach/concept-kinds.yaml")
        if data.get("slug") not in (None, file.stem):
            problems.append(f"slug: {data.get('slug')!r} does not match filename {file.stem!r}")
        ids = [c.get("id") for c in data.get("criteria") or [] if isinstance(c, dict)]
        for d in _duplicates(ids):
            problems.append(f"criteria: id {d!r} is used more than once")
    elif kind == "attempt":
        grading = data.get("grading")
        if isinstance(grading, dict):
            marks = grading.get("marks") or []
            ids = [m.get("id") for m in marks if isinstance(m, dict)]
            for d in _duplicates(ids):
                problems.append(f"grading/marks: criterion {d!r} is marked more than once")
            prompt = data.get("prompt") or {}
            wanted = set(prompt.get("criteria_ids") or []) if isinstance(prompt, dict) else set()
            missing = sorted(wanted - set(ids))
            if missing:
                problems.append(
                    f"grading/marks: criteria {missing} from prompt.criteria_ids have no mark"
                )
    elif kind == "links":
        links = data.get("links") or []
        for i, link in enumerate(links):
            if isinstance(link, dict) and link.get("from") == link.get("to"):
                problems.append(f"links/{i}: from and to are the same concept")
        for d in _duplicates(
            [lk.get("id") for lk in links if isinstance(lk, dict) and lk.get("id")]
        ):
            problems.append(f"links: id {d!r} is used more than once")
    elif kind == "misconceptions":
        items = data.get("misconceptions") or []
        for d in _duplicates([m.get("id") for m in items if isinstance(m, dict)]):
            problems.append(f"misconceptions: id {d!r} is used more than once")
    elif kind == "schedule":
        items = data.get("items") or []
        keys = [(it.get("item_type"), it.get("key")) for it in items if isinstance(it, dict)]
        for d in _duplicates(keys):
            problems.append(f"items: {d[0]} {d[1]!r} appears more than once")
    elif kind == "session":
        if data.get("date") not in (None, file.stem):
            problems.append(f"date: {data.get('date')!r} does not match filename {file.stem!r}")
    return problems


def classify(paths: Paths, file: Path) -> str | None:
    try:
        rel = file.resolve().relative_to(paths.root.resolve())
    except ValueError:
        return None
    parts = rel.parts
    if not parts:
        return None
    if parts[0] == "concepts" and file.suffix == ".md" and not file.name.startswith("_"):
        return "concept"
    if parts[0] == "threads" and file.suffix == ".md":
        return "thread"
    if parts[0] == "inbox" and len(parts) == 3 and parts[1] == "threads" and file.suffix == ".md":
        return "thread"
    if parts[0] == "inbox" and len(parts) == 3 and file.suffix == ".md":
        return "concept"  # a proposed concept or criteria revision waiting for approval
    if rel.as_posix() == "links.yaml":
        return "links"
    if rel.as_posix() == "misconceptions.yaml":
        return "misconceptions"
    if rel.as_posix() == "schedule.json":
        return "schedule"
    if rel.as_posix() == "goals.yaml":
        return "goals"
    if parts[0] == "attempts" and file.suffix == ".json":
        return "attempt"
    if parts[0] == "sessions" and file.suffix == ".md":
        return "session"
    if parts[0] == "assessments" and file.suffix == ".md":
        return "assessment"
    if parts[0] == "comparisons" and file.suffix == ".md":
        return "comparison"
    if parts[0] == "graph-reviews" and file.suffix == ".md":
        return "graph_review"
    return None


_SCHEMAS = {
    "concept": "concept.schema.json",
    "session": "session.schema.json",
    "links": "links.schema.json",
    "misconceptions": "misconceptions.schema.json",
    "schedule": "schedule.schema.json",
    "attempt": "attempt.schema.json",
    "assessment": "assessment.schema.json",
    "comparison": "comparison.schema.json",
    "graph_review": "graph-review.schema.json",
    "thread": "thread.schema.json",
    "goals": "goals.schema.json",
}


def validate_file(paths: Paths, file: Path) -> list[str] | None:
    """Return a list of problems (empty = valid), or None if the file is not a record."""
    kind = classify(paths, file)
    if kind is None:
        return None
    try:
        text = file.read_text(encoding="utf-8")
    except UnicodeDecodeError as e:
        return [f"not UTF-8: {e}"]
    try:
        if kind in ("concept", "session", "assessment", "comparison", "graph_review", "thread"):
            data = _frontmatter(text)
        elif kind in ("links", "misconceptions", "goals"):
            data = _dates_to_strings(yaml.safe_load(text) or {})
        else:
            data = json.loads(text)
    except (ValidationError, yaml.YAMLError, json.JSONDecodeError) as e:
        return [f"parse error: {e}"]
    problems = _errors(_load_schema(paths, _SCHEMAS[kind]), data)
    if isinstance(data, dict):
        problems += _extra_checks(kind, data, paths, file)
    return problems


def validate_all(paths: Paths) -> dict[str, list[str]]:
    """Validate every record in the workspace. Returns {relative path: problems} for bad files."""
    bad: dict[str, list[str]] = {}
    candidates: list[Path] = []
    candidates += sorted(paths.concepts.glob("*.md"))
    candidates += sorted(paths.attempts.glob("**/*.json"))
    candidates += sorted(paths.sessions.glob("*.md"))
    for folder in (paths.assessments, paths.comparisons, paths.graph_reviews, paths.threads):
        candidates += sorted(folder.glob("*.md"))
    candidates += sorted((paths.inbox / "threads").glob("*.md"))
    for single in (paths.links, paths.misconceptions, paths.schedule, paths.root / "goals.yaml"):
        if single.exists():
            candidates.append(single)
    for file in candidates:
        problems = validate_file(paths, file)
        if problems:
            bad[file.relative_to(paths.root).as_posix()] = problems
    return bad
