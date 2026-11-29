# Architecture

How the code is arranged. `CLAUDE.md` and the brief say what the coach must do; this file says
where each piece lives. Update it in the same change that adds or reshapes a module.

## Shape

Separate parts connected only through the workspace files; the app is the only interface.

```
  coach app (src/coachkit/app) ── the user's browser: Today, Session, Learn, Inbox, Progress, Settings
     │  starts                     │ starts                         │ decides (decisions.py, configedit.py)
     ▼                             ▼                                ▼
  session runner (runner.py)    research jobs (jobs.py)          config/, goals.yaml, links.yaml,
   tutor + prober models          claude -p --restricted           concept files, inbox/ …
   via providers.py               prompt: coach/jobs/*.md
     │ calls                       │ writes proposals only
     ▼                             ▼
  coach scripts (deterministic): grade (grader model), score, schedule, queue, metrics, validate
     │
     ▼
  records: attempts/, sessions/, assessments/, schedule.json, inbox/ …
```

## Modules under `src/coachkit/`

| Module | One job | Notes |
| --- | --- | --- |
| `cli.py` | The `coach` command line | One subcommand per script in the CLI contract, plus `talk` (a session in the terminal) and `jobs list/run`. Forces UTF-8 output on Windows. |
| `paths.py` | Every path, from one workspace root | The root is the folder holding `CLAUDE.md` and `config/`, found by walking up from the current directory, or `COACH_WORKSPACE`. |
| `config.py` | `config/models.yaml` and `config/coach.yaml` | `check_config()` lists roles and key status (yes/no, never the value), refuses a grader on the tutor's or prober's family, checks the settings the scripts need. `setting(cfg, "a.b.c")` reads a dotted key. |
| `configedit.py` | Settings edits from the app | Changes one value (`set_value`) or one role (`set_role`) in place, by line, so the hand-written comments survive; refuses an edit that would not parse. |
| `validate.py` | Schema checks for every record type | Path decides the schema (concepts, links, misconceptions, schedule, attempts, sessions, assessments, comparisons, graph reviews, threads, goals). Cross-field rules JSON Schema cannot express. `--from-hook` is what `.claude/settings.json` runs after every Write/Edit. |
| `records.py` | Read-only access to the records | Concepts (frontmatter + body), links, schedule, attempts, sessions, misconceptions, reports, proposals. Tolerant: a broken file is reported with its problem. Parsed files cached per file version. |
| `providers.py` | Model providers for every role | Plain `httpx` to Gemini, OpenAI, Anthropic, any OpenAI-compatible endpoint, and Ollama's own `/api/chat` (type `ollama`: context window and JSON mode; refuses a prompt that would be cut); `claude-cli` runs `claude -p` with no tools through the user's own Claude Code login. `Provider.local` says whether the model runs on this PC. Keys from the environment only; every failure a one-line `ProviderError`. A dropped connection or a 5xx answer is retried (five tries, a short wait); a timeout is not. The `offline` provider is a deterministic keyword matcher for tests and dry runs. |
| `claudecli.py` | The `claude` program | Finds it (config, PATH, usual folders, the copy bundled with the Claude desktop app), checks the login (`claude auth status`), builds the restricted `claude -p` command line, cleans the child environment. Never touches a credential. |
| `grade.py` | `coach grade` | Builds the grader input from the attempt, the criteria and `coach/grader.md`; N samples; enforces the quote rule and the source-limited cap (`solid` and `personal` criteria are trusted, the others capped at partial); consensus marks with agreement; low-confidence flag; `--second`. Inline criteria for defend, critique, compare, diagnose, decide and hands-on attempts. Evidence by label (`grading.evidence`): the learner's sentences are numbered, the grader cites a number, `resolve_quote` turns it back into the sentence before the quote rule runs. `withdrawn_marks()` lists the criteria the quote rule took a mark from. `progress(i, n)` reports each sample as it starts. |
| `regrade.py` | Re-grade from the app | Grades the same answer again, keeps the earlier grading in `grading_history`, rescores, never touches the schedule. |
| `score.py` | `coach score` | Axis fractions from marks and weights, the overrides, overall by style, outcome, FSRS rating (cold attempts only), interview signals. Never reads the transcript. |
| `attemptfile.py` | Attempt records | Load with schema check; save to a temporary file, validate, then replace, so nothing leaves an invalid attempt. |
| `scheduler.py` | `coach schedule update / postpone / simulate` and deadlines | py-fsrs (no learning steps, no fuzz) plus the custom layer: assisted attempts, prerequisite credit, lapse propagation, misconception items, the leech rule, concept `state`, link intake, evidence-only updates for challenges. Deadlines (`config/deadlines.yaml`): `deadline_due` computes the earlier date that keeps a subject's recall above the target on the date, read by the queue and the simulator; `schedule.json` is unchanged by them. The only writer of `schedule.json`. |
| `queue.py` | `coach queue` | Due items by overdue age and dependents (deadlines applied), interleaved, bounded by minutes (measured per kind, `durations.py`); backlog recovery with "cleared by"; the learning frontier with gates: new concepts on the route to a goal first, in route order (`goal_routes`), then the rest, limited to `queue.focus_subjects` when set (reviews are never held back); `--one`. Writes `inbox/queue.json`. |
| `durations.py` | Minutes per item | The median of the last 20 measured `duration_seconds` per kind once there are three; else the config; else the default. |
| `recall.py` | Predicted recall | FSRS retrievability now and the next review per concept, from `schedule.json`, in plain words for the concept page. |
| `runner.py` | The session runner | Every mode as one state machine: session and one item (the queue), learn, quiz, assess (adaptive, report at the end) and challenge (the tutor maps the material privately into inline criteria). Steps: pick, gate, learn, confidence, explain, probe (a "why" probe after a clean first answer), grade, feedback, second attempt or re-grade, schedule, wrap-up. Stored sample prompts are asked before a generated question; source excerpts ground the tutor; compact prompts on an `ollama` tutor. State in `inbox/talk-session.json` (written atomically); front ends: the Session page and `coach talk`. `note()` says what the coach is doing now; `checkpoint()` marks a point a failed turn goes back to (after a grade is saved the step is `advance`, so a failure preparing the next question keeps the grade); feedback is written by the tutor or built from the marks (`session.feedback`); a probe already asked ends probing. |
| `marksfeedback.py` | Feedback from the grader's marks, by code | The misconception stated, the points missing, the points partly there, the points right, each with the learner's quote; the top two or three first. No model call, so it cannot misread the answer. |
| `modes.py` | Assess and Challenge, the deterministic half | Picking the next assess concept (broad first, up after a pass, down after a miss), root gaps, the assessment report; the five challenge flavors, cleaning the tutor's criteria into the attempt schema, saving material under `material/`, the comparison record. |
| `excerpts.py` | Grounding | For each criterion, the paragraph of its cached source that best matches it (or the criterion's own `excerpt`), within a budget. |
| `jobs.py` | Background research jobs | Kinds, records (`inbox/jobs/{id}.json` and `.log`), the queue and one worker thread, the restricted `claude -p` run with streamed progress, timeout and kill, the guard (fingerprint every confirmed record, restore any a job changed), validation of what it wrote, and in-process kinds (re-grade, the grader check). `active()` keeps the app up while a job runs; `shutdown()` stops a running job's process tree when the app quits. |
| `learnmap.py` | The graph as route planner | The unlock chain to target concepts (requires links), position and fog of war, what is reachable now, `goals.yaml`, the bridge lens ("nearest thing you already know" and analogies), terms two fields share (false friends), the territory with its 90-day events. |
| `access.py` | Phone access | The access token (environment or `config/.app-token`), the cookie, local-client detection, the PC's network addresses. |
| `voice.py` | Local transcription | faster-whisper with word timings, the model loaded once per process; `inbox/latest.json`; audio kept only when asked. The transcriber is injectable, so it is tested without a model. |
| `metrics.py` | `coach metrics` | Speech metrics from word timings: words per minute without the leading pause, fillers, hedges, long pauses, time to first key point, flags with positions and dismissals, audio moved beside the attempt. |
| `svggraph.py` | The local concept graph as SVG | Neighbourhood within one or two links, ranks by prerequisite chain, barycentre ordering, deterministic positions; links from your own answers drawn heavier. |
| `progress.py` | The three tiles | Measured retention over 30 days, forecast minutes for 7 and 30 days (measured minutes), retained count. |
| `charts.py` | Inline SVG charts | Multi-series line chart and a sparkline. Colours are CSS classes. |
| `benchmark.py` | `coach benchmark` and the grader check | The trap set, agreement with the user's marks on hand-graded answers (per answer and per mark), `--regrade N` consistency; `benchmark/results/{timestamp}.json`; `history()` for the Grader trust page. |
| `decisions.py` | The user's decisions | Approve/reject concepts, links, threads and revisions, delete a concept, decide a leech, dispute a grade per criterion (the marks join `benchmark/transcripts/`), dismiss a speech flag, postpone; requests in `inbox/requests.json`; a log in `inbox/decisions.log.jsonl`. |
| `speak.py` | `coach say` | Local text-to-speech (pyttsx3). |
| `recommend.py` | Next up | What to practise next with reasons, from the graph and the schedule. |
| `threads.py` | Threads | Parse, resolve wikilinks, the stage × column grid with comfort, the links among members, the principle spine and the gaps. |
| `comfort.py` | Comfort per concept | Latest graded overall per concept, banded; the curve series. From attempts only; never sent to the grader. |
| `search.py` | Full-text search and backlinks | Built per query from the files. |
| `runtests.py`, `handson.py` | `coach run-tests`, `coach handson` | A solution against cases; a command locally or over ssh (terminal tools; the app's hands-on challenge takes pasted output). |
| `calibration.py` | Difficulty calibration | Pass rates by question lens and concept; the band stamped on each scored cold attempt. |
| `graph.py` | `coach graph check` | Cycles, dangling targets, frontmatter links missing from `links.yaml`, unconfirmed links in use, orphans, concepts without criteria. |
| `logsetup.py` | `logs/app.log` | Rotating file plus console. Never logs a transcript, a grade or a key. |
| `app/` | `coach app`, the web UI | See below. |

**Failing gracefully** is a rule, not a feature: `cli.main` turns any unexpected error into one line
and exit code 1 (`COACH_DEBUG=1` for the traceback); `check_config` reports a missing or broken
config as a problem; the app shows a banner for a broken `coach.yaml`, "unreadable" beside a broken
record, and an error page with the message for a bug on one page. `tests/test_graceful.py` keeps it so.

## The app, `src/coachkit/app/`

Same shape as the Health Tracker and Finance Tracker apps on this PC: one process, pages served
to the local browser, stopped when the browser goes.

| Module | One job |
| --- | --- |
| `server.py` | `run_app()`: logging, port choice, already-running check through `/api/ping`, the watchdog thread, opening the browser, uvicorn. `app.host` widens it to the network (phone access). |
| `lifetime.py` | Heartbeat deadline: the page posts a heartbeat every 5 seconds; goodbye on unload pulls the deadline in; Quit ends it now. Busy checks (`add_busy_check`) hold the deadline while a session turn or a research job is running. |
| `turns.py` | Session turns in the background: one at a time, on a thread; `inbox/talk-session.json` carries a `busy` marker with what the coach is doing; the state is snapshotted before the turn and at each checkpoint (`inbox/talk-session.undo.json`), and on any error it goes back to the last checkpoint, an attempt file the failed turn wrote is removed, and the learner's text is handed back as a draft with a notice. A turn the app died in is undone on the next visit. A repeated `turn_id` is ignored. |
| `nav.py` | The six sections (Today, Session, Learn, Inbox, Progress, Settings), the path prefixes each owns, and each section's tabs. |
| `web.py` | `create_app()`: FastAPI with Jinja2, the navigation, the Markdown filter (`[[wikilinks]]` to concept links, ```` ```mermaid ```` blocks to diagrams), the phone-access middleware, the error page, the lifetime API. |
| `screens/` | One router per page: `home` (Today), `session` (every mode and the voice loop; turns are submitted to `turns.py`, `/api/session/status` and `/session/chat` feed the page while one runs; a local runtime that is not answering is said before a session starts), `concepts`, `learnmap` (goals, territory, bridges), `graph`, `threads`, `search`, `proposals`, `jobs` (research jobs and their API), `trends`, `misconceptions` (Weak spots), `attempts` (with the dispute form), `reports`, `sessions`, `trust` (Grader trust, Scheduler internals), `settings` (models, schedule, voice, library, phone access), `actions` (the buttons), `voice` (the transcription API). Screens read through the core modules and render; they decide nothing about learning. |
| `templates/` | `base.html` (sections, tabs, the Inbox badge, footer, KaTeX and Mermaid when a page needs them), `_icons.html` (icons and macros), one template per screen (`run.html` is the Session page, `_chat.html` its conversation, `session.html` one session summary). |
| `static/` | `style.css`, `app.js` (heartbeat, goodbye, Quit, read-aloud, previews, the Inbox badge), `recorder.js` (start/stop recording), `session.js` (sends a turn with fetch and a turn id, polls while it runs, shows progress and new lines, reads new questions and feedback aloud, Ctrl+Enter and the space bar). |

The app's writes go through `decisions.py`, `configedit.py`, `learnmap` (goals), `scheduler.save_deadlines`, the session runner (through `turns.py`) and the job manager; it never computes a schedule, score or grade itself. A GET of any page changes no file, which a test asserts.

## Tests, `tests/`

Every test runs in a temporary workspace that copies `schema/`, `coach/` and `config/` and holds
made-up records (`conftest.py`; the grader is pinned to a placeholder and the claude program to a
missing path, so no model is reached). `test_app.py` renders every section and tab on an empty and
a populated workspace and checks that no file changed; `test_runner.py` and `test_modes.py` drive
every mode with a scripted tutor and the offline grader; `test_jobs.py` runs jobs against a fake
`claude` (progress, proposals, the guard, kill, timeout, not logged in); `test_learning_ui.py`
covers the route planner, settings edits, deadlines, measured minutes, phone access, disputes and
grounding; `test_turns.py` covers background turns (progress, one at a time, a failed turn undone, the grade kept when the next question fails, recovery after a crash), feedback from the marks, the repeated-probe guard, the runtime warning, goal-first queueing and withdrawn marks; `test_lifetime.py` drives the deadline with a fake clock; `test_launch.py` starts the
real process the way the launcher does.
