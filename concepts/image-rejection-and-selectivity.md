---
slug: image-rejection-and-selectivity
name: "Image rejection and selectivity"
subjects: [rf-engineering]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The transmit and receive chains]]"]
requires: ["[[Mixers and frequency conversion]]"]
causes: []
neighbour: ["[[Receiver dynamic range: IP3, blocking and AGC]]", "[[The LNA, the noise-figure cascade and receiver sensitivity]]", "[[The spectrum analyser: occupied bandwidth, spurs and ACLR]]"]
same_principle: []
analogy:
  - target: "[[A sieve with two mesh sizes: a coarse one at the top keeps out the rocks, a fine one below sorts the grains]]"
    breaks_where: "a sieve cannot be fooled into passing a rock as a grain; a mixer folds the image onto the wanted frequency, so the coarse filter must act before the folding, not merely before the fine one"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the two selection problems and why they are separate: the receiver must pick one channel out of many a few tens of kilohertz apart, which needs a very sharp filter that is only practical at a fixed, lower frequency, so selection is done at the IF; but the mixer that moves the signal there also moves a second frequency, the image at twice the IF on the other side of the LO, onto exactly the same IF, and once folded the two are indistinguishable, so image rejection must happen before the mixer while channel selection happens after it."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-receiver-fundamentals.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the receiver's fine tuning works at a fixed frequency, but the move to that frequency lets a second station in unless a coarse filter stops it first'"
  - id: c2
    slot: mechanism
    text: "Describes the arrangement and the arithmetic: with f_IF = |f_LO - f_RF| the image sits at f_RF plus or minus 2 f_IF (a 660 kHz station with a 455 kHz IF and 1115 kHz LO shares its IF with 1570 kHz), so a preselect filter ahead of the mixer, broad enough to pass the band but narrow enough to attenuate 2 f_IF away, removes the image; a high IF pushes the image far from the band and makes that filter easy but makes the sharp channel filter hard, a low IF does the reverse, and double conversion takes a high first IF for image rejection and a low second IF for selectivity; a spectrum analyser applies the same logic by putting its first IF above its whole tuning range behind a low-pass filter."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States what the filters cost and the alternatives: the preselect filter sits before the LNA or just after it, so its insertion loss adds to the noise figure, and its image rejection in dB is bounded by what a realisable filter can do that close to the passband; direct-conversion and low-IF receivers remove or shrink the image problem by converting to zero or near-zero IF with quadrature mixers that cancel the image by phase, trading the preselect filter for I/Q balance (an imbalance limits image rejection to tens of dB) and for DC-offset and flicker-noise problems at zero frequency."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-receiver-fundamentals.md
    source_confidence: thin
  - id: c4
    slot: connection
    text: "Connects it: the image is a consequence of [[Mixers and frequency conversion]]; the preselect filter's loss is a front-end term in [[The LNA, the noise-figure cascade and receiver sensitivity]] and its rejection decides how much blocker reaches the stages of [[Receiver dynamic range: IP3, blocking and AGC]]; and the instrument that measures all this, [[The spectrum analyser: occupied bandwidth, spurs and ACLR]], is itself a superheterodyne receiver whose image and LO-feedthrough responses the operator must recognise."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
  - id: m1
    text: "'the IF filter removes the image along with everything else outside the channel'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-receiver-fundamentals.md
    source_confidence: solid
  - id: m2
    text: "'a higher intermediate frequency is always better because it makes image rejection easier'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-receiver-fundamentals.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 433 MHz receiver with a 10.7 MHz IF picks up a strong paging transmitter that sits well outside the 433 MHz band and is absent when the receiver's LO is moved to the other side of the channel. Explain what the paging transmitter's frequency must be and why moving the LO cured it."
  - lens: what_if
    text: "If a receiver's intermediate frequency were raised from 455 kHz to 45 MHz, what would become easier and what would become harder in the two filters, and how do double-conversion designs get both?"
  - lens: why_not
    text: "Why is the image not simply filtered out at the IF, where the receiver already has its sharpest filter?"
---

# Image rejection and selectivity

**In one breath.** A superhet picks its channel with a sharp filter at a fixed IF, but the mixer that gets it there also drags in a second, unwanted frequency, the image. Kill the image before the mixer; pick the channel after it.

**Why it exists.** The receiver has to pull one channel out of many a few tens of kilohertz apart. A filter that sharp is impractical at a tunable RF stage; you would need multiple LC circuits tracking together. At one fixed, lower frequency you design it once. So you convert everything down to an intermediate frequency and filter there. The catch comes with the conversion.

**How it works.** The mixer converts whatever is at its input. With the IF as the difference between LO and RF, a signal twice the IF away, on the other side of the LO, lands on exactly the same IF. Wanted station at 660 kHz, 455 kHz IF, LO at 1115 kHz: a station at 1570 kHz comes out at 455 kHz too. Once folded, the two cannot be told apart. So a preselect filter ahead of the mixer has one main job: attenuate the image. It is wide enough to pass the band and narrow enough to cut two IFs away.

**Where it breaks.** The IF choice pulls two ways. High selectivity is easier at a low IF, but a low IF puts the image close to the band, where the preselector can barely touch it; 455 kHz was a compromise. Double conversion takes both: a high first IF for image rejection, a low second IF for selectivity. The preselector sits near the LNA, so its loss lands in [[The LNA, the noise-figure cascade and receiver sensitivity]], and its rejection sets how much blocker reaches [[Receiver dynamic range: IP3, blocking and AGC]]. Direct-conversion and low-IF receivers drop the preselector and cancel the image by phase with quadrature mixers, limited by I/Q balance. [[The spectrum analyser: occupied bandwidth, spurs and ACLR]] dodges it differently: an IF inside its tuning range would leave a hole, so it puts the first IF above the top of the range (3.9 GHz for a 3 GHz analyser), with a low-pass filter before the mixer.

**Nearest thing you already know.** A two-mesh sieve: the coarse mesh keeps out rocks, the fine one sorts grains. It stops at the folding: a sieve cannot pass a rock disguised as a grain, but a mixer does exactly that, so the coarse filter must act before the mixer, not merely before the fine filter.

## Notes

The image is a consequence of [[Mixers and frequency conversion]]. The direct-conversion and low-IF alternatives in c3 are from general knowledge plus the EVM note's mention of image rejection ratio; no fetched source describes them, so c3 is marked `thin`.

## Sources

- [Wikipedia bundle: receiver fundamentals (superheterodyne receiver)](sources/rf-engineering/wikipedia-receiver-fundamentals.md)
- [Keysight AN 150: Spectrum Analysis Basics (tuning equation, IF above the tuning range)](sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md)
- [Wikipedia bundle: transmitter, link and test (EVM: image rejection ratio)](sources/rf-engineering/wikipedia-transmitter-and-link.md)
