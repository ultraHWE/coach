"""Source excerpts for grounding: for each criterion, the passage of its cached source that best
matches it, so the tutor explains and probes from the same text the criterion was drawn from.

Deterministic: the passage is the paragraph sharing the most content words with the criterion
(a criterion can also carry its own `excerpt`, written by the researcher, which wins). Nothing
here calls a model.
"""

from __future__ import annotations

import re
from pathlib import Path

from . import records
from .paths import Paths
from .records import Concept

_WORD = re.compile(r"[a-z0-9]{4,}")
_STOP = set(
    "that this with from into than then them they their there these those which what when "
    "where while about after before through without within between explains states gives "
    "names says each other also only does more most such some very".split()
)


def _words(text: str) -> set[str]:
    return {w for w in _WORD.findall((text or "").lower()) if w not in _STOP}


def _paragraphs(path: Path) -> list[str]:
    def build(p: Path) -> list[str]:
        try:
            text = p.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return []
        if text.startswith("---"):
            try:
                text = records.split_frontmatter(text)[1]
            except (records.RecordError, ValueError):
                pass
        paras = [" ".join(p.split()) for p in re.split(r"\n\s*\n", text)]
        return [p for p in paras if len(p) > 60]

    return records.cached(path, build)


def best_passage(paths: Paths, source: str, text: str, max_chars: int = 400) -> str | None:
    file = paths.root / source
    if not source or not file.is_file():
        return None
    want = _words(text)
    if not want:
        return None
    scored = [(len(want & _words(p)), p) for p in _paragraphs(file)]
    scored = [s for s in scored if s[0] >= 2]
    if not scored:
        return None
    passage = max(scored, key=lambda s: s[0])[1]
    return passage if len(passage) <= max_chars else passage[: max_chars - 1] + "…"


def for_concept(paths: Paths, concept: Concept, budget: int = 1600) -> list[dict]:
    """[{"criterion": id, "source": path, "excerpt": text}] within a character budget."""
    out, used = [], 0
    per = max(200, budget // max(1, len(concept.criteria)))
    for c in concept.criteria:
        if c.get("must_not"):
            continue
        text = c.get("excerpt") or best_passage(paths, str(c.get("source") or ""), c["text"], per)
        if not text:
            continue
        if used + len(text) > budget:
            break
        out.append({"criterion": c.get("id"), "source": c.get("source"), "excerpt": text})
        used += len(text)
    return out
