## Task: graph updates from an answer

Attempt: {arg}

Find the attempt file under `attempts/` whose `id` is the attempt above. Read its transcript and grading, the concept file and its confirmed links. Propose only what the user's own words support, quoting them:

1. Links the user drew between this concept and another existing concept that `links.yaml` lacks (`neighbour`, `same_principle` with the principle named, or `causes`; never `requires` from an answer), each with a justification quoting the transcript, `proposed_in: inbox/links-from-answers.yaml` and `from_answer: true`. Append to `inbox/links-from-answers.yaml` (create it with `links:` if absent).
2. Notes: a phrasing, example or analogy the user used that explains the concept better than the body does: a revision `inbox/from-answers/{slug}.md` (the concept file with a `## From your answers` section appended: date, the quote, one line on why it is worth keeping).
3. Criteria: only when the user articulated a point the criteria miss or state worse; in the same revision, add or reword it, bump `criteria_version`, keep the source path.

Nothing else. The grader never sees any of it.
