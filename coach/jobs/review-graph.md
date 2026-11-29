## Task: review the concept graph

Subject that changed (empty means the whole graph): {arg}

Follow the "Graph review" part of `coach/researcher.md` over the confirmed graph. Propose, in shapes the app can apply:

1. Missing links (both directions, cross-topic `same_principle` with the principle named, reverse `requires` where a new concept is a prerequisite of an old one) in `inbox/links-review-{date}.yaml`.
2. Reclassifications and criteria fixes as revisions under `inbox/review-{date}/{slug}.md`.
3. Merges: a revision of the concept that survives (its body and criteria absorbing the other), and in the review file a line saying which concept to delete after applying it (the concept page in the app has a delete button).
4. Orphans (concepts with no confirmed links): name them in the review with the links that would join them, and put those links in the links file.
5. `graph-reviews/{date}-{subject or "graph"}.md` per `schema/graph-review.schema.json`: every proposal as a `decisions` entry with `decision: deferred`, and a body with each proposal and its justification.
