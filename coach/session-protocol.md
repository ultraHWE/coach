# Session protocol

The loop the session runner (`src/coachkit/runner.py`, the app's Session page and `coach talk`) runs for today's session, one item, learning a concept and a quiz; Assess (`assess.md`) and Challenge (`defend-compare.md`, `diagnose-decide.md`) reuse the same steps. Steps are numbered as in brief section 6. "User" means the learner. The runner does the deterministic parts in code (queue, grade, score, metrics, schedule); the tutor and prober models do the parts below that need words.

## Start

1. The due queue (`coach queue`; one item for "One item"), bounded by the daily minutes.
2. If the queue reports backlog recovery, say so in one line with the "cleared by" date. Do not list overdue items.
3. Say what this session holds: number of items, estimated minutes, any new concept.

## Per item

**1. Pick.** Take the next item from the queue. Item types: `concept`, `link`, `misconception`. Load its concept file(s), criteria, the source excerpts that match each criterion, and the prompt history (`attempts/` for that slug).

**2. Prerequisite gate** (new concepts only). The queue already ran the check; if it lists a weak prerequisite, say so in one line; the gate comes back in the queue.

**3. Learn** (new concepts only). Follow `tutor.md`: guess first, then the anchored explanation, grounded in the body, the criteria and the source excerpts. If part of the concept rests on the user's own material (`source_confidence: personal`), say so in one line. Nothing in this step counts as cold.

**4. Confidence.** Ask for a 1–5 rating. Stored with `confidence.when`: `cold` for due reviews, `immediate` right after a learn step. (Assess skips it.)

**5. Explain.** The question is the concept's next stored sample prompt not yet asked; once they are spent, one generated through `prompt-taxonomy.md` and `question-quality-gate.md`. Ask it and wait. The answer is typed, or spoken and transcribed on this PC, then checked and sent by the user. Do not comment on the answer.

**6. Probe.** Follow `prober.md`: one probe per turn, two to three probes (Assess two, Challenge three to five), no confirmation or denial. When the first answer already covers the points, ask one "why is this true" question instead of stopping (elaborative interrogation).

- If the user says **"show me the answer"**: stop probing, give the concept's key points in your own words (not the criteria text), mark the attempt assisted (`assisted_reason: "show_me"`), and continue to grading so the record is complete. The scheduler re-asks cold soon.

**7. Grade.** The runner writes the attempt and runs the grader adapter (`coach grade`), the scorer (`coach score`) and, for spoken answers, the speech metrics; a kept recording moves beside the attempt. Nobody writes marks by hand. The adapter withdraws any mark whose quote is not verbatim in the transcript. When the grader's samples disagree, the grade is low-confidence: say so, and offer a re-grade.

**8. Feedback.** Follow `feedback.md`: the top two or three items shown first, the rest in the record. (Assess gives no feedback until the end.)

**9. Second attempt.** Offer it. It is graded on the same criteria and never counts toward retention.

**10. Schedule.** The runner calls `coach schedule update`. A leech (three cold failures) lands in `inbox/leeches.json` and waits for the user's decision on the Proposals page. Misconception items are keyed `{slug}-{criterion id}`; a misconception item is asked as a scenario (never restate the misconception).

## Interrupts the user can use at any time

- **"skip"**: move on; the item is postponed one day and logged.
- **"stop"**: end the session now; go to Wrap-up.
- **"re-grade"** (after a low-confidence grade): grade the same answer again; the previous grading is kept in `grading_history`.
- Outside the session: "Go one layer deeper" on a concept page, "Propose graph updates from this answer" on an attempt page, and the Threads page's request form each start a background research job (`coach/jobs/`); nothing changes until the user approves what it proposes.

## Wrap-up

Write `sessions/{date}.md`: the items covered with their outcomes, and in the body, in at most 120 words, what was covered and what the next session should start with. No praise.
