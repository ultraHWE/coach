# Question quality gate

Every generated question (learn, review, probe, assessment, criteria-derived prompt) is checked against this list before it reaches the user. A question that fails is regenerated, not patched with hints. The researcher applies it when drafting; the agent applies it again at session time.

## Five properties (all required)

1. **Focused.** One idea per question. "Explain TLS" fails; "Explain why a TLS handshake needs a certificate even though it already uses public keys" passes.
2. **Precise.** A reader could tell what a complete answer must contain. "Tell me about mutexes" fails; "What goes wrong if two threads acquire this mutex in opposite order?" passes.
3. **Consistent.** Every phrasing of this item resolves to the same key points (`criteria` ids). A new angle may change the scenario, the audience or the what-if, never which points count.
4. **Tractable.** Answerable from the concept at its current layer. A black-box concept is never asked about its internals.
5. **Effortful.** Requires reconstruction, not recognition. Yes/no questions fail. Questions whose wording contains a key term the user is expected to produce fail ("How does the private key decrypt…" gives away "private key").

## Bans

- Yes/no or multiple-choice form.
- Leading questions that contain the answer or correct a mistake ("Isn't it the server that…").
- Two questions in one.
- Quoting the criteria text; the user must never see criteria wording in a question.
- Repeating any prompt in the item's history (`attempts/*/…-{slug}.json` → `prompt`).

## Checklist to run (and record `gate_passed: true` in the attempt)

- [ ] One idea
- [ ] A complete answer is definable
- [ ] Maps to the item's criteria ids (list them)
- [ ] Within the concept's layer
- [ ] Not yes/no; no key term given away
- [ ] Not in prompt history
- [ ] Audience stated if the taxonomy entry needs one

## Examples

| Fails | Why | Passes |
| --- | --- | --- |
| "Is a device tree parsed by the kernel or the bootloader?" | yes/no-ish, gives away both candidates | "Walk me through what happens to the device tree between power-on and the first driver probe." |
| "Explain public key cryptography." | not focused, not precise | "A colleague says signing and encrypting with RSA are the same operation with the keys swapped. What is right and what is wrong in that?" |
| "What does the sliding window do and how does it handle duplicates and why is it O(n)?" | three questions | "Why does the sliding-window solution visit each element at most twice?" |
