---
slug: evm-and-ber
name: "EVM and BER as quality measures"
subjects: [rf-engineering]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The transmit and receive chains]]"]
requires: ["[[The power amplifier: linearity against efficiency]]", "[[The LNA, the noise-figure cascade and receiver sensitivity]]"]
causes: []
neighbour: ["[[The spectrum analyser: occupied bandwidth, spurs and ACLR]]", "[[Independent noise adds in quadrature]]", "[[Physical layer]]", "[[Data link layer]]", "[[The transport checksum]]"]
same_principle: []
analogy:
  - target: "[[Archery: EVM is how far the arrows land from the centre of each ring; BER is how many land in the wrong ring]]"
    breaks_where: "an archer's scatter is the archer's alone; the constellation's scatter is the sum of the transmitter, the channel and the receiver, and the measurement must say which"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why a single quality number is needed and why power and spectrum are not enough: a transmitter can meet its power and spectral mask and still be unusable if its symbols land in the wrong places, and a receiver can be sensitive and still decode badly, so the chain needs a figure that captures every impairment that moves a symbol (noise, phase noise, I/Q imbalance, compression, spurs, carrier leakage) in one measurement, and a second figure that states the end result the user sees, the fraction of bits decoded wrongly."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/litepoint-evm.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'EVM is how blurry the dots on the constellation are; BER is how often the blur makes the receiver read the wrong dot'"
  - id: c2
    slot: mechanism
    text: "Defines both and how they relate: EVM is the RMS length of the error vector between each received symbol and its ideal constellation point, normalised to the reference amplitude, in percent or as 20 log in dB, averaged over symbols, subcarriers and streams; because independent impairments add in quadrature, it is the root-sum-square of their contributions, and for noise alone it is roughly the inverse square root of the SNR; BER is the fraction of bits wrong after demodulation (before or after error correction, which must be stated) and follows from EVM through the geometry of the constellation, since a denser constellation has less distance between points and so needs a smaller error vector for the same BER."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/litepoint-evm.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Gives the standard's numbers and the measurement traps: IEEE 802.11 requires transmitter EVM of -5 dB for BPSK, -25 dB for 64-QAM rate 3/4, -32 dB for 256-QAM rate 5/6 and -35 dB for 1024-QAM, tighter as constellations densify; the test set's own EVM floor adds in quadrature, so 16 dB of margin costs 0.1 dB and 6 dB costs 1 dB; non-standard corrections such as full-packet channel estimation or equalisation can hide phase noise, flatness and I/Q faults; and EVM pulsed with the PA enable (dynamic EVM) is worse than static because PA transients corrupt the channel estimate, so a transmitter can pass static and fail in use."
    axes: {transfer: 1, accuracy: 1}
    must_not: false
    source: sources/rf-engineering/litepoint-evm.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the transmitter's EVM is dominated by [[The power amplifier: linearity against efficiency]] and the LO's phase noise, the receiver's by [[The LNA, the noise-figure cascade and receiver sensitivity]]; the quadrature sum is [[Independent noise adds in quadrature]]; BER is the error rate the [[Physical layer]] hands upward, the reason the [[Data link layer]] frames and checks exist, and the residue that [[The transport checksum]] catches end to end; and the instrument side is the demodulating cousin of [[The spectrum analyser: occupied bandwidth, spurs and ACLR]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: solid
  - id: m1
    text: "'EVM is a receiver measurement; a transmitter that meets its spectral mask is fine'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/litepoint-evm.md
    source_confidence: solid
  - id: m2
    text: "'a lower-order modulation needs the same EVM as a higher-order one because the standard is one standard'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/litepoint-evm.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A Wi-Fi module meets -33 dB EVM on the bench with continuous transmission and fails at -29 dB in the product, where it transmits in short bursts from sleep. The spectrum looks identical. Explain what is different about the two measurements and where in the chain the extra error is coming from."
  - lens: what_if
    text: "If a design moved from 64-QAM to 1024-QAM at the same transmit power, by how much would its EVM requirement tighten, and which three blocks in the chain would you expect to have to improve to meet it?"
  - lens: why_not
    text: "Why do standards specify EVM for the transmitter instead of simply specifying a bit error rate, which is what the user cares about?"
---

# EVM and BER as quality measures

**In one breath.** EVM says how far your symbols land from where they should; BER says how many bits came out wrong. EVM is the cause you can measure on a transmitter, BER is the result the user feels.

**Why it exists.** A transmitter can hit its power and spectral mask and still be useless if its symbols land in the wrong places. With dense constellations the points sit closer together, so noise and nonlinearity push them over the line more easily. You need one number that catches every impairment that moves a symbol, and a second that states the end result.

**How it works.** The analyser demodulates the signal and, for each symbol, draws the error vector from the ideal constellation point to where the symbol actually landed. EVM is the RMS length of those vectors, normalised to the reference amplitude, averaged over symbols, subcarriers, frames and streams. You quote it in percent or in dB as 20 log of the ratio. It captures the sum of the chain's imperfections: I/Q gain and phase mismatch in the up-converter, symbol clock error, LO phase noise, and PA compression from [[The power amplifier: linearity against efficiency]]. Those add in quadrature ([[Independent noise adds in quadrature]]). On the receive side, [[The LNA, the noise-figure cascade and receiver sensitivity]] sets the noise. BER is the fraction of bits decoded wrongly, and the constellation's geometry links it to EVM.

**Where it breaks.** The limit tightens as the constellation densifies: Wi-Fi asks for -5 dB at BPSK, -25 dB at 64-QAM rate 3/4, -32 dB at 256-QAM rate 5/6, -35 dB at 1024-QAM and -38 dB at 4096-QAM. The test set has its own EVM floor, and it adds in quadrature too: 16 dB of headroom costs 0.1 dB, 6 dB costs 1 dB, equal floors cost 3 dB. Pulse the PA enable and you get dynamic EVM, worse than static, because PA transients disturb the preamble and channel estimate. A transmitter can pass on the bench and fail in bursts. BER is what the [[Physical layer]] hands upward; the [[Data link layer]] checks and [[The transport checksum]] catch the residue.

**Nearest thing you already know.** Archery: EVM is how far arrows land from the centre of each ring, BER how many land in the wrong ring. It stops at blame: an archer's scatter is the archer's alone, while a constellation's scatter sums transmitter, channel and receiver, and the measurement must say which.

## Notes

The EVM limits quoted are from IEEE 802.11. The EVM-to-SNR relation in c2 (EVM about 1/sqrt(SNR) for additive noise) is from general knowledge; LitePoint and Wikipedia do not state it, though both describe EVM as capturing noise. The demodulating analyser is a cousin of [[The spectrum analyser: occupied bandwidth, spurs and ACLR]].

## Sources

- [LitePoint: EVM, why it matters and how it is measured](sources/rf-engineering/litepoint-evm.md)
- [Wikipedia bundle: transmitter, link and test (error vector magnitude)](sources/rf-engineering/wikipedia-transmitter-and-link.md)
- [Keysight AN 150: Spectrum Analysis Basics (sensitivity defined by SNR or BER)](sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md)
