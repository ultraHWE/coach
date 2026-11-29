"""Local transcription without a microphone or a model: the inbox record, word timings, audio
retention and the WAV round trip are the real code; the transcriber is a stand-in."""

from __future__ import annotations

import json
import wave

import numpy as np
import pytest

from coachkit.voice import SAMPLE_RATE, VoiceError, read_wav, write_inbox, write_wav


def tone(seconds: float) -> np.ndarray:
    t = np.arange(int(SAMPLE_RATE * seconds)) / SAMPLE_RATE
    return (0.3 * np.sin(2 * np.pi * 220 * t)).astype("float32").reshape(-1, 1)


RESULT = {
    "text": "the network layer",
    "words": [
        {"w": "the", "start": 1.0, "end": 1.2},
        {"w": "network", "start": 1.3, "end": 1.8},
        {"w": "layer", "start": 1.9, "end": 2.3},
    ],
    "language": "en",
}


def test_the_inbox_record_keeps_timings_and_deletes_audio_by_default(workspace):
    record = write_inbox(workspace, RESULT, seconds=3.0, model_label="fake:1", keep=False)
    assert record["text"] == "the network layer" and len(record["words"]) == 3
    assert record["duration_seconds"] == 3.0 and record["audio_path"] is None
    latest = json.loads((workspace.inbox / "latest.json").read_text(encoding="utf-8"))
    assert latest["words"][1] == {"w": "network", "start": 1.3, "end": 1.8}
    assert latest["recorded_at"].endswith("+00:00")
    assert (workspace.inbox / "latest.txt").read_text(encoding="utf-8") == "the network layer"
    assert not list(workspace.inbox.glob("*.wav"))


def test_keep_writes_the_audio_beside_the_transcript(workspace):
    record = write_inbox(
        workspace, RESULT, seconds=2.0, model_label="fake:1", keep=True, audio=tone(2)
    )
    wavs = list(workspace.inbox.glob("*.wav"))
    assert len(wavs) == 1 and record["audio_path"] == wavs[0].relative_to(workspace.root).as_posix()
    back = read_wav(wavs[0])
    assert back.shape == (2 * SAMPLE_RATE, 1) and abs(float(back.max()) - 0.3) < 0.01
    record = write_inbox(
        workspace,
        RESULT,
        seconds=1.0,
        model_label="f",
        keep=True,
        audio_bytes=b"x" * 50,
        audio_suffix=".webm",
    )
    assert record["audio_path"].endswith(".webm")


def test_a_wav_that_is_not_16_khz_is_a_plain_error(workspace):
    bad = workspace.root / "bad.wav"
    with wave.open(str(bad), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(8000)
        w.writeframes(b"\x00\x00" * 8000)
    with pytest.raises(VoiceError):
        read_wav(bad)
    good = workspace.root / "good.wav"
    write_wav(good, tone(0.5))
    assert read_wav(good).shape == (SAMPLE_RATE // 2, 1)
