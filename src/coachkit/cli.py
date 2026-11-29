"""The `coach` command line. See docs/DECISIONS.md -> "CLI contract" for every subcommand.

Implemented: check-config, validate, graph check, grade, score, schedule (update, postpone,
simulate), queue, metrics, benchmark, talk, jobs, app.

Every command reads and writes files; every command prints a short human-readable summary.
Nothing here calls a model except `grade` (the grader model only), `talk` (the session
runner's tutor and prober) and `jobs run` (a background research job through Claude Code).

Failures are reported in one line with exit code 1 (2 for a hook rejection, 3 for a stub);
set COACH_DEBUG=1 to see the full traceback.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import sys
from pathlib import Path

from .config import check_config, coach_settings_summary
from .paths import Paths
from .validate import validate_all, validate_file


def _utf8_console() -> None:
    """Windows consoles default to a legacy code page; records and coach files are UTF-8."""
    for stream_name in ("stdout", "stderr"):
        stream = getattr(sys, stream_name)
        if isinstance(stream, io.TextIOWrapper) and (stream.encoding or "").lower() != "utf-8":
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (AttributeError, ValueError):
                pass


# --- check-config, validate --------------------------------------------------------------------


def cmd_check_config(args: argparse.Namespace) -> int:
    paths = Paths()
    statuses, problems = check_config(paths)
    print(f"workspace: {paths.root}")
    print(f"{'role':<11} {'provider':<13} {'family':<10} {'model':<34} key")
    for s in statuses:
        key = "n/a" if s.key_set is None else ("yes" if s.key_set else f"NO ({s.key_env})")
        print(f"{s.role:<11} {s.provider:<13} {s.family:<10} {s.model[:34]:<34} {key}")
    print()
    for line in coach_settings_summary(paths):
        print(line)
    if problems:
        print("\nproblems:")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("\nconfig ok")
    return 0


def _hook_file_path() -> str | None:
    """Claude Code PostToolUse hook: JSON on stdin with tool_input.file_path (Write and Edit)."""
    try:
        payload = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        return None
    if not isinstance(payload, dict):
        return None
    tool_input = payload.get("tool_input") or {}
    file_path = tool_input.get("file_path") if isinstance(tool_input, dict) else None
    return str(file_path) if file_path else None


def cmd_validate(args: argparse.Namespace) -> int:
    paths = Paths()
    if args.from_hook:
        file_path = _hook_file_path()
        if not file_path:
            return 0
        file = Path(file_path)
        if not file.is_file():
            return 0  # deleted or never written; nothing to check
        problems = validate_file(paths, file)
        if not problems:
            return 0
        try:
            shown = file.resolve().relative_to(paths.root).as_posix()
        except ValueError:
            shown = str(file)
        print(f"coach validate: {shown} does not match its schema:", file=sys.stderr)
        for p in problems:
            print(f"  - {p}", file=sys.stderr)
        print("Fix the record before continuing; the schema is in schema/.", file=sys.stderr)
        return 2  # exit 2 = the hook message is shown to Claude

    if args.paths:
        rc = 0
        for p in args.paths:
            file = Path(p)
            if not file.is_file():
                rc = 1
                print(f"{p}: no such file")
                continue
            problems = validate_file(paths, file)
            if problems is None:
                print(f"{p}: not a record (ignored)")
            elif problems:
                rc = 1
                print(f"{p}: INVALID")
                for item in problems:
                    print(f"  - {item}")
            else:
                print(f"{p}: ok")
        return rc

    bad = validate_all(paths)
    if not bad:
        print("all records valid")
        return 0
    for rel, problems in bad.items():
        print(f"{rel}: INVALID")
        for item in problems:
            print(f"  - {item}")
    return 1


# --- graph --------------------------------------------------------------------------------------


def cmd_graph(args: argparse.Namespace) -> int:
    from .graph import graph_check, summary_lines, write_report

    paths = Paths()
    report = graph_check(paths)
    write_report(paths, report)
    for line in summary_lines(report):
        print(line)
    print("-> inbox/graph-check.json")
    return 0 if report.ok else 1


def cmd_delete_concept(args: argparse.Namespace) -> int:
    from . import decisions

    print(decisions.delete_concept(Paths(), args.slug))
    return 0


# --- grade, score -------------------------------------------------------------------------------


def _concept_for(paths: Paths, attempt: dict):
    from . import records
    from .grade import GradeError

    slug = str(attempt.get("slug") or "")
    index = records.concept_index(records.list_concepts(paths))
    concept = index.get(slug)
    from .grade import INLINE_MODES

    if concept is None and attempt.get("mode") in INLINE_MODES:
        return None  # these attempts carry their own criteria
    if concept is None:
        raise GradeError(f"no concept file for slug '{slug}' in concepts/")
    if concept.problem:
        raise GradeError(f"concepts/{slug}.md is unreadable: {concept.problem}")
    if not concept.confirmed:
        raise GradeError(
            f"concept '{slug}' is not confirmed; approve it before it is used for grading"
        )
    return concept


def cmd_grade(args: argparse.Namespace) -> int:
    from . import attemptfile
    from .grade import grade_attempt

    paths = Paths()
    file, attempt = attemptfile.load(paths, args.attempt)
    concept = _concept_for(paths, attempt)
    grading = grade_attempt(paths, attempt, concept, second=args.second)
    attemptfile.save(paths, file, attempt)
    label = attempt.get("models", {}).get("grader", "?")
    print(
        f"graded {file.relative_to(paths.root).as_posix()} with {label}"
        + (" (second attempt)" if args.second else "")
    )
    for m in grading["marks"]:
        quote = f' "{m["quote"]}"' if m.get("quote") else " (absent)"
        agree = f" [{m['agreement']:.0%} agree]" if m.get("agreement", 1) < 1 else ""
        print(f"  {m['id']:<4} {m['mark']:<8}{quote}{agree}")
    for h in grading["must_not_hits"]:
        print(f'  {h["id"]:<4} MUST-NOT hit "{h["quote"]}"')
    if grading["low_confidence"]:
        print("  low-confidence: the grader samples disagreed on at least one criterion")
    if attempt.get("models", {}).get("grader_note"):
        print(f"  note: {attempt['models']['grader_note']}")
    print(
        f"  grader confidence: {grading['grader_confidence']}; {len(grading['samples'])} sample(s)"
    )
    return 0


def cmd_score(args: argparse.Namespace) -> int:
    from . import attemptfile
    from .score import score_attempt

    paths = Paths()
    file, attempt = attemptfile.load(paths, args.attempt)
    concept = _concept_for(paths, attempt)
    scores = score_attempt(paths, attempt, concept, second=args.second)
    if not args.second:
        from .calibration import stamp

        stamp(paths, attempt)
    attemptfile.save(paths, file, attempt)
    print(
        f"scored {file.relative_to(paths.root).as_posix()}"
        + (" (second attempt)" if args.second else "")
        + ": "
        f"accuracy {scores['accuracy']}, mechanism {scores['mechanism']}, "
        f"structure {scores['structure']}, "
        f"transfer {scores['transfer']}; overall {scores['overall']:.2f} -> {scores['outcome']}"
        + (
            f" -> FSRS {scores['fsrs_rating']}"
            if scores.get("fsrs_rating")
            else " (no FSRS rating: not a cold attempt)"
        )
    )
    for note in scores.get("notes") or []:
        print(f"  note: {note}")
    if scores.get("signals"):
        print("  interview signals: " + ", ".join(f"{k} {v}" for k, v in scores["signals"].items()))
    return 0


# --- schedule, queue ----------------------------------------------------------------------------


def cmd_schedule(args: argparse.Namespace) -> int:
    from . import attemptfile, scheduler

    paths = Paths()
    if args.action == "update":
        if not args.target:
            raise scheduler.ScheduleError("coach schedule update needs an attempt file")
        _, attempt = attemptfile.load(paths, args.target)
        for line in scheduler.update_from_attempt(paths, attempt):
            print(line)
        print("-> schedule.json")
        return 0
    if args.action == "postpone":
        for line in scheduler.postpone(paths, args.target, args.days, args.day):
            print(line)
        return 0
    if args.action == "simulate":
        if args.retention is None:
            raise scheduler.ScheduleError(
                "coach schedule simulate needs --retention R (for example 0.85)"
            )
        result = scheduler.simulate(paths, args.retention, days=args.horizon)
        print(
            f"desired retention {result['retention']:.2f}: {result['items']} items, "
            f"{result['reviews']} reviews in {result['days']} days"
        )
        print(
            f"  {result['minutes_per_day_mean']:.1f} minutes a day on average, "
            f"{result['minutes_per_day_max']:.0f} on the heaviest day, "
            f"{result['minutes_total']:.0f} in total"
        )
        print("  weekly minutes: " + " ".join(f"{w:.0f}" for w in result["weekly_minutes"]))
        print("  per day:        " + scheduler.sparkline(result["per_day"]))
        return 0
    return 3


def cmd_queue(args: argparse.Namespace) -> int:
    from . import queue, records

    paths = Paths()
    result = queue.build_queue(paths, minutes=args.minutes, one=args.one)
    index = records.concept_index(records.list_concepts(paths))
    for line in queue.summary_lines(result, index):
        print(line)
    print("-> inbox/queue.json")
    return 0


# --- metrics, voice -----------------------------------------------------------------------------


def cmd_metrics(args: argparse.Namespace) -> int:
    from . import attemptfile, metrics

    paths = Paths()
    file, attempt = attemptfile.load(paths, args.attempt)
    rel = file.relative_to(paths.root).as_posix()
    if args.audio:
        kept = metrics.attach_audio(paths, file, attempt, args.audio)
        print(f"audio kept beside the attempt: {kept}")
    if args.dismiss:
        flag = metrics.dismiss(attempt, args.dismiss)
        print(f"dismissed flag {args.dismiss}: {flag['kind']} '{flag['text']}' at {flag['start']}s")
    result = metrics.metrics_for(paths, attempt)
    attemptfile.save(paths, file, attempt)
    print(
        f"metrics for {rel}: {result['words_per_minute']:.0f} words per minute over "
        f"{result['answer_seconds']:.0f}s ({result['word_count']} words; leading pause of "
        f"{result['leading_pause_seconds']:.1f}s excluded)"
    )
    print(
        f"  {result['filler_count']} fillers, {result['hedge_count']} hedges, "
        f"{result['long_pauses']} long pauses"
        + (
            f"; first key point at {result['seconds_to_first_key_point']}s"
            if result["seconds_to_first_key_point"] is not None
            else "; first key point: not graded yet"
        )
    )
    for i, f in enumerate(result["flagged"], 1):
        mark = "dismissed" if f["dismissed"] else f["kind"]
        print(f"  {i:>2}. {mark:<9} {f['text']!r} at {f['start']}s")
    return 0


# --- benchmark ----------------------------------------------------------------------------------


def cmd_benchmark(args: argparse.Namespace) -> int:
    from . import benchmark

    result = benchmark.run(Paths(), role=args.role, regrade=args.regrade)
    for line in benchmark.summary_lines(result):
        print(line)
    return 0 if result["verdict"]["usable_as_grader"] else 1


# --- run-tests, handson -------------------------------------------------------------------------


def cmd_run_tests(args: argparse.Namespace) -> int:
    from . import runtests

    paths = Paths()
    solution = Path(args.solution)
    if not solution.is_absolute():
        solution = paths.root / solution
    if args.cases:
        cases = Path(args.cases)
        cases = cases if cases.is_absolute() else paths.root / cases
        result = runtests.run_cases(solution, cases, timeout=args.timeout)
    elif args.tests:
        tests = Path(args.tests)
        tests = tests if tests.is_absolute() else paths.root / tests
        result = runtests.run_pytest(solution, tests, timeout=args.timeout)
    else:
        raise runtests.RunTestsError("give --cases cases.json or --tests test_file.py")
    out = runtests.write_result(solution, result)
    for line in runtests.summary_lines(result, out, paths):
        print(line)
    ok = (
        not result.get("timed_out")
        and not result.get("error")
        and result.get("passed") == result.get("total")
    )
    return 0 if ok else 1


def cmd_handson(args: argparse.Namespace) -> int:
    from . import handson

    record = handson.run_command(Paths(), args.cmd, target=args.target, timeout=args.timeout)
    status = "timed out" if record["timed_out"] else f"exit {record['exit']}"
    print(
        f"ran on {record['where']} in {record['seconds']}s ({status}); "
        "output saved to inbox/handson.json"
    )
    print(record["stdout"][-3000:] or "(no output)")
    if record["stderr"]:
        print("stderr: " + record["stderr"][-1000:])
    return 0 if record["exit"] == 0 else 1


# --- talk ---------------------------------------------------------------------------------------


def cmd_talk(args: argparse.Namespace) -> int:
    """The session runner in the terminal: the same machine as the app's Session page."""
    from . import runner

    paths = Paths()
    sess = runner.Session(paths)
    shown = 0

    def flush() -> None:
        nonlocal shown
        for m in sess.state.get("chat", [])[shown:]:
            who = "you" if m["who"] == "you" else "coach"
            print(f"{who:>5}: {m['text']}")
        shown = len(sess.state.get("chat", []))

    if sess.state.get("step") in ("idle", "done") or args.restart:
        sess.start(minutes=args.minutes, one=args.one)
    flush()
    while sess.state.get("step") not in ("idle", "done"):
        try:
            text = input("  you: ")
        except (EOFError, KeyboardInterrupt):
            text = "stop"
        sess.act("say", text)
        flush()
    return 0


# --- jobs ---------------------------------------------------------------------------------------


def cmd_jobs(args: argparse.Namespace) -> int:
    """List background jobs, or run one now in this terminal (the app's queue is not used)."""
    from . import jobs

    paths = Paths()
    if args.action == "list":
        rows = jobs.list_jobs(paths)
        if not rows:
            print("no jobs")
        for j in rows:
            extra = f" ({len(j['pending'])} waiting)" if j.get("pending") else ""
            print(f"{j['id']:<34} {j['status']:<16} {j.get('arg') or ''}{extra}")
            if j.get("error"):
                print(f"{'':<34} {j['error']}")
        return 0
    text = Path(args.text_file).read_text(encoding="utf-8") if args.text_file else ""
    job = jobs.Manager(paths, start=False).run(jobs.create(paths, args.kind, args.arg or "", text))
    for line in job.get("progress") or []:
        print(line)
    print(f"{job['id']}: {job['status']}" + (f" ({job['error']})" if job.get("error") else ""))
    for rel in job.get("outputs") or []:
        print(f"  wrote {rel}")
    return 0 if job["status"] in ("done", "proposals-ready") else 1


# --- say ----------------------------------------------------------------------------------------


def cmd_say(args: argparse.Namespace) -> int:
    from .speak import say_from_config

    text = args.text
    if args.file:
        text = Path(args.file).read_text(encoding="utf-8")
    if not text or not text.strip():
        print("coach say: nothing to say", file=sys.stderr)
        return 1
    words = say_from_config(Paths(), text)
    print(f"spoke {words} words")
    return 0


# --- app ----------------------------------------------------------------------------------------


def cmd_app(args: argparse.Namespace) -> int:
    from .app.server import run_app  # imported here so the core scripts never load the web stack

    return run_app(
        Paths(),
        port=args.port,
        no_browser=args.no_browser,
        idle_timeout=args.idle_timeout,
        startup_grace=args.startup_grace,
    )


def _stub(phase: str, governed_by: str):
    def run(args: argparse.Namespace) -> int:
        print(
            f"coach {args.command}: not implemented yet. "
            f"Build it in {phase} of docs/build-plan.md; "
            f"behaviour is defined by {governed_by}.",
            file=sys.stderr,
        )
        return 3

    return run


# --- parser -------------------------------------------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="coach", description="Coach: the deterministic core scripts")
    sub = ap.add_subparsers(dest="command", required=True)

    p = sub.add_parser(
        "check-config", help="roles, providers, key set?; refuses a grader on the tutor's family"
    )
    p.set_defaults(func=cmd_check_config)

    p = sub.add_parser(
        "run-tests",
        help="run a solution against cases (JSON) or a pytest file; evidence for Defend",
    )
    p.add_argument("solution")
    p.add_argument("--cases", help="cases.json: {function, cases: [{args, expected}]}")
    p.add_argument("--tests", help="a pytest file beside the solution")
    p.add_argument("--timeout", type=float, default=30.0)
    p.set_defaults(func=cmd_run_tests)

    p = sub.add_parser(
        "handson",
        help="run a command (locally or over ssh) and keep its output for a hands-on check",
    )
    p.add_argument("cmd", help="the command line, quoted")
    p.add_argument("--target", help="a name under config/coach.yaml -> handson.targets")
    p.add_argument("--timeout", type=float, default=60.0)
    p.set_defaults(func=cmd_handson)

    p = sub.add_parser(
        "talk", help="run a whole session in the terminal with the tutor model (the session runner)"
    )
    p.add_argument("--minutes", type=float)
    p.add_argument("--one", action="store_true")
    p.add_argument("--restart", action="store_true", help="discard a session in progress")
    p.set_defaults(func=cmd_talk)

    p = sub.add_parser("jobs", help="background research jobs: list them, or run one here")
    jsub = p.add_subparsers(dest="action", required=True)
    jsub.add_parser("list", help="every job with its status")
    pr = jsub.add_parser("run", help="run one job now in this terminal and wait for it")
    pr.add_argument(
        "kind",
        choices=[
            "new-subject",
            "open-layer",
            "review-graph",
            "thread",
            "absorb",
            "ingest",
            "revise",
            "diagrams",
            "regrade",
            "benchmark",
        ],
    )
    pr.add_argument("arg", nargs="?", help="the subject, concept slug, question or attempt id")
    pr.add_argument("--text-file", help="material for ingest")
    p.set_defaults(func=cmd_jobs)

    p = sub.add_parser("say", help="read text aloud with the local voice (questions, feedback)")
    p.add_argument("text", nargs="?", help="the text; or --file")
    p.add_argument("--file", help="read the text from a file")
    p.set_defaults(func=cmd_say)

    p = sub.add_parser(
        "delete-concept", help="remove a concept from the graph (file kept in inbox/deleted/)"
    )
    p.add_argument("slug")
    p.set_defaults(func=cmd_delete_concept)
    p = sub.add_parser("validate", help="schema-check records (all, given paths, or --from-hook)")
    p.add_argument("paths", nargs="*")
    p.add_argument("--from-hook", action="store_true", help="read Claude Code hook JSON from stdin")
    p.set_defaults(func=cmd_validate)

    p = sub.add_parser("queue", help="today's due queue, interleaved, with backlog recovery")
    p.add_argument("--minutes", type=float, help="override the session cap for this queue")
    p.add_argument("--one", action="store_true", help="a single item (the /one restart path)")
    p.set_defaults(func=cmd_queue)

    p = sub.add_parser(
        "schedule",
        help="update <attempt> | postpone <item|--day> [--days N] | simulate --retention R",
    )
    p.add_argument("action", choices=["update", "postpone", "simulate"])
    p.add_argument("target", nargs="?", help="attempt file (update) or item key (postpone)")
    p.add_argument("--days", type=int, default=1, help="postpone: how many days")
    p.add_argument("--day", action="store_true", help="postpone: everything due today")
    p.add_argument("--retention", type=float, help="simulate: desired retention, e.g. 0.85")
    p.add_argument("--horizon", type=int, default=90, help="simulate: days to simulate")
    p.set_defaults(func=cmd_schedule)

    p = sub.add_parser(
        "grade", help="grader adapter: N samples from the grader model, consensus marks with quotes"
    )
    p.add_argument("attempt")
    p.add_argument("--second", action="store_true", help="grade second_attempt.transcript instead")
    p.set_defaults(func=cmd_grade)

    p = sub.add_parser(
        "score", help="axis scores, overall grade, outcome and FSRS rating from the marks"
    )
    p.add_argument("attempt")
    p.add_argument("--second", action="store_true", help="score the second attempt")
    p.set_defaults(func=cmd_score)

    p = sub.add_parser("metrics", help="speech metrics from the word timings of a spoken attempt")
    p.add_argument("attempt")
    p.add_argument(
        "--dismiss", type=int, metavar="N", help="dismiss flagged word or pause number N"
    )
    p.add_argument("--audio", metavar="FILE", help="move this kept recording beside the attempt")
    p.set_defaults(func=cmd_metrics)

    p = sub.add_parser(
        "graph",
        help="check: cycles in requires, dangling and unconfirmed links, orphans, no criteria",
    )
    p.add_argument("action", choices=["check"])
    p.set_defaults(func=cmd_graph)

    p = sub.add_parser("benchmark", help="the trap set, agreement with your marks, consistency")
    p.add_argument("--role", default="grader")
    p.add_argument(
        "--regrade", type=int, default=0, metavar="N", help="re-grade the N latest attempts"
    )
    p.set_defaults(func=cmd_benchmark)

    p = sub.add_parser(
        "app", help="local read-only web UI (127.0.0.1; stops when the browser closes)"
    )
    p.add_argument(
        "--port", type=int, help="override config/coach.yaml -> app.port (0 = any free port)"
    )
    p.add_argument("--no-browser", action="store_true", help="do not open the browser")
    p.add_argument("--idle-timeout", type=float, help="seconds without a heartbeat before stopping")
    p.add_argument(
        "--startup-grace", type=float, default=60.0, help="seconds allowed for the browser to open"
    )
    p.set_defaults(func=cmd_app)

    return ap


def _known_errors() -> tuple[type[Exception], ...]:
    from .attemptfile import AttemptError
    from .benchmark import BenchmarkError
    from .grade import GradeError
    from .handson import HandsOnError
    from .jobs import JobError
    from .metrics import MetricsError
    from .providers import ProviderError
    from .runner import RunnerError
    from .runtests import RunTestsError
    from .scheduler import ScheduleError
    from .score import ScoreError
    from .speak import SpeakError
    from .voice import VoiceError

    return (
        AttemptError,
        GradeError,
        ProviderError,
        ScheduleError,
        ScoreError,
        MetricsError,
        VoiceError,
        BenchmarkError,
        SpeakError,
        RunTestsError,
        HandsOnError,
        RunnerError,
        JobError,
    )


def main(argv: list[str] | None = None) -> int:
    _utf8_console()
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except KeyboardInterrupt:
        print("\ncoach: interrupted", file=sys.stderr)
        return 130
    except SystemExit:
        raise
    except _known_errors() as error:  # an expected failure: say what and what to do, no traceback
        print(f"coach {args.command}: {error}", file=sys.stderr)
        return 1
    except Exception as error:  # a bug: one line, not a traceback; the user is not a developer
        if os.environ.get("COACH_DEBUG"):
            raise
        print(f"coach {args.command}: {type(error).__name__}: {error}", file=sys.stderr)
        print("Set COACH_DEBUG=1 for the full traceback.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
