---
slug: power-amplifier-linearity-and-efficiency
name: "The power amplifier: linearity against efficiency"
subjects: [rf-engineering]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The transmit and receive chains]]"]
requires: ["[[The transmit and receive chains]]"]
causes: ["[[Harmonics and spurious emissions]]"]
neighbour: ["[[EVM and BER as quality measures]]", "[[Receiver dynamic range: IP3, blocking and AGC]]"]
same_principle: []
analogy:
  - target: "[[A car engine: idling at full throttle for instant response wastes fuel; a lean, pulsed engine is efficient but rough]]"
    breaks_where: "an engine's roughness stays in the car; a PA's roughness is radiated as spectrum into neighbouring channels, which is why regulators care"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the conflict: the PA is the one block that must deliver real power, usually most of the radio's energy budget, and it must do so without altering the modulation; a transistor that conducts all the time reproduces the waveform faithfully but burns supply power even with no signal, while one that conducts in pulses wastes little but reshapes the waveform, so efficiency and linearity are bought with the same currency and every PA sits somewhere on that line."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the amplifier can be faithful or frugal, not both; a frugal one bends the signal'"
  - id: c2
    slot: mechanism
    text: "Explains the classes as a black box through the conduction angle: class A conducts for the full cycle and tops out at 50 percent efficiency in theory (25 percent in usual circuits), class B for half a cycle at 78.5 percent, class C for less than half with higher efficiency and a tuned load that rings the pulses back into a sine; switching classes D, E and F push past 90 percent by never sitting in the resistive region; as the class letter advances the output is a more distorted version of the input, harmonics grow, and the designer relies on the tuned load, filters or feedback to restore the waveform."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Defines the numbers that mark the edge and what they imply for modulated signals: the 1 dB compression point is where gain has fallen 1 dB from its small-signal value because the output is approaching the supply rails, and the third-order intercept is an extrapolated point about 10 dB above it; a modulated signal with a high peak-to-average ratio must be backed off so its peaks stay below compression, which throws away efficiency, because compressed peaks produce intermodulation that regrows the spectrum into adjacent channels and bends the constellation; constant-envelope modulations tolerate nonlinear, efficient classes, which is why they are chosen for battery radios."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-receiver-fundamentals.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the PA's nonlinearity is the main cause of [[Harmonics and spurious emissions]] and of the adjacent-channel leakage measured by [[The spectrum analyser: occupied bandwidth, spurs and ACLR]]; its compression shows directly in the transmitter's figure in [[EVM and BER as quality measures]]; the same P1dB and IP3 vocabulary describes the receiver's limits in [[Receiver dynamic range: IP3, blocking and AGC]]; and its output power, with the antenna gain, is the EIRP that [[The link budget: path loss, EIRP and fade margin]] starts from."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/litepoint-evm.md
    source_confidence: solid
  - id: m1
    text: "'a more efficient amplifier class is simply a better amplifier; use the highest class the parts allow'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: solid
  - id: m2
    text: "'as long as the amplifier is below its 1 dB compression point its output is clean'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-receiver-fundamentals.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A Wi-Fi module meets its spectral mask at MCS0 but fails adjacent-channel limits at MCS9 with the same average output power. Explain what differs between the two signals as the amplifier sees them and why the same power setting cannot serve both."
  - lens: what_if
    text: "If a transmitter's modulation were changed from a constant-envelope scheme to a high-order QAM, what would have to change in the amplifier's operating point and class, and what would it cost in battery life?"
  - lens: why_not
    text: "Why is the output stage not run in class A, the most faithful class, in every product that cares about signal quality?"
---

# The power amplifier: linearity against efficiency

**In one breath.** The PA is the block that burns most of the radio's power, and every PA is a compromise between wasting energy and mangling the signal. You pick where on that line to sit based on the modulation.

**Why it exists.** The PA must deliver real power without changing the modulation. A transistor that conducts all the time copies the waveform faithfully but draws supply current even with no signal. One that conducts in short pulses wastes little but reshapes the waveform. Efficiency and linearity are paid for in the same currency.

**How it works.** The classes are a ladder ordered by how much of each cycle the transistor conducts. Class A conducts the whole cycle and tops out at 50 percent efficiency in theory, 25 percent in usual circuits. Class B conducts half the cycle, 78.5 percent. Class C conducts much less than half, gains efficiency, and uses a tuned load to ring the pulses back into a sine. Switching classes D, E and F pass 90 percent. Go down the alphabet and amplifiers get more efficient but less linear. The edge is the 1 dB compression point, where gain has dropped 1 dB as the output nears the rails. The third-order intercept is an extrapolated point roughly 10 dB above it for many linear amplifiers.

**Where it breaks.** Being below compression on average is not enough. A signal with a high peak-to-average ratio has to be backed off so its peaks stay clean, and back-off throws away efficiency. Let the peaks compress and they generate intermodulation that regrows the spectrum into neighbouring channels and bends the constellation. That is why PA compression is a top EVM impairment in [[EVM and BER as quality measures]], the main cause of [[Harmonics and spurious emissions]], and what [[The spectrum analyser: occupied bandwidth, spurs and ACLR]] catches as adjacent-channel leakage. Constant-envelope modulations tolerate efficient nonlinear classes, which is why battery radios favour them. The same compression and intercept vocabulary describes the receiver in [[Receiver dynamic range: IP3, blocking and AGC]]. The PA's output, plus antenna gain, is where [[The link budget: path loss, EIRP and fade margin]] starts.

**Nearest thing you already know.** A car engine: holding full throttle for instant response wastes fuel, while a lean, pulsed engine is efficient but rough. It stops at the roughness: an engine's roughness stays in the car, but a PA's is radiated as spectrum into other people's channels, which is why regulators care.

## Notes

Classes are kept at black-box level (what each does and costs); the circuit of each class is not a criterion. At the 1 dB compression point gain is 79.4 percent of its small-signal value. The PA sits in [[The transmit and receive chains]].

## Sources

- [Wikipedia bundle: transmitter, link and test (PA classes, gain compression)](sources/rf-engineering/wikipedia-transmitter-and-link.md)
- [Wikipedia bundle: receiver fundamentals (third-order intercept point)](sources/rf-engineering/wikipedia-receiver-fundamentals.md)
- [LitePoint: EVM, why it matters and how it is measured](sources/rf-engineering/litepoint-evm.md)
- [Keysight AN 150: Spectrum Analysis Basics (two-tone test on a PA)](sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md)
