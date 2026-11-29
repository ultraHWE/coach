"""The transcription API behind the Session page's record button. The page records with the
browser's microphone and posts the clip; the server transcribes it on this PC with faster-whisper
(word timings), writes inbox/latest.json and answers with the text and the timings, which the page
puts in the answer box for the user to check before sending. Audio is kept only when asked."""

from __future__ import annotations

import logging
import tempfile
from pathlib import Path

from fastapi import APIRouter, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import JSONResponse, RedirectResponse

from ... import records, voice
from ...config import setting
from .common import paths_of

router = APIRouter()
log = logging.getLogger("coachkit.app.voice")


@router.get("/voice")
def voice_page() -> RedirectResponse:
    """The old Speak page: answering by voice now happens inside the session."""
    return RedirectResponse("/session", status_code=301)


@router.get("/api/voice/latest")
def latest(request: Request) -> JSONResponse:
    data = records.load_json(paths_of(request).inbox / "latest.json")
    if not isinstance(data, dict):
        raise HTTPException(status_code=404, detail="no recording yet")
    return JSONResponse(data)


@router.post("/api/voice")
async def transcribe(
    request: Request,
    audio: UploadFile = File(...),  # noqa: B008
    keep: str = Form(""),
) -> JSONResponse:
    paths = paths_of(request)
    settings = request.app.state.settings
    model = str(setting(settings, "app.voice_model", "small"))
    data = await audio.read()
    if len(data) < 1000:
        raise HTTPException(status_code=400, detail="The recording is empty or too short.")
    suffix = Path(audio.filename or "clip.webm").suffix or ".webm"
    transcriber = getattr(request.app.state, "transcriber", None) or (
        lambda p: voice.transcribe_file(p, model)
    )
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        tmp.write(data)
        tmp_path = Path(tmp.name)
    try:
        result = transcriber(tmp_path)
    except voice.VoiceError as e:
        raise HTTPException(status_code=503, detail=str(e)) from e
    except Exception as e:  # noqa: BLE001 - say what happened, never a bare 500
        log.exception("transcription failed")
        raise HTTPException(status_code=500, detail=f"transcription failed: {e}") from e
    finally:
        tmp_path.unlink(missing_ok=True)
    record = voice.write_inbox(
        paths,
        result,
        seconds=float(result.get("seconds") or 0.0),
        model_label=f"faster-whisper:{model}",
        keep=keep == "1",
        audio_bytes=data if keep == "1" else None,
        audio_suffix=suffix,
    )
    return JSONResponse(
        {
            "text": record["text"],
            "words": len(record["words"]),
            "timings": record["words"],
            "duration_seconds": record["duration_seconds"],
            "audio_path": record["audio_path"],
            "recorded_at": record["recorded_at"],
        }
    )
