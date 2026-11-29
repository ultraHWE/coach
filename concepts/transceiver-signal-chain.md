---
slug: transceiver-signal-chain
name: "The transmit and receive chains"
subjects: [rf-engineering]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Physical layer]]"]
causes: []
neighbour: ["[[Physical layer]]", "[[Mixers and frequency conversion]]", "[[The LNA, the noise-figure cascade and receiver sensitivity]]", "[[Duplexers and RF switches]]"]
same_principle: ["[[Layering and abstraction]]"]
analogy:
  - target: "[[A water-supply chain of pump, pipes, valves and a sprinkler head]]"
    breaks_where: "water does not reflect at a mismatched joint and the pump does not add noise; the RF chain's two defining problems have no counterpart in plumbing"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why a radio needs a chain of distinct blocks at all: baseband bits live at a few megahertz and the medium wants a narrow band at hundreds of megahertz or gigahertz, so something must translate frequency (the mixer), something must raise the signal to the power the link budget demands without wrecking its spectrum (the power amplifier), and on the way back something must find a signal below a microvolt against the medium's own noise (the LNA and filters); each of those jobs has a different dominant failure, which is why they are separate blocks in a fixed order."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the transmitter moves the data up to the radio frequency and makes it loud; the receiver finds the faint signal, cleans it and brings it back down'"
  - id: c2
    slot: mechanism
    text: "Describes the transmit order and why it is that order: modulator (bits to I and Q at baseband), up-conversion by a mixer with a local oscillator, band-pass filtering to remove the unwanted mixer products, the power amplifier last because any filtering after it must absorb full power, then the duplexer or switch and the antenna; the receive order is the mirror: antenna, duplexer or switch, preselect filter, LNA as early as possible because everything before it adds noise dB for dB, down-conversion, channel filter, gain control and the demodulator."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the two constraints every block in the chain is judged by: at each interface the block must present and see the same reference impedance (usually 50 ohm) or power reflects instead of passing, and every active block adds noise and distortion, so the chain's sensitivity is set near its front and its linearity near its back; a chain that is excellent block by block can still fail as a whole if the gain is distributed so that a strong signal overdrives a later stage."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/marki-noise-figure-sensitivity.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it to the graph: the chain is the radio instance of the [[Physical layer]] promise (bits in, signals on the medium, bits out, with an error rate the layer above must tolerate); the fixed 50 ohm interface between blocks is [[Layering and abstraction]] applied to hardware, letting each block be designed and measured alone through its [[S-parameters, return loss and VSWR]]; the blocks that follow are [[Mixers and frequency conversion]], [[The power amplifier: linearity against efficiency]], [[Duplexers and RF switches]] and [[The LNA, the noise-figure cascade and receiver sensitivity]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
  - id: m1
    text: "'the order of the blocks does not matter as long as each block meets its own specification'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/marki-noise-figure-sensitivity.md
    source_confidence: solid
  - id: m2
    text: "'the transmitter and the receiver are separate designs that only share the antenna'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A team swaps a 3 dB attenuator from after the LNA to before it to tame a strong neighbouring transmitter. Range on weak signals collapses. Walk through what each position of that pad does to the chain and why the result differs so much."
  - lens: what_if
    text: "If a radio were built with only one amplifier shared by transmit and receive, which jobs of the two chains would it be unable to do well at the same time, and why?"
  - lens: why_not
    text: "Why does a transmitter not simply generate the modulated signal directly at the carrier frequency and amplify it, instead of building it at a low frequency and translating it up?"
---

# The transmit and receive chains

**In one breath.** A radio is a fixed-order chain of blocks: translate frequency, amplify, filter, share the antenna. Each block exists because one job has its own way of failing, and the order matters as much as the blocks.

**Why it exists.** Bits come out of baseband at a few megahertz. The air wants a narrow band at hundreds of megahertz or gigahertz. Something has to move the signal up in frequency, something has to raise it to the power the link budget needs without wrecking its spectrum, and on the way back something has to find a microvolt signal in the medium's noise. That is what the [[Physical layer]] promise of bits in, bits out looks like in a radio.

**How it works.** On transmit, a modulator turns bits into in-phase and quadrature baseband signals. [[Mixers and frequency conversion]] translate them up to the carrier with a local oscillator. A filter removes the unwanted mixer products and harmonics. [[The power amplifier: linearity against efficiency]] comes last, because any filter after it must handle full power. Then [[Duplexers and RF switches]] route it to the antenna. Receive is the mirror. The antenna's signal passes a preselect filter and the LNA, as early as possible, because everything before it adds noise dB for dB ([[The LNA, the noise-figure cascade and receiver sensitivity]]). Then a mixer translates it down, a filter picks the channel, gain control levels it and the demodulator recovers the bits.

**Where it breaks.** Every boundary is judged two ways. Impedance first: each block must present and see the same reference, usually 50 ohm, or power reflects instead of passing ([[S-parameters, return loss and VSWR]]). Then noise and distortion: noise figure is set near the front, linearity near the back. So a chain can be excellent block by block and still fail, if the gain is spread so that a strong signal overdrives a later stage. Swapping block order is never free.

**Nearest thing you already know.** A water-supply chain of pump, pipes, valves and a sprinkler head. It stops at the two problems that define RF: water does not reflect at a mismatched joint, and a pump adds no noise.

## Notes

Keysight AN 150 describes the same superheterodyne structure inside a spectrum analyser. The common 50 ohm interface lets each block be designed and measured alone, which is [[Layering and abstraction]] in hardware. The subject's three shared principles ([[Maximum power transfer and the matched termination]], [[Independent noise adds in quadrature]], [[The bandwidth-versus-efficiency trade-off]]) hang off this concept as `part_of`, following the convention of the OSI subject.

## Sources

- [Keysight AN 150: Spectrum Analysis Basics](sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md)
- [Keysight AN 1287-1: Vector network analysis fundamentals](sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md)
- [Marki Microwave: Noise figure and receiver sensitivity](sources/rf-engineering/marki-noise-figure-sensitivity.md)
- [Wikipedia bundle: transmitter, link and test](sources/rf-engineering/wikipedia-transmitter-and-link.md)
