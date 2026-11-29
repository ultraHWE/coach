---
slug: noise-adds-in-quadrature
name: "Independent noise adds in quadrature"
subjects: [rf-engineering]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The transmit and receive chains]]"]
requires: []
causes: []
neighbour: ["[[The LNA, the noise-figure cascade and receiver sensitivity]]", "[[EVM and BER as quality measures]]"]
same_principle: []
analogy:
  - target: "[[Random walks: N steps of unit length travel about sqrt(N), not N]]"
    breaks_where: "the random-walk picture assumes equal steps; in a real chain one source is usually ten times the others, and the point of the principle is that the small ones then vanish"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why a rule is needed: a chain has many noise sources (the antenna's thermal noise, every resistor, every amplifier's own noise, the oscillator's phase noise, the quantiser) and the question of which one to attack first cannot be answered by adding their voltages, because the sources are unrelated and never all peak at the same instant; the budget has to be built from a combination rule that matches that independence."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/ti-slva043b-noise-analysis.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'random noises do not line up, so two equal noises together are only about 1.4 times as big, not twice'"
  - id: c2
    slot: mechanism
    text: "Explains the rule from its cause: for independent sources the time average of the cross term 2 e1 e2 is zero, so the mean-square values add, E_t^2 = e1^2 + e2^2, which means powers add and RMS amplitudes add as the root of the sum of squares (in quadrature); the same holds for independent currents and for independent sinusoids, and it is the reason thermal noise power is written as kTB with the bandwidth, not the number of resistors, setting the total."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/ti-slva043b-noise-analysis.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Draws the consequence and its boundary: because the sum is in quadrature, a source an order of magnitude below another adds only about half a percent (sqrt(1 + 100) = 10.05), so the budget is dominated by the largest term and effort on the smaller ones is wasted until the largest is reduced; the rule fails for correlated sources (a common supply ripple, a shared reference clock, the LO phase noise appearing on both I and Q), which add linearly and can exceed the quadrature estimate."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/ti-slva043b-noise-analysis.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Names where the principle operates in the graph: the Friis cascade in [[The LNA, the noise-figure cascade and receiver sensitivity]] is this rule applied stage by stage with each stage's contribution scaled by the gain in front of it; the error vector in [[EVM and BER as quality measures]] combines thermal noise, phase noise and distortion in quadrature, which is why a test set's own EVM floor 16 dB below the device's adds only 0.1 dB; and the same root-sum-square appears in timing-jitter budgets and in measurement uncertainty."
    axes: {transfer: 1, structure: 1}
    must_not: false
    source: sources/rf-engineering/litepoint-evm.md
    source_confidence: solid
  - id: m1
    text: "'two equal independent noise sources in series give twice the noise voltage'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/ti-slva043b-noise-analysis.md
    source_confidence: solid
  - id: m2
    text: "'every noise source in a chain adds the same way, so all of them deserve equal attention'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/ti-slva043b-noise-analysis.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A receiver's measured noise floor is 1.5 dB above the spreadsheet prediction. The engineer has four candidate contributors, one of them about ten times larger than the rest in power. Explain which one to work on first and what improvement the other three could possibly give."
  - lens: what_if
    text: "If two noise contributions in a chain turned out to be correlated, say both driven by the same supply ripple, how would the combined noise differ from the usual estimate, and in which direction?"
  - lens: why_not
    text: "Why is the combined effect of several independent noise sources not simply the sum of their RMS values, which is how we add signals?"
---

# Independent noise adds in quadrature

**In one breath.** Unrelated noise sources add as powers, so their RMS values combine as the root of the sum of squares. The practical upshot: the biggest source dominates, and the small ones barely matter.

**Why it exists.** A radio chain is full of noise sources: the antenna's thermal noise, every resistor, every amplifier, the oscillator's phase noise, the quantiser. You want to know which to attack first. Adding their voltages gives the wrong answer, because they are unrelated and never all peak at the same instant. The budget needs a combination rule that respects that.

**How it works.** Take two independent sources, e1 and e2. The mean square of their sum is e1^2 + e2^2 + 2 e1 e2. Because they are independent, the cross term averages to zero. So mean squares add, which means powers add and RMS values add in quadrature. Run the numbers on a 1 and a 10: sqrt(1 + 100) is 10.05. Drop the 1 entirely and you are off by half a percent. Anything an order of magnitude smaller can be ignored with very little error. The same rule is why thermal noise power is kTB, with bandwidth, not the number of resistors, setting the total.

**Where it breaks.** It only holds for independent sources. Correlated ones, such as shared supply ripple, a common reference clock, or LO phase noise on both I and Q, add linearly and can beat the quadrature estimate. Watch for it in two places. The Friis cascade in [[The LNA, the noise-figure cascade and receiver sensitivity]] is this rule applied stage by stage, scaled by the gain in front, which is why you never add noise figures in dB. And in [[EVM and BER as quality measures]], a test set whose own EVM floor sits 16 dB below the device adds only 0.1 dB of uncertainty. The same root-sum-square runs through jitter budgets and measurement uncertainty.

**Nearest thing you already know.** A random walk: N unit steps take you about sqrt(N) from the start, not N. It stops at equal steps: the walk assumes every step is the same size, while in a real chain one source is usually ten times the rest, and the point is that the small ones then vanish.

## Notes

TI SLVA043B derives the rule from first principles; the thermal-noise statement is Johnson-Nyquist. ADI tutorial MT-049, which states the same rule for op-amp noise, could not be fetched (analog.com timed out).

## Sources

- [TI SLVA043B: Noise analysis in operational amplifier circuits](sources/rf-engineering/ti-slva043b-noise-analysis.md)
- [Wikipedia bundle: receiver fundamentals (Johnson-Nyquist noise, Friis)](sources/rf-engineering/wikipedia-receiver-fundamentals.md)
- [LitePoint: EVM, why it matters and how it is measured](sources/rf-engineering/litepoint-evm.md)
