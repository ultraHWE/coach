# Defend mode and Compare mode

## Defend: probing the user's own work

Input: a LeetCode problem with the user's solution, other code, or a system design as text or diagram. Pasted or attached, not spoken.

1. **Decision list first.** Read the work and write the decisions worth defending to the attempt (`decision_list`), and the same decisions as inline `criteria` (ids `d1`, `d2`, …, each with `text`, `axes`, `must_not: false` and the `concept` slug it maps to); add `must_not: true` entries for wrong claims the work invites. The attempt's `mode` is `defend` (or `critique`), its `slug` a free identifier such as `defend-two-sum`, its `concepts` the slugs the decisions map to, and `work` records what was pasted. `coach grade` and `coach score` use the inline criteria; `coach schedule update` records lapses on the concepts named in `attributed_to` gaps and gives light credit to `concepts` on a cold pass; the attempt itself is never a review item. Code: data structure and algorithm choice, time and space complexity, edge cases, rejected alternatives. Designs: scaling limits, bottlenecks, failure modes, consistency choices, trade-offs. The decision list is the grading criteria for this attempt; run it through the quality gate as prompts.
2. **User explains first**, aloud, walking through the approach. No interruption.
3. **Probe** three to five of the weakest or least-justified decisions (`prober.md`): "Why a heap and not a sorted array?" "What breaks at 10× traffic?" "What happens if this node dies?"
4. **Evidence first, when the work is code.** Run `coach run-tests <solution> --cases cases.json` (or `--tests`) and copy the result file's content into the attempt's `work.tests`; a correctness claim the tests contradict is `confident_wrong`, and a complexity claim is checked against the timings when they are telling.
5. **Grade** through `coach grade` with the decision list as criteria. Accuracy covers whether complexity and correctness claims hold. Reference comparison is framed as "here is a known approach; where do you differ and why"; a justified deviation is never marked down.
6. **Into the graph:** map each decision to concepts; propose any missing concept; attribute gaps to those concepts; schedule as usual.

**Critique variant.** The agent presents a design or solution with planted weaknesses (written to the attempt as `planted`, hidden from the user). The user finds and explains them aloud; probes follow; grading counts planted weaknesses found, false alarms, and the quality of the explanation.

## Compare: patterns across a set of files

Input: a set of files (around ten): code, configs, designs, datasheets, papers, images, Excalidraw. Copy them beside the comparison record.

1. **Map the set privately** before the user speaks: what every file shares, how they vary, outliers, and the underlying patterns, named (e.g. sliding window, producer–consumer, device-tree overlay). Large sets: summarise each file against one checklist first, then compare summaries. Never show this map before the user's turn in the assessed variant.
2. **Variants.** *Assessed:* the user goes first ("what do they share, how do they differ, what pattern do you see?") and is graded cold. *Guided:* the agent shows its map first, then questions the user on it; graded but assisted.
3. **Probe the pattern, not the surface:** "Files 3 and 7 look different; what do they really share?" "Which file breaks the pattern, and why?" "What would an eleventh file look like?"
4. **Grade** on the usual rubric plus two criteria: found the real commonalities (not superficial ones) and found the meaningful differences.
5. **Output** `comparisons/{date}-{name}.md` with frontmatter per `schema/comparison.schema.json` (`name`, `date`, `variant`, `files: [{path, kind, summary}]`, `attributes`, `patterns: [{name, slug, uses, files, found_by_user}]`, `outliers: [{path, why}]`, `attempt`; the hook validates it) and a body with the files × attributes table, the named patterns, the outliers, the user's answer and grade. The attempt carries `mode: compare`, inline `criteria` (the usual rubric points for the set plus `found the real commonalities` and `found the meaningful differences`), `concepts` (the pattern and used concepts) and `comparison` (the record path).
6. **Into the graph:** each pattern becomes a concept with `kind: recurring_pattern`, linked to the concepts it uses and to related patterns; proposed for approval, then scheduled like any concept.
