"""Full-text search and backlinks over the workspace, from the files, on request.

The workspace is a few hundred Markdown and JSON files, so the index is built per query: no
database, nothing to keep in sync. Results carry the matching line in context.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from . import records
from .paths import Paths
from .records import WIKILINK, Concept

REPORT_KINDS = (
    ("assessments", records.list_assessments),
    ("changes", records.list_graph_reviews),
    ("comparisons", records.list_comparisons),
)


@dataclass
class Hit:
    kind: str  # concept | attempt | session | report | misconception
    title: str
    href: str
    snippet: str
    score: float
    where: str = ""


def _snippet(text: str, terms: list[str], width: int = 160) -> str:
    low = text.lower()
    pos = min((low.find(t) for t in terms if low.find(t) >= 0), default=-1)
    if pos < 0:
        return text[:width].strip()
    start = max(0, pos - width // 3)
    end = min(len(text), start + width)
    piece = text[start:end].replace("\n", " ").strip()
    return ("…" if start > 0 else "") + piece + ("…" if end < len(text) else "")


def _score(text: str, terms: list[str], title: str = "") -> float:
    low, tl = text.lower(), title.lower()
    if not all(t in low or t in tl for t in terms):
        return 0.0
    score = 0.0
    for t in terms:
        score += low.count(t) * 1.0 + (5.0 if t in tl else 0.0)
    return score


def _attempt_text(a: records.Attempt) -> str:
    turns = " ".join(t.get("text", "") for t in a.data.get("transcript") or [])
    fb = a.data.get("feedback") or {}
    prompt_text = (a.data.get("prompt") or {}).get("text", "")
    return f"{prompt_text}\n{turns}\n{' '.join(fb.get('top') or [])}"


def search(paths: Paths, query: str, limit: int = 40) -> list[Hit]:
    terms = [t for t in re.split(r"\s+", query.strip().lower()) if t]
    if not terms:
        return []
    hits: list[Hit] = []
    for c in records.list_concepts(paths):
        crit = " ".join(str(x.get("text", "")) for x in c.criteria)
        prompts = " ".join(str(sp.get("text", "")) for sp in c.front.get("sample_prompts") or [])
        tags = " ".join(c.tags)
        text = f"{c.name}\n{c.body}\n{crit}\n{prompts}\n{' '.join(c.subjects)} {tags}"
        s = _score(text, terms, c.name)
        if s:
            where = ", ".join(c.subjects)
            hits.append(
                Hit("concept", c.name, f"/concepts/{c.slug}", _snippet(text, terms), s, where)
            )
    for a in records.list_attempts(paths):
        text = _attempt_text(a)
        s = _score(text, terms)
        if s:
            title = f"{a.slug} · {a.timestamp[:10]}"
            hits.append(
                Hit(
                    "attempt", title, f"/attempts/{a.id}", _snippet(text, terms), s * 0.8, a.outcome
                )
            )
    for sess in records.list_sessions(paths):
        text = f"{sess.body}\n{sess.front.get('next', '')}"
        s = _score(text, terms)
        if s:
            href = f"/sessions/{sess.name}"
            hits.append(
                Hit("session", f"Session {sess.date}", href, _snippet(text, terms), s * 0.6)
            )
    for kind, lister in REPORT_KINDS:
        for r in lister(paths):
            s = _score(r.body, terms, r.name)
            if s:
                href = f"/reports/{kind}/{r.name}"
                hits.append(Hit("report", r.name, href, _snippet(r.body, terms), s * 0.5, kind))
    for m in records.load_misconceptions(paths):
        text = str(m.get("statement", ""))
        s = _score(text, terms)
        if s:
            hits.append(
                Hit(
                    "misconception",
                    text,
                    "/misconceptions",
                    text,
                    s * 0.9,
                    str(m.get("concept", "")),
                )
            )
    hits.sort(key=lambda h: (-h.score, h.title))
    return hits[:limit]


# --- backlinks: every place a concept is mentioned -----------------------------------------------


@dataclass
class Backlinks:
    typed: list[dict] = field(default_factory=list)  # links.yaml, both directions
    bodies: list[dict] = field(default_factory=list)  # [[wikilinks]] in other concepts' bodies
    attempts: list[dict] = field(default_factory=list)  # transcript, prompt or feedback mentions
    sessions: list[dict] = field(default_factory=list)
    reports: list[dict] = field(default_factory=list)


def backlinks(paths: Paths, concept: Concept, concepts: list[Concept] | None = None) -> Backlinks:
    concepts = concepts or records.list_concepts(paths)
    out = Backlinks()
    names = {concept.name.lower(), concept.slug, concept.slug.replace("-", " ")}
    needle = [concept.name.lower()]
    for lk in records.load_links(paths):
        if lk.get("to") == concept.slug or lk.get("from") == concept.slug:
            out.typed.append(lk)
    for other in concepts:
        if other.slug == concept.slug:
            continue
        targets = {records.slugify(m.group(1)) for m in WIKILINK.finditer(other.body)}
        if concept.slug in targets or records.slugify(concept.name) in targets:
            out.bodies.append({"slug": other.slug, "name": other.name})
    for a in records.list_attempts(paths):
        if a.slug == concept.slug:
            continue
        text = _attempt_text(a)
        if any(n in text.lower() for n in names):
            out.attempts.append(
                {
                    "id": a.id,
                    "slug": a.slug,
                    "when": a.timestamp[:10],
                    "outcome": a.outcome,
                    "snippet": _snippet(text, needle),
                }
            )
    for sess in records.list_sessions(paths):
        text = sess.body + " " + str(sess.front)
        if any(n in text.lower() for n in names):
            out.sessions.append(
                {"name": sess.name, "date": sess.date, "snippet": _snippet(sess.body, needle)}
            )
    for kind, lister in REPORT_KINDS:
        for r in lister(paths):
            text = r.body + " " + str(r.front)
            if any(n in text.lower() for n in names):
                out.reports.append(
                    {"kind": kind, "name": r.name, "snippet": _snippet(r.body, needle)}
                )
    return out
