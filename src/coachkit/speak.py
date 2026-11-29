"""`coach say`: read a question or the feedback aloud with the operating system's own voice.

Local text-to-speech through pyttsx3 (SAPI on Windows, NSSpeechSynthesizer on macOS, espeak on
Linux): one plain voice, no mannerisms, nothing leaves the PC. The agent calls it when
`session.read_feedback_aloud` is on; the app's "Read aloud" buttons use the browser's own
speech synthesis instead and never reach this module.
"""

from __future__ import annotations

from .config import load_coach, setting
from .paths import Paths


class SpeakError(Exception):
    pass


def say(text: str, *, rate: int | None = None, engine=None) -> int:
    """Speak the text and return the number of words spoken."""
    words = len(text.split())
    if not words:
        return 0
    if engine is None:
        try:
            import pyttsx3
        except ImportError as e:
            raise SpeakError('pyttsx3 is not installed; run: pip install -e ".[tts]"') from e
        try:
            engine = pyttsx3.init()
        except Exception as e:  # noqa: BLE001 - the OS voice may be missing or broken
            raise SpeakError(f"no text-to-speech voice is available ({e})") from e
    if rate:
        engine.setProperty("rate", int(rate))
    engine.say(text)
    engine.runAndWait()
    return words


def say_from_config(paths: Paths, text: str, engine=None) -> int:
    cfg = load_coach(paths)
    rate = setting(cfg, "session.speech_rate", None)
    return say(text, rate=int(rate) if rate else None, engine=engine)
