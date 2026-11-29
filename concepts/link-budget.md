---
slug: link-budget
name: "The link budget: path loss, EIRP and fade margin"
subjects: [rf-engineering]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The transmit and receive chains]]"]
requires: ["[[The antenna as a transducer: radiation resistance, gain and polarisation]]", "[[The LNA, the noise-figure cascade and receiver sensitivity]]"]
causes: []
neighbour: ["[[Harmonics and spurious emissions]]", "[[Conducted versus radiated testing and the anechoic chamber]]", "[[Physical layer]]"]
same_principle: []
analogy:
  - target: "[[A household budget: income at the transmitter, fixed outgoings on the path, savings as margin]]"
    breaks_where: "a budget's outgoings are known; fading is statistical, so the margin is an insurance premium against a distribution, not a fixed bill"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why a link is planned in decibels end to end: the signal starts at the transmitter's power, is boosted or wasted by antenna gains and cable losses, spreads out over the path, and must arrive above the receiver's sensitivity with something to spare; because the terms multiply over ten or more orders of magnitude, the budget is kept as a sum of dB, P_rx = P_tx + G_tx - L_tx - L_path - L_misc + G_rx - L_rx, and the question it answers is whether the difference between what arrives and what the receiver needs is positive and large enough."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'add up everything that helps the signal and subtract everything that hurts it, in dB, and see whether what is left is enough for the receiver'"
  - id: c2
    slot: mechanism
    text: "Explains free-space loss from its cause rather than as a formula: power spreads over a sphere, so the density falls as 1/d^2, and the receiving antenna collects it with an aperture that scales with gain times lambda^2, so the isotropic-to-isotropic loss is (4 pi d / lambda)^2, or 32.45 + 20 log(f in MHz) + 20 log(d in km) dB; the frequency term is not the air absorbing more, it is a smaller antenna catching less, which is why halving the frequency doubles the range for the same gains and why the formula only holds in the far field, d >> lambda."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the regulatory and statistical terms: regulators cap EIRP, the power an isotropic radiator would need to produce the same field (transmit power minus losses plus dBi gain), or ERP relative to a dipole, 2.15 dB lower, because the field at a distance depends on the product of power and gain; under 47 CFR 15.247 a 2.4 GHz digital transmitter may run 1 W conducted with up to 6 dBi (36 dBm EIRP) and must cut power 1 dB for each 3 dB of extra gain except for fixed point-to-point links; and because real paths fade with multipath, walls (about 6 dB per stud wall at 2.4 GHz), bodies and polarisation mismatch, the budget must leave a fade margin of 10 to 30 dB above sensitivity rather than close to zero."
    axes: {transfer: 1, accuracy: 1}
    must_not: false
    source: sources/rf-engineering/fcc-part-15-247-209.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the gains and apertures come from [[The antenna as a transducer: radiation resistance, gain and polarisation]], the sensitivity floor from [[The LNA, the noise-figure cascade and receiver sensitivity]], and the EIRP ceiling from the same regulation that bounds [[Harmonics and spurious emissions]]; the EIRP and total radiated power are what [[Conducted versus radiated testing and the anechoic chamber]] measures; and the budget is the physical-layer reality beneath the [[Physical layer]] promise of a bit stream with an error rate, which is where that error rate comes from."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
  - id: m1
    text: "'free-space path loss grows with frequency because higher frequencies are absorbed more by the air'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: solid
  - id: m2
    text: "'if the budget shows the received power above the sensitivity figure the link will work'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 2.4 GHz link with 0 dBm output, 2 dBi antennas at both ends and a receiver sensitivity of -95 dBm is specified for 300 m outdoors. Work out whether it has any margin in free space, then say what in a real deployment would eat that margin first."
  - lens: what_if
    text: "If the operating frequency of an otherwise identical link were moved from 915 MHz to 2.4 GHz, what would change in the budget, which term carries the change, and what could be done at the antennas to recover it?"
  - lens: why_not
    text: "Why do regulators limit the radiated power including the antenna gain rather than simply limiting the transmitter's output power?"
---

# The link budget: path loss, EIRP and fade margin

**In one breath.** Add up in dB everything that helps and hurts the signal from transmitter to receiver, and check that what arrives clears the receiver's sensitivity with room to spare. That room is the link margin.

**Why it exists.** The signal's power changes by ten or more orders of magnitude between the PA and the receiver's input. Multiplying that out is unworkable, so you keep it as a sum of dB: transmit power, plus transmit antenna gain, minus cable loss, minus path loss, minus everything else, plus receive gain, minus receive loss. Compare the result with sensitivity from [[The LNA, the noise-figure cascade and receiver sensitivity]]. The difference is the safety margin between what arrives and the minimum the receiver needs.

**How it works.** Free-space loss is geometry. Power spreads over a sphere, so density falls with distance squared. The receiving antenna catches it with an aperture that scales with gain times wavelength squared ([[The antenna as a transducer: radiation resistance, gain and polarisation]]). Between isotropic antennas that gives (4 pi d / lambda)^2, about 32.45 + 20 log f(MHz) + 20 log d(km) dB. The frequency term is not the air absorbing more; it is the antenna catching less. So halving the frequency doubles line-of-sight range for the same gains. The formula holds only in the far field.

**Where it breaks.** Regulators cap the radiated quantity, because the field at a distance depends on power times gain. EIRP is transmit power minus losses plus gain in dBi; ERP is the same against a dipole, always 2.15 dB lower. At 2.4 GHz a digital transmitter may run 1 W conducted with up to 6 dBi, and must drop 1 dB of power for every 3 dB of extra gain, except fixed point-to-point links. The same rules bound [[Harmonics and spurious emissions]], and [[Conducted versus radiated testing and the anechoic chamber]] is where EIRP gets measured. And a positive margin on paper is not a working link. Multipath fading, walls (about 6 dB per stud wall at 2.4 GHz), bodies and polarisation mismatch eat it. You carry a fade margin well above zero.

**Nearest thing you already know.** A household budget: income at the transmitter, fixed outgoings on the path, savings as margin. It stops at fading: bills are known, fading is statistical, so the margin is insurance against a distribution, not a fixed bill.

## Notes

The budget is what sits beneath the [[Physical layer]] promise of a bit stream with an error rate. The power and gain rules are 47 CFR 15.247. ITU-R P.525, the primary source for the free-space formula, rejected the fetch; the formula is taken from the Wikipedia pages and the TI note's Friis section. The 10 to 30 dB fade-margin range in c3 is engineering practice rather than a figure in a fetched source.

## Sources

- [Wikipedia bundle: transmitter, link and test (free-space path loss, link budget)](sources/rf-engineering/wikipedia-transmitter-and-link.md)
- [Wikipedia bundle: antenna fundamentals (effective radiated power)](sources/rf-engineering/wikipedia-antenna-fundamentals.md)
- [47 CFR 15.247 and 15.209](sources/rf-engineering/fcc-part-15-247-209.md)
- [TI AN058: Antenna selection guide (Friis transmission equation)](sources/rf-engineering/ti-swra161b-antenna-selection-guide.md)
