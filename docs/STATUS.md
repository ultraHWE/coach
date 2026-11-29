# Status

What is done, what is next, what is blocked. Updated at the end of every build session.
Phases are from `docs/DECISIONS.md`.

**Last updated:** 2026-11-28. **Version 0.8.0: the session holds up on the local models (background turns with progress, a failed turn undone, feedback from the marks, withdrawn marks made visible). The local 7B grader passes only three of the eight trap cases, so its grades are a rough signal, not a measurement.** Before that, 0.7.0: **everything runs in the browser. One session runner for every mode (session, one item, learn, quiz, assess, challenge), research as background jobs, models chosen per role in Settings, the graph as a route planner. Twelve subjects (285 concepts, 2264 links). What remains is the user's own: log Claude Code in once, pick the tutor model, git, and the first live session.**

## Done

- **0.8.0, from the first real run on the local models** (2026-11-28): turns in the background with live progress, one at a time, undone on failure with the text handed back, the grade kept when only the next question fails; retries for dropped model connections; a warning before the session when Ollama is not answering; feedback built from the grader's marks on a small local tutor; no repeated probes; marks the quote rule withdrew are said in the session, on the attempt and on Grader trust; evidence by numbered sentences for the grader (`grading.evidence`); new concepts follow the goals and the focus subjects; two faults in the Session page's script found in a browser and fixed. Measurements in the CHANGELOG.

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
- 260 tests, lint clean. Every page answers in under half a second on the real records.

## In progress

- Nothing.

## Waiting on the user

- **Approve the embedded-linux subject** (proposed 2026-10-18): 27 concepts (boot sequence, U-Boot, device tree, kernel and drivers, Yocto and Buildroot, updates, verified boot, PREEMPT_RT, debugging) and 167 links, 82 of them into the existing subjects, on Inbox > Proposals. Summary in `inbox/proposal-embedded-linux.md`, review in `graph-reviews/2026-10-18-embedded-linux.md`. A dry run of the approval leaves validation and the graph check clean.
- **The first live session** and the first spoken answer, on the local models (the default; the first transcription downloads the whisper model). Settings > Models lists the models installed in Ollama if you want a different one.
- **Optional, for research jobs only:** log Claude Code in once (`claude auth login`; Inbox > Research jobs shows the exact command and checks it). Sessions do not need it.
- **Optional, later:** the grader check (Progress > Grader trust) is an eval of the grader against your own marks; disputing a few grades builds it. Nothing depends on it.
- **The grader on this PC.** Measured on 2026-11-28, one sample per case, in a scratch workspace: `qwen2.5:7b` passes 3 of the 8 trap cases, the same whether it quotes or cites numbered sentences. It gives full marks to a confidently wrong claim (trap 1) and to a right conclusion reached by a wrong step (trap 5), and marks a hedged but correct point down (trap 4). By the benchmark's own rule a grader that fails a trap is not to be trusted. The choices are yours, on Settings > Models: a larger local model if this PC can run one, or a remote grader; then Progress > Grader trust > Check the grader now (about twenty minutes on a local model) measures it in this workspace. Until then, treat a grade as a rough signal and dispute a mark that is wrong.
- **This PC's network fault:** since the restart on 2026-11-28 Windows resets 3 to 9 percent of connections to 127.0.0.1 (IPv6 is clean). It stopped Ollama once and makes `tests/test_launch.py` fail here while it passes on GitHub. A restart or the next Windows update is the thing to try; the app retries dropped model calls meanwhile.
- **Git:** the workspace is a repository since 2026-11-28 (private `coach-workspace`, public `coach` built by `scripts/publish_public.py`). The 0.8.0 changes are not committed yet, and the public copy still carries the `schedule.json` the schema rejects until it is republished.

## Not built

- Nothing from the build plan. Known limits: research jobs have run only against a fake `claude`; the local 8B tutor is slow (a step takes one to two minutes, grading three samples about eight) and misreads answers when it writes feedback, which is why feedback comes from the marks on it; the local 7B grader fails the trap set (see above); shared-term warnings are a heuristic (linked concepts in two fields with a common technical word), so some pairs mean the same thing.
