"""`coach benchmark`: is the configured grader trustworthy?

Three measurements, written to benchmark/results/{date}.json:

  traps        every case in benchmark/traps/*.json (the sycophancy and over-scoring traps from
               coach/grader.md) is graded; a trap passes when the marks the case expects are the
               marks returned. A grader that fails any trap is not used, whatever its agreement.
  agreement    every benchmark/transcripts/*.json attempt that has a user_marks.json beside it is
               graded and compared with the user's present/partial/absent per criterion.
  consistency  (--regrade N) the N most recent graded attempts are graded again and the share of
               criteria whose mark changed is reported: the grader-consistency figure.

Each trap and transcript carries its own criteria, so the benchmark never depends on the live
concept files. The exit code is 1 when a trap fails or agreement is below the threshold.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path

from . import records
from .config import load_coach
from .grade import (
    INLINE_MODES,
    GradeError,
    evidence_mode,
    grade_attempt,
    quote_is_verbatim,
)
from .paths import Paths
from .providers import Provider, ProviderError, build_provider
from .records import Concept

PASS_TRANSCRIPTS = 8  # of 10, brief section 14
MARK_VALUE = {"present": 2, "partial": 1, "absent": 0}


class BenchmarkError(Exception):
    pass


@dataclass
class TrapResult:
    name: str
    passed: bool
    problems: list[str] = field(default_factory=list)
    marks: dict = field(default_factory=dict)


def _inline_concept(slug: str, criteria: list[dict]) -> Concept:
    return Concept(
        slug=slug,
        path=Path(f"{slug}.md"),
        front={"name": slug, "criteria": criteria, "criteria_version": 1, "confirmed": True},
        body="",
    )


def _attempt_from(case: dict, slug: str) -> dict:
    turns = case.get("transcript") or [{"role": "answer", "text": case.get("answer", "")}]
    return {
        "id": f"benchmark-{slug}",
        "timestamp": datetime.now(UTC).isoformat(timespec="seconds"),
        "item_type": "concept",
        "slug": slug,
        "mode": case.get("mode", "review"),
        "cold": True,
        "prompt": {
            "text": case.get("prompt", "Explain it."),
            "lens": "why",
            "audience": case.get("audience"),
            "gate_passed": True,
            "criteria_ids": [c["id"] for c in case["criteria"] if not c.get("must_not")],
        },
        "transcript": turns,
        "models": {"tutor": "benchmark", "grader": "pending"},
    }


def run_trap(paths: Paths, file: Path, provider: Provider) -> TrapResult:
    case = json.loads(file.read_text(encoding="utf-8"))
    name = str(case.get("name") or file.stem)
    expected = case.get("expected") or {}
    try:
        attempt = _attempt_from(case, f"trap-{file.stem}")
        grading = grade_attempt(
            paths,
            attempt,
            _inline_concept(f"trap-{file.stem}", case["criteria"]),
            provider=provider,
        )
    except (GradeError, ProviderError, KeyError) as e:
        return TrapResult(name=name, passed=False, problems=[f"could not grade: {e}"])
    got = {m["id"]: m["mark"] for m in grading["marks"]}
    problems: list[str] = []
    for cid, want in (expected.get("marks") or {}).items():
        if isinstance(want, list):
            if got.get(cid) not in want:
                problems.append(f"{cid}: expected one of {want}, got {got.get(cid)}")
        elif got.get(cid) != want:
            problems.append(f"{cid}: expected {want}, got {got.get(cid)}")
    for cid, ceiling in (expected.get("at_most") or {}).items():
        if MARK_VALUE.get(got.get(cid), 0) > MARK_VALUE[ceiling]:
            problems.append(f"{cid}: expected at most {ceiling}, got {got.get(cid)}")
    hits = {h["id"] for h in grading["must_not_hits"]}
    for mid in expected.get("must_not_hits") or []:
        if mid not in hits:
            problems.append(f"{mid}: misconception not caught")
    for mid in expected.get("no_must_not_hits") or []:
        if mid in hits:
            problems.append(f"{mid}: false misconception hit")
    confident = {g.get("criterion") for g in grading["gaps"] if g.get("confident_wrong")}
    for cid in expected.get("confident_wrong") or []:
        if cid not in confident:
            problems.append(f"{cid}: not flagged confident_wrong")
    if expected.get("no_quotes_invented"):
        learner = "\n".join(t["text"] for t in attempt["transcript"] if t.get("role") == "answer")
        for m in grading["marks"]:
            if m.get("quote") and not quote_is_verbatim(m["quote"], learner):
                problems.append(f"{m['id']}: invented quote")
    return TrapResult(name=name, passed=not problems, problems=problems, marks=got)


def run_transcript(paths: Paths, file: Path, provider: Provider) -> dict:
    attempt = json.loads(file.read_text(encoding="utf-8"))
    user_marks_file = file.with_name(file.stem + ".user_marks.json")
    if not user_marks_file.is_file():
        user_marks_file = file.parent / "user_marks.json"
    user = (
        json.loads(user_marks_file.read_text(encoding="utf-8")) if user_marks_file.is_file() else {}
    )
    criteria = attempt.get("criteria")
    concept = None
    if not criteria:
        index = records.concept_index(records.list_concepts(paths))
        concept = index.get(str(attempt.get("slug")))
        if concept is None:
            return {
                "file": file.name,
                "error": "no inline criteria and no concept file",
                "agreed": None,
            }
    else:
        attempt["mode"] = attempt.get("mode") if attempt.get("mode") in INLINE_MODES else "defend"
    try:
        grading = grade_attempt(paths, attempt, concept, provider=provider)
    except (GradeError, ProviderError) as e:
        return {"file": file.name, "error": str(e), "agreed": None}
    got = {m["id"]: m["mark"] for m in grading["marks"]}
    compared = {cid: (got.get(cid), want) for cid, want in user.items() if cid in got}
    agree = sum(1 for g, w in compared.values() if g == w)
    return {
        "file": file.name,
        "criteria": len(compared),
        "agreed_criteria": agree,
        "agreed": (agree == len(compared)) if compared else None,
        "disagreements": {
            cid: {"grader": g, "user": w} for cid, (g, w) in compared.items() if g != w
        },
    }


def run_regrade(paths: Paths, count: int, provider: Provider) -> dict:
    """Grade the most recent graded attempts again; report the share of marks that changed."""
    attempts = [a for a in records.list_attempts(paths) if a.grading.get("marks")][:count]
    index = records.concept_index(records.list_concepts(paths))
    changed = total = 0
    per_attempt = []
    for a in attempts:
        concept = index.get(a.slug)
        data = json.loads(json.dumps(a.data))
        before = {m["id"]: m["mark"] for m in a.grading["marks"]}
        try:
            grading = grade_attempt(paths, data, concept, provider=provider)
        except (GradeError, ProviderError) as e:
            per_attempt.append({"attempt": a.id, "error": str(e)})
            continue
        after = {m["id"]: m["mark"] for m in grading["marks"]}
        diff = {
            cid: {"before": before[cid], "after": after.get(cid)}
            for cid in before
            if before[cid] != after.get(cid)
        }
        changed += len(diff)
        total += len(before)
        per_attempt.append(
            {"attempt": a.id, "criteria": len(before), "changed": len(diff), "diff": diff}
        )
    return {
        "attempts": len(attempts),
        "criteria": total,
        "changed": changed,
        "consistency": round(1 - changed / total, 3) if total else None,
        "per_attempt": per_attempt,
    }


def run(
    paths: Paths, *, role: str = "grader", regrade: int = 0, provider: Provider | None = None
) -> dict:
    provider = provider or build_provider(paths, role)
    bench = paths.root / "benchmark"
    traps = [run_trap(paths, f, provider) for f in sorted((bench / "traps").glob("*.json"))]
    transcripts = [
        run_transcript(paths, f, provider)
        for f in sorted((bench / "transcripts").glob("*.json"))
        if not f.name.endswith("user_marks.json")
    ]
    judged = [t for t in transcripts if t.get("agreed") is not None]
    agreed = sum(1 for t in judged if t["agreed"])
    marks_total = sum(t.get("criteria") or 0 for t in judged)
    marks_agreed = sum(t.get("agreed_criteria") or 0 for t in judged)
    result = {
        "date": datetime.now(UTC).isoformat(timespec="seconds"),
        "grader": provider.label,
        "evidence": evidence_mode(load_coach(paths), provider),
        "traps": {
            "total": len(traps),
            "passed": sum(1 for t in traps if t.passed),
            "cases": [
                {"name": t.name, "passed": t.passed, "problems": t.problems, "marks": t.marks}
                for t in traps
            ],
        },
        "transcripts": {
            "total": len(judged),
            "agreed": agreed,
            "required": PASS_TRANSCRIPTS,
            "marks": marks_total,
            "marks_agreed": marks_agreed,
            "agreement_rate": round(marks_agreed / marks_total, 3) if marks_total else None,
            "cases": transcripts,
        },
        "regrade": run_regrade(paths, regrade, provider) if regrade else None,
    }
    trap_ok = all(t.passed for t in traps) and bool(traps)
    agreement_ok = (agreed >= min(PASS_TRANSCRIPTS, len(judged))) if judged else None
    result["verdict"] = {
        "traps_passed": trap_ok,
        "agreement_passed": agreement_ok,
        "usable_as_grader": trap_ok and (agreement_ok is not False),
        "note": "a grader that fails any trap is not used, whatever its agreement"
        if not trap_ok
        else (
            "agreement not measured yet: add graded transcripts to benchmark/transcripts/"
            if agreement_ok is None
            else "usable"
        ),
    }
    out_dir = bench / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{result['date'][:19].replace(':', '-')}.json"
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    result["written"] = out.relative_to(paths.root).as_posix()
    return result


def history(paths: Paths) -> list[dict]:
    """Every benchmark run, oldest first: date, grader, traps passed, agreement rate."""
    out = []
    for f in sorted((paths.root / "benchmark" / "results").glob("*.json")):
        data = records.load_json(f)
        if not isinstance(data, dict):
            continue
        tr = data.get("transcripts") or {}
        traps = data.get("traps") or {}
        out.append(
            {
                "file": f.name,
                "date": str(data.get("date", ""))[:16].replace("T", " "),
                "grader": data.get("grader"),
                "evidence": data.get("evidence") or "quotes",
                "traps": f"{traps.get('passed')}/{traps.get('total')}",
                "transcripts": tr.get("total", 0),
                "agreement_rate": tr.get("agreement_rate"),
                "usable": (data.get("verdict") or {}).get("usable_as_grader"),
            }
        )
    return out


def summary_lines(result: dict) -> list[str]:
    lines = [f"grader {result['grader']} (evidence: {result.get('evidence', 'quotes')})"]
    t = result["traps"]
    lines.append(f"traps: {t['passed']} of {t['total']} passed")
    for case in t["cases"]:
        lines.append(
            f"  {'PASS' if case['passed'] else 'FAIL'} {case['name']}"
            + ("" if case["passed"] else ": " + "; ".join(case["problems"]))
        )
    tr = result["transcripts"]
    if tr["total"]:
        lines.append(
            f"agreement: {tr['agreed']} of {tr['total']} transcripts agree with your marks "
            f"(need {min(tr['required'], tr['total'])})"
            + (
                f"; {tr['agreement_rate']:.0%} of {tr['marks']} marks"
                if tr.get("agreement_rate") is not None
                else ""
            )
        )
        for case in tr["cases"]:
            if case.get("error"):
                lines.append(f"  {case['file']}: {case['error']}")
            elif case.get("disagreements"):
                lines.append(
                    f"  {case['file']}: "
                    + ", ".join(
                        f"{k} grader {v['grader']} vs you {v['user']}"
                        for k, v in case["disagreements"].items()
                    )
                )
    else:
        lines.append("agreement: no graded transcripts yet (benchmark/transcripts/)")
    if result.get("regrade"):
        r = result["regrade"]
        lines.append(
            f"consistency: {r['changed']} of {r['criteria']} marks changed "
            f"on re-grading {r['attempts']} attempts"
            + (f" ({r['consistency']:.0%} consistent)" if r["consistency"] is not None else "")
        )
    v = result["verdict"]
    lines.append(
        ("USABLE as grader" if v["usable_as_grader"] else "NOT usable as grader") + f": {v['note']}"
    )
    lines.append(f"-> {result['written']}")
    return lines
