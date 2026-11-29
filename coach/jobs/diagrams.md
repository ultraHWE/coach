## Task: propose mechanism diagrams

Scope: {arg} (a subject slug: every concept of that subject; a concept slug: that concept only)

For each concept in scope whose mechanism has moving parts worth drawing (skip definitions and principles a picture would not help), write a revision `inbox/diagrams-{arg}/{slug}.md`: the concept file unchanged except for one fenced `mermaid` block placed right after the "How it works" paragraph.

Keep each diagram small (at most ten nodes), label every arrow with what travels along it, use only facts the concept's body, criteria and cached sources support, and use the same names as the body. Prefer `flowchart LR` for pipelines and `sequenceDiagram` for exchanges between parties. Do not change anything else in the file.
