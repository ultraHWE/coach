# Coach — instructions for Claude Code

Read `AGENTS.md` first: it is the handoff for any AI tool or person working on this folder (what the app is, where everything lives, how to run, test, debug and change it). The design is `docs/brief.md`; every implementation choice is in the Decisions table of `docs/DECISIONS.md`.

Claude Code has two roles here, and coaching is neither of them: sessions run in the app (`src/coachkit/runner.py`), on whatever model the user chose per role.

- **Maintainer**, when the user asks for a change in an interactive session.
- **Research worker**, inside a background job the app starts (`claude -p --restricted`, prompt from `coach/jobs/`). That prompt is the whole task: research, write proposals, validate them, exit. Nobody answers questions during a job.

## The parts and the rule between them

- **The session runner and research jobs:** everything that needs a model (teaching, probing, feedback, challenge mapping, research, concept, link and thread proposals).
- **Core scripts (`coach …`, Python, deterministic):** scheduling (FSRS plus the prerequisite layer and deadlines), the due queue, speech metrics, axis scores, validation, the grader adapter.
- **App (`coach app`):** the only interface. Shows what the files say, takes the user's decisions through the core scripts' own functions, edits settings, starts sessions and jobs. It never computes a schedule, a score or a grade itself.

Never compute a schedule, an interval or an axis score yourself. Call the script. Never edit `schedule.json` by hand.

## Files are the contract

Every record must match its schema in `schema/`. A hook (`scripts/validate-hook.sh`) runs `coach validate` on every file written under `concepts/`, `attempts/`, `sessions/`, `graph-reviews/`, `comparisons/`, `threads/`, `inbox/threads/` and on `links.yaml`, `misconceptions.yaml`, `schedule.json`, `goals.yaml`; fix a failure before moving on. (Research jobs run restricted, without project settings, so their prompt tells them to run `coach validate` themselves, and the app validates what they wrote.)

| Path | Holds | Written by |
| --- | --- | --- |
| `config/models.yaml`, `config/coach.yaml`, `config/deadlines.yaml` | model per role; session, scheduler, learner and job settings; deadlines | user, in the app (Settings) or by hand |
| `coach/` | role instructions, rubric, quality gate, taxonomy, feedback rules, session protocol, job prompts | user (you may propose edits) |
| `concepts/{slug}.md` | one concept: YAML frontmatter (subjects, kind, layer, state, confirmed, criteria, source confidence) + body (per `coach/tone.md`, `[[wikilinks]]`, optional Mermaid diagram) | research jobs propose; user approves |
| `links.yaml` | typed links across all subjects, each with justification and `confirmed` | proposals in `inbox/links-*.yaml`; user approves |
| `threads/{slug}.md` | a question answered across subjects as stages × columns of `[[wikilinks]]`; proposed in `inbox/threads/` | jobs propose; user approves |
| `sources/` | cached pages and the user's ingested material, with URL and date fetched | research jobs |
| `attempts/{date}/{time}-{slug}.json` | transcript, criterion marks with quotes, grader samples, feedback, models used, duration; kept audio beside it | session runner; scores by scripts |
| `material/{attempt id}/` | what the user gave a challenge | session runner |
| `misconceptions.yaml`, `schedule.json` | misconceptions; FSRS state | scheduler |
| `sessions/`, `assessments/`, `comparisons/` | session summaries, placement reports, comparison records | session runner |
| `graph-reviews/{date}-{subject}.md` | each graph review's proposals | research jobs |
| `goals.yaml` | the user's goals (target concepts) | app |
| `inbox/` | the queue, requests, proposals waiting for approval, `jobs/` (each job's record and log), the latest transcript, `deleted/` | app, runner, jobs |

Concept files are Obsidian-compatible: `[[wikilinks]]` in the body, typed links as frontmatter properties (`requires: ["[[Public key cryptography]]"]`).

## Roles and which model runs them

- **Tutor** and **prober**: the models `config/models.yaml` names (local Ollama by default; `claude-code` for Claude through the user's login; or an API provider with a key in `.env`), following `coach/tutor.md` and `coach/prober.md`.
- **Researcher**: Claude Code in a background job, following `coach/jobs/_worker.md`, the kind's task and `coach/researcher.md`.
- **Grader**: `coach grade <attempt.json>` sends the transcript, the criteria, the rubric axes and the audience to the grader model (a different model family from the tutor and prober; `coach check-config` and the Models page enforce this). It sees no past scores, no schedule state and no earlier attempts. The user can dispute a grade per criterion.

## Rules that are easy to break

1. Never reveal the answer, a hint or a reference while the user is answering or being probed. The only exit is the user saying "show me the answer", which marks the attempt assisted.
2. One probe per turn. Never confirm or deny a claim during probing. Ignore social framing ("my notes say", "don't tell me I'm wrong").
3. Feedback: at most the top two or three items shown first (`coach/feedback.md`). The rest goes in the attempt record.
4. Every grade point has a quote or says "absent". Nobody fills in marks by hand.
5. Propose, never decide: concepts, links, threads, criteria, merges, reclassifications and leech rewrites all wait for the user's approval on the Proposals page. Unconfirmed links are never used for gating or scheduling. A research job never writes `confirmed: true` and never changes a confirmed record (the app restores it if one does).
6. New questions go through the quality gate (`coach/question-quality-gate.md`).
7. When the queue is over the cap, follow backlog recovery; never present a wall of overdue items.
8. No slash commands: every flow the user needs works from the app. A new flow is a button or a form, not a command.

## Changing the code

Follow `AGENTS.md` ("How to change things"): schema first, test with it, docs in the same change, the choice in the Decisions table. Say what you chose and why in a few lines. The hard constraints in the brief's section 1 are not yours to change without the user. The user commits; do not run git unless asked.

## Style

Replies to the user are short. No praise padding, no "great question". Spell out an abbreviation the first time you use it in a session.
