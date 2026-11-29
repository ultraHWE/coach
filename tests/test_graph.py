"""coach graph check: cycles, dangling targets, missing and unconfirmed links, orphans, criteria."""

from __future__ import annotations

import json
import os
import subprocess
import sys

from conftest import valid_concept_md

from coachkit.graph import _find_cycles, graph_check, summary_lines


def concept(workspace, slug: str, name: str, confirmed: bool = True, **links: list[str]):
    text = (
        valid_concept_md()
        .replace("slug: tls-handshake", f"slug: {slug}")
        .replace("name: TLS handshake", f"name: {name}")
        .replace('requires: ["[[Public key cryptography]]"]', "requires: []")
        .replace("confirmed: true", f"confirmed: {'true' if confirmed else 'false'}")
    )
    for typ, targets in links.items():
        wl = ", ".join(f'"[[{t}]]"' for t in targets)
        text = (
            text.replace(f"{typ}: []", f"{typ}: [{wl}]")
            if f"{typ}: []" in text
            else text.replace("criteria_version: 1", f"{typ}: [{wl}]\ncriteria_version: 1")
        )
    (workspace.concepts / f"{slug}.md").write_text(text, encoding="utf-8")


def links_yaml(workspace, *rows: tuple[str, str, str, bool]):
    lines = ["links:"]
    for src, typ, dst, ok in rows:
        lines.append(
            f"  - {{from: {src}, to: {dst}, type: {typ}, justification: 'because', confirmed: {'true' if ok else 'false'}}}"
        )
    workspace.links.write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_empty_workspace_is_ok(workspace):
    report = graph_check(workspace)
    assert report.ok and report.concepts == 0
    assert summary_lines(report)[-1] == "graph ok"


def test_clean_graph_reports_nothing(workspace):
    concept(workspace, "a", "A", requires=["B"])
    concept(workspace, "b", "B")
    links_yaml(workspace, ("a", "requires", "b", True))
    report = graph_check(workspace)
    assert report.ok
    assert not (report.cycles or report.dangling or report.missing_links or report.orphans)
    assert report.unconfirmed_in_use == [] and report.no_criteria == []


def test_requires_cycle_is_found_and_fails(workspace):
    concept(workspace, "a", "A", requires=["B"])
    concept(workspace, "b", "B", requires=["C"])
    concept(workspace, "c", "C", requires=["A"])
    links_yaml(
        workspace,
        ("a", "requires", "b", True),
        ("b", "requires", "c", True),
        ("c", "requires", "a", True),
    )
    report = graph_check(workspace)
    assert report.cycles == [["a", "b", "c"]]
    assert not report.ok
    assert any(line.startswith("CYCLE") for line in summary_lines(report))


def test_unconfirmed_requires_does_not_make_a_cycle(workspace):
    concept(workspace, "a", "A", requires=["B"])
    concept(workspace, "b", "B", confirmed=False, requires=["A"])
    links_yaml(workspace, ("a", "requires", "b", True), ("b", "requires", "a", False))
    report = graph_check(workspace)
    assert report.ok and report.cycles == []
    assert report.unconfirmed == ["b"]


def test_dangling_missing_and_unconfirmed_in_use(workspace):
    concept(workspace, "a", "A", requires=["Nowhere"], neighbour=["B"])
    concept(workspace, "b", "B")
    links_yaml(workspace, ("a", "neighbour", "ghost", False), ("a", "causes", "b", False))
    report = graph_check(workspace)
    assert {d["missing"] for d in report.dangling} == {"Nowhere", "ghost"}
    assert report.missing_links == [{"from": "a", "to": "b", "type": "neighbour"}]
    assert {(u["from"], u["type"], u["to"]) for u in report.unconfirmed_in_use} == {
        ("a", "neighbour", "ghost"),
        ("a", "causes", "b"),
    }


def test_orphans_and_no_criteria(workspace):
    concept(workspace, "a", "A", requires=["B"])
    concept(workspace, "b", "B")
    concept(workspace, "lonely", "Lonely")
    links_yaml(workspace, ("a", "requires", "b", True))
    text = (workspace.concepts / "lonely.md").read_text(encoding="utf-8")
    head, _, tail = text.partition("criteria:\n")
    body = tail.split("sample_prompts:", 1)[1] if "sample_prompts:" in tail else "\n---\n"
    (workspace.concepts / "lonely.md").write_text(
        head + "criteria: []\nsample_prompts:" + body, encoding="utf-8"
    )
    report = graph_check(workspace)
    assert report.orphans == ["lonely"]
    assert report.no_criteria == ["lonely"]


def test_cli_writes_report_and_exit_code(workspace):
    concept(workspace, "a", "A", requires=["B"])
    concept(workspace, "b", "B", requires=["A"])
    links_yaml(workspace, ("a", "requires", "b", True), ("b", "requires", "a", True))
    env = {**os.environ, "COACH_WORKSPACE": str(workspace.root)}
    r = subprocess.run(
        [sys.executable, "-m", "coachkit.cli", "graph", "check"],
        capture_output=True,
        text=True,
        env=env,
        cwd=workspace.root,
        check=False,
    )
    assert r.returncode == 1 and "CYCLE" in r.stdout
    data = json.loads((workspace.inbox / "graph-check.json").read_text(encoding="utf-8"))
    assert data["ok"] is False and data["cycles"] == [["a", "b"]]


def test_find_cycles_reports_each_once():
    assert _find_cycles({"a": {"b"}, "b": {"a"}, "c": {"a"}}) == [["a", "b"]]
    assert _find_cycles({"x": {"y"}, "y": set()}) == []


def test_analogy_targets_need_no_concept_file(workspace):
    concept(workspace, "a", "A", requires=["B"])
    concept(workspace, "b", "B")
    text = (workspace.concepts / "a.md").read_text(encoding="utf-8")
    analogy = "analogy:" + chr(10) + "  - target: '[[Nested envelopes]]'" + chr(10)
    analogy += "    breaks_where: 'relays open them'" + chr(10) + "criteria_version: 1"
    text = text.replace("criteria_version: 1", analogy)
    (workspace.concepts / "a.md").write_text(text, encoding="utf-8")
    links_yaml(workspace, ("a", "requires", "b", True))
    report = graph_check(workspace)
    assert report.dangling == [] and report.ok
