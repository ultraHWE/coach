"""`coach graph check`: the health of the concept graph, from the files alone.

Reports, in this order of seriousness:
  cycles          in the confirmed `requires` graph (a cycle breaks the prerequisite gate) -> exit 1
  dangling        links whose target has no concept file (analogy targets are free text, exempt)
  missing_links   frontmatter links in confirmed concepts with no entry in links.yaml
  unconfirmed_in_use  unconfirmed links in links.yaml whose `from` concept is confirmed
                  (they would be used for gating if nobody noticed)
  orphans         confirmed concepts with no confirmed link in either direction
  no_criteria     concepts without grading criteria
  unconfirmed     concepts still waiting for approval (information)
Writes inbox/graph-check.json so the app and the session can show it.
"""

from __future__ import annotations

import json
from collections import defaultdict
from dataclasses import asdict, dataclass, field

from . import records
from .paths import Paths
from .records import LINK_TYPES, Concept


@dataclass
class GraphReport:
    concepts: int = 0
    confirmed: int = 0
    links: int = 0
    cycles: list[list[str]] = field(default_factory=list)
    dangling: list[dict] = field(default_factory=list)
    missing_links: list[dict] = field(default_factory=list)
    unconfirmed_in_use: list[dict] = field(default_factory=list)
    orphans: list[str] = field(default_factory=list)
    no_criteria: list[str] = field(default_factory=list)
    unconfirmed: list[str] = field(default_factory=list)
    unreadable: list[dict] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.cycles

    def to_dict(self) -> dict:
        d = asdict(self)
        d["ok"] = self.ok
        return d


def _resolve(index: dict[str, Concept], target: str) -> Concept | None:
    return index.get(target) or index.get(records.slugify(target))


def _find_cycles(edges: dict[str, set[str]]) -> list[list[str]]:
    """Every elementary cycle found by depth-first search, each once, from its smallest node."""
    cycles: list[list[str]] = []
    seen_cycles: set[tuple[str, ...]] = set()
    state: dict[str, int] = {}  # 1 = on the current path, 2 = done
    path: list[str] = []

    def visit(node: str) -> None:
        state[node] = 1
        path.append(node)
        for nxt in sorted(edges.get(node, ())):
            s = state.get(nxt)
            if s is None:
                visit(nxt)
            elif s == 1:
                cycle = path[path.index(nxt) :]
                start = cycle.index(min(cycle))
                key = tuple(cycle[start:] + cycle[:start])
                if key not in seen_cycles:
                    seen_cycles.add(key)
                    cycles.append(list(key))
        path.pop()
        state[node] = 2

    for node in sorted(edges):
        if node not in state:
            visit(node)
    return cycles


def graph_check(paths: Paths) -> GraphReport:
    concepts = records.list_concepts(paths)
    index = records.concept_index(concepts)
    links = records.load_links(paths)
    report = GraphReport(concepts=len(concepts), links=len(links))
    report.unreadable = [{"slug": c.slug, "problem": c.problem} for c in concepts if c.problem]
    report.unconfirmed = [c.slug for c in concepts if not c.confirmed and not c.problem]
    report.confirmed = sum(1 for c in concepts if c.confirmed)
    report.no_criteria = [c.slug for c in concepts if not c.problem and not c.criteria]

    requires: dict[str, set[str]] = defaultdict(set)
    touched: set[str] = set()  # concepts with at least one confirmed link
    yaml_pairs: set[tuple[str, str, str]] = set()

    for i, link in enumerate(links):
        src, dst, typ = str(link.get("from")), str(link.get("to")), str(link.get("type"))
        yaml_pairs.add((src, typ, dst))
        for end in (src, dst):
            if end not in index:
                report.dangling.append(
                    {"where": f"links.yaml[{i}]", "from": src, "to": dst, "missing": end}
                )
        if link.get("confirmed"):
            touched.update((src, dst))
            if typ == "requires":
                requires[src].add(dst)
        elif src in index and index[src].confirmed:
            report.unconfirmed_in_use.append({"from": src, "to": dst, "type": typ})

    for c in concepts:
        if c.problem:
            continue
        for typ in LINK_TYPES:
            for target in c.links(typ):
                hit = _resolve(index, target)
                if hit is None and typ == "analogy":
                    continue  # an analogy target is free text with a breaking point, not a node
                if hit is None:
                    report.dangling.append(
                        {
                            "where": f"concepts/{c.slug}.md",
                            "from": c.slug,
                            "type": typ,
                            "missing": target,
                        }
                    )
                    continue
                if c.confirmed:
                    if (c.slug, typ, hit.slug) not in yaml_pairs:
                        report.missing_links.append({"from": c.slug, "to": hit.slug, "type": typ})
                    touched.update((c.slug, hit.slug))
                    if typ == "requires":
                        requires[c.slug].add(hit.slug)

    report.cycles = _find_cycles(requires)
    report.orphans = [c.slug for c in concepts if c.confirmed and c.slug not in touched]
    return report


def write_report(paths: Paths, report: GraphReport) -> None:
    paths.inbox.mkdir(parents=True, exist_ok=True)
    (paths.inbox / "graph-check.json").write_text(
        json.dumps(report.to_dict(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def summary_lines(report: GraphReport) -> list[str]:
    lines = [
        f"{report.concepts} concepts ({report.confirmed} confirmed, "
        f"{len(report.unconfirmed)} proposed), "
        f"{report.links} links in links.yaml"
    ]
    for cycle in report.cycles:
        lines.append(f"CYCLE in requires: {' -> '.join(cycle + [cycle[0]])}")
    for d in report.dangling:
        lines.append(
            f"dangling: {d['where']} points at '{d['missing']}', which has no concept file"
        )
    for m in report.missing_links:
        lines.append(
            f"missing from links.yaml: {m['from']} {m['type']} {m['to']} (in the concept file only)"
        )
    for u in report.unconfirmed_in_use:
        lines.append(
            f"unconfirmed link in use: {u['from']} {u['type']} {u['to']} (approve or remove it)"
        )
    if report.orphans:
        lines.append(f"orphans (no confirmed link): {', '.join(report.orphans)}")
    if report.no_criteria:
        lines.append(f"no criteria: {', '.join(report.no_criteria)}")
    for u in report.unreadable:
        lines.append(f"unreadable: concepts/{u['slug']}.md ({u['problem']})")
    if len(lines) == 1:
        lines.append("graph ok")
    return lines
