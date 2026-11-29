"""coach metrics: words per minute without the leading pause, fillers and hedges with positions,
long pauses (not across a probe), the first key point from the grader's quote, dismissals that
survive recomputation, and audio kept beside the attempt."""

from __future__ import annotations

import json
import os
import subprocess
import sys

import pytest
from conftest import attempt_for, write_concept, write_json

from coachkit import attemptfile, metrics
from coachkit.config import load_coach


def timed(text: str, start: float, gap: float = 0.1, dur: float = 0.3) -> list[dict]:
    words, t = [], start
    for w in text.split():
        words.append({"w": w, "start": round(t, 2), "end": round(t + dur, 2)})
        t += dur + gap
    return words


def spoken_attempt() -> dict:
    a = attempt_for("x", "placeholder", criteria_ids=["c1"])
    first = "um the network layer um carries packets you know between end systems"
    a["transcript"] = [
        {"role": "answer", "text": first, "input": "voice", "words": timed(first, 3.0)},
        {"role": "probe", "text": "What happens hop by hop?"},
    ]
    second = "I think routers forward hop by hop"
    w2 = timed(second, 20.0)
    w2[3]["start"], w2[3]["end"] = 24.0, 24.3  # a 2.5 s pause before "forward"... adjust the rest
    for i in range(4, len(w2)):
        w2[i]["start"] += 2.4
        w2[i]["end"] += 2.4
    a["transcript"].append({"role": "answer", "text": second, "input": "voice", "words": w2})
    a["grading"] = {
        "criteria_version": 1,
        "rubric_version": 1,
        "marks": [
            {"id": "c1", "mark": "present", "quote": "carries packets you know between end systems"}
        ],
        "samples": [],
        "low_confidence": False,
    }
    return a


def test_counts_positions_and_leading_pause(workspace):
    a = spoken_attempt()
    m = metrics.compute(a, load_coach(workspace))
    assert m["leading_pause_seconds"] == 3.0
    assert m["word_count"] == 19
    assert m["filler_count"] == 3  # um, um, you know
    assert m["hedge_count"] == 1  # i think
    kinds = [(f["kind"], f["text"]) for f in m["flagged"]]
    assert ("filler", "you know") in kinds and ("hedge", "i think") in kinds
    assert m["long_pauses"] == 1 and any(
        f["kind"] == "pause" and "forward" in f["text"] for f in m["flagged"]
    )
    assert all("start" in f and f["start"] >= 3.0 for f in m["flagged"])
    # first key point: the quote starts at "carries", the sixth word of the first turn
    carries = next(w for w in a["transcript"][0]["words"] if w["w"] == "carries")
    assert m["seconds_to_first_key_point"] == pytest.approx(carries["start"] - 3.0, abs=0.01)
    assert m["answer_seconds"] > 0 and m["words_per_minute"] == pytest.approx(
        19 / (m["answer_seconds"] / 60), rel=0.01
    )


def test_the_gap_across_a_probe_is_not_a_pause(workspace):
    a = spoken_attempt()
    m = metrics.compute(a, load_coach(workspace))
    assert not any(
        f["kind"] == "pause" and f["start"] < 20 and f["end"] >= 20 for f in m["flagged"]
    )


def test_dismissal_is_kept_and_excluded_from_counts(workspace):
    a = spoken_attempt()
    a["speech_metrics"] = metrics.compute(a, load_coach(workspace))
    first_filler = next(
        i for i, f in enumerate(a["speech_metrics"]["flagged"], 1) if f["kind"] == "filler"
    )
    metrics.dismiss(a, first_filler)
    again = metrics.compute(a, load_coach(workspace))
    assert again["filler_count"] == 2
    assert again["flagged"][first_filler - 1]["dismissed"] is True
    with pytest.raises(metrics.MetricsError):
        metrics.dismiss(a, 99)


def test_typed_attempt_has_no_metrics(workspace):
    with pytest.raises(metrics.MetricsError):
        metrics.compute(attempt_for("x", "typed words", criteria_ids=["c1"]), load_coach(workspace))


def test_cli_round_trip_with_audio_and_dismiss(workspace):
    write_concept(workspace, "x", "X", [{"id": "c1", "text": "key", "axes": {"accuracy": 1}}])
    a = spoken_attempt()
    file = write_json(workspace.attempts / "2026-10-12" / "09-00-00-x.json", a)
    audio = workspace.inbox / "2026-10-12T09-00-00.wav"
    audio.write_bytes(b"RIFF....fake")
    env = {**os.environ, "COACH_WORKSPACE": str(workspace.root)}

    def run(*args):
        return subprocess.run(
            [
                sys.executable,
                "-m",
                "coachkit.cli",
                "metrics",
                "attempts/2026-10-12/09-00-00-x.json",
                *args,
            ],
            capture_output=True,
            text=True,
            env=env,
            cwd=workspace.root,
            check=False,
        )  # noqa: E731

    r = run("--audio", "inbox/2026-10-12T09-00-00.wav")
    assert r.returncode == 0, r.stderr
    assert "words per minute" in r.stdout and "audio kept" in r.stdout
    data = json.loads(file.read_text(encoding="utf-8"))
    assert data["audio_kept"] is True and data["attachments"][0] == {
        "kind": "audio",
        "path": "attempts/2026-10-12/09-00-00-x.wav",
    }
    assert (workspace.attempts / "2026-10-12" / "09-00-00-x.wav").is_file() and not audio.exists()
    assert data["speech_metrics"]["filler_count"] == 3

    r = run("--dismiss", "1")
    assert r.returncode == 0 and "dismissed flag 1" in r.stdout
    data = json.loads(file.read_text(encoding="utf-8"))
    assert data["speech_metrics"]["flagged"][0]["dismissed"] is True
    assert data["speech_metrics"]["filler_count"] == 2

    typed = write_json(
        workspace.attempts / "2026-10-12" / "09-05-00-x.json",
        attempt_for("x", "typed", criteria_ids=["c1"], when="2026-10-12T09:05:00+00:00"),
    )
    r = subprocess.run(
        [sys.executable, "-m", "coachkit.cli", "metrics", str(typed)],
        capture_output=True,
        text=True,
        env=env,
        cwd=workspace.root,
        check=False,
    )
    assert r.returncode == 1 and "no word timings" in r.stderr and "Traceback" not in r.stderr


def test_attempt_without_audio_says_so(workspace):
    a = spoken_attempt()
    metrics.metrics_for(workspace, a)
    assert a["audio_kept"] is False
    _ = attemptfile  # the save path is exercised by the CLI test above
