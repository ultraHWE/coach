"""Progress > Grader trust and Scheduler internals.

Grader trust: how often the grader agrees with your own marks (the hand-graded set, which every
per-criterion dispute adds to), the benchmark runs over time, a warning when the grader changed
since the last run, and the low-confidence grades waiting for a re-grade. Scheduler internals:
every schedule item with its FSRS stability, difficulty and recall (the brief's advanced view)."""

from __future__ import annotations

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from ... import benchmark, configedit, records, scheduler
from ...config import load_coach, setting
from ...grade import evidence_mode, withdrawn_marks
from ...providers import ProviderError, build_provider
from .common import paths_of, render

router = APIRouter()


def dispute_agreement(paths) -> dict:
    """From every dispute with per-criterion marks: how many marks the grader and you agreed on."""
    marks = agreed = disputes = 0
    for a in records.list_attempts(paths):
        g = a.grading or {}
        mine = g.get("dispute_marks")
        if not mine:
            continue
        disputes += 1
        history = a.data.get("grading_history") or []
        original = history[0] if history else g
        grader = {m.get("id"): m.get("mark") for m in original.get("marks") or []}
        for cid, mark in mine.items():
            if cid in grader:
                marks += 1
                agreed += grader[cid] == mark
    return {
        "disputes": disputes,
        "marks": marks,
        "agreed": agreed,
        "rate": round(agreed / marks, 3) if marks else None,
    }


@router.get("/grader", response_class=HTMLResponse)
def grader_page(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    cfg = load_coach(paths)
    try:
        provider = build_provider(paths, "grader")
        current, problem = provider.label, None
        evidence_now = evidence_mode(cfg, provider)
    except ProviderError as e:
        current, problem, evidence_now = None, str(e), None
    runs = benchmark.history(paths)
    last = runs[-1] if runs else None
    changed = bool(last and current and last["grader"] != current)
    folder = paths.root / "benchmark" / "transcripts"
    hand_graded = (
        sorted(f.name for f in folder.glob("*.user_marks.json")) if folder.is_dir() else []
    )
    low = [
        a
        for a in records.list_attempts(paths)
        if (a.grading or {}).get("low_confidence") and not (a.grading or {}).get("disputed")
    ]
    withdrawn = []
    for a in records.list_attempts(paths):
        ids = withdrawn_marks(a.grading) if not (a.grading or {}).get("disputed") else []
        if ids:
            withdrawn.append({"attempt": a, "ids": ids})
    return render(
        request,
        "grader.html",
        evidence=str(setting(cfg, "grading.evidence", "auto")),
        evidence_now=evidence_now,
        withdrawn=withdrawn[:20],
        withdrawn_total=len(withdrawn),
        current=current,
        problem=problem,
        runs=list(reversed(runs)),
        last=last,
        changed=changed,
        hand_graded=hand_graded,
        disputes=dispute_agreement(paths),
        low=low[:20],
    )


@router.post("/grader/evidence")
def evidence_save(request: Request, evidence: str = Form("auto")) -> RedirectResponse:
    """How the grader points at the learner's words: quotes, numbered sentences, or automatic."""
    from .settings import _back, _reload

    paths = paths_of(request)
    if evidence not in ("auto", "quotes", "labels"):
        return _back("/grader", "Unknown evidence setting.", ok=False)
    try:
        configedit.set_value(paths.config_coach, "grading.evidence", evidence)
    except configedit.ConfigEditError as e:
        return _back("/grader", str(e), ok=False)
    _reload(request)
    return _back("/grader", "Saved. It applies from the next grade; run the check to measure it.")


@router.get("/advanced", response_class=HTMLResponse)
def advanced(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    cfg = load_coach(paths)
    data = scheduler.load_schedule(paths, cfg)
    sched = scheduler.make_scheduler(cfg, data)
    now = scheduler.now_utc()
    index = records.concept_index(records.list_concepts(paths))
    rows = []
    for it in sorted(data.get("items") or [], key=lambda i: str(i.get("due") or "")):
        rows.append(
            {
                "key": it.get("key"),
                "type": it.get("item_type"),
                "name": index[it["key"]].name if it.get("key") in index else it.get("key"),
                "state": it.get("state"),
                "due": it.get("due"),
                "stability": it.get("stability"),
                "difficulty": it.get("difficulty"),
                "recall": scheduler.retrievability(sched, it, now),
                "reps": it.get("reps", 0),
                "lapses": it.get("lapses", 0),
                "cold_passes": it.get("cold_passes", 0),
            }
        )
    return render(
        request,
        "advanced.html",
        rows=rows,
        retention=data.get("desired_retention")
        or (cfg.get("scheduler") or {}).get("desired_retention"),
        parameters=bool(data.get("fsrs_parameters")),
    )
