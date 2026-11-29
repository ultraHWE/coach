---
slug: vector-network-analyser
name: "The vector network analyser"
subjects: [rf-engineering]
kind: tool
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[S-parameters, return loss and VSWR]]"]
causes: []
neighbour: ["[[The Smith chart]]", "[[Matching networks: L and pi sections and why they are narrow-band]]", "[[The spectrum analyser: occupied bandwidth, spurs and ACLR]]", "[[PCB and chip antennas and their ground-plane dependence]]"]
same_principle: []
analogy:
  - target: "[[Sonar: send a known ping, listen for the echo and the pass-through, and infer the object from both]]"
    breaks_where: "sonar images an unknown object; a VNA assumes a linear device at a known reference plane and gives nonsense for a mixer or a compressed amplifier"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what question the instrument answers and why nothing simpler does: a designer needs to know how much of a wave a block reflects and how much it passes, with phase, across frequency, because that is the information that predicts reflections, mismatch loss and cascaded behaviour; a voltmeter cannot see travelling waves, a scalar power meter gives magnitude without phase and so cannot locate an impedance or correct its own errors, so the instrument must separate incident from reflected waves and compare them as vectors."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it sends a sweep of frequencies into a part and measures how much bounces back and how much comes out the other side, including the timing of each'"
  - id: c2
    slot: mechanism
    text: "Describes what S11 and S21 tell you and how: the analyser drives port 1 with a swept source, directional couplers separate the incident and reflected waves, and receivers measure their ratio as S11 (reflection, displayed as return loss, VSWR or impedance on the Smith chart) and the wave arriving at port 2 as S21 (gain or insertion loss with phase, from which group delay follows); because both magnitude and phase are measured, a calibration with known standards (open, short, load, through) lets the instrument remove its own cables and couplers mathematically and move the reference plane to the device."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States what it assumes and where it misleads: it measures a linear, time-invariant device at the drive level it uses, so a compressing amplifier or a mixer needs other methods; the result is only as good as the calibration and the reference plane, and an antenna's S11 depends on everything within a wavelength of it, so TI warns that the probe cable alone shifts a small antenna's resonance by 5 to 10 MHz and the reflection by 3 to 4 dB, and that a good S11 proves power is accepted, not that it is radiated rather than lost."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/ti-swra117d-2p4ghz-pcb-antenna.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it is the instrument that produces [[S-parameters, return loss and VSWR]] and displays them on [[The Smith chart]]; it is how [[Matching networks: L and pi sections and why they are narrow-band]] are tuned in place and how [[PCB and chip antennas and their ground-plane dependence]] is measured; and it is complementary to [[The spectrum analyser: occupied bandwidth, spurs and ACLR]], which measures an unknown signal's power across frequency rather than a known stimulus's reflection and transmission."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
  - id: m1
    text: "'a VNA measures the power an antenna radiates'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/ti-swra117d-2p4ghz-pcb-antenna.md
    source_confidence: solid
  - id: m2
    text: "'calibration is only needed when the instrument drifts; the cables are part of the measurement anyway'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "An antenna shows 18 dB return loss on the analyser at the bench, but the product's range is poor and a chamber test shows 30 percent efficiency. Explain what the analyser did and did not establish, and what measurement the number you need actually requires."
  - lens: what_if
    text: "If an analyser were used without a calibration, with a 50 cm cable between port and device, what would the displayed S11 look like compared with the true one, and which parts of it could an experienced operator still trust?"
  - lens: why_not
    text: "Why is a scalar measurement of reflected power not enough for the matching work that an analyser is used for?"
---

# The vector network analyser

**In one breath.** A VNA sends a known swept signal into a part and measures what bounces back and what comes through, magnitude and phase. It is the tool you match antennas and filters with.

**Why it exists.** To predict reflections, mismatch loss and how blocks behave in cascade, you need to know what fraction of a wave a block reflects and passes, with phase, across frequency. Low-frequency parameters need total voltage, current and open or short terminations, which are impractical and dangerous at RF. A voltmeter cannot see travelling waves. A scalar power meter gives magnitude without phase, so it cannot locate an impedance or correct its own errors.

**How it works.** The analyser drives port 1 with a swept source. Directional couplers separate the incident and reflected waves, and receivers measure their ratio: that is S11, shown as return loss, VSWR or impedance on [[The Smith chart]]. The wave arriving at port 2 gives S21, gain or insertion loss with phase, and group delay from that. S22 and S12 are the same from the other side ([[S-parameters, return loss and VSWR]]). Because it measures phase, it can do vector error correction. You calibrate with known standards, and the instrument removes its own cables and couplers mathematically and moves the reference plane to the device. Phase matters even when all you want is return loss.

**Where it breaks.** It assumes a linear device at its drive level and a correct reference plane, so a compressing amplifier or a mixer needs other methods. An antenna's S11 depends on everything near it. TI found the measurement coax alone shifts a small antenna's resonance by 5 to 10 MHz and its reflection by 3 to 4 dB, which matters when you tune [[Matching networks: L and pi sections and why they are narrow-band]] in place or measure [[PCB and chip antennas and their ground-plane dependence]]. And a good S11 proves the power was accepted, not that it was radiated. Radiation is the chamber's job.

**Nearest thing you already know.** Sonar: send a known ping, listen for the echo and the pass-through, infer the object. It stops at the object: sonar images unknown things, while a VNA assumes a linear device at a known reference plane and gives nonsense for a mixer or a compressed amplifier.

## Notes

It complements [[The spectrum analyser: occupied bandwidth, spurs and ACLR]], which measures an unknown signal's power rather than a known stimulus's reflection and transmission. Keysight AN 1287-1 defines the method and vector error correction.

## Sources

- [Keysight AN 1287-1: Vector network analysis fundamentals](sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md)
- [TI AN043: Small size 2.4 GHz PCB antenna (reflection measurements)](sources/rf-engineering/ti-swra117d-2p4ghz-pcb-antenna.md)
- [TI AN058: Antenna selection guide (measuring RL, impedance and bandwidth)](sources/rf-engineering/ti-swra161b-antenna-selection-guide.md)
