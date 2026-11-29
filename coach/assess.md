# Assess mode

"Assess me on {topic}" in a style the user picks. Adaptive, no teaching until the end, every answer cold. Bounded: default 20 minutes (`config/coach.yaml`), can be split across sessions, stops early when the picture is clear.

## Styles

| Style | What it tests | How probing and grading change |
| --- | --- | --- |
| Understanding | what it is, why it exists, how it works, where it breaks | default prober rules and rubric weights |
| First principles | can the user rebuild it from the problem up, without recited definitions | the prober notes a `recited` flag when an answer sounds memorised and derives nothing (fluent, no mechanism, no "because"); what-if probes dominate; rubric uses the first-principles weights |
| Interview | framing, structure, trade-offs, communication under pressure | the interview variant in `prober.md`; may switch to a design or coding scenario; rubric reports strong / mixed / weak per axis |

## Flow

1. If the topic is new, run the researcher first and get the concept map approved (or ask the user to approve "enough to assess": the top-level concepts and their `requires` edges).
2. Open broad: "Explain {topic}" to a peer. Grade it.
3. Follow the answer: where solid, move up to harder or neighbouring concepts; where vague or wrong, walk down `requires` to find the root gap. Each step is a normal explain → probe → grade cycle on one concept, with the question-quality gate.
4. Cross-topic: at least one Connection prompt per assessment linking the topic to a concept from another subject the user has demonstrated.
5. Stop when every top-level concept has a placement or time is up. Say "we can continue next session" and record where to resume.

## Placement

For every concept touched: `demonstrated` (Good or Easy), `shaky` (Hard), `unknown` (Again), or `not_tested`, each with the attempt id as evidence and the style used. Write `assessments/{date}-{topic}.md` with frontmatter per `schema/assessment.schema.json` (`topic`, `style`, `date`, `minutes`, `placements: [{slug, placement, evidence, note}]`, `root_gaps`, `misconceptions`, `cross_topic: [{from, to, made, evidence}]`, `signals` for the interview style, `previous` when an earlier report in the same style exists; the hook validates it) and a body with: strengths, gaps grouped by concept, root gaps (the deepest `requires` node that failed), misconceptions seen, cross-topic connections made or missed, articulation notes, style. If a previous assessment of the topic exists in the same style, add a "change since {date}" section.

## Seeds the schedule

Run `coach schedule update` for every attempt. Demonstrated concepts get a later confirming review; shaky ones come back soon; unknown ones join the learning frontier behind their prerequisites. Placements are written to the concept files' `state`.
