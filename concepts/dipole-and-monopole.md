---
slug: dipole-and-monopole
name: "The half-wave dipole and the quarter-wave monopole"
subjects: [rf-engineering]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: ["[[The antenna as a transducer: radiation resistance, gain and polarisation]]"]
part_of: []
requires: ["[[The antenna as a transducer: radiation resistance, gain and polarisation]]"]
causes: []
neighbour: ["[[PCB and chip antennas and their ground-plane dependence]]", "[[Matching networks: L and pi sections and why they are narrow-band]]"]
same_principle: []
analogy:
  - target: "[[A tuning fork and its reflection in a mirror]]"
    breaks_where: "a mirror image of a fork does not help it sound; the monopole's image current really does radiate, because the ground plane carries real return current"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why the half-wave length is the natural one: a centre-fed wire resonates when the current can stand as a half sine with nodes at the open ends and a maximum at the feed, so the feedpoint reactance passes through zero and the transmitter sees a nearly pure resistance of about 73 ohm, close enough to common 50 and 75 ohm lines to drive without a transformer; shorter wires look capacitive and longer ones inductive, both needing a matching element."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-antenna-fundamentals.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a wire half a wavelength long rings at that frequency like a string of the right length, and then it is easy to drive'"
  - id: c2
    slot: mechanism
    text: "Derives the monopole from the dipole by image theory: a quarter-wave element over a conducting plane induces a mirror current in the plane in the same direction and phase, so the pair radiates like a dipole into the upper half-space; the feedpoint sees half the dipole's impedance (about 36 ohm) and, because the same field is produced with half the input power, the gain doubles to 5.14 dBi against the dipole's 2.15 dBi; TI's guide summarises it as the ground plane acting as the other quarter-wave element."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the conditions that break the textbook figures: the 73 and 36 ohm values and the resonant length (about 0.95 of a half wave for thin wire, shorter for fat elements) assume free space and, for the monopole, a plane large compared with a quarter wave; a small or oddly shaped ground, nearby metal or a plastic housing detunes the resonance and reshapes the pattern, and a thin element has a narrower bandwidth than a thick one because its reactance swings faster with frequency."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-antenna-fundamentals.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the dipole is the reference for the dBd gain unit and the 2.15 dB offset between ERP and EIRP in [[The link budget: path loss, EIRP and fade margin]]; every compact antenna in [[PCB and chip antennas and their ground-plane dependence]] is a folded or shortened monopole that borrows the board as its ground, which is why ground-plane size decides their performance; and the feedpoint impedance is what [[Matching networks: L and pi sections and why they are narrow-band]] transform to the line."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
  - id: m1
    text: "'a monopole works on its own; the ground plane is only there for mechanical support or shielding'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
  - id: m2
    text: "'a dipole radiates strongest off its ends, along the wire'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 433 MHz whip that worked on the evaluation board is fitted to a product with a 30 mm by 30 mm circuit board, and range drops sharply while the VSWR meter shows a resonance 40 MHz low. Explain what the small board has done to the antenna, in terms of what the whip needs from it."
  - lens: what_if
    text: "If the quarter-wave element over a large ground plane were replaced by a full half-wave dipole held above the same plane, what would change in the feedpoint impedance and in how the plane participates?"
  - lens: why_not
    text: "Why do handheld and board-mounted products almost always use a monopole-derived antenna rather than a proper dipole, when the dipole needs no ground plane at all?"
---

# The half-wave dipole and the quarter-wave monopole

**In one breath.** The dipole is the reference antenna: a centre-fed wire half a wavelength long. The monopole is half of it standing on a ground plane, and almost every small antenna you will meet is a folded-up monopole using the board as its ground.

**Why it exists.** You want a radiator the transmitter can drive without fuss. A centre-fed wire resonates when the current stands as a half sine: maximum at the feed, zero at the open ends. At that length the feedpoint reactance passes through zero and the transmitter sees a nearly pure resistance of about 73 ohm, close enough to 50 or 75 ohm line to drive directly. Shorter looks capacitive, longer looks inductive, and both need a matching element.

**How it works.** At exactly a half wave the impedance is about 73 + j43 ohm; trimming the length to about 0.95 of that cancels the reactance. The dipole's directive gain is 1.64, or 2.15 dBi. Its pattern is a doughnut with nulls along the wire, so you mount it vertical to put energy on the horizon. For the monopole, the conducting plane carries a mirror current in the same direction and phase. Element plus image act as a dipole in the upper half-space. The feedpoint sees half the impedance, about 36 + j21 ohm, and gain doubles to 5.14 dBi because the same field comes from half the power. TI puts it simply: the ground plane is the other quarter wave.

**Where it breaks.** Those numbers assume free space and, for the monopole, a plane large against a quarter wave. Shrink the ground, add nearby metal or a plastic housing, and the resonance detunes and the pattern changes shape. So the monopole's performance depends on the ground size, which is why it decides everything for [[PCB and chip antennas and their ground-plane dependence]]. Thin elements are narrower-band than thick ones because their reactance swings faster with frequency. Whatever impedance you end up with, [[Matching networks: L and pi sections and why they are narrow-band]] has to bring it to the line.

**Nearest thing you already know.** A tuning fork and its reflection in a mirror. The analogy stops there: a mirror image of a fork adds nothing to its sound, but the monopole's image current really radiates, because the ground plane carries real return current.

## Notes

Both are cases of [[The antenna as a transducer: radiation resistance, gain and polarisation]]. TI's AN058 says all small antennas are derivatives of a simple dipole with one element folded into ground (figure 3 shows the vertical mounting). Wikipedia gives 5.14 dBi for the monopole; many texts round to 5.15 dBi; TI writes 0 dBd = 2.14 dBi where others use 2.15. The differences are rounding, not disagreement.

## Sources

- [Wikipedia bundle: antenna fundamentals (dipole antenna, radiation resistance)](sources/rf-engineering/wikipedia-antenna-fundamentals.md)
- [TI AN058: Antenna selection guide](sources/rf-engineering/ti-swra161b-antenna-selection-guide.md)
