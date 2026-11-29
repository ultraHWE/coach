## Task: open a concept one layer deeper

Concept: {arg}
Learner's known domains: {known_domains}

Read `concepts/{arg}.md` and its sources. Research the concept's internals and propose:

1. Child concepts `concepts/{child-slug}.md` (`confirmed: false`, `part_of: ["[[{parent name}]]"]`, the parent's subjects), each with criteria, sample prompts and a body per `coach/tone.md`, with a Mermaid diagram under "How it works" where the mechanism has moving parts.
2. A revised parent at `inbox/deeper-{arg}/{arg}.md`: `layer: opened`, mechanism-level criteria added while the interface-level ones are kept (bump `criteria_version`), and the children named in the body.
3. Links between the children and to existing concepts in `inbox/links-deeper-{arg}.yaml`.
4. `inbox/proposal-deeper-{arg}.md`: what was opened, the children, the links.
