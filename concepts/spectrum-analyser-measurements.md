---
slug: spectrum-analyser-measurements
name: "The spectrum analyser: occupied bandwidth, spurs and ACLR"
subjects: [rf-engineering]
kind: tool
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Mixers and frequency conversion]]", "[[Harmonics and spurious emissions]]"]
causes: []
neighbour: ["[[The vector network analyser]]", "[[EVM and BER as quality measures]]", "[[Image rejection and selectivity]]"]
same_principle: []
analogy:
  - target: "[[A radio receiver whose dial is turned by a motor while a pen records how loud each station is]]"
    breaks_where: "a receiver is meant to be deaf to everything but its channel; an analyser must be honest about its own hearing, its noise floor and its own distortion, before it can speak about the signal"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why the measurement is made in frequency rather than time and what it is for: an oscilloscope shows the waveform, but how much energy sits at each frequency is what decides whether a transmitter stays in its channel, leaks into the neighbour's or emits harmonics, and those are the properties the regulations and the standards specify, so the instrument is a frequency-selective, peak-responding voltmeter calibrated in power that sweeps across the band and reports the level at each frequency."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it draws a picture of how loud the signal is at every frequency, so you can see the bits that are where they should not be'"
  - id: c2
    slot: mechanism
    text: "Describes the three named measurements and what each exposes: occupied bandwidth integrates the spectrum to find the span holding 99 percent of the power (or the 6 dB bandwidth that 15.247 requires to be at least 500 kHz), which checks the modulation against the channel; spurious search sweeps far from the carrier for harmonics and mixer products against a mask such as 20 dB below the in-band peak or the absolute 15.209 table; adjacent channel leakage ratio integrates the power in the assigned channel and in the neighbour with the standard's filter and reports the ratio, exposing the power amplifier's spectral regrowth, with 3GPP requiring on the order of 30 to 33 dB from a handset and 45 dB from a base station."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/3gpp-tr36942-aclr.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "States what the instrument itself contributes and the settings that decide it: it is a superheterodyne, so it has an image response, an LO feedthrough at zero hertz and its own mixer distortion that rises 2 dB per dB for second order and 3 dB per dB for third order as the level at its mixer rises, so an ACLR or harmonic reading can be the analyser's own; its noise floor moves 10 dB for every tenfold change of resolution bandwidth, so a narrow bandwidth buys sensitivity at the cost of sweep time, and a modulated signal must be measured in a bandwidth and with a detector that the standard specifies or the number means nothing."
    axes: {transfer: 1, accuracy: 1}
    must_not: false
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: its front end is the same [[Mixers and frequency conversion]] and faces the same [[Image rejection and selectivity]] problem as a receiver; it is the instrument for [[Harmonics and spurious emissions]] and for the regrowth caused by [[The power amplifier: linearity against efficiency]]; it complements [[The vector network analyser]], which measures a known stimulus's reflection and transmission; and it feeds the demodulating measurement of [[EVM and BER as quality measures]], where a signal analyser recovers the constellation rather than only the power."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
  - id: m1
    text: "'the analyser's displayed noise floor is the receiver sensitivity of the device under test'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
  - id: m2
    text: "'whatever spurs the analyser shows must be coming from the device'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A transmitter's third-harmonic reading drops by 9 dB when a 3 dB pad is placed between the device and the analyser, while the carrier reading drops by 3 dB. Explain what that pair of numbers tells you about where the harmonic was generated."
  - lens: what_if
    text: "If the resolution bandwidth were reduced from 100 kHz to 1 kHz while hunting a spur near the noise floor, what would change on the screen, what would it cost, and what would happen to the reading of a wideband modulated signal measured the same way?"
  - lens: why_not
    text: "Why does a wideband modulated signal's adjacent-channel leakage not get measured with a narrow filter and a peak detector, which would be the obvious way to find a small signal next to a large one?"
---

# The spectrum analyser: occupied bandwidth, spurs and ACLR

**In one breath.** A spectrum analyser shows how much power sits at each frequency, which is what decides whether a transmitter stays in its lane. It is a swept receiver, so it has a receiver's flaws, and you have to know which readings are its own.

**Why it exists.** A scope shows the waveform, but regulators and standards ask frequency questions. Is the signal inside its channel? How much spills into the neighbour's? Are there harmonics and spurs out of band? Is the modulation distorted? The analyser answers those: a frequency-selective, peak-responding voltmeter calibrated in power.

**How it works.** Inside it is a superheterodyne: attenuator, low-pass filter or preselector, mixer, swept LO, IF filter, detector. It puts its first IF above the tuning range (3.9 GHz for a 3 GHz analyser) so there is no hole in coverage. Occupied bandwidth checks the modulation against the channel. Spurious searches sweep far from the carrier for [[Harmonics and spurious emissions]]. Adjacent channel leakage integrates the power in your channel and in the neighbour's over a bandwidth the standard defines, because modulated signals and their distortion are noise-like. ACLR is the ratio of the two. It exposes the regrowth from [[The power amplifier: linearity against efficiency]]; 3GPP's co-existence studies use about 33 dB for a handset and 45 dB for a base station.

**Where it breaks.** The analyser has its own mixer from [[Mixers and frequency conversion]], so it has its own distortion. Second-order products move 2 dB and third-order 3 dB per dB at its mixer. Add attenuation and see whether a product drops faster than the carrier: if so, the analyser made it. Finite LO-to-IF isolation gives an LO feedthrough at zero hertz, and it shares the image problem of [[Image rejection and selectivity]]. Its noise floor moves 10 dB for every tenfold change in resolution bandwidth, so sensitivity costs sweep time. That floor is not the receiver sensitivity of the device, which is defined by SNR or BER. For ACLR, the analyser's own figure must beat the device's.

**Nearest thing you already know.** A radio whose dial is turned by a motor while a pen records how loud each station is. It stops at honesty: a radio is meant to hear one channel, while an analyser must account for its own noise and distortion before it can say anything about the signal.

## Notes

It complements [[The vector network analyser]], which measures a known stimulus, and feeds the demodulating measurement of [[EVM and BER as quality measures]]. ACLR is defined in 3GPP TR 36.942. The FCC 6 dB bandwidth rule (at least 500 kHz) and spurious limits are 47 CFR 15.247 and 15.209. c2 is marked `thin` on the numbers: the normative UE ACLR of 30 dB (TS 36.101) is from memory; the fetched TR 36.942 gives 33 dB and 45 dB in its study clauses. The 99 percent occupied-bandwidth convention is engineering practice (ITU-R SM.328) rather than a figure in a fetched source.

## Sources

- [Keysight AN 150: Spectrum Analysis Basics](sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md)
- [3GPP TR 36.942 clause 8.1: BS and UE ACLR](sources/rf-engineering/3gpp-tr36942-aclr.md)
- [47 CFR 15.247 and 15.209 (6 dB bandwidth, emission limits)](sources/rf-engineering/fcc-part-15-247-209.md)
