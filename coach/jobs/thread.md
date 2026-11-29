## Task: propose a thread

Question: {arg}

Read `schema/thread.schema.json` and an existing thread (`threads/*.md` or `inbox/threads/*.md`) for the shape. Using confirmed concepts only:

1. Stages: the three to six steps an understander walks through to answer the question, each with a one-line question.
2. Columns: the fields the question plays out in (four to seven), each grouping one or more subjects.
3. Cells: existing concepts by exact `name` as `[[wikilinks]]`; never invent a concept; leave a cell empty rather than force it. Name the principle concepts the thread runs on.
4. Write `inbox/threads/{slug}.md` with `confirmed: false`, `proposed_in`, `created`, and a body: why these belong together (one paragraph), the gaps you see (missing links between adjacent stages, empty cells), and which gaps are worth a graph review or a new subject later.
