"""The transcription API behind the Session page, read-aloud, coach say, recommendations."""

from __future__ import annotations

import json
from datetime import UTC, datetime

from conftest import attempt_for, write_concept, write_json, write_links
from fastapi.testclient import TestClient

from coachkit import recommend, scheduler, speak
from coachkit.app.lifetime import Lifetime
from coachkit.app.web import create_app

C = [{"id": "c1", "text": "key point one", "axes": {"accuracy": 1, "mechanism": 1}}]


def test_voice_api_returns_text_and_timings_and_writes_the_inbox(workspace):
    app = create_app(workspace, Lifetime())
    app.state.transcriber = lambda path: {
        "text": "the network layer",
        "words": [
            {"w": "the", "start": 0.5, "end": 0.6},
            {"w": "network", "start": 0.7, "end": 1.1},
            {"w": "layer", "start": 1.2, "end": 1.6},
        ],
        "language": "en",
        "seconds": 1.8,
    }
    client = TestClient(app)
    assert client.get("/voice", follow_redirects=False).headers["location"] == "/session"
    r = client.post(
        "/api/voice", files={"audio": ("clip.webm", b"x" * 2000, "audio/webm")}, data={"keep": ""}
    )
    assert r.status_code == 200, r.text
    assert (
        r.json()["text"] == "the network layer"
        and r.json()["words"] == 3
        and r.json()["audio_path"] is None
    )
    assert r.json()["timings"][1] == {"w": "network", "start": 0.7, "end": 1.1}
    latest = json.loads((workspace.inbox / "latest.json").read_text(encoding="utf-8"))
    assert latest["words"][1]["w"] == "network" and latest["model"] == "faster-whisper:small"
    assert not list(workspace.inbox.glob("*.webm"))
    r = client.post(
        "/api/voice", files={"audio": ("clip.webm", b"x" * 2000, "audio/webm")}, data={"keep": "1"}
    )
    assert r.json()["audio_path"] and list(workspace.inbox.glob("*.webm"))
    r = client.post("/api/voice", files={"audio": ("clip.webm", b"x", "audio/webm")})
    assert r.status_code == 400

    def boom(path):
        from coachkit.voice import VoiceError

        raise VoiceError("could not load the model")

    app.state.transcriber = boom
    r = client.post("/api/voice", files={"audio": ("clip.webm", b"x" * 2000, "audio/webm")})
    assert r.status_code == 503 and "could not load" in r.json()["detail"]


def test_read_aloud_buttons_are_on_the_pages(workspace):
    write_concept(workspace, "x", "X", C)
    text = (
        (workspace.concepts / "x.md")
        .read_text(encoding="utf-8")
        .replace(
            "---\n\n# X",
            'sample_prompts:\n  - {lens: scenario, text: "A packet arrives. What happens?"}\n---\n\n# X',
        )
    )
    (workspace.concepts / "x.md").write_text(text, encoding="utf-8")
    a = attempt_for("x", "key point one", criteria_ids=["c1"])
    a["feedback"] = {"top": ["You did not say why."], "sections": {}}
    write_json(workspace.attempts / "2026-10-12" / "09-00-00-x.json", a)
    client = TestClient(create_app(workspace, Lifetime()))
    assert 'class="speak quiet"' in client.get("/concepts/x?reveal=1").text
    assert "Read aloud" in client.get("/attempts/2026-10-12T09-00-00-x").text
    assert "speechSynthesis" in client.get("/static/app.js").text


def test_coach_say_uses_the_engine(workspace):
    class Engine:
        def __init__(self):
            self.spoken = []
            self.props = {}

        def setProperty(self, k, v):
            self.props[k] = v

        def say(self, t):
            self.spoken.append(t)

        def runAndWait(self):
            pass

    e = Engine()
    assert speak.say_from_config(workspace, "two words", engine=e) == 2
    assert e.spoken == ["two words"] and e.props["rate"] == 175
    assert speak.say("   ", engine=e) == 0


def test_recommendations_have_reasons(workspace):
    write_concept(workspace, "root", "Root", C)
    write_concept(workspace, "mid", "Mid", C, requires=["Root"])
    write_concept(workspace, "top1", "Top one", C, requires=["Mid"])
    write_concept(workspace, "top2", "Top two", C, requires=["Mid"])
    write_links(
        workspace,
        [("mid", "requires", "root"), ("top1", "requires", "mid"), ("top2", "requires", "mid")],
    )
    workspace.misconceptions.write_text(
        "misconceptions:\n  - {id: m, statement: 'wrong', concept: root, first_seen: a, times_seen: 2, corrected: false}\n",
        encoding="utf-8",
    )
    recs = recommend.recommendations(workspace, now=datetime(2026, 10, 12, tzinfo=UTC))
    by = {r["slug"]: r for r in recs}
    assert by["mid"]["kind"] == "prerequisite" and "2 concepts build on it" in by["mid"]["why"]
    assert by["root"]["kind"] == "misconception"
    graded = attempt_for("root", "key point one", criteria_ids=["c1"])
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
    scheduler.update_from_attempt(workspace, graded, datetime(2026, 9, 1, tzinfo=UTC))
    recs = recommend.recommendations(workspace, now=datetime(2026, 10, 12, tzinfo=UTC))
    kinds = {r["slug"]: r["kind"] for r in recs}
    assert kinds.get("root") in ("misconception", "fading")
    assert all(
        r["slug"] != "top1" or r["kind"] != "frontier" for r in recs
    )  # its prerequisite is unseen
    home = TestClient(create_app(workspace, Lifetime())).get("/").text
    assert "Next up" in home and "build on it" in home


def test_the_session_page_records_with_the_start_stop_recorder(workspace):
    client = TestClient(create_app(workspace, Lifetime()))
    page = client.get("/session").text
    assert "/static/recorder.js" in page and "Hold" not in page
    assert client.get("/static/recorder.js").status_code == 200
    assert "coachRecorder" in client.get("/static/recorder.js").text
