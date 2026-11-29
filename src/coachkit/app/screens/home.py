"""Today: what is due, the recovery line when there is a backlog, the buttons that start a
session, the goals, where each role runs, and whether the workspace is ready."""

from __future__ import annotations

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from ... import charts, jobs, learnmap, progress, recall, recommend, records
from ...config import check_config
from .common import paths_of, render
from .session import local_runtime_problem, privacy_lines

router = APIRouter()


@router.get("/", response_class=HTMLResponse)
def home(request: Request) -> HTMLResponse:
    paths = paths_of(request)
    schedule = records.load_schedule(paths)
    due = records.due_summary(schedule)
    queue = records.load_json(paths.inbox / "queue.json")
    queue = queue if isinstance(queue, dict) else None
    requests_file = records.load_json(paths.inbox / "requests.json")
    requests_list = (
        requests_file.get("requests") if isinstance(requests_file, dict) else requests_file
    )
    leeches = records.load_json(paths.inbox / "leeches.json")
    concepts = records.list_concepts(paths)
    sessions = records.list_sessions(paths)
    attempts = records.list_attempts(paths)
    statuses, problems = check_config(paths)
    grader = next((s for s in statuses if s.role == "grader"), None)
    tiles = progress.tiles(paths)
    subject_rows = progress.subjects(paths)
    try:
        next_up = recommend.recommendations(paths)
    except Exception:  # noqa: BLE001 - a recommendation is advice, never a reason to fail the page
        next_up = []
    predicted = recall.predicted(paths)
    goal_rows = []
    for g in learnmap.load_goals(paths)[:5]:
        goal_rows.append({"goal": g, "route": learnmap.route(paths, g["targets"], predicted)})
    return render(
        request,
        "home.html",
        privacy=privacy_lines(paths),
        runtime_problem=local_runtime_problem(paths),
        index=records.concept_index(concepts),
        jobs=jobs.status_summary(paths),
        goals=goal_rows,
        tiles=tiles,
        subject_rows=subject_rows,
        next_up=next_up,
        spark=charts.sparkline(
            tiles["forecast"]["per_day"], label="minutes due per day, next 30 days"
        ),
        due=due,
        recovery=schedule.get("recovery"),
        queue=queue,
        requests=requests_list if isinstance(requests_list, list) else [],
        leeches=leeches if isinstance(leeches, list) else [],
        confirmed=sum(1 for c in concepts if c.confirmed),
        unconfirmed=sum(1 for c in concepts if not c.confirmed),
        links=len(records.load_links(paths)),
        attempts=len(attempts),
        last_session=sessions[0] if sessions else None,
        config_problems=problems,
        grader=grader,
        minutes=request.app.state.settings.get("session", {}).get("minutes"),
    )
