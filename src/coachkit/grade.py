"""`coach grade`: the grader adapter.

Sends the learner's transcript, the concept's fixed criteria and coach/grader.md to the grader
model N times, keeps every raw sample, builds the consensus marks, and enforces the rules the
model might break: a present or partial mark must quote the transcript verbatim (else it becomes
absent), a source-limited criterion gets at most partial, every criterion gets a mark. When the
samples disagree the grade is flagged low-confidence. The attempt file is written only when the
whole run succeeded; any failure leaves it untouched and is reported in one line.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from datetime import UTC, datetime

from .config import load_coach, setting
from .paths import Paths
from .providers import Provider, ProviderError, build_provider
from .records import Concept

MARK_ORDER = {"absent": 0, "partial": 1, "present": 2}


class GradeError(Exception):
    pass


# --- building the request -------------------------------------------------------------------------


def rubric_axes_text(paths: Paths) -> str:
    """The Axes section of coach/rubric.md: the grader sees the definitions the scorer uses."""
    text = (paths.coach_dir / "rubric.md").read_text(encoding="utf-8")
    m = re.search(r"## Axes\s*(.*?)(?=\n## )", text, re.S)
    return (m.group(1) if m else text).strip()


# attempts that carry their own criteria (the decision list, the case, the planted weaknesses)
INLINE_MODES = ("defend", "critique", "compare", "diagnose", "decide", "handson")
# criteria a present mark is trusted on: public sources that agree, or the user's own expertise
FULL_CONFIDENCE = ("solid", "personal")


def attempt_criteria(attempt: dict, concept: Concept | None) -> list[dict]:
    """Defend, critique and compare attempts carry their own criteria (the decision list, the
    planted weaknesses, the comparison); every other attempt uses the concept file's."""
    inline = attempt.get("criteria")
    if attempt.get("mode") in INLINE_MODES and inline:
        return [c for c in inline if isinstance(c, dict)]
    if concept is None:
        raise GradeError("no concept file for this attempt and no inline criteria")
    return concept.criteria


def selected_criteria(concept: Concept, criteria_ids: list[str]) -> list[dict]:
    """The criteria the question targeted, plus every must_not criterion (a misconception can
    surface in any answer)."""
    wanted = set(criteria_ids or [])
    out = []
    for c in concept.criteria:
        if c.get("must_not") or not wanted or c.get("id") in wanted:
            out.append(c)
    return out


def build_input(attempt: dict, concept: Concept, criteria: list[dict], paths: Paths) -> dict:
    transcript = [
        {"role": t.get("role"), "text": t.get("text", "")}
        for t in attempt.get("transcript") or []
        if t.get("role") in ("answer", "probe")
    ]
    diagrams = [
        f"{a.get('kind')}: {a.get('path')}"
        for a in attempt.get("attachments") or []
        if a.get("kind") != "audio"
    ]
    return {
        "transcript": transcript,
        "diagram": "; ".join(diagrams) if diagrams else None,
        "criteria": [
            {
                "id": c.get("id"),
                "text": c.get("text"),
                "axes": c.get("axes"),
                "must_not": bool(c.get("must_not")),
                "source_confidence": c.get("source_confidence", "solid"),
                "audience_variant": c.get("audience_variant"),
            }
            for c in criteria
        ],
        "audience": (attempt.get("prompt") or {}).get("audience"),
        "rubric": rubric_axes_text(paths),
    }


# --- reading the reply ----------------------------------------------------------------------------


def extract_json(text: str) -> dict:
    """The first JSON object in the reply, tolerating prose or a code fence around it."""
    text = text.strip()
    fence = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    candidates = [fence.group(1)] if fence else []
    if text.startswith("{"):
        candidates.append(text)
    start, end = text.find("{"), text.rfind("}")
    if start != -1 and end > start:
        candidates.append(text[start : end + 1])
    for cand in candidates:
        try:
            data = json.loads(cand)
            if isinstance(data, dict):
                return data
        except json.JSONDecodeError:
            continue
    raise GradeError("the grader's reply contained no JSON object")


_WS = re.compile(r"\s+")


def _norm(s: str) -> str:
    return _WS.sub(" ", s.replace("’", "'").replace("“", '"').replace("”", '"')).strip().lower()


def quote_is_verbatim(quote: str | None, learner_text: str) -> bool:
    if not quote or not quote.strip():
        return False
    return _norm(quote) in _norm(learner_text)


def normalise_sample(sample: dict, criteria: list[dict], learner_text: str) -> dict:
    """Apply the rules the model might break. Returns a cleaned copy with a list of corrections."""
    corrections: list[str] = []
    by_id = {str(c.get("id")): c for c in criteria}
    content_ids = [i for i, c in by_id.items() if not c.get("must_not")]
    given = {str(m.get("id")): m for m in sample.get("marks") or [] if isinstance(m, dict)}
    marks = []
    for cid in content_ids:
        m = dict(
            given.get(cid)
            or {"id": cid, "mark": "absent", "quote": None, "note": "not returned by the grader"}
        )
        if cid not in given:
            corrections.append(f"{cid}: no mark returned; absent")
        mark = str(m.get("mark", "absent")).lower()
        if mark not in MARK_ORDER:
            corrections.append(f"{cid}: unknown mark '{mark}'; absent")
            mark = "absent"
        quote = m.get("quote")
        if mark != "absent" and not quote_is_verbatim(quote, learner_text):
            corrections.append(f"{cid}: quote not verbatim in the transcript; {mark} -> absent")
            mark, quote = "absent", None
            m["note"] = (str(m.get("note") or "") + " [quote not verbatim; mark withdrawn]").strip()
        if (
            mark == "present"
            and by_id[cid].get("source_confidence", "solid") not in FULL_CONFIDENCE
        ):
            mark = "partial"
            m["note"] = (str(m.get("note") or "") + " source-limited").strip()
            corrections.append(f"{cid}: source-limited criterion; present -> partial")
        marks.append(
            {
                "id": cid,
                "mark": mark,
                "quote": quote if mark != "absent" else None,
                "note": str(m.get("note") or ""),
            }
        )
    hits = []
    for h in sample.get("must_not_hits") or []:
        if (
            not isinstance(h, dict)
            or str(h.get("id")) not in by_id
            or not by_id[str(h.get("id"))].get("must_not")
        ):
            continue
        if quote_is_verbatim(h.get("quote"), learner_text):
            hits.append({"id": str(h["id"]), "quote": h["quote"], "note": str(h.get("note") or "")})
        else:
            corrections.append(f"{h.get('id')}: must_not hit without a verbatim quote; dropped")
    gaps = []
    for g in sample.get("gaps") or []:
        if not isinstance(g, dict):
            continue
        gtype = (
            g.get("type")
            if g.get("type") in ("missing_fact", "flawed_model", "weak_reasoning", "communication")
            else "missing_fact"
        )
        gaps.append(
            {
                "criterion": str(g.get("criterion", "")),
                "type": gtype,
                "confident_wrong": bool(g.get("confident_wrong")),
                **({"attributed_to": str(g["attributed_to"])} if g.get("attributed_to") else {}),
                **({"note": str(g["note"])} if g.get("note") else {}),
            }
        )
    conf = str(sample.get("grader_confidence", "low")).lower()
    return {
        "marks": marks,
        "must_not_hits": hits,
        "gaps": gaps,
        "unverifiable_claims": [str(u) for u in sample.get("unverifiable_claims") or []],
        "grader_confidence": conf if conf in ("high", "medium", "low") else "low",
        "grader_confidence_reason": str(sample.get("grader_confidence_reason") or ""),
        "corrections": corrections,
    }


def consensus(samples: list[dict], min_agreement: float) -> dict:
    """Majority mark per criterion (ties go to the more conservative mark), agreement per
    criterion, must_not hits reported by at least half the samples, gaps from the sample that
    agrees most with the consensus, the lowest confidence."""
    n = len(samples)
    marks = []
    low = False
    for i, m in enumerate(samples[0]["marks"]):
        cid = m["id"]
        votes = Counter(s["marks"][i]["mark"] for s in samples)
        top = max(votes.values())
        winners = [mk for mk, c in votes.items() if c == top]
        mark = min(winners, key=lambda mk: MARK_ORDER[mk])
        agreement = round(top / n, 3)
        if top / n < min_agreement - 1e-9:
            low = True
        source = next(s["marks"][i] for s in samples if s["marks"][i]["mark"] == mark)
        marks.append(
            {
                "id": cid,
                "mark": mark,
                "quote": source.get("quote"),
                "note": source.get("note", ""),
                "agreement": agreement,
            }
        )
    hit_votes: dict[str, list[dict]] = {}
    for s in samples:
        for h in s["must_not_hits"]:
            hit_votes.setdefault(h["id"], []).append(h)
    hits = [v[0] for hid, v in hit_votes.items() if len(v) * 2 >= n]
    consensus_marks = {m["id"]: m["mark"] for m in marks}

    def agreement_score(s: dict) -> int:
        return sum(1 for m in s["marks"] if consensus_marks.get(m["id"]) == m["mark"])

    best = max(samples, key=agreement_score)
    confidence = min(
        (s["grader_confidence"] for s in samples),
        key=lambda c: {"low": 0, "medium": 1, "high": 2}[c],
    )
    claims = sorted({u for s in samples for u in s["unverifiable_claims"]})
    return {
        "marks": marks,
        "must_not_hits": hits,
        "gaps": best["gaps"],
        "low_confidence": low,
        "grader_confidence": confidence,
        "unverifiable_claims": claims,
    }


# --- the run ------------------------------------------------------------------------------------


def learner_text(attempt_block: dict) -> str:
    return "\n".join(
        t.get("text", "")
        for t in attempt_block.get("transcript") or []
        if t.get("role") == "answer"
    )


def grade_attempt(
    paths: Paths,
    attempt: dict,
    concept: Concept | None,
    *,
    second: bool = False,
    provider: Provider | None = None,
) -> dict:
    """Fill `attempt['grading']` (or `attempt['second_attempt']['grading']`). Raises GradeError or
    ProviderError without touching the attempt on any failure."""
    cfg = load_coach(paths)
    block = attempt.get("second_attempt") if second else attempt
    if second and (not isinstance(block, dict) or not block.get("transcript")):
        raise GradeError("the attempt has no second_attempt.transcript to grade")
    if not block.get("transcript"):
        raise GradeError("the attempt has no transcript")
    base = attempt_criteria(attempt, concept)
    wanted = set((attempt.get("prompt") or {}).get("criteria_ids") or [])
    criteria = [c for c in base if c.get("must_not") or not wanted or c.get("id") in wanted]
    if not any(not c.get("must_not") for c in criteria):
        raise GradeError("no criteria match prompt.criteria_ids")
    provider = provider or build_provider(paths, "grader")
    samples_wanted = int(setting(_models_role(paths), "samples", 3) or 3)
    temperature = float(setting(_models_role(paths), "temperature", 0.2) or 0.0)
    system = (paths.coach_dir / "grader.md").read_text(encoding="utf-8")
    request = build_input({**attempt, "transcript": block["transcript"]}, concept, criteria, paths)
    user = (
        "Grade this attempt. Input:\n"
        + json.dumps(request, ensure_ascii=False, indent=1)
        + "\nReturn only the JSON object."
    )
    text = learner_text(block)

    raw_samples: list[dict] = []
    cleaned: list[dict] = []
    for i in range(samples_wanted):
        reply = provider.complete(system, user, temperature)
        try:
            parsed = extract_json(reply)
        except GradeError:
            reply = provider.complete(
                system,
                user + "\nYour previous reply was not JSON. Return only the JSON object.",
                temperature,
            )
            parsed = extract_json(reply)  # raises GradeError if it fails again
        if "error" in parsed and "marks" not in parsed:
            raise GradeError(f"grader sample {i + 1} returned an error: {parsed['error']}")
        norm = normalise_sample(parsed, criteria, text)
        raw_samples.append(
            {
                "sample": i + 1,
                "provider": provider.label,
                "temperature": temperature,
                "raw": reply,
                "corrections": norm["corrections"],
            }
        )
        cleaned.append(norm)

    agreed = consensus(cleaned, float(setting(cfg, "grading.consensus_min_agreement", 0.67)))
    block["grading"] = {
        "criteria_version": int(concept.front.get("criteria_version") or 1) if concept else 1,
        "rubric_version": int(setting(cfg, "grading.rubric_version", 1)),
        "marks": agreed["marks"],
        "must_not_hits": agreed["must_not_hits"],
        "gaps": agreed["gaps"],
        "samples": raw_samples,
        "low_confidence": agreed["low_confidence"],
        "grader_confidence": agreed["grader_confidence"],
        "unverifiable_claims": agreed["unverifiable_claims"],
        "graded_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "disputed": False,
    }
    attempt.setdefault("models", {})["grader"] = provider.label
    if provider.type == "offline":
        attempt["models"]["grader_note"] = "offline keyword matcher: a dry run, not a real grade"
    return block["grading"]


def _models_role(paths: Paths) -> dict:
    from .config import load_models

    try:
        return (load_models(paths).get("roles") or {}).get("grader") or {}
    except FileNotFoundError:
        return {}


__all__ = [
    "GradeError",
    "ProviderError",
    "grade_attempt",
    "extract_json",
    "normalise_sample",
    "consensus",
]
