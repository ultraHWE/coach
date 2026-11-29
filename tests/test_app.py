"""coach app: every page renders from the files alone, empty or populated, with no model call
and no record written; the lifetime API answers; unknown pages get the error page."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from conftest import valid_attempt, valid_concept_md, valid_session_md, write_json
from fastapi.testclient import TestClient

from coachkit.app import PING_ID, nav
from coachkit.app.lifetime import Lifetime
from coachkit.app.web import create_app

PAGES = (
    [href for _, href, _, _, _ in nav.SECTIONS]
    + [href for tabs in nav.TABS.values() for href, _ in tabs]
    + ["/reports/changes", "/reports/comparisons"]
)


def snapshot(root: Path) -> dict[str, float]:
    return {p.as_posix(): p.stat().st_mtime for p in root.rglob("*") if p.is_file()}


@pytest.fixture
def client(workspace) -> TestClient:
    return TestClient(create_app(workspace, Lifetime(idle_timeout=10, startup_grace=60)))


@pytest.fixture
def populated(workspace):
    (workspace.concepts / "tls-handshake.md").write_text(valid_concept_md(), encoding="utf-8")
    (workspace.concepts / "public-key-cryptography.md").write_text(
        valid_concept_md()
        .replace("slug: tls-handshake", "slug: public-key-cryptography")
        .replace("name: TLS handshake", "name: Public key cryptography")
        .replace('requires: ["[[Public key cryptography]]"]', "requires: []")
        .replace("confirmed: true", "confirmed: false"),
        encoding="utf-8",
    )
    workspace.links.write_text(
        "links:\n"
        "  - {id: l1, from: tls-handshake, to: public-key-cryptography, type: requires, justification: 'the handshake signs and encrypts', confirmed: true}\n"
        "  - {id: l2, from: tls-handshake, to: ssh-handshake, type: neighbour, justification: 'often confused', confirmed: false}\n",
        encoding="utf-8",
    )
    workspace.misconceptions.write_text(
        "misconceptions:\n"
        "  - {id: mc1, statement: 'server decrypts with its public key', concept: tls-handshake, first_seen: 2026-10-12T09-00-00-tls-handshake, times_seen: 2, corrected: false}\n",
        encoding="utf-8",
    )
    write_json(
        workspace.schedule,
        {
            "version": 1,
            "desired_retention": 0.87,
            "items": [
                {
                    "key": "tls-handshake",
                    "item_type": "concept",
                    "due": "2020-01-01T08:00:00+00:00",
                    "state": "review",
                    "cold_passes": 1,
                    "lapses": 0,
                },
                {
                    "key": "public-key-cryptography",
                    "item_type": "concept",
                    "due": "2999-01-01T08:00:00+00:00",
                    "state": "new",
                },
            ],
            "recovery": {
                "started": "2026-10-12",
                "cleared_by": "2026-10-15",
                "overdue_minutes": 40,
                "new_concepts_frozen": True,
            },
        },
    )
    a = valid_attempt()
    a["speech_metrics"] = {
        "words_per_minute": 141.2,
        "filler_count": 3,
        "hedge_count": 1,
        "long_pauses": 0,
        "answer_seconds": 61.0,
        "flagged": [{"kind": "filler", "text": "um", "start": 2.1}],
    }
    write_json(workspace.attempts / "2026-10-12" / "09-00-00-tls-handshake.json", a)
    (workspace.sessions / "2026-10-12.md").write_text(valid_session_md(), encoding="utf-8")
    for folder, name in (
        ("assessments", "2026-10-12-tls"),
        ("graph-reviews", "2026-10-12-networking"),
        ("comparisons", "2026-10-12-drivers"),
    ):
        (workspace.root / folder).mkdir(exist_ok=True)
        (workspace.root / folder / f"{name}.md").write_text(
            f"# {name}\n\nSome **report** text with a [[TLS handshake]] link.\n", encoding="utf-8"
        )
    (workspace.inbox / "proposal-networking.md").write_text(
        "# Proposal\n\n| slug | kind |\n| --- | --- |\n| ssh-handshake | protocol |\n",
        encoding="utf-8",
    )
    (workspace.inbox / "links-networking.yaml").write_text(
        "links:\n  - {from: ssh-handshake, to: public-key-cryptography, type: requires, justification: 'same primitive', confirmed: false}\n",
        encoding="utf-8",
    )
    write_json(
        workspace.inbox / "requests.json",
        {"requests": [{"slug": "tls-handshake", "requested": "2026-10-12T10:00:00+00:00"}]},
    )
    write_json(
        workspace.inbox / "leeches.json", [{"key": "tls-handshake", "note": "three cold failures"}]
    )
    return workspace


@pytest.mark.parametrize("path", PAGES)
def test_every_page_renders_on_an_empty_workspace(client, workspace, path):
    before = snapshot(workspace.root)
    reply = client.get(path, follow_redirects=True)
    assert reply.status_code == 200, path
    assert "{{" not in reply.text and "{%" not in reply.text
    assert snapshot(workspace.root) == before  # the app wrote nothing


@pytest.mark.parametrize("path", PAGES)
def test_every_page_renders_on_a_populated_workspace(populated, path):
    client = TestClient(create_app(populated, Lifetime()))
    before = snapshot(populated.root)
    reply = client.get(path, follow_redirects=True)
    assert reply.status_code == 200, path
    assert "{{" not in reply.text and "{%" not in reply.text
    assert snapshot(populated.root) == before


def test_navigation_marks_the_current_section_and_tab(client):
    html = client.get("/concepts").text
    assert '<a href="/concepts" class="active">' in html  # the Learn section and its tab
    assert '<a href="/graph" class="">Graph</a>' in html
    for _, _, label, _, _ in nav.SECTIONS:
        assert f" {label}" in html
    html = client.get("/sessions").text
    assert '<a href="/sessions" class="active">Sessions</a>' in html  # Progress, not Session


def test_home_shows_due_counts_recovery_and_readiness(populated):
    html = TestClient(create_app(populated, Lifetime())).get("/").text
    assert "Backlog recovery" in html and "2026-10-15" in html
    assert "1 confirmed concept" in html and "waiting for approval" in html
    assert "The coach cannot grade yet" in html  # grader placeholder in the copied config


def test_concept_page_shows_links_criteria_and_last_grade_with_quotes(populated):
    client = TestClient(create_app(populated, Lifetime()))
    html = client.get("/concepts/tls-handshake").text
    assert "Public key cryptography" in html and "not: " in html
    assert "Public key operations are slow" in html  # the quote behind the present mark
    assert "mark-absent" in html and "mark-present" in html
    assert "gemini:example-model" in html
    assert client.get("/concepts/no-such-thing").status_code == 404
    # wikilink in a report body becomes a link to the concept page
    assert (
        'href="/concepts/tls-handshake"' in client.get("/reports/assessments/2026-10-12-tls").text
    )


def test_concepts_list_filters_and_tree(populated):
    client = TestClient(create_app(populated, Lifetime()))
    assert "TLS handshake" in client.get("/concepts?state=unseen").text
    assert "TLS handshake" not in client.get("/concepts?state=retained").text
    html = client.get("/concepts").text
    assert 'class="tree"' in html and "proposed" in html


def test_attempt_page_shows_transcript_marks_scores_and_models(populated):
    client = TestClient(create_app(populated, Lifetime()))
    html = client.get("/attempts/2026-10-12T09-00-00-tls-handshake").text
    for needle in (
        "Public key operations are slow",
        "You",
        "Probe",
        "solid",
        "FSRS rating",
        "good",
        "claude-code:session",
        "141 words per minute",
    ):
        assert needle in html, needle
    assert client.get("/attempts").status_code == 200
    assert "TLS handshake" in client.get("/attempts?cold=yes").text
    assert "Nothing matches" in client.get("/attempts?cold=no").text
    assert client.get("/attempts/missing").status_code == 404


def test_proposals_and_misconceptions_and_graph(populated):
    client = TestClient(create_app(populated, Lifetime()))
    proposals = client.get("/proposals").text
    assert (
        "Public key cryptography" in proposals
        and "ssh-handshake" in proposals
        and "three cold failures" in proposals
    )
    assert "Open one layer deeper" in proposals
    assert "server decrypts with its public key" in client.get("/misconceptions").text
    graph = client.get("/graph").text
    assert (
        "requires" in graph and "proposed" in graph and "the handshake signs and encrypts" in graph
    )


def test_reports_tabs_and_sessions(populated):
    client = TestClient(create_app(populated, Lifetime()))
    assert client.get("/reports", follow_redirects=False).status_code == 303
    for kind, name in (
        ("assessments", "2026-10-12-tls"),
        ("changes", "2026-10-12-networking"),
        ("comparisons", "2026-10-12-drivers"),
    ):
        assert name in client.get(f"/reports/{kind}").text
        assert "<strong>report</strong>" in client.get(f"/reports/{kind}/{name}").text
    assert client.get("/reports/bogus").status_code == 404
    assert "Start with the public-key-cryptography gap" in client.get("/sessions").text
    assert "tls-handshake" in client.get("/sessions/2026-10-12").text


def test_trends_uses_cold_attempts_only(populated):
    a = valid_attempt()
    a["id"] = "assisted-one"
    a["cold"] = False
    a["assisted_reason"] = "show_me"
    write_json(populated.attempts / "2026-10-12" / "09-30-00-tls-handshake.json", a)
    html = TestClient(create_app(populated, Lifetime())).get("/trends").text
    assert (
        html.count('href="/attempts/') == 2
    )  # one cold attempt row in the axis table, one in speech
    assert "assisted-one" not in html


def test_lifetime_api_and_error_page(client):
    assert client.get("/api/ping").json()["id"] == PING_ID
    assert client.post("/api/heartbeat").json() == {"ok": True}
    assert client.post("/api/goodbye").json() == {"ok": True}
    assert client.get("/api/missing").status_code == 404
    assert client.get("/api/missing").json()["detail"]
    page = client.get("/no-such-page")
    assert page.status_code == 404 and "Page not found" in page.text
    assert client.post("/api/quit").json()["stopping"] is True
    assert client.app.state.lifetime.quit_requested


def test_unreadable_records_are_reported_not_fatal(populated):
    (populated.concepts / "broken.md").write_text("no frontmatter here", encoding="utf-8")
    (populated.attempts / "2026-10-12" / "broken.json").write_text("{", encoding="utf-8")
    client = TestClient(create_app(populated, Lifetime()))
    assert "unreadable" in client.get("/concepts").text
    assert client.get("/attempts").status_code == 200
    assert json.loads(client.get("/api/ping").text)["id"] == PING_ID
