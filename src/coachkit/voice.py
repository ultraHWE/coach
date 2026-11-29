"""Local transcription for the Session page.

The browser records; the app transcribes the clip on this PC with faster-whisper (word timestamps
on) and returns the text and the timings to the page, where the user can fix a misheard word
before sending. The latest transcript is also written to inbox/latest.json. Audio is deleted
after transcription unless the user ticks "keep the audio" (default `session.keep_audio_default`);
a kept clip lands in inbox/ and moves beside the attempt when the answer is graded.

Transcription never leaves the machine, whatever the tutor runs on. The model library is
imported only when used, and the transcriber is injectable so the pipeline is testable without a
microphone or a model.
"""

from __future__ import annotations

import json
import wave
from datetime import UTC, datetime
from pathlib import Path

from .paths import Paths

SAMPLE_RATE = 16000


class VoiceError(Exception):
    pass


def read_wav(path: Path):
    """A WAV file as float32 mono at 16 kHz (the file must already be 16 kHz)."""
    import numpy as np

    with wave.open(str(path), "rb") as w:
        if w.getframerate() != SAMPLE_RATE or w.getsampwidth() != 2:
            raise VoiceError(f"{path.name} must be 16 kHz 16-bit PCM")
        data = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype("float32") / 32768.0
        if w.getnchannels() > 1:
            data = data.reshape(-1, w.getnchannels()).mean(axis=1)
    return data.reshape(-1, 1)


def write_wav(path: Path, audio) -> None:
    import numpy as np

    pcm = (np.clip(audio[:, 0], -1.0, 1.0) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SAMPLE_RATE)
        w.writeframes(pcm.tobytes())


# --- transcription --------------------------------------------------------------------------------


_MODELS: dict[str, object] = {}


def load_model(model_name: str):
    """One WhisperModel per name per process: loading takes seconds, so the app keeps it."""
    try:
        from faster_whisper import WhisperModel
    except ImportError as e:
        raise VoiceError('faster-whisper is not installed; run: pip install -e ".[voice]"') from e
    if model_name not in _MODELS:
        try:
            _MODELS[model_name] = WhisperModel(model_name, device="cpu", compute_type="int8")
        except Exception as e:  # noqa: BLE001 - the first run downloads the model; say so plainly
            raise VoiceError(
                f"could not load the '{model_name}' model ({e}). The first run needs the internet "
                "to download it once; afterwards it runs offline."
            ) from e
    return _MODELS[model_name]


def _words_of(segments) -> tuple[list[dict], list[str]]:
    words, parts = [], []
    for seg in segments:
        parts.append(seg.text.strip())
        for w in seg.words or []:
            words.append(
                {
                    "w": w.word.strip(),
                    "start": round(float(w.start), 2),
                    "end": round(float(w.end), 2),
                }
            )
    return words, parts


def transcribe_whisper(audio, model_name: str) -> dict:
    model = load_model(model_name)
    segments, info = model.transcribe(audio[:, 0], word_timestamps=True, vad_filter=True)
    words, parts = _words_of(segments)
    return {"text": " ".join(parts).strip(), "words": words, "language": info.language}


def transcribe_file(path: Path, model_name: str) -> dict:
    """Transcribe an audio file of any common format (the browser's webm/opus included)."""
    model = load_model(model_name)
    try:
        segments, info = model.transcribe(str(path), word_timestamps=True, vad_filter=True)
        words, parts = _words_of(segments)
    except Exception as e:  # noqa: BLE001
        raise VoiceError(f"could not decode or transcribe the recording ({e})") from e
    return {
        "text": " ".join(parts).strip(),
        "words": words,
        "language": info.language,
        "seconds": round(
            float(getattr(info, "duration", 0.0) or (words[-1]["end"] if words else 0.0)), 2
        ),
    }


# --- the record -----------------------------------------------------------------------------------


def write_inbox(
    paths: Paths,
    result: dict,
    *,
    seconds: float,
    model_label: str,
    keep: bool,
    audio=None,
    audio_bytes: bytes | None = None,
    audio_suffix: str = ".wav",
    transcribe_seconds: float = 0.0,
) -> dict:
    """inbox/latest.json and latest.txt, and the kept audio if asked."""
    recorded_at = datetime.now(UTC).replace(microsecond=0)
    record = {
        "text": result.get("text", ""),
        "words": result.get("words", []),
        "language": result.get("language"),
        "duration_seconds": round(seconds, 2),
        "recorded_at": recorded_at.isoformat(),
        "model": model_label,
        "transcribe_seconds": round(transcribe_seconds, 1),
        "audio_path": None,
    }
    paths.inbox.mkdir(exist_ok=True)
    if keep and (audio is not None or audio_bytes is not None):
        stamp = recorded_at.strftime("%Y-%m-%dT%H-%M-%S")
        if audio is not None:
            audio_file = paths.inbox / f"{stamp}.wav"
            write_wav(audio_file, audio)
        else:
            audio_file = paths.inbox / f"{stamp}{audio_suffix}"
            audio_file.write_bytes(audio_bytes or b"")
        record["audio_path"] = audio_file.relative_to(paths.root).as_posix()
    (paths.inbox / "latest.json").write_text(
        json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (paths.inbox / "latest.txt").write_text(record["text"], encoding="utf-8")
    return record
