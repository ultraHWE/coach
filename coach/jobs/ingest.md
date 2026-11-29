## Task: ingest material into a few concepts

Title: {arg}
Material (read every file): {material}
Learner's known domains: {known_domains}

This is the light capture path, not a full subject. Read the material, then:

1. Save it as a source: `sources/ingest/{title-slug}.md` with frontmatter `url` (the original URL if the material states one, else `user-material`), `title`, `fetched: {date}`, `subject: ingest`, and the text.
2. Extract three to eight candidate concepts the material teaches. For each, first search `concepts/` for an existing concept that already covers it: if one exists, propose links, or a revision `inbox/ingest-{title-slug}/{slug}.md`, instead of a new concept.
3. New concepts go to `concepts/{slug}.md` with `confirmed: false`, `subjects` set to the closest existing subject (or `ingest` when none fits), criteria in the four slots, sample prompts, and a body per `coach/tone.md`.
4. Provenance: a criterion backed by a public source you fetched keeps that source and its usual confidence. A criterion that rests only on the user's material (their notes, their own expertise) cites `sources/ingest/{title-slug}.md` and carries `source_confidence: personal`; the concept's own `source_confidence` is `personal` when most of its criteria are. Say so in the body's Notes.
5. Links to existing concepts in `inbox/links-ingest-{title-slug}.yaml`; a short summary in `inbox/proposal-ingest-{title-slug}.md`.
