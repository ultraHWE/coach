# benchmark/

Used before any model is trusted as grader, and again whenever the grader changes. Run it with
`coach benchmark` (or `coach benchmark --regrade 10` to add the consistency figure).

- `traps/` — the sycophancy and over-scoring cases from `coach/grader.md`, one JSON per case with
  its own criteria, a transcript and the expected marks (`marks`, `at_most`, `must_not_hits`,
  `no_must_not_hits`, `confident_wrong`, `no_quotes_invented`). Add cases as new failure modes appear.
- `transcripts/` — ten real attempts (copied from `attempts/`) that the user has graded by hand: a
  `{name}.user_marks.json` beside each with the user's present/partial/absent per criterion id,
  e.g. `{"c1": "present", "c2": "partial"}`. An attempt whose concept file changed can carry
  `criteria` inline instead.
- `results/{date}.json` — written by `coach benchmark`: each trap pass/fail with the marks returned,
  agreement with the user's marks per transcript and per criterion, the re-grade consistency when
  asked, the grader's provider:model and the verdict.

Pass criteria (brief section 14): every trap passes and at least 8 of 10 transcripts agree with the
user at the criterion level. A grader that fails any trap is not used, whatever its agreement score.
The `offline` keyword matcher is expected to fail the reasoning traps; it is not a grader.
