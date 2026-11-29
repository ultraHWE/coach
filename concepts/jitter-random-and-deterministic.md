---
slug: jitter-random-and-deterministic
name: "Jitter: random, deterministic and total jitter at a BER"
subjects: [high-speed-digital-design]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Setup, hold and flight time: the common-clock timing budget]]"]
causes: []
neighbour: ["[[Eye diagrams, bathtub curves and BER]]", "[[SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery]]", "[[PCIe electrical details: AC-coupling capacitors and the 100 MHz reference clock]]", "[[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]]"]
same_principle: ["[[Independent noise adds in quadrature]]"]
analogy:
  - target: "[[A metronome whose ticks wander: some wander is a slow drift you can follow, some is a nervous twitch you cannot]]"
    breaks_where: "the metronome analogy has no notion of a bit error rate: the twitch is Gaussian and unbounded, so the question is never 'how big is it' but 'how often does it exceed the window'"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what jitter is and why it is split into kinds: jitter is the deviation of each edge from its ideal time, and it matters because every picosecond of it is taken from the sampling window; it is divided into deterministic jitter, which is repeatable and bounded (periodic jitter from a switching supply coupling into a PLL, duty-cycle distortion from asymmetric rise and fall, data-dependent jitter from the channel's low-pass response), and random jitter, which comes from thermal and shot noise, is Gaussian and therefore unbounded, so a peak-to-peak measurement of it grows without limit as more edges are collected and only a probability statement means anything."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/tektronix-jitter-primer.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'edges never land exactly on time; some of the error repeats and can be predicted, some is pure noise and can be any size if you wait long enough'"
  - id: c2
    slot: mechanism
    text: "Explains how the kinds combine and why that changes the answer: the total jitter distribution is the convolution of the component distributions, so the bounded deterministic parts add linearly to the width while the Gaussian part adds a tail, and two links with identical peak-to-peak jitter over 42,000 edges can differ enormously at low error rates (the Tektronix example: one has an eye only 26 percent open at 1e-12); the standard model therefore reports deterministic jitter as a peak-to-peak number and random jitter as an rms sigma, and total jitter at a target bit error rate as the deterministic part plus a multiple of sigma that the BER sets."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/tektronix-jitter-primer.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Gives the number that makes the model usable and its caveats: at a BER of 1e-12 the Gaussian tail is cut at about 7 sigma on each side, so total jitter is about the deterministic jitter plus 14 times the rms random jitter (the dual-Dirac relation), which is why a link with 1 ps rms random jitter has lost 14 ps of its eye before any deterministic jitter is counted and why specifications state random jitter in rms and deterministic in peak-to-peak; the caveats are that the deterministic value in that formula is a model-fitted number, not the true peak-to-peak, that crosstalk produces bounded but uncorrelated jitter that fits neither bin cleanly, and that the receiver's clock recovery tracks slow jitter, so only jitter above its loop bandwidth counts and the specification states which filter to apply."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/tektronix-jitter-primer.md
    source_confidence: thin
  - id: c4
    slot: connection
    text: "Connects it to the graph: it is the uncertainty term of [[Setup, hold and flight time: the common-clock timing budget]]; its data-dependent component is [[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]] in the time domain and its bounded uncorrelated component is [[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]]; random components add as in [[Independent noise adds in quadrature]]; the [[Eye diagrams, bathtub curves and BER]] is its picture, the clock recovery in [[SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery]] decides which of it counts, and the reference clock in [[PCIe electrical details: AC-coupling capacitors and the 100 MHz reference clock]] is one of its sources."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/pcie-reference-clock-ti-snaa386-congatec-an45.md
    source_confidence: solid
  - id: m1
    text: "measuring the peak-to-peak jitter over a long enough capture gives the worst case the link will ever see"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/tektronix-jitter-primer.md
    source_confidence: solid
  - id: m2
    text: "two links with the same peak-to-peak jitter on an oscilloscope will have the same bit error rate"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/tektronix-jitter-primer.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two reference-clock oscillators both measure 30 ps peak-to-peak jitter on a one-second oscilloscope capture; with one of them the serial link runs error-free for days, with the other it shows an error every few minutes. Reason through what differs between the two clocks that the capture could not show, and what measurement would have separated them."
  - lens: what_if
    text: "If a link's random jitter rose from 1 ps rms to 2 ps rms and nothing else changed, by how much would the eye at 1e-12 shrink, and why is that so much more than the 1 ps the number suggests?"
  - lens: why_not
    text: "Why do serial-link specifications give random jitter as an rms value and deterministic jitter as a peak-to-peak value, rather than one peak-to-peak figure for both?"
---

# Jitter: random, deterministic and total jitter at a BER

**In one breath.** Jitter is edges showing up early or late. Some of it is bounded and repeatable, some is random and unbounded, and the random part is why you quote jitter at an error rate, not as a single worst case.

**Why it exists.** Every edge has an ideal time. Each picosecond it wanders off that time comes out of the sampling window. You need to know how much window is left, and "how much does it wander" turns out to be the wrong question for part of the jitter.

**How it works.** Split it by cause. Deterministic jitter repeats and has a limit. Periodic jitter comes from something like a switching supply coupling into a PLL. Duty-cycle distortion comes from unequal rise and fall. Data-dependent jitter comes from the channel's low-pass response, so the crossing time depends on the bits before. Random jitter comes from thermal and shot noise. It is Gaussian, so it has no limit: capture more edges and its peak-to-peak keeps growing. The parts combine by convolution. Bounded parts add width; the random part adds a tail. So you report deterministic jitter peak-to-peak and random jitter as an rms sigma. Total jitter at a target bit error rate is the deterministic part plus a multiple of sigma. At 1e-12 that multiple is about 14, seven on each side. A link with 1 ps rms random jitter has lost 14 ps of eye before anything else.

**Where it breaks.** Peak-to-peak on a scope lies. Two links with the same peak-to-peak over tens of thousands of edges can differ hugely at 1e-12; in Tektronix's example one eye is only 26 percent open. The deterministic number in the formula is model-fitted, not the true peak-to-peak. Crosstalk gives bounded but uncorrelated jitter that fits neither bin cleanly. And the receiver's clock recovery follows slow jitter, so only jitter above its loop bandwidth counts. That is why specifications name the filter.

**Nearest thing you already know.** A metronome whose ticks wander: some wander is a slow drift you can follow, some a nervous twitch you cannot. The metronome has no error rate: the twitch is unbounded, so the question is never how big it is, only how often it leaves the window.

## Notes

The dual-Dirac relation and the 14-sigma figure are from the Keysight white paper, which could not be fetched (login wall); c3 is therefore marked thin although the relation is universal in link specifications. The Tektronix primer carries the decomposition, the convolution statement and the bathtub example.

## Sources

- [Tektronix: Understanding and Characterizing Timing Jitter](sources/high-speed-digital-design/tektronix-jitter-primer.md)
- [TI SNAA386 and congatec AN45 (reference-clock jitter filters)](sources/high-speed-digital-design/pcie-reference-clock-ti-snaa386-congatec-an45.md)
