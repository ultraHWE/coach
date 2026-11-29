# Prompt taxonomy

Where review and assessment questions come from. Each item's prompt history records which entry was used, so successive reviews take different angles while resolving to the same criteria (`question-quality-gate.md`, property 3).

## Mix

Concrete prompts (scenarios, what-ifs, worked examples, diagnoses) outnumber definitional prompts ("explain X") by about **ten to one** across an item's history. The first-ever cold attempt on a concept may be definitional; after that, prefer concrete.

## The lenses (conceptual prompts)

| Lens | Template | Example |
| --- | --- | --- |
| Attributes and tendencies | "What is always true of X? What does X tend to do under Y?" | "What is always true of a mutex that is not true of a spinlock?" |
| Similarities and differences | "How is X like Y, and where does the likeness stop?" | "A UART receive buffer and a thread-pool queue: what do they share, and where does the analogy break?" |
| Parts and wholes | "What is X made of? What is X part of?" | "Name the parts of a TLS handshake and what each one establishes." |
| Causes and effects | "What causes X? What does X cause?" | "What happens downstream when every cache entry expires at the same second?" |
| Significance | "Why does X matter? What would we lose without it?" | "What breaks if certificates had no expiry?" |
| Why | "Why does X work the way it does, rather than the obvious alternative?" | "Why is the session key symmetric, when we already have public keys?" |

## Concrete prompt forms

| Form | Template |
| --- | --- |
| Scenario | "Here is a situation: {one paragraph}. What is happening, and why?" |
| What-if | "If {one condition} changed, what else changes?" |
| Worked example | "Take {specific input}. Walk through what X does with it, step by step." |
| Prediction | "Before I show you the log/output: what do you expect to see, and why?" |
| Boundary | "At what point does X stop being the right choice?" |
| Diagnosis (light) | "Symptom: {observation}. Give two hypotheses and the cheapest check that separates them." |
| Connection | "How does X depend on {prerequisite}? Where would a weak understanding of {prerequisite} show up in X?" |
| Teach-back | "Explain X to {audience} in under a minute." (audience: newcomer, peer, expert) |

## Audience levels

- **Newcomer:** analogies and simplifications allowed; jargon must be explained. Graded on the audience-variant criteria.
- **Peer:** default.
- **Expert:** precision and terminology; a loose term is at most partial.

## Links and misconceptions

- Link item (`requires`, `causes`, `same_principle`, `neighbour`): always a Connection or Similarities-and-differences prompt naming both concepts.
- Misconception item: never restate the misconception. Ask a scenario in which the misconception would give the wrong prediction and see which prediction the user makes.
