# Status

What is done, what is next, what is blocked. Updated at the end of every build session.
Phases are from `docs/DECISIONS.md`.

**Last updated:** 2026-10-14. **Version 0.7.0: everything runs in the browser. One session runner for every mode (session, one item, learn, quiz, assess, challenge), research as background jobs, models chosen per role in Settings, the graph as a route planner. Twelve subjects (285 concepts, 2264 links). What remains is the user's own: log Claude Code in once, pick the tutor model, git, and the first live session.**

## Done

- **0.7.0, the one-release rebuild** (the reviewer's build plan, adopted by the user), all nine slices:
  1. Background research jobs (`jobs.py`, Inbox > Research jobs): nine kinds, restricted headless Claude Code, live progress, timeout, stop, the guard that restores any approved record a job changed. Tested against a fake `claude`; not yet run against the real one (it needs `claude auth login` once).
  2. One session runner: session, one item, learn, quiz, assess (adaptive, report, schedule seeded), challenge (defend, compare, diagnose, decide, hands-on). No slash commands, no Claude Code session path, no Speak page, no `coach voice`.
  3. Voice inside the session: local transcription, edit before sending, keep-audio.
  4. Settings > Models: per role, local/remote badge, key status, test, consent before remote, the family rule enforced; the `claude-code` provider (Claude through the Claude Code login).
  5. Six sections with tabs; Weak spots; the Proposals copy; criteria hidden until the first cold attempt; predicted recall; scheduler internals; speech metrics labelled "delivery, not knowledge".
  6. The route planner: goals with unlock chain and fog, what you can learn now, territory with a 90-day replay, bridges and shared-term warnings, heavier self-made links, Mermaid rendering and a diagrams job.
  7. Grader trust: per-criterion disputes feed the hand-graded set, agreement per mark over time, a grader-changed warning, re-grade in session and on attempts.
  8. Deadlines, measured minutes, phone access with a token, the "why" probe.
  9. Source excerpts ground the tutor.
- **Twelve subjects, wired together:** autonomous-edge-systems, embedded-compute-platforms, embedded-firmware, embedded-interfaces, high-speed-digital-design, internet-transport, memory-technologies, osi-model, pcb-layout, power-electronics-and-protection, rf-engineering, ros2-and-autonomy. 285 concepts, 2264 confirmed links, 923 of them cross-topic; every body in the spoken voice of `coach/tone.md`; graph check clean.
- **Scripts, schemas, the hook:** `coach check-config`, `validate`, `graph check`, `grade`, `score`, `schedule update / postpone / simulate`, `queue`, `metrics`, `say`, `benchmark`, `talk`, `jobs`, `app`. Every record type has a schema. Failing gracefully everywhere.
- **Earlier:** spoken-voice bodies and local prompts that fit (0.6.3), local tutor (0.6.2), start/stop recording (0.6.1), the rename, deletion and handoff (0.6.0), threads and comfort (0.5.0), the three software subjects (0.4.0), the hardware subjects and the cross review (0.3.0), search, tags, previews, equations, calibration, hands-on (0.2.0).
- 240 tests, lint clean. Every page answers in under half a second on the real records.

## In progress

- Nothing.

## Waiting on the user

- **Approve the embedded-linux subject** (proposed 2026-10-18): 27 concepts (boot sequence, U-Boot, device tree, kernel and drivers, Yocto and Buildroot, updates, verified boot, PREEMPT_RT, debugging) and 167 links, 82 of them into the existing subjects, on Inbox > Proposals. Summary in `inbox/proposal-embedded-linux.md`, review in `graph-reviews/2026-10-18-embedded-linux.md`. A dry run of the approval leaves validation and the graph check clean.
- **The first live session** and the first spoken answer, on the local models (the default; the first transcription downloads the whisper model). Settings > Models lists the models installed in Ollama if you want a different one.
- **Optional, for research jobs only:** log Claude Code in once (`claude auth login`; Inbox > Research jobs shows the exact command and checks it). Sessions do not need it.
- **Optional, later:** the grader check (Progress > Grader trust) is an eval of the grader against your own marks; disputing a few grades builds it. Nothing depends on it.
- **Git:** `git init` and the first commit; everything is uncommitted at the user's request.

## Not built

- Nothing from the build plan. Known limits: research jobs have run only against a fake `claude`; the local 8B tutor is slow and sometimes misreads an answer in feedback; shared-term warnings are a heuristic (linked concepts in two fields with a common technical word), so some pairs mean the same thing.
