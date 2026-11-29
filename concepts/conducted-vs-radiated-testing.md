---
slug: conducted-vs-radiated-testing
name: "Conducted versus radiated testing and the anechoic chamber"
subjects: [rf-engineering]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The antenna as a transducer: radiation resistance, gain and polarisation]]", "[[The link budget: path loss, EIRP and fade margin]]", "[[The spectrum analyser: occupied bandwidth, spurs and ACLR]]"]
causes: []
neighbour: ["[[PCB and chip antennas and their ground-plane dependence]]", "[[Harmonics and spurious emissions]]", "[[The vector network analyser]]"]
same_principle: ["[[End-to-end versus hop-by-hop functions]]"]
analogy:
  - target: "[[Testing a car engine on a dynamometer versus driving the finished car on the road]]"
    breaks_where: "a road test can be done anywhere; the radio's road is free space, which does not exist in a lab, so the chamber has to manufacture it and even then only beyond the far-field distance"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why two kinds of test exist and what each can and cannot say: a conducted test connects the transmitter's port to the instrument through a cable, so it measures the chain precisely and repeatably but says nothing about the antenna, the enclosure or the board's own radiation; a radiated test measures what actually leaves the product, which is the only thing the user and the regulator experience, but it depends on distance, orientation, polarisation and every reflection in the room, so it needs an environment built to behave like free space."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'through a cable you measure the radio; through the air you measure the product; both are needed because the antenna and the box change everything'"
  - id: c2
    slot: mechanism
    text: "Describes how the chamber manufactures free space and why near-field readings mislead: a shielded room keeps outside signals out and lines its walls with pyramidal absorber about a quarter wavelength tall so reflections are swallowed; the device is rotated on a positioner while a calibrated antenna records the field, giving the pattern, gain, total radiated power and efficiency; the probe must sit beyond the far-field distance 2 D^2 / lambda (D the largest dimension of the radiating structure, including the ground plane), because closer in the field is still partly stored energy, the E and H fields are not in their free-space ratio and fall as 1/r^2 or 1/r^3 rather than 1/r, so a near-field reading does not predict the far-field pattern unless it is mathematically transformed."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/rs-1ma304-antenna-measurement.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the practical boundaries and the rule that forces radiated tests: the far-field distance grows with the square of the device's size, so a large low-frequency product may need an outdoor range or a near-field scan with transformation, while a millimetre-wave module fits a small chamber; regulators specify radiated limits as field strength at a distance with a stated detector (47 CFR 15.209: 500 uV/m at 3 m above 960 MHz, average detector above 1 GHz), and a product with a non-detachable antenna or with harmonics radiating from the board can only be shown compliant radiated, so a conducted pass is necessary but never sufficient."
    axes: {transfer: 1, accuracy: 1}
    must_not: false
    source: sources/rf-engineering/fcc-part-15-247-209.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the radiated figures are the gain and efficiency of [[The antenna as a transducer: radiation resistance, gain and polarisation]] and the EIRP and total radiated power of [[The link budget: path loss, EIRP and fade margin]]; the conducted instruments are [[The spectrum analyser: occupied bandwidth, spurs and ACLR]] and [[The vector network analyser]]; the gap between the two is largest for [[PCB and chip antennas and their ground-plane dependence]]; and the logic that a check at each block's port cannot prove the assembled product, only a measurement of the whole can, is [[End-to-end versus hop-by-hop functions]] in hardware form."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/rs-1ma304-antenna-measurement.md
    source_confidence: solid
  - id: m1
    text: "'a product whose transmitter passes conducted emission limits at the antenna port is compliant'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/fcc-part-15-247-209.md
    source_confidence: solid
  - id: m2
    text: "'measuring the field a few centimetres from a small antenna gives its radiation pattern, just scaled up'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-antenna-fundamentals.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 2.4 GHz product has an antenna on a 120 mm board and is measured in a small chamber with the probe at 60 cm; the pattern looks strangely lumpy and the gain reads 3 dB higher than simulation. Work out whether the measurement is valid and what to change."
  - lens: what_if
    text: "If a product were moved from a detachable external antenna to a PCB antenna inside the housing, which of its tests could still be done conducted, which could not, and why does the regulator care about the difference?"
  - lens: why_not
    text: "Why not characterise an antenna close up, where the signal is strong and the room's reflections are negligible by comparison, instead of in an expensive chamber at a distance?"
---

# Conducted versus radiated testing and the anechoic chamber

**In one breath.** Through a cable you measure the radio; through the air you measure the product. You need both, because the antenna, the board and the box change everything the cable test told you.

**Why it exists.** A conducted test wires the transmitter's port straight into the instrument. It is precise and repeatable, and it says nothing about the antenna, the enclosure or what the board radiates on its own. What the user and the regulator actually experience is what leaves the product. Measuring that means fighting distance, orientation, polarisation and every reflection in the room.

**How it works.** You build fake free space. The chamber is a shielded, Faraday-cage room lined with pyramidal absorber about a quarter wavelength tall, so outside signals stay out and reflections get swallowed. Only the direct wave from the antenna under test should reach the probe. The device turns on a positioner while a calibrated antenna records the field, giving pattern, gain, radiated power and efficiency. The probe sits in the far field, beyond 2 D^2 / lambda, where D is the diameter of the sphere enclosing the radiator, ground plane included. That distance often sets the minimum chamber size. If the room is too small, you measure the near field and transform it mathematically to the far field.

**Where it breaks.** Close in, within about lambda / 2 pi, the field is reactive: energy is stored, not radiated, and E and H are not in their free-space ratio. A reading there is ambiguous and does not scale up into a pattern. The far-field distance grows with the square of size, so big low-frequency products need an outdoor range or a near-field scan. Absorber height ties the chamber's lowest usable frequency to its cost. A connectorised antenna lets you use conducted tests for regulation. But regulators state radiated limits as field strength at a distance with a stated detector, and a PCB antenna or harmonics leaking off the board can only be shown compliant radiated. So a conducted pass is necessary, never sufficient. The same logic as [[End-to-end versus hop-by-hop functions]]: checking each port cannot prove the assembled whole.

**Nearest thing you already know.** Testing an engine on a dynamometer versus driving the finished car on the road. The analogy stops at the road: you can drive anywhere, but the radio's road is free space, which no lab has, so the chamber has to manufacture it, and only beyond the far-field distance.

## Notes

The radiated figures are those of [[The antenna as a transducer: radiation resistance, gain and polarisation]] and [[The link budget: path loss, EIRP and fade margin]]; the conducted instruments are [[The spectrum analyser: occupied bandwidth, spurs and ACLR]] and [[The vector network analyser]]. The radiated limits cited are 47 CFR 15.209. The CTIA OTA test plan (TRP and TIS definitions) and IEEE Std 149 (antenna measurement) were not fetched; TRP appears only through TI's reference to CTIA reports.

## Sources

- [TI AN058: Antenna selection guide (OTA measurements, far-field distance)](sources/rf-engineering/ti-swra161b-antenna-selection-guide.md)
- [Rohde & Schwarz 1MA304: far field versus near field](sources/rf-engineering/rs-1ma304-antenna-measurement.md)
- [Wikipedia bundle: antenna fundamentals (near and far field)](sources/rf-engineering/wikipedia-antenna-fundamentals.md)
- [Wikipedia bundle: transmitter, link and test (anechoic chamber)](sources/rf-engineering/wikipedia-transmitter-and-link.md)
- [47 CFR 15.247 and 15.209](sources/rf-engineering/fcc-part-15-247-209.md)
