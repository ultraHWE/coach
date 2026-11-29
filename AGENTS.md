# AGENTS.md — read this first, whichever AI tool or person you are

Coach is a personal, local, voice-first technical coach, used entirely from a small web app. Background research jobs (Claude Code, run headless from the app) research a subject from public sources or the user's own material and propose a concept graph (Obsidian-compatible Markdown with typed links); the user approves it in the app; the app's session runner quizzes the user out loud, a separate grader model marks each answer against the concept's evaluation criteria with quoted evidence, and code computes scores and the review schedule. The graph is also a route planner: goals, the unlock chain to them, what is reachable now. Everything is files in this folder. Nothing here depends on the chat history of any previous session: this file, `docs/`, the schemas and the tests are the whole context.

## Orientation, in order

1. This file.
2. `CLAUDE.md`: the standing rules for Claude Code in this folder (maintainer, and the worker inside research jobs).
3. `docs/STATUS.md`: what is done, what is open.
4. `docs/DECISIONS.md`: the Decisions table (every implementation choice, with why) and the original phase plan with the CLI contract.
5. `docs/ARCHITECTURE.md`: one line per module and screen.
6. `docs/brief.md`: the full design; section 1 holds the hard constraints.
7. `docs/CHANGELOG.md`: what changed, by version.

## What is where

| Path | What |
| --- | --- |
| `src/coachkit/` | The Python package: `cli.py` (every `coach …` command), the core modules, `app/` (FastAPI + Jinja2 + vanilla JS; `nav.py` the six sections, `screens/` one router per page, `templates/`, `static/`) |
| `tests/` | pytest; `conftest.py` builds a temporary workspace with the real schemas, coach files and config, pins the grader to a placeholder and points the claude program at a path that does not exist, so no model is ever called |
| `schema/` | JSON Schema per record type: the contract between the runner, the jobs, the scripts and the app |
| `coach/` | Role instructions: tutor, prober, grader, researcher, rubric, question gate, taxonomy, feedback, session protocol, assess and the challenge protocols, `tone.md` (how a concept body is written), and `jobs/` (the research job prompts) |
| `config/` | `models.yaml` (provider and model per role; no keys), `coach.yaml` (session, scheduler, queue, app, voice, learner, jobs), `deadlines.yaml` (written by the app), `.app-token` (phone access; kept out of git) |
| `.claude/` | `settings.json` (permissions and the validation hook) and `launch.json` (starts the app for a browser pane). No slash commands: the app is the interface |
| `scripts/validate-hook.sh` | The hook: validates the record just written, with whichever venv exists (Windows or Unix) |
| `scripts/publish_public.py` | Builds the public showcase repository from this private workspace: code, tests, docs and the concept graph only, progress reset, scanned for keys and personal paths. `.github/workflows/tests.yml` runs lint and tests on every push |
| `concepts/`, `links.yaml`, `threads/`, `sources/`, `attempts/`, `material/`, `sessions/`, `assessments/`, `graph-reviews/`, `comparisons/`, `misconceptions.yaml`, `schedule.json`, `goals.yaml`, `inbox/` | The user's learning records. Code never edits them outside the runner, the scripts and the app's decisions; tests use made-up records in a temp folder; only the scheduler writes `schedule.json` |
| `benchmark/` | The grader check: eight trap transcripts, and the hand-graded answers every per-criterion dispute adds |
| `docs/history/` | The original first prompt and the community feature research; context, not instructions |
| `Start Coach App.cmd`, `start-coach.sh` | Launchers for the app on Windows and on macOS/Linux |
| `.env`, `logs/`, `.venv/` | Never read `.env`. Logs and the virtual environment are disposable |

## Run, test, lint

Windows (Git Bash or PowerShell):

```
python -m venv .venv
.venv\Scripts\pip install -e ".[dev,app,voice,tts]"
.venv\Scripts\coach check-config
.venv\Scripts\python -m pytest -q -p no:cacheprovider
.venv\Scripts\ruff check src tests
.venv\Scripts\ruff format src tests
```

macOS / Linux: the same with `.venv/bin/…` and `python3`. The venv must be at `.venv/` in this folder: the hook and the launchers look for it there. `voice` and `tts` extras are optional (local transcription and read-aloud).

`coach app` (or a launcher) opens the web app on `http://127.0.0.1:8767`; it stops when the browser tab closes. Everything the user does happens there: Today, Session (session, one item, learn, quiz, assess, challenge, voice), Learn (concepts, goals, graph, territory, bridges, threads), Inbox (proposals, research jobs), Progress, Settings. `coach --help` lists the commands; `coach talk` runs a session in a terminal and `coach jobs run <kind> [arg]` a research job; `COACH_DEBUG=1` shows tracebacks instead of one-line errors.

Research jobs need Claude Code installed and logged in on this PC once (`claude auth login`; the app finds the program on PATH, in the usual install folders, or the copy bundled with the Claude desktop app, and Inbox > Research jobs checks the login).

## How the parts connect

- **The session runner** (`runner.py`, the Session page and `coach talk`): asks with the tutor and prober models (whatever `config/models.yaml` names: local Ollama, a hosted API, or Claude through the user's Claude Code login), writes attempts, calls the grader adapter and the scorer, calls the scheduler, writes `sessions/{date}.md` and, for Assess, `assessments/…`, for Compare, `comparisons/…`. Transcription is always local.
- **Research jobs** (`jobs.py`, Inbox > Research jobs): one unattended `claude -p --restricted` run per job with a prompt from `coach/jobs/`, allowed only to read, search the web, write under `inbox/`, `sources/`, `graph-reviews/` and new `concepts/` files, and run `coach validate`. Every confirmed record is fingerprinted first and restored if a job changed it. Outputs wait on the Proposals page.
- **Scripts → files:** `coach grade` fills `attempt.grading` (grader model, quotes enforced); `coach score` fills `attempt.scores` (code); `coach schedule update` moves `schedule.json` (FSRS plus prerequisite credit and lapse propagation); `coach queue` writes `inbox/queue.json` (deadlines and measured minutes applied); `coach graph check` writes `inbox/graph-check.json`.
- **App → files:** decisions through `decisions.py` (approve or reject concepts, links, threads and revisions; delete a concept; leech choices; per-criterion disputes; dismiss a speech flag; postpone), settings through `configedit.py` (comments kept), goals to `goals.yaml`, deadlines to `config/deadlines.yaml`.
- **The grader** sees the transcript, the criteria, the rubric axes and the audience. Never past scores, never the schedule, never earlier attempts. Comfort, recall and the territory map are computed for display only.

A session, end to end: queue → pick → (learn or review) → the user answers (typed, or recorded, transcribed on this PC and checked before sending) → probes (a "why" probe after a clean answer) → `coach grade` → `coach score` → feedback (top two or three items) → optional second attempt (or re-grade when the grader was unsure) → `coach schedule update` → `sessions/{date}.md`. In the app each turn runs on a background thread (`app/turns.py`): the page polls for progress, a failed turn is rolled back to the last checkpoint, and the app stays up while a turn or a job is running.

## How we debug (the recipe that worked)

1. **Reproduce in a test or a throwaway workspace**, never on the user's records. `tests/conftest.py` gives `workspace`, `write_concept`, `write_links`, `attempt_for`, `write_json`, `set_offline_grader`; `tests/test_modes.py` has a scripted tutor for every mode and `tests/test_jobs.py` a fake `claude` for jobs. For the real data, copy `schema/`, `coach/`, `config/` and the files you need into a scratch folder and run `coach …` there with `COACH_WORKSPACE=<folder>`.
2. **Check the files first:** `coach validate` (every record against its schema), `coach graph check` (dangling links, cycles, unconfirmed links in use), then `inbox/graph-check.json`.
3. **Time a page** before guessing: `TestClient(create_app(Paths(), Lifetime())).get(url)` in a loop with `time.perf_counter()`. Parsed files are cached per file version in `records.cached`; a slow page is almost always work repeated per request, not parsing.
4. **The grader:** `coach grade <attempt.json>` prints each mark with its quote. A mark withdrawn with "quote not verbatim" means the model paraphrased or copied the criterion; that is the quote rule working, and the session, the attempt page and Grader trust now say when it happened (`grade.withdrawn_marks`). Each stored sample says `evidence: labels` when the grader was asked for sentence numbers; its raw reply then holds `L3`, and the mark holds the sentence. `config/models.yaml` → `samples` and `timeout_seconds` are the knobs. The `offline` provider is a keyword matcher for dry runs and tests, never a real grade. Progress > Grader trust shows the agreement with your hand-graded answers.
5. **A job:** its record and progress are `inbox/jobs/{id}.json`, the raw stream `inbox/jobs/{id}.log`. "Not logged in" means `claude auth login` once in a terminal. "Not found" means `claudecli.find_claude` found no program: the Claude desktop app's copy is a Store package, so outside it the program is under `AppData\Local\Packages\Claude_*\LocalCache\Roaming\Claude\claude-code\`; a shell started by the desktop app sees it at `AppData\Roaming\Claude\` instead, so reproduce from a plain terminal, not from inside Claude.
6. **The app:** `logs/app.log`; config problems show as a banner. Voice depends on faster-whisper with PyAV below 15 (pinned in the `voice` extra); if transcription fails with an `av.open` error, check `pip show av`. `.claude/launch.json` starts the app for a browser pane.
7. **Local models:** Ollama serves 4096 tokens by default and silently cuts a longer prompt; the `ollama` provider type asks for `context_length` (8192) and refuses a prompt that would not fit.
8. **Shell quirks on Windows:** heredocs and backslashes get mangled in some tools; write patch scripts with an editor tool and run `python -I script.py`. `ruff format` moves lines, so re-anchor patches on stable text.
9. **A session turn:** `inbox/talk-session.json` is the state (`busy` while a turn runs, `notice` and `draft` after a failed one), `inbox/talk-session.undo.json` the snapshot a failed turn goes back to. A turn that never ends is a model call still waiting: the provider's `timeout_seconds` bounds it. In tests `COACH_TURN_WAIT=60` makes a request wait for its turn; the app's default is under a second, then the page polls.
10. **Look at the page in a browser** after changing a template or a script: two faults in 0.8.0 (a form posting to the wrong address, a page that never refreshed) were invisible to every Python test. For the Session page without a model, start the app from a script that sets `app.state.talk_coach` to a scripted tutor (as `tests/test_turns.py` does) on a throwaway workspace.
11. **Dropped local connections:** if model calls fail with "forcibly closed" or HTTP 500 from Ollama, test the loopback itself before the code (a loop of plain socket connects to `127.0.0.1`). On this PC in November 2026 Windows was resetting 3 to 9 percent of IPv4 loopback connections after a restart, which also makes `tests/test_launch.py` fail locally while it passes on GitHub. The providers retry dropped connections for that reason.
12. **Run the whole suite** (`pytest -q -p no:cacheprovider`, about three minutes) and `ruff check` before saying a change is done. Tests must never reach a real model.

## How to change things

- **A new record type or field:** schema first (`schema/*.schema.json`), `validate.classify` and `_SCHEMAS`, a loader in `records.py` or its own module, a test that validates a made-up record, then the screen and the docs.
- **A new page:** `app/screens/<name>.py` with a router, register it in `app/web.py` (import and the `include_router` loop), a template extending `base.html`, its path under a section in `app/nav.py` (and a tab if it is one), a TestClient test. The page-renders test walks every section and tab.
- **A new decision the user can take in the app:** a function in `decisions.py` that edits the files and appends to `inbox/decisions.log.jsonl`, a POST route in `app/screens/actions.py`, a button in the template, a test. The schedule is touched only through `scheduler.py` functions.
- **A new research job:** a kind in `jobs.KINDS`, a prompt `coach/jobs/<kind>.md` that writes only proposals in the shapes the Proposals page decides, a button or form that starts it, a test with the fake `claude`.
- **A new session mode or challenge flavor:** a `start_*` method in `runner.Session` (or a `modes.Flavor`), its protocol in `coach/`, the form on the Session page (class `turn-form`, posted through `_submit` in `screens/session.py` so it runs as a background turn), a `note()` before each model call and a `checkpoint()` after anything that must survive a later failure, a test with the scripted tutor.
- **A new subject:** Settings > Library > Add a subject (a `new-subject` job), then approve on Proposals and start a graph review. Analogies stay as text in concept files, never as nodes.
- **Removing:** a concept is deleted from its page in the app or with `coach delete-concept <slug>` (links, mentions, schedule items and misconceptions go; the file is parked in `inbox/deleted/`; attempts stay). Proposals, threads and revisions are rejected from the Proposals page.
- **Every change:** keep `docs/STATUS.md`, `docs/CHANGELOG.md`, `docs/ARCHITECTURE.md` and the Decisions table in `docs/DECISIONS.md` current in the same change. Bump `__version__` in `src/coachkit/__init__.py` and `pyproject.toml` when the user-visible behaviour changes. The user commits; do not run git unless asked.

## The hard rules (brief, section 1)

1. Separate parts (the session runner and research jobs, the core scripts, the app) connected only through files.
2. The schedule is computed by code, never by a model. Only the scheduler writes `schedule.json`.
3. Every grade point is backed by a quote from the user's transcript, or says "absent".
4. The grader runs on a different model family from the tutor and prober; `coach check-config` and the Models page refuse otherwise.
5. A bounded daily workload with a recovery plan; no streaks, no guilt mechanics.
6. Keys live only in environment variables; config names the variable, never the key.
7. Nothing changes the graph without the user's approval: research jobs and "Propose graph updates" only propose; the Proposals page decides.
8. Any model role can run on a local or remote model, chosen per role on the Models page; local is the default, and the user confirms before a role first sends anything off the machine.

## Models and moving to another machine

Roles and models are in `config/models.yaml`, changed on Settings > Models. The tutor and prober default to `llama3.1:8b` through Ollama (family meta); `claude-code` with model `sonnet` runs them on Claude through the user's Claude Code login (no API key; uses the subscription); `anthropic`, `openai`, `gemini` and `openrouter` use a key in `.env`. The researcher is always Claude Code (jobs need web tools). The grader is `qwen2.5:7b` through Ollama (`ollama` provider of type `ollama`, Ollama's own `/api/chat`, `context_length: 8192`, `timeout_seconds: 900`). On an `ollama` tutor the runner sends compact prompts (only the coach-file sections a step needs and the concept's five body paragraphs plus criteria text).

To move: copy the folder without `.venv/` and `logs/` (or clone the repository), install Python 3.12 or newer, create the venv and install as above, install Ollama and pull the models (or set other providers), install and log in to Claude Code for research jobs, run `coach check-config`, the test suite, and start the app. Paths are relative to the folder. The first transcription downloads the whisper model.

## Open items worth knowing

- Local models are the default for every model role, and the user wants it that way: never make a remote model the default. On this CPU-only laptop a session turn with the local 8B tutor takes 75 seconds to 2.5 minutes and a three-sample grade about eight minutes (turns run in the background with progress); the 8B misreads the learner when it writes feedback, so on an `ollama` tutor feedback is built from the grader's marks (`session.feedback`); the Models page lets the user pick another installed model or move a role to `claude-code` or a hosted model by choice.
- The local 7B grader (`qwen2.5:7b`) passes 3 of the 8 trap cases (measured 2026-11-28, one sample each, the same with quotes or with numbered sentences): it over-scores confident wrong claims. With quotes it also copied the criterion instead of the learner's words and lost the marks to the quote rule, which is why a local grader cites numbered sentences (`grading.evidence`, `grade.resolve_quote`). A stronger grader is the real fix and is the user's choice; never change the default model. Disputes build the hand-graded set that measures it (Progress > Grader trust).
- Research jobs have only been tested against a fake `claude`; the first real run needs `claude auth login` once.
