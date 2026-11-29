# Coach

> **About this repository.** This is the public copy of a tool I build and use every day. It holds
> the whole app, its tests and docs, and the concept graph it teaches from (13 subjects, every
> concept reset to "unseen"). My own learning records (answers, grades, schedule) and the cached
> third-party pages that the criteria cite under `sources/` stay in a private repository, so those
> citations point at files that are not here. Tests run on every push (see Actions).

A personal, local, voice-first technical coach, used entirely in the browser. Research jobs read public sources (or material you paste) and propose a concept graph you approve (Obsidian-compatible Markdown with typed links); the coach quizzes you out loud; a separate grader model marks each answer against the concept's evaluation criteria with quoted evidence; code computes scores and the review schedule. The graph doubles as a route planner: set a goal, see the chain of prerequisites to it, what is unlocked now, and what is still in the fog.

**State (2026-11-28): version 0.8.0.** Twelve subjects (285 concepts, 2264 links), a thirteenth (embedded Linux) proposed. Every model role runs locally through Ollama by default; on Settings > Models you can pick another installed model, or move a role to Claude through your Claude Code login or a hosted model with a key. Transcription always runs on this PC. Working on this folder with any AI tool or person starts at `AGENTS.md`.

## Start

Windows: double-click `Start Coach App.cmd`. macOS or Linux: `./start-coach.sh`. Close the browser tab to stop the app.

- **Today**: what is due, your goals, and the buttons that start a session.
- **Session**: today's session, one item, learn a concept, quiz, assess a subject, or a challenge (defend your work, compare a set, diagnose a problem, decide between approaches, explain command output). Record your answer, check the transcript, send.
- **Learn**: concepts, goals (the route), the graph, the territory map, "from what you know" (bridges and false friends), threads.
- **Inbox**: proposals to approve, and research jobs (add a subject, ingest material, open a layer deeper, review the graph, diagrams).
- **Progress**: trends, weak spots, attempts, reports, sessions, grader trust, scheduler internals.
- **Settings**: models per role, schedule (daily minutes, retention, exam-style deadlines), voice, library, phone access.

## Setup on a new machine (about fifteen minutes)

1. Python 3.12 or newer. From this folder:

   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
   pip install -e ".[dev,app,voice,tts]"
   coach check-config
   ```

   The venv must be at `.venv/` in this folder: the launchers and the record-validation hook look for it there. `voice` and `tts` are optional (transcription and read-aloud).

2. The local models (the defaults). Install [Ollama](https://ollama.com), then:

   ```bash
   ollama pull qwen2.5:7b
   ollama pull llama3.1:8b
   ```

   Local is the default and sessions need nothing else. On a CPU-only laptop a tutor turn takes a minute or two and a grade several; the page shows what is happening meanwhile and you can leave it. The small local grader is a rough signal, not a measurement: Progress > Grader trust checks any grader against trap cases and your own marks. You can pick another installed model, or move a role to `claude-code` or a hosted model, any time on Settings > Models (the grader stays on a different model family).

3. Optional: Claude Code, only for research jobs (adding a subject, ingesting material, opening a layer deeper); sessions do not need it. `irm https://claude.ai/install.ps1 | iex` (Windows PowerShell) or `curl -fsSL https://claude.ai/install.sh | bash`, then log in once: `claude auth login`. The app also finds the copy bundled with the Claude desktop app; Inbox > Research jobs checks the login. Do not set `ANTHROPIC_API_KEY` in your shell (it would bill the key instead of your subscription).

4. Check: `python -m pytest -q -p no:cacheprovider` (all green, a few minutes), then start the app.

To move the whole thing, copy the folder without `.venv/` and `logs/` (or clone the repository) and do the steps above. Everything is relative to the folder.

## What is in here

| Path | What it is |
| --- | --- |
| `AGENTS.md` | The handoff: where things are, how to run, test, debug and change the app. Read first |
| `docs/HOW-TO.md` | For you: how to switch models, and what every page does underneath |
| `CLAUDE.md` | The rules for Claude Code here (maintainer, and worker inside research jobs) |
| `docs/brief.md` | The design (the north star); `docs/DECISIONS.md` the Decisions table; `docs/ARCHITECTURE.md`, `docs/STATUS.md`, `docs/CHANGELOG.md` |
| `coach/` | Role instructions: tutor, prober, grader, researcher; rubric, question gate, prompt taxonomy, feedback rules, session protocol, challenge protocols; `jobs/` the research job prompts |
| `config/` | Model per role; session, scheduler, learner and job settings; deadlines |
| `schema/` | JSON Schema for every record type |
| `concepts/`, `links.yaml`, `threads/`, `goals.yaml` | The graph: one Markdown file per concept, typed links, threads, your goals |
| `attempts/`, `material/`, `sessions/`, `assessments/`, `comparisons/`, `graph-reviews/`, `misconceptions.yaml`, `schedule.json`, `inbox/` | Your records: answers with grades, what you gave challenges, summaries, reports, the schedule, proposals and jobs |
| `sources/` | Cached pages (and ingested material) the criteria cite |
| `src/coachkit/` | The Python package: the `coach` command and the web app |

## How a session goes

The queue brings what is due (bounded; a backlog gets a recovery plan, never a wall; a deadline brings items forward). You explain a concept, out loud or typed; the coach probes once per turn, asks "why" after a clean answer, and never confirms; the grader marks each criterion present, partial or absent with a quote from your words; code scores it and schedules the next review. Feedback is the top two or three items; when the grader was unsure you can have it re-grade. Your comfort with each concept is drawn over time on its page and colours the graph and the territory. If an answer connected things the graph does not, "Propose graph updates from this answer" starts a research job that proposes links or notes; nothing changes until you approve them.
