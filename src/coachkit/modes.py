"""The deterministic half of the Assess and Challenge modes; the runner (`runner.py`) drives them.

Assess (`coach/assess.md`): adaptive placement on one subject. Starts broad (the concept most
others depend on), moves up to dependents after a pass and down to prerequisites after a
failure, every answer cold, no teaching until the end; ends with a placement report under
`assessments/` and seeds the schedule from the attempts.

Challenge (`coach/defend-compare.md`, `coach/diagnose-decide.md`): one protocol with a flavor.
The tutor maps the user's material privately into inline criteria; the user answers; three to
five probes; the grader marks against those criteria; scheduling is evidence-only.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

import yaml

from . import records
from .paths import Paths
from .records import Concept

AXES = ("accuracy", "mechanism", "structure", "transfer")
SLOTS = ("problem", "mechanism", "limits", "connection")
STYLES = ("understanding", "first_principles", "interview")
PLACEMENT = {
    "complete": "demonstrated",
    "solid": "demonstrated",
    "pass_with_gaps": "shaky",
    "fail": "unknown",
}


# --- Assess --------------------------------------------------------------------------------------


def subject_concepts(paths: Paths, subject: str) -> list[Concept]:
    return [
        c
        for c in records.list_concepts(paths)
        if c.confirmed and not c.problem and subject in c.subjects
    ]


def _requires(paths: Paths) -> list[tuple[str, str]]:
    return [
        (str(lk.get("from")), str(lk.get("to")))
        for lk in records.load_links(paths)
        if lk.get("confirmed") and lk.get("type") == "requires"
    ]


def next_assess_concept(
    paths: Paths, subject: str, placements: dict[str, str], last: tuple[str, str] | None
) -> str | None:
    """The next concept to test. `placements` maps slug -> placement so far; `last` is
    (slug, placement) of the previous answer."""
    pool = {c.slug: c for c in subject_concepts(paths, subject)}
    untested = [s for s in pool if s not in placements]
    if not untested:
        return None
    edges = _requires(paths)
    needs = {s: [t for f, t in edges if f == s] for s in pool}  # s requires these
    needed_by = {s: [f for f, t in edges if t == s] for s in pool}  # these require s
    weight = {s: len(needed_by.get(s, [])) for s in pool}

    def best(slugs: list[str]) -> str | None:
        options = [s for s in slugs if s in untested]
        if not options:
            return None
        return sorted(options, key=lambda s: (-weight.get(s, 0), pool[s].name.lower()))[0]

    if last is not None:
        slug, placement = last
        if placement == "demonstrated":
            up = best(needed_by.get(slug, []))
            if up:
                return up
        else:
            down = best(needs.get(slug, []))
            if down:
                return down
    # the frontier: untested concepts whose prerequisites are placed demonstrated or untested
    frontier = [
        s for s in untested if all(placements.get(t, "demonstrated") != "unknown" for t in needs[s])
    ]
    return best(frontier) or best(untested)


def root_gaps(paths: Paths, placements: dict[str, str]) -> list[str]:
    """Failed concepts none of whose failed prerequisites were found: the deepest failures."""
    failed = {s for s, p in placements.items() if p == "unknown"}
    edges = _requires(paths)
    return sorted(s for s in failed if not any(f == s and t in failed for f, t in edges))


def _front(path: Path) -> dict:
    try:
        return records.split_frontmatter(path.read_text(encoding="utf-8"))[0] or {}
    except (OSError, records.RecordError, ValueError):
        return {}


def write_assessment(
    paths: Paths,
    subject: str,
    style: str,
    started: datetime,
    tested: list[dict],
    misconceptions: list[str],
) -> Path:
    """`assessments/{date}-{subject}.md`: frontmatter per schema, the report as the body."""
    now = datetime.now(UTC).replace(microsecond=0)
    placements = {t["slug"]: t["placement"] for t in tested}
    index = records.concept_index(records.list_concepts(paths))
    folder = paths.root / "assessments"
    folder.mkdir(exist_ok=True)
    previous = sorted(
        (f for f in folder.glob(f"*-{subject}*.md") if _front(f).get("style") == style),
        reverse=True,
    )
    path = folder / f"{now.date().isoformat()}-{subject}.md"
    n = 1
    while path.exists():
        n += 1
        path = folder / f"{now.date().isoformat()}-{subject}-{n}.md"
    front: dict = {
        "topic": subject,
        "style": style,
        "date": now.date().isoformat(),
        "minutes": round((now - started).total_seconds() / 60, 1),
        "placements": [
            {
                "slug": t["slug"],
                "placement": t["placement"],
                **({"evidence": t["attempt_id"]} if t.get("attempt_id") else {}),
                **({"note": t["note"]} if t.get("note") else {}),
            }
            for t in tested
        ],
        "root_gaps": root_gaps(paths, placements),
        "misconceptions": sorted(set(misconceptions)),
    }
    if previous:
        front["previous"] = previous[0].relative_to(paths.root).as_posix()

    def names(kind: str) -> str:
        rows = [index[s].name if s in index else s for s, p in placements.items() if p == kind]
        return ", ".join(rows) or "none"

    body = [
        f"# Assessment: {subject} ({style.replace('_', ' ')})",
        "",
        f"**Demonstrated.** {names('demonstrated')}.",
        "",
        f"**Shaky.** {names('shaky')}.",
        "",
        f"**Not known yet.** {names('unknown')}.",
        "",
        "**Root gaps** (the deepest failures; start here): "
        + (", ".join(index[s].name if s in index else s for s in front["root_gaps"]) or "none")
        + ".",
    ]
    if misconceptions:
        body += ["", "**Misconceptions seen:** " + ", ".join(sorted(set(misconceptions))) + "."]
    if previous:
        body += ["", f"Change since {previous[0].stem}: compare with the previous report."]
    text = "---\n" + yaml.safe_dump(front, sort_keys=False, allow_unicode=True) + "---\n\n"
    path.write_text(text + "\n".join(body) + "\n", encoding="utf-8")
    return path


# --- Challenge ------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Flavor:
    key: str
    label: str
    mode: str  # the attempt's mode
    prefix: str  # criteria id prefix
    intake: str  # what the user gives
    protocol: str  # the coach file section the tutor maps by
    mapping: str  # what the private mapping must contain
    opening: str  # the first question when the model gives none
    probes: int


FLAVORS: dict[str, Flavor] = {
    "defend": Flavor(
        "defend",
        "Defend your work",
        "defend",
        "d",
        "Paste your code, solution or design, or name a topic to critique a design with planted "
        "weaknesses.",
        "defend-compare.md#Defend: probing the user's own work",
        "the decisions in the work worth defending (data structure and algorithm choice, "
        "complexity, edge cases, rejected alternatives; for designs: scaling limits, "
        "bottlenecks, failure modes, consistency, trade-offs) as criteria d1..; when only a "
        "topic is given, write a short design with two or three planted weaknesses in "
        '"show_user", record them in private.planted, and make finding and explaining them the '
        "criteria",
        "Walk me through it: what did you decide, and why?",
        4,
    ),
    "compare": Flavor(
        "compare",
        "Compare a set",
        "compare",
        "c",
        "Upload two or more files, or paste several pieces separated by a line with ---.",
        "defend-compare.md#Compare: patterns across a set of files",
        "what the files share, how they vary, the outliers and the named patterns, privately; "
        "criteria c1.. are the usual points for the set plus 'found the real commonalities' and "
        "'found the meaningful differences'",
        "What do these share, how do they differ, and what pattern do you see?",
        3,
    ),
    "diagnose": Flavor(
        "diagnose",
        "Diagnose a problem",
        "diagnose",
        "d",
        "Describe a problem (a symptom, a log, a failing step), or name a topic for a made-up "
        "case.",
        "diagnose-decide.md#Diagnose: applied problem solving",
        "the true cause (private.answer), the evidence each plausible check would reveal "
        "(private.evidence, one line per check), and criteria d1..d5 in the protocol's slots "
        "adapted to this case",
        "Restate the problem: what is observed, what is expected, what do you know for sure? "
        "Then give at least two hypotheses.",
        4,
    ),
    "decide": Flavor(
        "decide",
        "Decide between approaches",
        "decide",
        "e",
        "State the choice and its constraints (e.g. mutex or lock-free queue for this ISR).",
        "diagnose-decide.md#Decide: engineering judgment",
        "criteria e1..e4 in the protocol's slots adapted to this choice, and the reference call a "
        "known design made (private.answer)",
        "State the constraints and what you are optimising, then the options and what each "
        "gives up.",
        3,
    ),
    "handson": Flavor(
        "handson",
        "Explain command output",
        "handson",
        "h",
        "Paste a command and its output (from your PC or a board).",
        "",
        "what a correct reading of the output must contain, as criteria h1.. (what it shows, "
        "what caused it, what to check next)",
        "What does this output show, what caused it, and what would you check next?",
        3,
    ),
}


class ChallengeError(Exception):
    pass


def split_material(text: str) -> list[str]:
    """Pasted pieces for Compare are separated by a line holding only ---."""
    parts = [p.strip() for p in re.split(r"(?m)^\s*-{3,}\s*$", text or "")]
    return [p for p in parts if p]


def relevant_concepts(paths: Paths, text: str, limit: int = 25) -> list[dict]:
    """Confirmed concepts whose names share the most words with the material: the graph the
    tutor may map decisions onto, kept short so a local model's prompt stays small."""
    words = {w for w in re.findall(r"[a-z0-9]{3,}", (text or "").lower())}
    scored = []
    for c in records.list_concepts(paths):
        if not c.confirmed or c.problem:
            continue
        name_words = set(re.findall(r"[a-z0-9]{3,}", f"{c.name} {c.slug}".lower()))
        overlap = len(words & name_words)
        if overlap:
            scored.append((overlap, c))
    scored.sort(key=lambda x: (-x[0], x[1].name.lower()))
    return [{"slug": c.slug, "name": c.name} for _, c in scored[:limit]]


def clean_criteria(raw: list, prefix: str, known_slugs: set[str]) -> list[dict]:
    """The tutor's criteria in the attempt schema's shape, or ChallengeError."""
    out: list[dict] = []
    used: set[str] = set()
    for i, c in enumerate(raw or [], 1):
        if not isinstance(c, dict) or not str(c.get("text") or "").strip():
            continue
        cid = str(c.get("id") or "").lower()
        if not re.fullmatch(r"[a-z]+[0-9]+", cid) or cid in used:
            cid = f"{prefix}{i}"
            while cid in used:
                cid += "0"
        used.add(cid)
        axes = {
            k: float(v)
            for k, v in (c.get("axes") or {}).items()
            if k in AXES and isinstance(v, int | float) and v > 0
        } or {"accuracy": 1.0}
        item: dict = {
            "id": cid,
            "text": " ".join(str(c["text"]).split()),
            "axes": axes,
            "must_not": bool(c.get("must_not")),
        }
        if not item["must_not"] and c.get("slot") in SLOTS:
            item["slot"] = c["slot"]
        concept = str(c.get("concept") or "")
        if concept in known_slugs:
            item["concept"] = concept
        out.append(item)
    musts = [c for c in out if c["must_not"]][:2]
    points = [c for c in out if not c["must_not"]][:6]
    if len(points) < 2:
        raise ChallengeError(
            "the tutor could not turn this into at least two gradable points; add more detail "
            "or use a stronger tutor model (Settings > Models)"
        )
    return points + musts


def save_material(paths: Paths, attempt_id: str, pieces: list[tuple[str, bytes]]) -> list[str]:
    """Keep what the user gave in material/{attempt id}/, so the record can show it later."""
    if not pieces:
        return []
    folder = paths.root / "material" / attempt_id
    folder.mkdir(parents=True, exist_ok=True)
    out = []
    for name, data in pieces:
        safe = "".join(ch if ch.isalnum() or ch in "-_." else "-" for ch in Path(name).name)
        target = folder / (safe or "material.txt")
        target.write_bytes(data)
        out.append(target.relative_to(paths.root).as_posix())
    return out


def write_comparison(
    paths: Paths, name: str, files: list[str], mapping: dict, attempt: str
) -> Path:
    """`comparisons/{date}-{name}.md` for a Compare challenge."""
    now = datetime.now(UTC).date().isoformat()
    slug = records.slugify(name) or "set"
    folder = paths.root / "comparisons"
    folder.mkdir(exist_ok=True)
    path = folder / f"{now}-{slug}.md"
    n = 1
    while path.exists():
        n += 1
        path = folder / f"{now}-{slug}-{n}.md"
    private = mapping.get("private") or {}
    patterns = []
    for p in private.get("patterns") or []:
        if isinstance(p, dict) and p.get("name"):
            patterns.append({"name": str(p["name"])})
        elif isinstance(p, str) and p.strip():
            patterns.append({"name": p.strip()})
    front = {
        "name": name,
        "date": now,
        "variant": "assessed",
        "files": [{"path": f} for f in files],
        "patterns": patterns or [{"name": "(none named)"}],
        "outliers": [
            {"path": str(o.get("path")), "why": str(o.get("why"))}
            for o in private.get("outliers") or []
            if isinstance(o, dict) and o.get("path") and o.get("why")
        ],
        "attempt": attempt,
    }
    lines = [f"# {name}", ""]
    for key, title in (("commonalities", "Shared"), ("differences", "How they differ")):
        items = [str(x) for x in private.get(key) or [] if str(x).strip()]
        if items:
            lines += [f"## {title}", ""] + [f"- {x}" for x in items] + [""]
    text = "---\n" + yaml.safe_dump(front, sort_keys=False, allow_unicode=True) + "---\n\n"
    path.write_text(text + "\n".join(lines) + "\n", encoding="utf-8")
    return path
