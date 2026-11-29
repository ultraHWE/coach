"""Phase 5: the app runs from the files alone; the local graph has a stable layout; a concept
page shows its last grade with quotes; the "deeper" request is the app's only write and shows
up where the next session reads it; the tiles and charts compute from the records."""

from __future__ import annotations

import json
from datetime import UTC
from pathlib import Path

from conftest import attempt_for, write_concept, write_json, write_links
from fastapi.testclient import TestClient

from coachkit import charts, progress, records, svggraph
from coachkit.app.lifetime import Lifetime
from coachkit.app.web import create_app

C = [{"id": "c1", "text": "key point one", "axes": {"accuracy": 1, "mechanism": 1}}]


def snapshot(root: Path) -> dict[str, float]:
    return {p.as_posix(): p.stat().st_mtime for p in root.rglob("*") if p.is_file()}


def small_graph(workspace):
    write_concept(workspace, "pkc", "Public key cryptography", C)
    write_concept(workspace, "tls", "TLS handshake", C, requires=["Public key cryptography"])
    write_concept(workspace, "ssh", "SSH handshake", C, neighbour=["TLS handshake"])
    write_concept(workspace, "https", "HTTPS", C, requires=["TLS handshake"])
    write_concept(workspace, "lonely", "Lonely concept", C)
    write_links(
        workspace,
        [("tls", "requires", "pkc"), ("ssh", "neighbour", "tls"), ("https", "requires", "tls")],
    )
    return workspace


def test_layout_is_hierarchical_and_identical_on_every_build(workspace):
    small_graph(workspace)
    index = {c.slug: c for c in records.list_concepts(workspace)}
    links = records.load_links(workspace)
    nodes, edges = svggraph.neighbourhood(index, links, "tls", hops=1)
    assert {c.slug for c in nodes} == {"tls", "pkc", "ssh", "https"} and len(edges) == 3
    pos = svggraph.layout(nodes, edges)
    assert (
        pos["pkc"]["y"] > pos["tls"]["y"] > pos["https"]["y"]
    )  # prerequisites below, dependents above
    first = svggraph.render(nodes, edges, "tls")
    second = svggraph.render(*svggraph.neighbourhood(index, links, "tls", hops=1), "tls")
    assert first == second
    assert (
        'href="/concepts/pkc"' in first and "<title>" in first and 'class="edge requires"' in first
    )
    nodes2, _ = svggraph.neighbourhood(index, links, "pkc", hops=2)
    assert {c.slug for c in nodes2} == {"pkc", "tls", "ssh", "https"}
    nodes3, edges3 = svggraph.neighbourhood(index, links, "tls", hops=1, types={"requires"})
    assert {c.slug for c in nodes3} == {"tls", "pkc", "https"} and all(
        e["type"] == "requires" for e in edges3
    )
    assert svggraph.default_center(index, links) == "tls"


def test_graph_page_renders_twice_the_same_and_writes_nothing(workspace):
    small_graph(workspace)
    client = TestClient(create_app(workspace, Lifetime()))
    before = snapshot(workspace.root)
    a = client.get("/graph").text
    b = client.get("/graph").text
    assert a == b and "<svg" in a and 'class="node state-unseen center"' in a
    assert snapshot(workspace.root) == before
    page = client.get("/graph?center=pkc&hops=2&types=requires,neighbour&proposed=1").text
    assert "SSH handshake" in page and 'name="center"' in page
    assert client.get("/graph?center=nope").status_code == 200  # falls back to the default centre
    assert "Lonely concept" in client.get("/graph").text  # orphans are listed


def test_concept_page_shows_last_grade_with_quotes(workspace):
    small_graph(workspace)
    a = attempt_for("tls", "key point one, said plainly", criteria_ids=["c1"])
    a["grading"] = {
        "criteria_version": 1,
        "rubric_version": 1,
        "marks": [{"id": "c1", "mark": "present", "quote": "key point one, said plainly"}],
        "samples": [],
        "low_confidence": False,
    }
    a["scores"] = {
        "accuracy": 3,
        "mechanism": 3,
        "structure": 3,
        "transfer": 3,
        "overall": 1.0,
        "outcome": "complete",
        "fsrs_rating": "easy",
    }
    write_json(workspace.attempts / "2026-10-12" / "09-00-00-tls.json", a)
    html = TestClient(create_app(workspace, Lifetime())).get("/concepts/tls").text
    assert "key point one, said plainly" in html and "mark-present" in html and "complete" in html


def test_deeper_request_records_itself_and_starts_a_research_job(workspace):
    small_graph(workspace)
    client = TestClient(create_app(workspace, Lifetime()))
    before = snapshot(workspace.root)
    reply = client.post("/concepts/tls/deeper", follow_redirects=False)
    assert reply.status_code == 303 and reply.headers["location"] == "/concepts/tls?requested=1"
    after = snapshot(workspace.root)
    changed = {k for k in set(before) | set(after) if before.get(k) != after.get(k)}
    jobs_dir = (workspace.inbox / "jobs").as_posix()
    assert (workspace.inbox / "requests.json").as_posix() in changed
    assert all(
        c.startswith(jobs_dir) for c in changed - {(workspace.inbox / "requests.json").as_posix()}
    )
    job = json.loads(next((workspace.inbox / "jobs").glob("*-open-layer.json")).read_text("utf-8"))
    assert job["kind"] == "open-layer" and job["arg"] == "tls"
    data = json.loads((workspace.inbox / "requests.json").read_text(encoding="utf-8"))
    assert data["requests"][0]["slug"] == "tls" and data["requests"][0]["kind"] == "deeper"
    client.post("/concepts/tls/deeper")  # again: no duplicate
    assert (
        len(json.loads((workspace.inbox / "requests.json").read_text(encoding="utf-8"))["requests"])
        == 1
    )
    page = client.get("/concepts/tls?requested=1").text
    assert "Started: a research job" in page and "Research jobs" in page
    assert "Already requested" in client.get("/concepts/tls").text
    assert "Open one layer deeper on <strong>tls</strong>" in client.get("/proposals").text
    jobs_page = client.get("/jobs").text
    assert "Open a concept one layer deeper" in jobs_page and "tls" in jobs_page
    assert 'class="node state-unseen center requested"' in client.get("/graph?center=tls").text
    assert client.post("/concepts/nope/deeper").status_code == 404


def test_tiles_and_charts_compute_from_the_records(workspace):
    small_graph(workspace)
    (workspace.concepts / "pkc.md").write_text(
        (workspace.concepts / "pkc.md")
        .read_text(encoding="utf-8")
        .replace("state: unseen", "state: retained"),
        encoding="utf-8",
    )
    for i, outcome in enumerate(("solid", "fail", "complete")):
        a = attempt_for(
            "tls", "key point one", criteria_ids=["c1"], when=f"2026-10-1{i}T09:00:00+00:00"
        )
        a["grading"] = {
            "criteria_version": 1,
            "rubric_version": 1,
            "marks": [{"id": "c1", "mark": "present", "quote": "key point one"}],
            "samples": [],
            "low_confidence": False,
        }
        a["scores"] = {
            "accuracy": 3 if outcome != "fail" else 1,
            "mechanism": 2,
            "structure": 2,
            "transfer": 1,
            "overall": 0.7,
            "outcome": outcome,
            "fsrs_rating": "good",
        }
        a["speech_metrics"] = {
            "words_per_minute": 120 + i,
            "filler_count": i,
            "hedge_count": 0,
            "long_pauses": 1,
            "answer_seconds": 60,
            "flagged": [],
        }
        write_json(workspace.attempts / f"2026-10-1{i}" / "09-00-00-tls.json", a)
    write_json(
        workspace.schedule,
        {
            "version": 1,
            "desired_retention": 0.87,
            "items": [
                {
                    "key": "tls",
                    "item_type": "concept",
                    "due": "2026-10-14T08:00:00+00:00",
                    "state": "review",
                },
                {
                    "key": "pkc",
                    "item_type": "concept",
                    "due": "2026-11-05T08:00:00+00:00",
                    "state": "review",
                },
                {
                    "key": "ssh",
                    "item_type": "concept",
                    "due": "2020-01-01T08:00:00+00:00",
                    "state": "review",
                },
            ],
        },
    )
    from datetime import datetime

    now = datetime(2026, 10, 13, 12, tzinfo=UTC)
    t = progress.tiles(workspace, now)
    assert t["retention"] == {
        "measured": 0.667,
        "target": 0.87,
        "reviews": 3,
        "passed": 2,
        "window_days": 30,
    }
    assert (
        t["forecast"]["next7_items"] == 2
        and t["forecast"]["next7_minutes"] == 10
        and t["forecast"]["next30_items"] == 3
    )
    assert t["retained"]["count"] == 1 and t["retained"]["confirmed"] == 5
    svg = charts.line_chart(
        [
            {"name": "a", "slot": 1, "values": [1, 2, None]},
            {"name": "b", "slot": 2, "values": [0, 1, 3]},
        ],
        y_max=3,
        x_labels=["x", "y", "z"],
        markers=[1],
    )
    assert (
        svg.count("<circle") == 5
        and 'class="line s2"' in svg
        and "marker-line" in svg
        and 'class="legend"' in svg
    )
    assert charts.line_chart([], y_max=1, x_labels=[]) == ""
    assert charts.sparkline([0, 2, 1]).count("<rect") == 3
    client = TestClient(create_app(workspace, Lifetime()))
    home = client.get("/").text
    assert "measured retention" in home and 'data-tile="forecast"' in home and "<svg" in home
    trends = client.get("/trends").text
    assert trends.count("<svg") >= 3 and "grader changed" not in trends


def test_subjects_card_shows_targets_and_cross_links(workspace):
    write_concept(workspace, "a", "A", C, subjects=["one"])
    write_concept(workspace, "b", "B", C, subjects=["one"], requires=["A"])
    write_concept(workspace, "c", "C", C, subjects=["two"], requires=["B"])
    write_links(workspace, [("b", "requires", "a"), ("c", "requires", "b")])
    (workspace.concepts / "a.md").write_text(
        (workspace.concepts / "a.md")
        .read_text(encoding="utf-8")
        .replace("state: unseen", "state: retained"),
        encoding="utf-8",
    )
    rows = {r["subject"]: r for r in progress.subjects(workspace)}
    assert rows["one"]["concepts"] == 2 and rows["one"]["counts"]["retained"] == 1
    assert (
        rows["one"]["target"] == 0.8 and rows["one"]["gap"] == 1
    )  # round(0.8 * 2) = 2 wanted, 1 retained
    assert (
        rows["two"]["cross_links"] == 1 and rows["one"]["cross_links"] == 0
    )  # the link starts in "two"
    html = TestClient(create_app(workspace, Lifetime())).get("/").text
    assert "Subjects" in html and "1 more to retain" in html


def test_search_backlinks_tags_and_previews(workspace):
    from coachkit import search

    small_graph(workspace)
    text = (workspace.concepts / "tls.md").read_text(encoding="utf-8")
    text = text.replace("criteria_version: 1", "tags: [security, handshake]\ncriteria_version: 1")
    text = text.replace(
        "TLS handshake definition.",
        "TLS handshake definition. It rests on [[Public key cryptography]] for identity.",
    )
    (workspace.concepts / "tls.md").write_text(text, encoding="utf-8")
    a = attempt_for("https", "HTTPS wraps HTTP in the TLS handshake first", criteria_ids=["c1"])
    a["feedback"] = {"top": ["Name the TLS handshake step that proves identity."], "sections": {}}
    write_json(workspace.attempts / "2026-10-12" / "09-00-00-https.json", a)
    hits = search.search(workspace, "tls handshake")
    kinds = {h.kind for h in hits}
    assert "concept" in kinds and "attempt" in kinds and hits[0].kind == "concept"
    assert search.search(workspace, "") == [] and search.search(workspace, "zzzz") == []
    back = search.backlinks(
        workspace, records.concept_index(records.list_concepts(workspace))["pkc"]
    )
    assert back.bodies[0]["slug"] == "tls" and len(back.typed) == 1
    back = search.backlinks(
        workspace, records.concept_index(records.list_concepts(workspace))["tls"]
    )
    assert back.attempts and back.attempts[0]["slug"] == "https"
    client = TestClient(create_app(workspace, Lifetime()))
    page = client.get("/search?q=tls").text
    assert "TLS handshake" in page and 'class="pill">concept' in page
    page = client.get("/concepts/pkc").text
    assert "Mentioned in" in page and 'class="wl"' in client.get("/concepts/tls").text
    assert "#security" in client.get("/concepts/tls").text
    assert "TLS handshake" in client.get("/concepts?tag=security").text
    assert "SSH handshake" not in client.get("/concepts?tag=security").text
    data = client.get("/api/concepts/tls/preview").json()
    assert data["name"] == "TLS handshake" and data["state"] == "unseen"
    assert client.get("/api/concepts/nope/preview").status_code == 404
    assert 'class="top-search"' in client.get("/").text
