# Diagnose mode and Decide mode

Two flavors of the Challenge mode on the Session page. They use the same loop: explain → probe
→ `coach grade` → `coach score` → feedback → `coach schedule update`. Both carry inline `criteria` in the attempt (like Defend),
`mode: diagnose` or `mode: decide`, and `concepts` for the concepts they are evidence about.

## Diagnose: applied problem solving

Input: a problem with evidence revealed step by step ("the board hangs after U-Boot", "this
proof step is wrong, find it", "latency doubled after the deploy"). The agent prepares the case
privately: the true cause, the evidence that will be revealed, and the checks that separate the
hypotheses.

1. **State the problem.** Ask the user to restate it: what is observed, what is expected, what is
   known for sure. Criterion `d1` (slot problem): separates symptoms from the stated problem.
2. **Hypotheses.** Ask for at least two competing hypotheses before any check. Criterion `d2`
   (mechanism): each hypothesis names a mechanism that would produce the symptom.
3. **The cheapest informative check.** Ask which check they would run first and why. Criterion
   `d3` (limits): picks a check that separates hypotheses and names what each outcome would mean.
4. **Reveal evidence** one piece at a time, only what the chosen check would show. Ask them to
   update: which hypotheses survive. Criterion `d4` (mechanism): updates on evidence rather than
   restating the favourite.
5. **Confidence.** Ask how sure they are of the cause now and what would change their mind.
   Criterion `d5` (connection): states confidence honestly and names the next check.

Never confirm a hypothesis until grading. A wrong cause stated with certainty is `confident_wrong`.
Misconceptions: at most two, the tempting wrong causes.

## Decide: engineering judgment

Input: a choice between approaches under constraints ("mutex or lock-free queue for this ISR",
"monolith or two services for this team", "retry or circuit-breaker here").

1. **Frame first.** Ask the user to state the constraints and what is being optimised before
   picking. Criterion `e1` (problem): frames the ambiguous problem, names the constraint that
   dominates.
2. **Options and trade-offs.** Ask for the options and what each gives up. Criterion `e2`
   (mechanism): names the real trade-off per option, not a slogan.
3. **Risks and quick fixes.** Ask what breaks under each option at scale or over time, and which
   choice is a quick fix versus a durable one. Criterion `e3` (limits).
4. **Decide and justify.** Ask for the decision and the reason it beats the runner-up. Criterion
   `e4` (connection): the justification follows from the constraint, and names what would reverse
   the decision.
5. **Probe** the weakest step (`prober.md`), two to three probes.

Reference comparison is framed as "here is how a known design made this call; where do you
differ and why". A justified deviation is never marked down.

## Records

Attempt: `mode`, inline `criteria` (ids d1… or e1… with `slot`), `concepts`, `work` for the case
or the options, the transcript. Scheduling: evidence-only, like Defend (lapses on
`attributed_to` concepts, light credit on `concepts`).
