---
slug: mixers-and-frequency-conversion
name: "Mixers and frequency conversion"
subjects: [rf-engineering]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The transmit and receive chains]]"]
requires: ["[[The transmit and receive chains]]"]
causes: ["[[Image rejection and selectivity]]"]
neighbour: ["[[Image rejection and selectivity]]", "[[Harmonics and spurious emissions]]", "[[The spectrum analyser: occupied bandwidth, spurs and ACLR]]"]
same_principle: []
analogy:
  - target: "[[Two gears meshing to change speed: the output turns at the sum or difference of the inputs]]"
    breaks_where: "gears give one output ratio; a mixer gives both the sum and the difference at once, plus the harmonics, and something must choose among them"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why frequency translation is needed at all: modulation, filtering and amplification are cheap and precise at a fixed low frequency and expensive at the carrier, and a receiver cannot build a sharp tunable filter at hundreds of megahertz, so the chain moves the signal to where the hard work is easy (up to the carrier on transmit, down to a fixed intermediate frequency on receive) and a mixer is the block that does the moving."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-receiver-fundamentals.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the mixer slides the whole signal up or down the dial by the local oscillator's frequency, so the rest of the radio can work at one convenient frequency'"
  - id: c2
    slot: mechanism
    text: "Explains how multiplication translates frequency and why real mixers add more: multiplying two sinusoids gives sin a sin b = half cos(a - b) minus half cos(a + b), so an RF input and a local oscillator produce the sum and the difference, and the IF filter keeps one; a practical mixer is a switch or a diode driven hard by the LO, which multiplies by a square wave and therefore also produces products at odd LO harmonics plus/minus the input, LO and RF feedthrough, and intermodulation; single- and double-balanced topologies cancel the LO and RF feedthrough by symmetry, and the mixer is characterised by conversion loss or gain, noise figure and linearity."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the two consequences the designer must manage: two input frequencies, the wanted one and its image at twice the IF away, both land on the same IF, so the mixer cannot tell them apart and a filter before it must; and because the LO leaks through finite isolation, a spectrum analyser shows a response at zero hertz when the LO equals the IF, and a transmitter's up-converter leaks carrier and the unwanted sideband, which the I/Q modulator's balance and the following band-pass filter must suppress."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the mixer is the frequency-translating block of [[The transmit and receive chains]]; its ambiguity is the cause of [[Image rejection and selectivity]]; its unwanted products are one source of [[Harmonics and spurious emissions]] on transmit; and the same block, swept by a ramped LO, is the heart of [[The spectrum analyser: occupied bandwidth, spurs and ACLR]], which is why that instrument has the same image and LO-feedthrough problems as a receiver."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
  - id: m1
    text: "'a mixer adds the two input signals together'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-receiver-fundamentals.md
    source_confidence: solid
  - id: m2
    text: "'a mixer produces only the one output frequency you want'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 2.4 GHz transmitter with a 100 MHz IF shows an unwanted tone 200 MHz below the carrier at -30 dBc that no amount of PA tuning removes. Explain where it comes from and which block, in which position, is responsible for suppressing it."
  - lens: what_if
    text: "If the local oscillator's drive to a diode mixer dropped by 10 dB, what would change about the conversion loss and about which other products appear, and why does the LO level matter so much more than the signal level?"
  - lens: why_not
    text: "Why does a receiver not simply amplify and filter the signal at the frequency it arrives at, which would avoid the mixer and all of its unwanted products?"
---

# Mixers and frequency conversion

**In one breath.** A mixer moves a signal from one frequency to another by multiplying it with a local oscillator. It is how a receiver gets every channel down to one fixed IF, and how a transmitter gets baseband up to the carrier.

**Why it exists.** Gain, filtering and modulation are cheap and precise at a fixed low frequency and expensive at the carrier. Nobody builds a sharp tunable filter at hundreds of megahertz. So the chain moves the signal to where the hard work is easy. A superhet tunes the LO so the difference frequency equals the IF, and every channel arrives at the same place. A transmitter does the reverse, translating baseband or IF up to the carrier.

**How it works.** Multiply two sinusoids and you get half the cosine of the difference minus half the cosine of the sum. So RF times LO gives the sum and the difference, and the filter after the mixer keeps one. A real mixer is nonlinear, though. Its output holds the two inputs, their harmonics, and the sums and differences of all of them. A switching mixer, driven hard by the LO, adds products at odd LO harmonics. Single-balanced topologies cancel either the LO or the RF at the output; double-balanced cancel both. You specify a mixer by conversion loss or gain, noise figure and linearity.

**Where it breaks.** Two inputs land on the same IF: the wanted signal and an image twice the IF away. The mixer cannot tell them apart, so something before it has to, which is why [[Image rejection and selectivity]] exists. Isolation between ports is finite, so the LO leaks to the output. In [[The spectrum analyser: occupied bandwidth, spurs and ACLR]], which is a swept mixer at heart, that shows up as the LO-feedthrough response. On transmit, the up-converter leaks carrier and the unwanted sideband, one source of [[Harmonics and spurious emissions]]. The I/Q modulator's balance and the following band-pass filter have to clean that up.

**Nearest thing you already know.** Two meshing gears: the output turns at a speed set by both inputs. It stops at choice: a gear pair gives one ratio, while a mixer gives sum and difference at once, plus harmonics, and something downstream has to pick.

## Notes

The mixer is the frequency-translating block of [[The transmit and receive chains]]. ADI tutorial MT-080 (Mixers and modulators) could not be fetched; the I/Q modulator is covered only through the EVM note's description of I/Q gain and phase mismatch.

## Sources

- [Keysight AN 150: Spectrum Analysis Basics](sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md)
- [Wikipedia bundle: receiver fundamentals (frequency mixer, superheterodyne receiver)](sources/rf-engineering/wikipedia-receiver-fundamentals.md)
- [LitePoint: EVM, why it matters and how it is measured](sources/rf-engineering/litepoint-evm.md)
