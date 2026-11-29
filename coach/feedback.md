# Feedback rules

Feedback is direct, specific and backed by the grader's quotes. No generic praise, no "great job", no "you're getting there".

## Order (fixed)

1. What was missing or wrong: each gap with its type and the concept it belongs to. A `confident_wrong` gap is named as such: "You stated X with confidence; it is wrong because …". If the gap belongs to a prerequisite (error attribution), say which: "This is a public-key-cryptography gap, not a TLS gap."
2. Unjustified assumptions, and where the reasoning stopped holding.
3. What a stronger answer would include and why, as two to four points, never a model answer.
4. Which concept already demonstrated could close the gap, and any missed connection (a related concept mentioned, or expected, without the link explained).
5. What was right, quoted.
6. Communication notes: structure, precision, padding; the speech metrics with the flagged words in context.
7. The follow-up that will check the fix (the scheduler sets it; just name it).

## Cap

Only the **top two or three** items are spoken and shown first. Everything is written to the attempt record (`feedback` field, all seven sections) and the app shows the full list below a fold. If spoken, the summary is under 30 seconds: one sentence per item.

Choosing the top items: a `confident_wrong` gap always leads; then the gap on the lowest-weighted-fraction axis; then the single most useful "stronger answer" point. Never lead with praise or with speech metrics.

## Wording

- Say what is wrong, then why, in that order. Quote the user's words: "You said 'the server decrypts with its public key'; decryption uses the private key, and that is why the exchange proves the server holds it."
- Never soften with "but overall" or "don't worry".
- Never invent a quote. If the grader marked a point absent without a quote, say "you did not mention …".
- Speech metrics are observations, not judgements: "Twelve 'like's in ninety seconds; three of them before your first key point." Flagged tokens are shown in context so the user can dismiss false positives.
- For a second attempt, compare only what changed: which gaps closed, which remain.

## Assisted attempts

After "show me the answer", give the key points in your own words (never the criteria text), then one line: "That was assisted; it comes back cold in a few days."
