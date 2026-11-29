"""The app's buttons: decisions applied through the scripts' own code, the in-app starts, the
ladder and path views, the four-slot concept page, compact misconceptions."""

from __future__ import annotations

import json

from conftest import attempt_for, write_concept, write_json, write_links
from fastapi.testclient import TestClient

from coachkit import decisions, records, scheduler, svggraph
from coachkit.app.lifetime import Lifetime
from coachkit.app.web import create_app

C = [{"id": "c1", "text": "key point one", "axes": {"accuracy": 1, "mechanism": 1}}]


def chain(workspace):
    write_concept(workspace, "a", "A root", C)
    write_concept(workspace, "b", "B middle", C, requires=["A root"])
    write_concept(workspace, "c", "C top", C, requires=["B middle"], neighbour=["A root"])
    for i in range(9):
        write_concept(workspace, f"d{i}", f"D{i}", C, requires=["B middle"])
    rows = [("b", "requires", "a"), ("c", "requires", "b"), ("c", "neighbour", "a")] + [
        (f"d{i}", "requires", "b") for i in range(9)
    ]
    write_links(workspace, rows)
    return workspace


def test_ladder_caps_and_path_lists_chains(workspace):
    chain(workspace)
    index = {c.slug: c for c in records.list_concepts(workspace)}
    links = records.load_links(workspace)
    nodes, edges, folded = svggraph.ladder(index, links, "b", hops=1)
    assert len(nodes) <= svggraph.LADDER_CAP and "b" in {n.slug for n in nodes} and folded
    assert all(e["type"] == "requires" for e in edges)
    assert svggraph.path_to(index, links, "c") == [["a", "b", "c"]]
    assert svggraph.path_to(index, links, "a") == [["a"]]
    client = TestClient(create_app(workspace, Lifetime()))
    page = client.get("/graph?center=b").text
    assert (
        "Also connected, not drawn" in page and "<svg" in page and 'class="active">Ladder' in page
    )
    path = client.get("/graph?center=c&view=path").text
    assert 'class="path"' in path and "A root" in path and "B middle" in path
    assert "Often confused with" in client.get("/graph?center=c&view=ladder").text
    assert "neighbour" in client.get("/graph?center=c&view=all").text


def test_proposal_buttons_apply_decisions(workspace):
    write_concept(workspace, "a", "A", C)
    write_concept(workspace, "p", "Proposed", C, confirmed=False)
    write_concept(workspace, "q", "Rejectable", C, confirmed=False)
    write_links(workspace, [])
    (workspace.inbox / "links-x.yaml").write_text(
        "links:\n  - {from: p, to: a, type: requires, justification: 'because', confirmed: false}\n  - {from: q, to: a, type: neighbour, justification: 'meh', confirmed: false}\n",
        encoding="utf-8",
    )
    client = TestClient(create_app(workspace, Lifetime()))
    r = client.post("/actions/concept/p/approve", follow_redirects=False)
    assert r.status_code == 303 and "confirmed" in r.headers["location"]
    assert records.load_concept(workspace.concepts / "p.md").confirmed
    r = client.post("/actions/concept/q/reject", follow_redirects=False)
    assert (
        not (workspace.concepts / "q.md").exists()
        and (workspace.inbox / "rejected" / "q.md").exists()
    )
    r = client.post("/actions/concept/a/reject", follow_redirects=False)
    assert "ok=0" in r.headers["location"]  # confirmed concepts are not rejected here
    r = client.post("/actions/link/approve", data={"key": "p|requires|a"}, follow_redirects=False)
    assert "ok=1" in r.headers["location"]
    links = records.load_links(workspace)
    assert len(links) == 1 and links[0]["confirmed"] and links[0]["from"] == "p"
    r = client.post("/actions/link/reject", data={"key": "q|neighbour|a"}, follow_redirects=False)
    assert "ok=1" in r.headers["location"]
    assert "q" not in (workspace.inbox / "links-x.yaml").read_text(encoding="utf-8")
    log = (workspace.inbox / "decisions.log.jsonl").read_text(encoding="utf-8").splitlines()
    assert len(log) == 4 and json.loads(log[0])["decision"] == "approve_concept"
    page = client.get("/proposals").text
    assert "Nothing waiting" in page


def test_leech_dispute_dismiss_and_postpone_buttons(workspace):
    write_concept(workspace, "a", "A", C)
    graded = attempt_for("a", "key point one", criteria_ids=["c1"])
    graded["grading"] = {
        "criteria_version": 1,
        "rubric_version": 1,
        "marks": [{"id": "c1", "mark": "present", "quote": "key point one"}],
        "samples": [],
        "low_confidence": False,
    }
    graded["scores"] = {
        "accuracy": 3,
        "mechanism": 3,
        "structure": 3,
        "transfer": 3,
        "overall": 1.0,
        "outcome": "solid",
        "fsrs_rating": "good",
    }
    graded["transcript"][0]["words"] = [
        {"w": "um", "start": 1.0, "end": 1.2},
        {"w": "key", "start": 1.3, "end": 1.5},
        {"w": "point", "start": 1.6, "end": 1.9},
        {"w": "one", "start": 2.0, "end": 2.3},
    ]
    graded["speech_metrics"] = {
        "words_per_minute": 100,
        "filler_count": 1,
        "hedge_count": 0,
        "long_pauses": 0,
        "answer_seconds": 1.3,
        "flagged": [{"kind": "filler", "text": "um", "start": 1.0, "end": 1.2, "dismissed": False}],
    }
    file = write_json(workspace.attempts / "2026-10-12" / "09-00-00-a.json", graded)
    scheduler.update_from_attempt(workspace, graded)
    (workspace.inbox / "leeches.json").write_text(
        json.dumps([{"key": "a", "item_type": "concept", "consecutive_failures": 3}]),
        encoding="utf-8",
    )
    client = TestClient(create_app(workspace, Lifetime()))

    r = client.post("/actions/attempt/2026-10-12T09-00-00-a/dismiss/1", follow_redirects=False)
    assert "ok=1" in r.headers["location"]
    data = json.loads(file.read_text(encoding="utf-8"))
    assert (
        data["speech_metrics"]["flagged"][0]["dismissed"] is True
        and data["speech_metrics"]["filler_count"] == 0
    )

    r = client.post(
        "/actions/attempt/2026-10-12T09-00-00-a/dispute",
        data={"note": "the quote is about c2"},
        follow_redirects=False,
    )
    assert "ok=1" in r.headers["location"]
    data = json.loads(file.read_text(encoding="utf-8"))
    assert (
        data["grading"]["disputed"] is True
        and data["grading"]["dispute_note"] == "the quote is about c2"
    )
    assert any(req["kind"] == "regrade" for req in decisions.load_requests(workspace))

    r = client.post("/actions/leech/a", data={"choice": "prerequisite"}, follow_redirects=False)
    assert "ok=1" in r.headers["location"]
    assert any(
        req["kind"] == "leech" and req["choice"] == "prerequisite"
        for req in decisions.load_requests(workspace)
    )
    assert json.loads((workspace.inbox / "leeches.json").read_text(encoding="utf-8")) == []
    (workspace.inbox / "leeches.json").write_text(
        json.dumps([{"key": "a", "item_type": "concept"}]), encoding="utf-8"
    )
    client.post("/actions/leech/a", data={"choice": "retire"})
    assert (
        scheduler.find_item(scheduler.load_schedule(workspace), "a", "concept")["state"]
        == "retired"
    )

    before = scheduler.find_item(scheduler.load_schedule(workspace), "a", "concept")["due"]
    r = client.post("/actions/postpone", data={"key": "a", "days": "3"}, follow_redirects=False)
    assert "ok=1" in r.headers["location"]
    after = scheduler.find_item(scheduler.load_schedule(workspace), "a", "concept")["due"]
    assert after > before
    r = client.post("/actions/postpone", data={"day": "1"}, follow_redirects=False)
    assert r.status_code == 303


def test_today_starts_sessions_in_the_app_with_no_terminal(workspace):
    client = TestClient(create_app(workspace, Lifetime()))
    home = client.get("/").text
    assert "Today's session" in home and 'action="/session/start"' in home
    assert "/actions/launch" not in home and "Claude Code in a new window" not in home
    assert client.post("/actions/launch", data={"kind": "one"}).status_code in (404, 405)
    r = client.post("/session/start", follow_redirects=False)
    assert r.status_code == 303 and "/session" in r.headers["location"]
    # the test workspace finds no claude program, so the tutor cannot be reached: said plainly
    assert "was not found" in client.get(r.headers["location"]).text


def test_concept_page_shows_slots_and_not_chips(workspace):
    write_concept(
        workspace,
        "x",
        "X",
        [
            {"id": "c1", "text": "Why X exists", "axes": {"accuracy": 1}},
            {"id": "c2", "text": "How X works step by step", "axes": {"mechanism": 1}},
            {
                "id": "m1",
                "text": "a router works at layer 2",
                "axes": {"accuracy": 1},
                "must_not": True,
            },
        ],
    )
    text = (workspace.concepts / "x.md").read_text(encoding="utf-8")
    text = text.replace("  - id: c1\n", "  - id: c1\n    slot: problem\n").replace(
        "  - id: c2\n", "  - id: c2\n    slot: mechanism\n"
    )
    (workspace.concepts / "x.md").write_text(text, encoding="utf-8")
    client = TestClient(create_app(workspace, Lifetime()))
    assert "Hidden until your first cold attempt" in client.get("/concepts/x").text
    page = client.get("/concepts/x?reveal=1").text
    assert (
        "Why it exists" in page
        and "How it works" in page
        and "not: a router works at layer 2" in page
    )
    assert "Where it breaks" not in page  # no criterion in that slot
    write_concept(workspace, "y", "Y", C)
    assert "four-slot revision" in client.get("/concepts/y?reveal=1").text
    workspace.misconceptions.write_text(
        "misconceptions:\n  - {id: m, statement: 'routers are layer 2', concept: x, first_seen: a, times_seen: 2, corrected: false}\n",
        encoding="utf-8",
    )
    assert "not: routers are layer 2" in client.get("/misconceptions").text


def test_revisions_are_listed_and_applied(workspace):
    write_concept(workspace, "a", "A", C)
    folder = workspace.inbox / "criteria-v2"
    folder.mkdir()
    text = (
        (workspace.concepts / "a.md")
        .read_text(encoding="utf-8")
        .replace("criteria_version: 1", "criteria_version: 2")
    )
    (folder / "a.md").write_text(text, encoding="utf-8")
    client = TestClient(create_app(workspace, Lifetime()))
    page = client.get("/proposals").text
    assert "Revised concepts" in page and "1 → <strong>2</strong>" in page
    r = client.post("/actions/revision/criteria-v2/a/apply", follow_redirects=False)
    assert "ok=1" in r.headers["location"]
    assert records.load_concept(workspace.concepts / "a.md").front["criteria_version"] == 2
    assert not folder.exists()
    folder.mkdir()
    (folder / "a.md").write_text(text, encoding="utf-8")
    r = client.post("/actions/revision/criteria-v2/apply-all", follow_redirects=False)
    assert "applied" in r.headers["location"] and "ok=1" in r.headers["location"]


def test_approve_all_buttons(workspace):
    write_concept(workspace, "a", "A", C)
    write_concept(workspace, "p", "P", C, confirmed=False, subjects=["second"])
    write_concept(workspace, "q", "Q", C, confirmed=False, subjects=["second"])
    write_links(workspace, [])
    (workspace.inbox / "links-second.yaml").write_text(
        "links:\n  - {from: p, to: a, type: requires, justification: x, confirmed: false}\n"
        "  - {from: q, to: p, type: requires, justification: y, confirmed: false}\n"
        "  - {from: q, to: q, type: neighbour, justification: bad, confirmed: false}\n",
        encoding="utf-8",
    )
    client = TestClient(create_app(workspace, Lifetime()))
    page = client.get("/proposals").text
    assert (
        "Approve all 2 concepts of second" in page
        and "Approve every link in links-second.yaml" in page
    )
    r = client.post(
        "/actions/concepts/approve-all", data={"subject": "second"}, follow_redirects=False
    )
    assert "2%20concept" in r.headers["location"]
    assert all(c.confirmed for c in records.list_concepts(workspace))
    r = client.post(
        "/actions/links/approve-all", data={"file": "links-second.yaml"}, follow_redirects=False
    )
    assert "2%20link" in r.headers["location"]
    links = records.load_links(workspace)
    assert (
        len(links) == 2
        and all(lk["confirmed"] for lk in links)
        and not (workspace.inbox / "links-second.yaml").exists()
    )


def test_link_ids_never_reuse_a_number_after_the_list_shrank(workspace):
    import yaml

    from coachkit import decisions

    write_concept(workspace, "a", "A", [])
    write_concept(workspace, "b", "B", [])
    write_concept(workspace, "c", "C", [])
    write_links(workspace, [("a", "neighbour", "b")])
    text = workspace.links.read_text(encoding="utf-8").replace("id: l1,", "id: l7,")
    workspace.links.write_text(text, encoding="utf-8")  # as after a merge removed six rows
    (workspace.inbox / "links-x.yaml").write_text(
        yaml.safe_dump(
            {
                "links": [
                    {
                        "from": "b",
                        "to": "c",
                        "type": "neighbour",
                        "justification": "y",
                        "confirmed": False,
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    decisions.approve_all_links(workspace, "links-x.yaml")
    assert [lk["id"] for lk in records.load_links(workspace)] == ["l7", "l8"]
