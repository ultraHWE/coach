# Changelog

One entry per build phase or notable change. Newest first.

## 0.7.0 — 2026-10-14 — everything in the browser: one runner, research jobs, the graph as a route planner

Built from the reviewer's build plan (2026-10-14), which the user adopted. No slash commands remain: every flow works from the app.

- **Research as background jobs** (`jobs.py`, Inbox > Research jobs): new subject, open a layer deeper, review the graph, thread, graph updates from an answer, ingest material (new: paste or upload, a few concepts), revise a concept (leech or criteria), mechanism diagrams, plus in-process re-grade and the grader check. Each runs Claude Code headless (`claude -p --restricted --permission-mode dontAsk`), allowed only to read, search and fetch the web, write proposals under `inbox/`, `sources/`, `graph-reviews/` and new `concepts/` files, and run `coach validate`; `.env` is denied. Live progress, a timeout and a stop button. **The guard:** every confirmed record is fingerprinted before a job and restored if the job changed it. Prompts in `coach/jobs/` replace the interactive skills. The buttons that used to queue requests for "the next session" (go deeper, propose graph updates, make a thread, leech decisions, disputes) now start the job at once.
- **One session runner** (`runner.py`, the Session page): today's session, one item, learn a concept, quiz (a concept, or the path to it), **assess** (adaptive placement: broad first, up after a pass, down to prerequisites after a miss, cold, no teaching until the end, a validated report under `assessments/`, the schedule seeded from the attempts) and **challenge** (one protocol, five flavors: defend, compare, diagnose, decide, hands-on; the tutor maps the material privately into inline criteria, three to five probes, evidence-only scheduling, a comparison record for Compare). The Claude Code session path, the Talk/Speak split, `coach voice` and the terminal launcher are gone (`/talk` and `/voice` redirect).
- **Voice in the session**: record, transcribe on this PC, the transcript lands in the answer box with its word timings to fix before sending; keep-audio per answer.
- **Models and privacy** (Settings > Models): local stays the default for every role, local providers are listed first, and the model field offers the models installed in Ollama (family filled in from the pick; a local model without a family is refused with a plain message; a banner when Ollama is not running). Per role provider and model, local/remote badge, key status, a test button; a role moving from local to remote needs a confirmation that says what leaves the machine; the grader-family rule is enforced and a refused edit leaves the file untouched. A one-line "where each role runs" on Today and Session. New provider type **`claude-cli`** (`claude-code` in `models.yaml`): the tutor and prober on Claude through the user's Claude Code login, no key. Config edits keep the file's comments (`configedit.py`).
- **Six sections** (`app/nav.py`): Today, Session, Learn, Inbox, Progress, Settings, with tabs. Misconceptions became Weak spots. The Proposals page says decisions happen there. A badge on Inbox counts proposals waiting and jobs running.
- **Concept page**: criteria and sample questions hidden until the first cold attempt ("Show them anyway"); "predicted recall 82% · next review in 6 days"; Learn this, Quiz me, Quiz me on the path, Challenge me, Make it a goal; same-word-in-another-field warnings; a "from your own material" badge.
- **The graph as a route planner** (Learn): **Goals** (target concepts in `goals.yaml`, the unlock chain, your position, what is available now, fog beyond two locked steps), **What you can learn now** (forward reachability), **Territory** (subjects as regions, cells by comfort, faded by recall, a 90-day replay), **From what you know** (each concept's bridge from a familiar idea with where it breaks, and linked pairs across fields that share a term), heavier edges for links drawn from your own answers, **Mermaid diagrams** rendered from concept bodies (and a diagrams job that proposes them).
- **Grader trust** (Progress): disputes now take your mark per criterion; your marks join `benchmark/transcripts/` as hand-graded answers; the check reports agreement per mark and keeps a history; a warning when the grader changed since the last check; uncertain grades offer a re-grade, in the session and on the attempt page.
- **Schedule**: **deadlines** (Settings > Schedule: hold X% of a subject retained by a date; an item whose recall on the date would fall short comes up earlier, at the earliest day from which one more good review carries it past the date; `schedule.json` is never changed by it), **measured minutes** per item kind replace the guesses once three attempts exist, **Scheduler internals** (stability, difficulty, recall per item).
- **Tutoring**: a "why is this true" probe after a clean first answer (elaborative interrogation); source excerpts matched to each criterion ground the explanations and probes (`excerpts.py`); attempts record `duration_seconds`.
- **Phone access**: with `app.host: 0.0.0.0`, other devices need the access link once (token in `COACH_APP_TOKEN` or `config/.app-token`, kept out of git); this PC never does.
- **Deliberate changes to recorded decisions** (the user's plan, marked DELIBERATE there): the user's own material may become criteria, tagged `source_confidence: personal`, graded like solid ones once approved and badged; the concept page shows the plain-language recall line (raw internals stay in the advanced view); the app's runner is the only runner.
- **Git and the public showcase (2026-11-28):** the workspace is a git repository; `.gitignore` leaves out the app's working state (the session in progress, the last transcript, the computed queue, the graph check, job records). `scripts/publish_public.py` builds the public showcase repository from this private one: the code, tests, schemas, coach files, docs (not `docs/history/`) and the concept graph, with every concept's progress reset to unseen; no personal records, no cached third-party pages; it scans the result for keys and personal paths and refuses on a hit. `.github/workflows/tests.yml` runs lint and the tests on Windows for every push. The phone-access check is now plain ASGI middleware instead of `@app.middleware("http")`, whose per-request task a Quit or goodbye could cut off mid-reply.
- **Fixed after the first real use (2026-10-16):** research jobs failed with "the claude program was not found" when the app was started from Explorer. The Claude desktop app is a Store (MSIX) package: its copy of Claude Code really lives under `AppData\Local\Packages\Claude_<id>\LocalCache\Roaming\Claude\claude-code\`, and Windows shows it at `AppData\Roaming\Claude\` only to processes started inside the package. `claudecli.find_claude` now looks in the package folder too (newest version wins), and the error says where it looked.
- **Fixed on the way:** a question without an audience wrote `audience: null`, which the schema rejects, so grading failed for every stored sample prompt in a live session; the launcher could not find the `claude` program bundled with the Claude desktop app; Diagnose and Decide attempts were not valid records (modes missing from the schema, the grader and the scheduler).
- Schemas: attempt modes `diagnose`, `decide`, `handson`; `source_confidence: personal`; links `from_answer`; `goals.schema.json`. Tests: 240, lint clean.

## 0.6.3 — 2026-10-13 — concept bodies in a spoken voice; local prompts that fit

- **Tone** (`coach/tone.md`, new): how a concept body is written. Five short paragraphs (in one breath; why it exists; how it works; where it breaks; the nearest thing you already know, with where the analogy stops), then Notes and Sources, the way a senior engineer explains it at a whiteboard. Standard numbers and years go under Sources. The criteria stay precise. `coach/researcher.md` points to it.
- **Every concept body rewritten in that tone, as proposals:** 285 body-only revisions in `inbox/rewrite-<subject>/` (12 folders). The frontmatter is byte-for-byte the live file's, so criteria, links and schedule are untouched. Every old `[[wikilink]]` and source is kept, and new wikilinks only name existing concepts. All 285 pass `coach validate`. The user approved all of them on 2026-10-14 ("apply all"); they were applied through `decisions.apply_revision`, the same path as the Proposals page button, together with the identical OSI example in `inbox/tone-example/`. After applying: all records valid, graph check unchanged, 1049 body wikilinks, all resolving.
- **Stored sample prompts first:** the runner's question step asks the concept's own `sample_prompts` (one per attempt, skipping ones already asked) before calling the tutor model. It accepts the model's question under `text`, `question` or `prompt`, and retries once with a minimal instruction.
- Proposals page: "Revised concepts waiting for approval" (was "Revised criteria"), because a revision can carry a new body, new criteria, or both.
- **Fixed: local prompts were cut in half.** Ollama serves a 4096-token context by default and silently truncates a longer prompt (its log showed `truncating input prompt limit=2050 prompt=4160`). The tutor's instructions fell off the top, so the model summarised the context instead of returning JSON. A new provider type, `ollama`, calls Ollama's own `/api/chat` with `num_ctx` from `context_length` (8192 in `config/models.yaml`) and JSON mode. It refuses a prompt estimated not to fit, and fails with a clear message when Ollama reports reading a cut prompt. The grader on `qwen2.5:7b` goes through the same provider and is protected the same way.
- **Compact prompts on a local tutor:** with an `ollama` tutor the runner sends only the coach-file sections each step needs, plus the concept's five body paragraphs and its criteria text. Measured with `llama3.1:8b` on this Ryzen 7 5700U (prompt tokens, seconds, full → compact): learn 2208 → 1217 tokens, 178 → 82 s; probe 2312 → 1444, 142 → 73 s; feedback 2363 → 1464, 243 → 157 s; new question 3570 → 1621, 163 → 91 s; wrap-up 1434 → 219, 77 → 26 s. Every reply was valid JSON. Talk works on this machine but is not conversational. Speak plus the Claude Code session stays the daily path (see STATUS).
- Tutor and prober on `llama3.1:8b` (family meta) and the grader on `qwen2.5:7b` (family qwen), as in 0.6.2. Tests pin the tutor roles to `claude-code` in the test workspace, so no test calls a model. 185 tests, lint clean.

## 0.6.2 — 2026-10-13 — the Talk page on a local open model

- Tutor and prober now run on `llama3.1:8b` through Ollama (family meta; the grader stays on `qwen2.5:7b`, family qwen), so the Talk page and `coach talk` run the whole session on this PC with no key. Swapping to a hosted model is two lines in `config/models.yaml` (commented examples there) plus the key in `.env`.
- Tests pin the tutor roles to the Claude Code runner in the temporary workspace, so no test ever calls a model.

## 0.6.1 — 2026-10-13 — recording works again, start/stop instead of hold

- Fixed: every in-app transcription failed with "open() got an unexpected keyword argument 'metadata_errors'": faster-whisper 1.2 does not work with PyAV 15 and later. The voice extra now pins `av<15` (installed 13.1.0). The error was only visible in the small status line, which is why no transcript ever appeared.
- Speak and Talk pages: one button starts the recording and the next click (or the space bar) stops it, with the elapsed time shown while recording and while transcribing; errors show in a banner; the transcript appears under the button. Shared script `static/recorder.js`.
- The whisper model is loaded once per process and kept (`voice.load_model`), so a one-minute answer transcribes in about ten seconds on this PC instead of twenty.
- The Speak page says what it is for (dictating an answer for the Claude Code session) and how it differs from Talk (the whole session inside the app, needs an API tutor).

## 0.6.0 — 2026-10-13 — Coach: the name, deletion, the handoff, portability

- Renamed to **Coach** everywhere (app title, launcher, docs; the brief is `docs/brief.md`, the plan and Decisions table `docs/DECISIONS.md`, history under `docs/history/`).
- **Delete a concept** from its page in the app (type the slug to confirm) or with `coach delete-concept <slug>`: its links leave `links.yaml`, other concepts and threads stop naming it, its schedule items, misconceptions and pending requests go; attempts stay; the file is parked in `inbox/deleted/`.
- **Handoff for any AI tool:** `AGENTS.md` rewritten as the complete context (layout, run, test, the debugging recipe, how to change and remove things, models, moving machines); `CLAUDE.md` reduced to the session rules and points to it; the README to what a new machine needs.
- **Portable:** the validation hook is `scripts/validate-hook.sh` (finds the venv on Windows or Unix), `start-coach.sh` for macOS and Linux, permissions for both venv layouts.

## 0.5.0 — 2026-10-13 — threads, comfort over time, the answer-to-graph bridge

- **Threads** (`threads.py`, `threads/{slug}.md`, `schema/thread.schema.json`): a question answered across subjects as a grid of stages × columns of `[[wikilinks]]`. The agent proposes (`/thread`, or the Threads page's request form) to `inbox/threads/`; the user approves on the Proposals or Threads page. The thread page shows the grid coloured by comfort, the confirmed links among its concepts, the principles it runs on, and the gaps (adjacent stages with no link; empty cells). First proposal: "A reliability failure in a system".
- **Comfort** (`comfort.py`): the latest graded attempt's overall score per concept, banded low/mid/high by the scheduler's thresholds. The concept page draws the curve over attempts (cold solid, assisted dashed); graph nodes and thread cells are coloured by it. Read from attempts only; never sent to the grader.
- **The bridge**: "Propose graph updates from this answer" on every graded attempt queues a `graph-from-attempt` request; `/absorb` turns the user's own words into link, note or criteria proposals that wait for approval. Nothing changes by default.
- Proposals page: threads waiting for approval; requests listed by kind (thread, graph updates, layer, leech).

## 0.4.1 — 2026-10-13 — local grader, benchmark optional, cleanup

- The grader runs on a local model (Ollama, `qwen2.5:7b`), keyless. Per-provider `timeout_seconds` (900 s for Ollama) because a 7B model on a CPU needs minutes for a long prompt.
- `check-config` no longer mentions the benchmark; the benchmark is an optional tool. README, STATUS and the grader instructions reworded accordingly.
- Audit recorded in the plan: the grader never sees past scores or earlier attempts.

## 0.4.0 — 2026-10-13 — three software-side subjects for an engineer coming from the web

- **ROS 2 and autonomy** (30 concepts): the computation graph, nodes and executors, topics, DDS and the RMW layer, QoS and its silent mismatch, services, actions, parameters, launch and lifecycle, time, tf2 and REP 105 frames, URDF, the sense-to-act pipeline, sensors, odometry and the EKF, SLAM and AMCL, costmaps, Nav2, ros2_control, real-time against best effort, multi-machine and micro-ROS, SROS2, the tools, executor starvation.
- **Embedded firmware** (30): firmware without an OS, the memory map, the toolchain and linker script, startup, volatile and barriers, undefined behaviour, static allocation, stack overflow, the superloop, the ISR as a preempting callback, ISR races, RTOS tasks and scheduling, ticks and timers, queues and semaphores, priority inversion, determinism and WCET, state machines and active objects, drivers and the HAL, the MPU, flash settings, low power, bootloaders and updates, the watchdog contract, faults and post-mortem, debugging, testing, debouncing, device security.
- **Autonomous edge systems** (30): autonomy levels and intent-based tasking, DDIL and the edge-cloud split, loss-of-link behaviours, publish/subscribe decoupling, brokered against brokerless, delivery semantics, store-and-forward, the global data space, keyed instances, discovery without a registry, entities and tracks, the data-centric mission platform (Lattice as the public example), CRDTs, CAP for a fleet, split brain, mesh and MANET routing, delay-tolerant networking, fleet time sync, GNSS denial, perception at the edge, fail-safe and run-time assurance, zero trust, fleet updates, open architectures, Cursor on Target and TAK, stale world state, decouple by data.
- Every concept of the three names the nearest backend or frontend idea and where that mapping breaks; each proposal carries a suggested learning order for a software engineer.
- A second cross review joined the three new subjects to each other and to the existing principles; the edge subject's pending links to ROS 2 and firmware were remapped and confirmed in both directions.
- Graph now: 285 confirmed concepts in 12 subjects, 2264 confirmed links, 923 of them cross-topic; validation and graph check clean. 174 tests, lint clean.

## 0.3.0 — 2026-10-12 — nine subjects, the cross-subject review, usable out of the box

- **Seven hardware subjects** researched from primary sources and applied under the user's standing approval: memory technologies, embedded interfaces, RF engineering, embedded compute platforms, high-speed digital design, power electronics and protection, PCB layout. Each has its graph review in `graph-reviews/` with the proposal beside it.
- **One cross-subject review** over all nine subjects: merges of duplicate concepts, same-principle links between the hardware and networking subjects, reverse links, reclassifications and shared principle concepts; recorded in `graph-reviews/2026-10-12-cross-subject.md` (dropped files kept in `graph-reviews/merged/`).
- Graph now: 193 confirmed concepts in 9 subjects, 1446 confirmed links, 543 of them cross-topic; validation and graph check clean.
- The grader names a concrete default model (`gemini-2.5-flash`), so only the key in `.env` is missing before the first real grade. The launcher's comment no longer calls the app read-only.
- 174 tests, lint clean.

## 0.2.0 — 2026-10-12 — the pending items: search, backlinks, tags, previews, the second runner, tests, hands-on, calibration, equations, mobile

- Performance at 170 concepts and 1100 links: parsed concept, link and misconception files are cached per file version (size and modification time), so a page re-reads only what changed; the C YAML loader is used when available; the graph page's link tables render only when asked. Home went from about 10 s to under 0.5 s.

- **Obsidian side.** Full-text search over concepts, attempts, sessions, reports and misconceptions (`search.py`, the box in the top bar, `/search`); a "Mentioned in" panel on every concept page (other concepts' notes, your answers and feedback, sessions, reports); `tags` in concept frontmatter with a tag filter; hover previews on every wikilink in page text.
- **The second runner** (`runner.py`): the whole coaching session as a state machine driven by a tutor model through the provider adapter, with the grader on its own family. Two front ends on one machine: the **Talk page** in the app (type or hold-to-talk, show me the answer, skip, stop) and `coach talk` in the terminal. Needs `roles.tutor` and `roles.prober` on an API provider; with the Claude Code runner it says so. Writes the same attempt, schedule and session records.
- `coach run-tests`: a solution against JSON cases or a pytest file, with a timeout; the result goes into a Defend attempt's `work.tests`.
- `coach handson` and `/handson`: run a command locally or on a board over ssh, keep the output, explain it, be graded.
- Difficulty calibration (`calibration.py`): pass rate per question lens; `coach score` stamps each cold attempt's lens difficulty; Trends groups axis scores by band.
- Equations: `$…$` and `$$…$$` render with KaTeX when online (raw TeX stays readable offline).
- Mobile: a phone-width layout; `app.host` can expose the app on the local network (no login, so only on a trusted network).
- Fixed: link ids were allocated as list length plus one, so after a merge shrank the list a new link could reuse an existing id; ids are now the highest number plus one.
- Fixed: the frontmatter splitter returned an empty body for every concept, so definitions, previews and body backlinks were blank.
- Hardware subjects in research (seven, in three waves); memory technologies proposed first.

## 0.1.0 — 2026-10-12 — version 1 complete, pending the live runs

- Approved by the user ("approve all"): criteria version 2 for the 25 OSI concepts; the second subject, Internet transport (TCP and UDP), 17 concepts and 129 links, of which 66 join the two subjects; decisions recorded in `graph-reviews/2026-10-12-internet-transport.md` and `…-osi-model-criteria-v2.md`. The graph: 42 confirmed concepts, 235 confirmed links, no cycle, no orphan.
- Approve-all buttons on Proposals (every proposed concept of a subject, every link of a proposal file).
- Target levels per subject (`targets` in `config/coach.yaml`) and a Subjects card on Home: state counts, retained share against the target, the gap, and the links to other subjects with how many were explained.
- Everything the brief's version 1 lists is built. What remains is the user's: the grader key, the benchmark on the real grader, the first live session, ten graded transcripts, the two-week trial, and git.

## 0.0.8 — 2026-10-12 — speak in the app, read aloud, next up, diagnose and decide

- **Speak page** (`/voice`): hold-to-talk in the browser; the server transcribes locally with faster-whisper (word timings) and writes `inbox/latest.json` exactly as `coach voice` does; "keep the audio" stores the recording beside the transcript. `app.voice_model` picks the model.
- **Read aloud**: the browser's own voice reads a concept's sample questions and an attempt's top feedback (no install, nothing leaves the PC). `coach say` reads text with the operating system voice (pyttsx3, `tts` extra); the session protocol uses it when `session.read_feedback_aloud` or `session.read_questions_aloud` is on; `session.speech_rate` sets the pace.
- **Next up** on Home (`recommend.py`): what to practise next with the reason: a weak prerequisite many concepts depend on, an open misconception, a leech awaiting a decision, a concept introduced but never demonstrated, a demonstrated concept whose predicted retention is about to fall under the target, the learning frontier.
- **Diagnose and Decide modes** (`coach/diagnose-decide.md`, `/diagnose`, `/decide`): applied problem solving from evidence revealed step by step, and engineering judgment under constraints; inline criteria with slots, evidence-only scheduling like Defend.
- **Criteria revisions** on the Proposals page: a proposed copy of a confirmed concept (for example `inbox/criteria-v2/`) is listed with the version and point counts, and Apply / Reject / Apply all buttons copy it over the live file; past grades keep the version they were marked against.
- OSI criteria version 2 drafted by the researcher in the four-slot style, awaiting approval. Second subject (Internet transport: TCP and UDP) under research.

## 0.0.7 — 2026-10-12 — work from the app, a simpler graph, understanding-first criteria

- Rule removed by the user: "the app never calls a model". The app now takes decisions and launches the agent. Buttons: approve or reject a proposed concept or link, decide a leech (retire now, or queue rewrite / split / prerequisite for the next session), dispute a grade (queues a re-grade), dismiss a speech flag, postpone an item or the whole day. Each applies through `decisions.py`, which calls the same code the scripts use, and appends to `inbox/decisions.log.jsonl`.
- Launch buttons on Home (`app/launcher.py`): today's session, one item, review the graph, and forms for assess, defend, compare, add a subject, learn one concept. Each opens a terminal running Claude Code with the command. If the `claude` program is not found, the page shows the command to paste; `app.claude_command` in `config/coach.yaml` can point at it.
- Graph: the ladder is the default (prerequisites only, one hop, at most eight nodes, the rest folded into chips, "part of" and "often confused with" as text); a path view lists every prerequisite chain from the roots to the concept; "everything" is the old full local view.
- Concept page: criteria shown in four slots (why it exists, how it works, where it breaks, what it needs and enables) with the sample questions; misconceptions as "not:" chips; axes and sources behind a fold. Misconceptions page reduced to the belief, the concept and the count.
- Criteria schema: optional `slot`. Researcher instructions rewritten for the four-slot, understanding-first style; the OSI concepts are being re-drafted as criteria version 2 for approval (`inbox/criteria-v2/`). Default assessment style: first principles.

## 0.0.6 — 2026-10-12 — modes, records and the trust benchmark (Phases 6 and 7)

- Defend, Critique and Compare attempts carry their own `criteria` (the decision list, the planted weaknesses, the comparison), graded and scored on them; `coach schedule update` treats them as evidence about the concepts they name (lapses from attributed gaps, light credit on a pass), never as review items.
- Structured records with schemas and validation: `assessments/` (placements per concept, root gaps, cross-topic connections, signals, change since the previous report in the same style), `comparisons/` (files, attributes, patterns with their concepts, outliers, the graded answer), `graph-reviews/` (every proposal with the user's decision, what was added, merged, re-linked, moved, and cross-topic links). The app renders each; the first OSI review got its frontmatter.
- Home lists every mode with its command; the Reports tabs name Assess mode and Compare mode and say which command fills them.
- `coach benchmark` (`benchmark.py`): the eight traps from `coach/grader.md` as `benchmark/traps/*.json` with their own criteria and expected marks; agreement with the user's marks on `benchmark/transcripts/`; `--regrade N` for the grader-consistency figure; `benchmark/results/{date}.json` with a verdict; exit 1 when a trap fails. `coach check-config` says whether the configured grader has passed.
- The offline matcher fails the reasoning traps, as it should: it is not a grader.

## 0.0.5 — 2026-10-12 — voice and the finished app (Phases 4 and 5)

- `coach voice` (`voice.py`): push-to-talk with faster-whisper on the CPU, word timings, `inbox/latest.json` and `latest.txt`, clipboard; `--keep` or `session.keep_audio_default` keeps the WAV in `inbox/`, otherwise nothing is kept; `--from-file` transcribes a 16 kHz WAV; `--list-devices`. The draft `scripts/voice_helper.py` is gone.
- `coach metrics` (`metrics.py`): words per minute without the leading pause, fillers and hedges (multi-word phrases too) with positions, long pauses (never across a probe), time to the first key point from the grader's quote, `--dismiss N` kept across recomputation and excluded from counts, `--audio FILE` moves a kept recording beside the attempt and sets `audio_kept`.
- The app: the clickable local graph as inline SVG (`svggraph.py`: one or two links around a concept, hierarchical by prerequisites, filtered by link type, coloured by state, orphans and proposals marked, identical layout on every visit); the three progress tiles (`progress.py`: measured retention, forecast load, retained count) with a forecast sparkline and a hide-tile control; axis and speech charts on Trends (`charts.py`); the "go one layer deeper" request on a concept page, the app's only write (`inbox/requests.json`), shown on Home, Proposals and the graph.
- Tests for the voice pipeline without a microphone, the metrics, the layout's determinism, the single write, the tiles and the charts.

## 0.0.4 — 2026-10-12 — the core loop and the scheduler (Phases 2 and 3)

- `coach grade` (`grade.py`, `providers.py`): the grader adapter over plain HTTP for Gemini, OpenAI, Anthropic and OpenAI-compatible endpoints; N samples, consensus marks with agreement, low-confidence flag; the quote rule enforced (a mark without a verbatim quote is withdrawn), source-limited criteria capped at partial; `--second` for the second attempt. An `offline` keyword-matcher provider for tests and dry runs, labelled "not a real grade".
- `coach score` (`score.py`): axis scores, overrides, overall by style, outcome, FSRS rating (cold only), interview signals.
- `coach schedule update` (`scheduler.py`): py-fsrs without learning steps or fuzz; assisted attempts return cold in a day; prerequisite credit, lapse propagation, misconception items (`{slug}-{criterion}`), the leech rule with `inbox/leeches.json`, and the concept `state` line (introduced, demonstrated, retained).
- `coach schedule postpone` with the predicted retention drop logged; `coach schedule simulate --retention R` with weekly minutes and a per-day sparkline.
- `coach queue` (`queue.py`): due items ordered by overdue age and dependents, interleaved (no concept next to its prerequisite or neighbour), bounded by minutes, backlog recovery with "cleared by" and frozen intake, the learning frontier with prerequisite gates, link intake, `--one`; writes `inbox/queue.json`.
- `attemptfile.py`: scripts write an attempt only after it validates. Known errors print one line (no key, no model id, unreachable endpoint, no JSON, not confirmed, no scores).
- Tests for every piece plus the scripted three-concept run (`tests/test_loop.py`).

## 0.0.3 — 2026-10-12 — graph check, graceful failures, first subject (Phase 1)

- `coach graph check` (`graph.py`): cycles in confirmed `requires`, dangling targets, frontmatter links missing from `links.yaml`, unconfirmed links in use, orphans, no criteria; `inbox/graph-check.json`.
- Failing gracefully: one-line CLI errors, config problems reported instead of raised, app banner for a broken `coach.yaml`, error page instead of a bare 500, broken records marked "unreadable". `tests/test_graceful.py`.
- First subject: OSI model. 25 concepts approved and confirmed, 106 confirmed links written to `links.yaml`, 12 sources under `sources/osi-model/`, the proposal and decisions in `graph-reviews/2026-10-12-osi-model.md`. Analogies stay as text in the concept files.
- `coach validate` accepts unquoted YAML dates in `links.yaml` and `misconceptions.yaml`.

## 0.0.2 — 2026-10-12 — app shell with navigation (Phase 0b)

- `coach app`: FastAPI + Jinja2 read-only UI in the shape of the Health Tracker and Finance Tracker apps: 127.0.0.1 only, heartbeat lifetime (`app/lifetime.py`), Quit, already-running detection, `logs/app.log`, `--port`, `--no-browser`, `--idle-timeout`, `--startup-grace`.
- Nine screens with top-bar navigation and empty states, reading the files through the new `records.py`.
- `config/coach.yaml` → `app:` section (port 8767, idle timeout, open browser).
- `Start Coach App.cmd` launcher; `AGENTS.md`, `docs/ARCHITECTURE.md`, `docs/STATUS.md`, this file.
- Tests: pages on empty and populated workspaces, lifetime with a fake clock, real-process launch.

## 0.0.1 — 2026-10-12 — skeleton and contract (Phase 0)

- Python 3.12 and a `.venv/`; `coach check-config` and `coach validate` finished; the write hook calls the venv interpreter directly.
- Fixed: Windows console crash on non-ASCII output; hook crash when the written file no longer exists; `date-time`/`date` formats were never checked; unquoted YAML dates in frontmatter.
- Schemas tightened: a present or partial mark needs a quote; `cold: false` ⇔ `assisted_reason`; every asked criterion has a mark; slugs, dates and ids pattern-checked and unique.
- Decisions table added to `docs/DECISIONS.md`; 25 tests; explicit ruff rules.
