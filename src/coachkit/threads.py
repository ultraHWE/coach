"""Threads: a curated route through the graph that answers one understander's question across
subjects. Rows are stages, columns group subjects, cells hold concepts. The agent proposes
(`inbox/threads/{slug}.md`), the user approves (`threads/{slug}.md`), the app shows the grid
with the links that exist among its concepts, the comfort per concept, and the gaps: adjacent
stages in one column with no link between them, and empty cells.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from . import records
from .comfort import comfort_map
from .paths import Paths
from .records import Concept, MarkdownRecord


@dataclass
class Thread:
    record: MarkdownRecord
    proposed: bool = False

    @property
    def slug(self) -> str:
        return str(self.record.front.get("slug") or self.record.name)

    @property
    def name(self) -> str:
        return str(self.record.front.get("name") or self.slug)

    @property
    def question(self) -> str:
        return str(self.record.front.get("question") or "")

    @property
    def confirmed(self) -> bool:
        return bool(self.record.front.get("confirmed"))

    @property
    def columns(self) -> list[dict]:
        return [c for c in self.record.front.get("columns") or [] if isinstance(c, dict)]

    @property
    def stages(self) -> list[dict]:
        return [s for s in self.record.front.get("stages") or [] if isinstance(s, dict)]

    @property
    def cells(self) -> list[dict]:
        return [c for c in self.record.front.get("cells") or [] if isinstance(c, dict)]

    @property
    def principles(self) -> list[str]:
        return [str(p) for p in self.record.front.get("principles") or []]

    @property
    def problem(self) -> str | None:
        return self.record.problem

    @property
    def path(self) -> Path:
        return self.record.path


def list_threads(paths: Paths, include_proposed: bool = True) -> list[Thread]:
    out = [Thread(r) for r in records.list_markdown(paths, paths.threads, require_frontmatter=True)]
    if include_proposed:
        out += [
            Thread(r, proposed=True)
            for r in records.list_markdown(paths, paths.inbox / "threads", require_frontmatter=True)
        ]
    out.sort(key=lambda t: (t.proposed, t.name.lower()))
    return out


def find_thread(paths: Paths, slug: str) -> Thread | None:
    return next((t for t in list_threads(paths) if t.slug == slug), None)


def _strip(link: str) -> str:
    s = str(link).strip()
    if s.startswith("[[") and s.endswith("]]"):
        s = s[2:-2]
    return s.split("|", 1)[0].strip()


def resolve(name: str, index: dict[str, Concept], by_name: dict[str, Concept]) -> Concept | None:
    target = _strip(name)
    return by_name.get(target) or index.get(target) or index.get(records.slugify(target))


@dataclass
class ThreadView:
    thread: Thread
    stages: list[dict]
    columns: list[dict]
    grid: dict[str, dict[str, list[dict]]]  # stage id -> column id -> cells
    members: list[str] = field(default_factory=list)
    links: dict[str, list[dict]] = field(default_factory=dict)  # type -> links among members
    principles: list[dict] = field(default_factory=list)
    gaps: list[str] = field(default_factory=list)
    unresolved: list[str] = field(default_factory=list)
    coverage: dict = field(default_factory=dict)


def build_view(paths: Paths, thread: Thread, concepts: list[Concept] | None = None) -> ThreadView:
    concepts = concepts if concepts is not None else records.list_concepts(paths)
    index = records.concept_index(concepts)
    by_name = {c.name: c for c in concepts}
    comfort = comfort_map(paths)
    stages, columns = thread.stages, thread.columns
    grid: dict[str, dict[str, list[dict]]] = {
        str(s["id"]): {str(c["id"]): [] for c in columns} for s in stages
    }
    members: list[str] = []
    unresolved: list[str] = []
    for cell in thread.cells:
        stage, column = str(cell.get("stage")), str(cell.get("column"))
        if stage not in grid or column not in grid[stage]:
            unresolved.append(f"cell {stage}/{column} names an unknown stage or column")
            continue
        for link in cell.get("concepts") or []:
            c = resolve(str(link), index, by_name)
            if c is None:
                unresolved.append(f"{_strip(str(link))} ({stage}/{column}) is not a concept file")
                continue
            if c.slug not in members:
                members.append(c.slug)
            info = comfort.get(c.slug) or {"value": None, "band": "none", "attempts": 0}
            grid[stage][column].append(
                {
                    "slug": c.slug,
                    "name": c.name,
                    "kind": c.kind,
                    "state": c.state,
                    "subjects": c.subjects,
                    "definition": c.definition,
                    "comfort": info["value"],
                    "band": info["band"],
                    "attempts": info.get("attempts", 0),
                }
            )
    member_set = set(members)
    links: dict[str, list[dict]] = {}
    for lk in records.load_links(paths):
        if lk.get("confirmed") and lk.get("from") in member_set and lk.get("to") in member_set:
            links.setdefault(str(lk.get("type")), []).append(lk)
    joined: set[tuple[str, str]] = set()
    for rows in links.values():
        for lk in rows:
            joined.add((str(lk["from"]), str(lk["to"])))
            joined.add((str(lk["to"]), str(lk["from"])))
    principles = []
    for p in thread.principles:
        c = resolve(p, index, by_name)
        if c is None:
            unresolved.append(f"{_strip(p)} (principle) is not a concept file")
            continue
        info = comfort.get(c.slug) or {"value": None, "band": "none"}
        spokes = [
            lk
            for lk in records.load_links(paths)
            if lk.get("confirmed")
            and lk.get("type") == "same_principle"
            and (lk.get("to") == c.slug or lk.get("principle") == c.slug)
            and lk.get("from") in member_set
        ]
        principles.append(
            {
                "slug": c.slug,
                "name": c.name,
                "band": info["band"],
                "instances": sorted({str(lk["from"]) for lk in spokes}),
            }
        )
    gaps: list[str] = []
    stage_ids = [str(s["id"]) for s in stages]
    stage_name = {str(s["id"]): str(s["name"]) for s in stages}
    for col in columns:
        cid = str(col["id"])
        for a, b in zip(stage_ids, stage_ids[1:], strict=False):
            cell_a, cell_b = grid[a][cid], grid[b][cid]
            if not cell_a or not cell_b:
                continue
            if not any((x["slug"], y["slug"]) in joined for x in cell_a for y in cell_b):
                gaps.append(
                    f"{col['name']}: nothing links '{stage_name[a]}' to '{stage_name[b]}' "
                    f"({cell_a[0]['name']} and {cell_b[0]['name']} are unconnected)"
                )
    empty = [
        f"{col['name']} has nothing for '{stage_name[sid]}'"
        for sid in stage_ids
        for col in columns
        if not grid[sid][str(col["id"])]
    ]
    filled = sum(1 for sid in stage_ids for col in columns if grid[sid][str(col["id"])])
    coverage = {
        "cells": len(stage_ids) * len(columns),
        "filled": filled,
        "concepts": len(members),
        "links": sum(len(v) for v in links.values()),
        "graded": sum(1 for m in members if (comfort.get(m) or {}).get("value") is not None),
    }
    return ThreadView(
        thread=thread,
        stages=stages,
        columns=columns,
        grid=grid,
        members=members,
        links=links,
        principles=principles,
        gaps=gaps + empty,
        unresolved=unresolved,
        coverage=coverage,
    )
