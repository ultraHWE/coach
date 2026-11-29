# How to use Coach

Two things: how to choose models, and what every page does and what happens underneath. Written 2026-10-14 at version 0.7.0; current to 0.8.0 (2026-11-28).

## 1. Choosing models

Settings > Models changes them in the app; underneath it edits `config/models.yaml` (comments kept) and checks the result the way `coach check-config` does. The file has **providers** (where a model is called and which environment variable holds the key) and **roles** (which provider and model each job uses). Keys never go in the file; they go in `.env` (copy `.env.example`), one line per variable; the app never writes `.env`.

### The roles and what uses them

| Role | What it does | Used by |
| --- | --- | --- |
| `tutor` | Explains, asks the question, maps a challenge into criteria, writes feedback and the session summary | Every session in the app, and `coach talk` |
| `prober` | Asks the follow-up probes (and the "why" probe after a clean answer), never confirms or denies | Same |
| `grader` | Marks each answer against the criteria with quotes | Every grade: sessions, re-grades, `coach grade`, the grader check |
| `researcher` | Researches and proposes concepts, links, criteria, threads, diagrams | Research jobs only; always Claude Code (it needs web tools) |

Transcription is not a role: it always runs on this PC (faster-whisper, Settings > Voice).

### The rules

- The grader must be a different model family from the tutor and the prober. The Models page refuses a change that breaks this and leaves the file as it was. The family is read from the provider (`anthropic`, `openai`, `google`) or, for Ollama and OpenRouter, from the `family:` on the role (`meta`, `qwen`, `mistral`, …). `claude-code` counts as `anthropic`.
- Local is the default. The first time a role moves from a local model to a remote one, the page asks you to confirm that your answers (and for the tutor and prober, the concept notes and criteria) go to that provider.
- What you pay depends on the model you pick: Ollama is free, `claude-code` uses your Claude subscription, API providers bill your key.

### Choices

**Local (default).** `tutor` and `prober` on `llama3.1:8b`, grader on `qwen2.5:7b`, all through Ollama. On this CPU-only laptop a tutor turn takes one to three minutes; prompts are compact on a local model, and the context window is set to 8192 so nothing is cut.

**Claude through your Claude Code login (no key).** Pick provider `claude-code`, model `sonnet` (or `opus`, `haiku`) for the tutor and the prober. Needs Claude Code installed and logged in once (`claude auth login`). Keep the grader local or on another non-Anthropic family.

**A hosted tutor on a key.** `anthropic` with `COACH_ANTHROPIC_API_KEY` (not `ANTHROPIC_API_KEY`, which Claude Code would bill instead of your subscription), or `openai`, `gemini`, `openrouter`.

**A bigger local model (a machine with a GPU).** `ollama pull qwen2.5:32b`, then set the grader's model to it (family `qwen`); for the tutor pick another family (for example `llama3.3:70b`, family `meta`).

**A hosted grader.** `gemini` with `gemini-2.5-flash` and `GEMINI_API_KEY`, or `openai`, or `openrouter` (model id with the vendor prefix).

**Faster grades on a slow machine.** `samples: 2` in the file halves grading time; disagreement between samples marks a grade low-confidence and offers a re-grade.

**A dry run with no model.** `grader: { provider: offline, model: keyword-v1, samples: 1 }`. It is a keyword matcher for tests; every grade it produces says "not a real grade".

Where the code is: `src/coachkit/providers.py` (the calls per provider type, including `claude-cli` and `ollama`), `src/coachkit/config.py` (the checks), `src/coachkit/configedit.py` (the in-place edits).

## 2. The pages, and what happens underneath

### Today

Due counts, the recovery line when there is a backlog, where each role runs, your goals with the next step, the buttons that start a session, and whether the workspace is ready. Reads `schedule.json`, `inbox/queue.json`, `goals.yaml`; writes nothing.

### Session

- **Today's session / One item**: `coach queue` builds the due list inside your daily minutes (measured minutes per item once there are three attempts of a kind; deadlines bring items forward), then the runner (`runner.py`) takes each item: learn (guess, explanation, classify) for new concepts, otherwise confidence, question, answer, probes, grade, feedback, second attempt, schedule.
- **Learn a concept**: the learn path for one concept, gated on its prerequisites.
- **Quiz me**: cold questions on chosen concepts (also from a concept page: "Quiz me on this", "Quiz me on the path to this").
- **Assess a subject**: adaptive placement. It starts at the concept most others depend on, moves to dependents after a pass and to prerequisites after a miss, asks every question cold, gives no feedback until the end, writes `assessments/{date}-{subject}.md`, then seeds the schedule from the attempts.
- **Challenge**: give it material (paste, upload, or a topic). The tutor maps it privately into criteria (defend: your decisions; compare: what a set shares and how it differs; diagnose: the cause and the evidence each check reveals; decide: the trade-offs; hands-on: what the output shows), you explain, it probes three to five times, the grader marks against those criteria. Scheduling is evidence-only: lapses on the concepts a gap belongs to, light credit on the ones it exercised. Compare writes a comparison record.
- **Voice**: Start recording, speak, Stop: the clip is transcribed on this PC and lands in the answer box with word timings; fix a misheard word, then Send. "Keep the audio" saves the clip beside the attempt.
- **While the coach works**: Send returns at once and the turn runs in the background. The page says what is happening ("The grader is marking your answer against the criteria (pass 2 of 3)") and for how long, and new lines appear as they are written. You can close the tab; the app stays up until the turn ends. If a model fails mid-turn, the turn is undone, your text is back in the box and a banner says why; if it fails after your answer was graded, the grade is kept and a Continue button prepares the next question. Ctrl+Enter sends; with the cursor outside the box the space bar starts and stops the recording.
- **Feedback**: from a remote tutor, written by the tutor from the grader's marks. From a small local tutor, built from the marks by code: what you stated that is a misconception, what was missing, what was partly there, what was right, each with your quote (Settings > Schedule > Feedback after a grade changes it).
- **Re-grade**: when the grader's samples disagreed, or when the grader counted a point as covered without showing your words (so the quote rule withdrew the mark), the grade says so and offers a re-grade; the earlier grading is kept.

### Learn

- **Concepts**: the list, the tree, and each concept's page: the body, links, false friends, last grade with quotes, comfort over time, predicted recall ("predicted recall 82% · next review in 6 days"), and the buttons (learn, quiz, quiz the path, challenge, make it a goal, go one layer deeper, propose a diagram). The criteria stay hidden until your first cold attempt (so the first answer is recall, not recognition); "Show them anyway" opens them.
- **Goals**: pick target concepts; the route is the chain of `requires` links below them, with what you know, what is available now, how many steps lock each later one, and the steps too far ahead in the fog. "What you can learn now" is every concept whose prerequisites you already know. Stored in `goals.yaml`.
- **Graph**: the ladder (one hop of `requires`) by default, the path, and everything. Links you drew in your own answers are drawn heavier.
- **Territory**: each subject a region, each concept a cell coloured by comfort and faded as recall drops; the slider replays the last 90 days.
- **From what you know**: each concept's "nearest thing you already know" paragraph and analogies with where they break, and pairs of linked concepts in two fields that share a term (check whether it means the same thing).
- **Threads**: a question answered across subjects.

### Inbox

- **Proposals**: every concept, link, revision, thread and leech decision waiting for you; approve or reject one at a time or a whole file or subject.
- **Research jobs**: start one (new subject, open a layer deeper, review the graph, thread, graph updates from an answer, ingest material, revise a concept, diagrams, re-grade, check the grader), watch its progress, stop it. A job is Claude Code run headless and restricted: it can read, search the web, write proposals and run `coach validate`, nothing else; if it changes an approved record, the app restores it. Records under `inbox/jobs/`.

### Progress

Trends (axis scores from cold attempts, calibration, speech metrics marked "delivery, not knowledge"), Weak spots (misconceptions and whether they stayed corrected), Attempts (with the per-criterion dispute form), Reports (assessments, graph changes, comparisons), Sessions, Grader trust (agreement with your hand-graded answers, the trap results over time, a warning when the grader changed since the last check, uncertain grades to re-grade, the grades the quote rule lowered, and how the grader points at your words: it copies them, or, for a small local model that copies the criterion instead, it cites the number of one of your sentences and the app shows that sentence), Scheduler internals (stability, difficulty, recall now per item).

### Settings

Models (above), Schedule (daily minutes, target retention, where new concepts come from: the route to your goals first, then only the subjects you tick; feedback after a grade: automatic, always the marks, always the tutor; deadlines: hold a share of a subject retained by a date; items whose recall would fall below the target by then come up earlier, without changing `schedule.json`), Voice (model, keep audio, read aloud), Library (what you already know, subjects with assess / review / diagrams, add a subject, ingest material), Phone access (open the app to your home network with an access link; this PC never needs it).

### Useful commands

```bash
coach check-config            # models, keys, families
coach validate                # every record against its schema
coach graph check             # dangling links, cycles, orphans
coach queue                   # today's queue
coach talk                    # a session in the terminal
coach jobs list               # research jobs
coach jobs run ingest "SPI notes" --text-file notes.md
coach benchmark               # the grader check
coach schedule simulate --retention 0.9
```
