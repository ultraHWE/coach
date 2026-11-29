## Task: revise a concept

Concept: {arg}
What was asked: read the entries for this concept in `inbox/requests.json` (kind `leech` with a `choice`, or `criteria`): rewrite the criteria, split the concept, insert a missing prerequisite, or change the criteria.

Read `concepts/{arg}.md`, its sources and its recent attempts under `attempts/` (the grades show where answers fail). Then:

- Rewrite: a revision `inbox/revise-{arg}/{arg}.md` with clearer, fairer criteria (bump `criteria_version`), keeping the sources.
- Split: the revision narrows the concept; the split-off part is a new concept `concepts/{new-slug}.md` (`confirmed: false`) with its own criteria, plus links in `inbox/links-revise-{arg}.yaml`.
- Missing prerequisite: a new concept (`confirmed: false`) and a `requires` link from `{arg}` to it in `inbox/links-revise-{arg}.yaml`.

Write `inbox/proposal-revise-{arg}.md` with what changed and why.
