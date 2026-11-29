"""`coach metrics`: speech metrics from the timed transcript, by code, never by a model.

From the `words` timings on the attempt's spoken turns: words per minute, filler words, hedge
phrases, long pauses, time to the first key point, answer length. The pause before the first
word is excluded. Every flagged word or pause carries its position so the app can show it in
context, and a flag the user dismissed stays dismissed across recomputation and is left out of
the counts. Shown as trends, never folded into the grade.
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path

from .config import load_coach, setting
from .paths import Paths

_WORD = re.compile(r"[a-z0-9']+")


class MetricsError(Exception):
    pass


def _clean(w: str) -> str:
    return "".join(_WORD.findall(w.lower()))


def spoken_words(attempt: dict) -> list[dict]:
    """Every timed word across the learner's spoken turns, in order, with the turn index."""
    out = []
    for i, turn in enumerate(attempt.get("transcript") or []):
        if turn.get("role") != "answer" or not turn.get("words"):
            continue
        for w in turn["words"]:
            try:
                out.append(
                    {
                        "w": str(w["w"]),
                        "start": float(w["start"]),
                        "end": float(w["end"]),
                        "turn": i,
                    }
                )
            except (KeyError, TypeError, ValueError):
                continue
    return out


def _phrase_hits(words: list[dict], phrases: list[str]) -> list[tuple[int, int, str]]:
    """(start index, length, phrase) for every occurrence of a phrase (one or more words)."""
    cleaned = [_clean(w["w"]) for w in words]
    hits = []
    for phrase in phrases:
        parts = [_clean(p) for p in str(phrase).split()]
        if not parts:
            continue
        n = len(parts)
        for i in range(len(cleaned) - n + 1):
            if cleaned[i : i + n] == parts:
                hits.append((i, n, str(phrase)))
    return sorted(hits)


def _first_key_point(attempt: dict, words: list[dict]) -> float | None:
    """The start time of the first quoted present or partial mark, found in the timed words."""
    marks = (attempt.get("grading") or {}).get("marks") or []
    quotes = [
        str(m["quote"]) for m in marks if m.get("quote") and m.get("mark") in ("present", "partial")
    ]
    if not quotes or not words:
        return None
    cleaned = [_clean(w["w"]) for w in words]
    best = None
    for q in quotes:
        parts = [_clean(p) for p in q.split() if _clean(p)]
        if not parts:
            continue
        n = min(len(parts), 4)  # the first few words are enough to locate the quote
        for i in range(len(cleaned) - n + 1):
            if cleaned[i : i + n] == parts[:n]:
                t = words[i]["start"]
                best = t if best is None else min(best, t)
                break
    return best


def compute(attempt: dict, cfg: dict) -> dict:
    words = spoken_words(attempt)
    if not words:
        raise MetricsError(
            "no word timings on any spoken turn; typed attempts have no speech metrics"
        )
    fillers = [str(f) for f in setting(cfg, "speech_metrics.filler_words", []) or []]
    hedges = [str(h) for h in setting(cfg, "speech_metrics.hedge_phrases", []) or []]
    long_pause = float(setting(cfg, "speech_metrics.long_pause_seconds", 2.0))

    first_start = words[0]["start"]  # the leading pause is excluded
    last_end = max(w["end"] for w in words)
    answer_seconds = max(0.0, last_end - first_start)
    previous = {
        (f.get("kind"), f.get("text"), round(float(f.get("start", 0)), 2)): bool(f.get("dismissed"))
        for f in (attempt.get("speech_metrics") or {}).get("flagged") or []
    }

    flagged = []
    for i, n, phrase in _phrase_hits(words, fillers):
        flagged.append(
            {
                "kind": "filler",
                "text": phrase,
                "start": words[i]["start"],
                "end": words[i + n - 1]["end"],
            }
        )
    for i, n, phrase in _phrase_hits(words, hedges):
        flagged.append(
            {
                "kind": "hedge",
                "text": phrase,
                "start": words[i]["start"],
                "end": words[i + n - 1]["end"],
            }
        )
    for a, b in zip(words, words[1:], strict=False):
        if a["turn"] != b["turn"]:
            continue  # a probe sat between these words
        gap = b["start"] - a["end"]
        if gap >= long_pause:
            flagged.append(
                {
                    "kind": "pause",
                    "text": f"{gap:.1f}s before '{b['w']}'",
                    "start": a["end"],
                    "end": b["start"],
                }
            )
    flagged.sort(key=lambda f: (f["start"], f["kind"]))
    for f in flagged:
        f["start"] = round(f["start"], 2)
        f["end"] = round(f["end"], 2)
        f["dismissed"] = previous.get((f["kind"], f["text"], f["start"]), False)
    live = [f for f in flagged if not f["dismissed"]]
    minutes = answer_seconds / 60 if answer_seconds > 0 else 0
    return {
        "words_per_minute": round(len(words) / minutes, 1) if minutes else 0.0,
        "filler_count": sum(1 for f in live if f["kind"] == "filler"),
        "hedge_count": sum(1 for f in live if f["kind"] == "hedge"),
        "long_pauses": sum(1 for f in live if f["kind"] == "pause"),
        "seconds_to_first_key_point": (
            round(t - first_start, 2)
            if (t := _first_key_point(attempt, words)) is not None
            else None
        ),
        "answer_seconds": round(answer_seconds, 2),
        "word_count": len(words),
        "leading_pause_seconds": round(first_start, 2),
        "flagged": flagged,
    }


def dismiss(attempt: dict, number: int) -> dict:
    """Mark the Nth flag (1-based, in display order) dismissed and recompute the counts."""
    flags = (attempt.get("speech_metrics") or {}).get("flagged") or []
    if not 1 <= number <= len(flags):
        raise MetricsError(f"there is no flag number {number}; the attempt has {len(flags)}")
    flags[number - 1]["dismissed"] = True
    return flags[number - 1]


def attach_audio(paths: Paths, attempt_file: Path, attempt: dict, audio: str) -> str:
    """Move a kept recording from inbox/ to sit beside the attempt and record it."""
    src = Path(audio)
    if not src.is_absolute():
        src = paths.root / src
    if not src.is_file():
        raise MetricsError(f"no such audio file: {audio}")
    dest = attempt_file.with_suffix(src.suffix.lower() or ".wav")
    if src.resolve() != dest.resolve():
        shutil.move(str(src), str(dest))
    rel = dest.relative_to(paths.root).as_posix()
    attachments = attempt.setdefault("attachments", [])
    if not any(a.get("kind") == "audio" and a.get("path") == rel for a in attachments):
        attachments.append({"kind": "audio", "path": rel})
    attempt["audio_kept"] = True
    return rel


def metrics_for(paths: Paths, attempt: dict) -> dict:
    cfg = load_coach(paths)
    result = compute(attempt, cfg)
    attempt["speech_metrics"] = result
    attempt.setdefault("audio_kept", False)
    return result
