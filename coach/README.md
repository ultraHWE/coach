# coach/ — role instructions and rules

These files are prompts and rules, not code. The session runner sends the sections each step needs to the tutor and prober models; the grader adapter sends `grader.md` to the grader model; background research jobs (`jobs/`) run Claude Code with `researcher.md`. Edit them freely; they are versioned in git, and `config/coach.yaml` records which version of the rubric a grade used.

| File | Used by | Purpose |
| --- | --- | --- |
| `session-protocol.md` | session runner | the loop, step by step |
| `tutor.md` | tutor model | how to teach a new concept and run the explain step |
| `prober.md` | prober model | how to ask follow-up questions without leaking or flattering, and the "why" probe after a clean answer |
| `grader.md` | grader model, via `coach grade` | how to mark criteria with quotes; output format |
| `researcher.md` | research jobs | how to research a subject and propose concepts, links and criteria |
| `tone.md` | research jobs | how a concept body is written |
| `jobs/` | research jobs | the worker preamble (`_worker.md`) and one task per job kind: new subject, open a layer, review the graph, thread, graph updates from an answer, ingest material, revise a concept, diagrams |
| `rubric.md` | `coach score`, feedback | axes, how marks become scores, pass thresholds, FSRS rating mapping |
| `question-quality-gate.md` | tutor model, research jobs | the checklist every generated question must pass |
| `prompt-taxonomy.md` | tutor model, research jobs | the kinds of question to generate, and the concrete-over-definitional rule |
| `feedback.md` | tutor model | order, cap and wording of feedback |
| `assess.md` | session runner (Assess) | the three assessment styles and the placement report |
| `defend-compare.md` | session runner (Challenge: defend, compare) | how the material is mapped into criteria |
| `diagnose-decide.md` | session runner (Challenge: diagnose, decide) | how the case is mapped into criteria |
| `concept-kinds.yaml` | research jobs, `coach validate` | the closed list of concept kinds |
