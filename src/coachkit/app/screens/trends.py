"""Trends: rubric-axis scores from cold attempts only, marked where the grader model changed;
confidence calibration (cold ratings against outcomes); speech metrics over time.
Tables now; charts and the three progress tiles come with Phase 5."""

from __future__ import annotations

from collections import defaultdict

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from ... import calibration as difficulty
from ... import charts, records
from .common import paths_of, render

router = APIRouter()

AXES = ("accuracy", "mechanism", "structure", "transfer")


@router.get("/trends", response_class=HTMLResponse)
def trends(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    index = records.concept_index(records.list_concepts(paths))
    cold = [
        a for a in reversed(records.list_attempts(paths)) if a.cold and a.scores
    ]  # oldest first
    rows = []
    previous_grader = None
    for a in cold:
        rows.append(
            {
                "attempt": a,
                "grader_changed": previous_grader is not None and a.grader != previous_grader,
            }
        )
        previous_grader = a.grader
    averages = {}
    if cold:
        for axis in AXES:
            values = [
                a.scores.get(axis) for a in cold if isinstance(a.scores.get(axis), (int, float))
            ]
            averages[axis] = round(sum(values) / len(values), 2) if values else None

    # Confidence calibration: cold ratings only, by outcome.
    calibration: dict[int, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    confident_wrong = 0
    for a in cold:
        conf = a.data.get("confidence") or {}
        if conf.get("when") != "cold" or not isinstance(conf.get("rating"), int):
            continue
        calibration[conf["rating"]][a.outcome] += 1
        if conf["rating"] >= 4 and a.outcome == "fail":
            confident_wrong += 1

    bands: dict[str, list] = {"easy": [], "medium": [], "hard": [], "unknown": []}
    for a in cold:
        bands.setdefault(
            str((a.data.get("prompt") or {}).get("difficulty") or "unknown"), []
        ).append(a)
    band_means = {
        b: {axis: round(sum(x.scores.get(axis, 0) for x in xs) / len(xs), 2) for axis in AXES}
        if xs
        else None
        for b, xs in bands.items()
    }
    rates = difficulty.pass_rates(paths)
    speech = [a for a in cold if a.data.get("speech_metrics")]
    labels = [a.timestamp[5:10] for a in cold]
    axis_chart = charts.line_chart(
        [
            {"name": axis, "slot": i + 1, "values": [a.scores.get(axis) for a in cold]}
            for i, axis in enumerate(AXES)
        ],
        y_max=3,
        y_ticks=[0, 1, 2, 3],
        x_labels=labels,
        markers=[i for i, r in enumerate(rows) if r["grader_changed"]],
        title="axis scores per cold attempt",
    )
    speech_chart = (
        charts.line_chart(
            [
                {
                    "name": "fillers",
                    "slot": 2,
                    "values": [a.data["speech_metrics"].get("filler_count") for a in speech],
                },
                {
                    "name": "hedges",
                    "slot": 3,
                    "values": [a.data["speech_metrics"].get("hedge_count") for a in speech],
                },
                {
                    "name": "long pauses",
                    "slot": 4,
                    "values": [a.data["speech_metrics"].get("long_pauses") for a in speech],
                },
            ],
            y_max=max(
                [1]
                + [
                    max(
                        a.data["speech_metrics"].get(k, 0) or 0
                        for k in ("filler_count", "hedge_count", "long_pauses")
                    )
                    for a in speech
                ]
            ),
            x_labels=[a.timestamp[5:10] for a in speech],
            title="speech flags per spoken attempt",
        )
        if speech
        else ""
    )
    wpm_chart = (
        charts.line_chart(
            [
                {
                    "name": "words per minute",
                    "slot": 1,
                    "values": [a.data["speech_metrics"].get("words_per_minute") for a in speech],
                }
            ],
            y_max=max(
                [60] + [a.data["speech_metrics"].get("words_per_minute", 0) or 0 for a in speech]
            )
            * 1.1,
            x_labels=[a.timestamp[5:10] for a in speech],
            title="words per minute per spoken attempt",
        )
        if speech
        else ""
    )
    return render(
        request,
        "trends.html",
        rows=list(reversed(rows)),
        averages=averages,
        axes=AXES,
        index=index,
        calibration={k: dict(v) for k, v in sorted(calibration.items())},
        confident_wrong=confident_wrong,
        speech=list(reversed(speech)),
        axis_chart=axis_chart,
        band_means=band_means,
        bands=bands,
        lens_rates=rates["lens"],
        speech_chart=speech_chart,
        wpm_chart=wpm_chart,
    )
