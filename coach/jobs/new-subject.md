## Task: research a new subject

Subject: {arg}
Learner's known domains: {known_domains}
Material the user attached (read it for emphasis and examples): {material}

1. Follow `coach/researcher.md` for the subject: primary sources first, cache what you rely on under `sources/{subject-slug}/`, 15 to 40 concepts sized to two or three minutes of explanation, each `layer: black_box` unless it is a principle, four-slot criteria with sources and confidence, at most two `must_not` beliefs, three sample prompts through the quality gate. Under "How it works", add a Mermaid diagram (a fenced `mermaid` block, a flowchart or sequence of at most ten nodes, every arrow labelled) when the mechanism has moving parts worth drawing.
2. Write the concept files to `concepts/` with `confirmed: false` and `subjects: [{subject-slug}]`.
3. Write the links inside the subject, and to existing concepts in other subjects, to `inbox/links-{subject-slug}.yaml`: both directions where they hold, cross-topic `same_principle` links with the shared principle named, `analogy` entries in the concept frontmatter (with `breaks_where`) drawn from the learner's known domains.
4. Write `inbox/proposal-{subject-slug}.md`: a table of concepts (slug, kind, layer, is-a, part-of, confidence, criteria count), a table of links, the merges and reclassifications you suggest for existing concepts, and a suggested learning order.
5. Graph review: write `graph-reviews/{date}-{subject-slug}.md` per `schema/graph-review.schema.json` with every proposal as a `decisions` entry with `decision: deferred`.
