---
slug: maximum-power-transfer
name: "Maximum power transfer and the matched termination"
subjects: [rf-engineering]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The transmit and receive chains]]"]
requires: []
causes: []
neighbour: ["[[S-parameters, return loss and VSWR]]", "[[Matching networks: L and pi sections and why they are narrow-band]]"]
same_principle: []
analogy:
  - target: "[[A rope wave hitting a heavier or lighter rope]]"
    breaks_where: "the rope picture shows reflection at a mismatch but not the conjugate part: a reactive source needs the opposite reactance, not merely the same resistance"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem the principle answers: a source with internal impedance can only hand part of its available power to a load, and at radio frequencies a conductor is long compared with the wavelength, so energy that the load does not accept does not just stay in the source but travels back as a reflected wave that distorts the signal, heats the amplifier and, through the standing wave, makes the impedance seen at the source depend on cable length."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the load has to look like the source, or part of the power bounces back'"
  - id: c2
    slot: mechanism
    text: "Explains the condition and why it holds: for a resistive source the delivered power V^2 R_L / (R_S + R_L)^2 peaks when R_L = R_S; with reactance the load must be the complex conjugate of the source, Z_L = Z_S*, so that the reactances cancel and only the resistances divide the voltage; on a transmission line the same statement reads: terminate the line in its characteristic impedance and the reflection coefficient (Z_L - Z_0)/(Z_L + Z_0) is zero."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-matching-and-smith-chart.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Separates maximum power from maximum efficiency: at the matched point exactly half the power is dissipated in the source, so efficiency is 50 percent; a power supply or an audio amplifier wants a source impedance near zero and a load much larger, not a match, and Edison's team reached about 90 percent that way; RF matches to 50 ohm because reflection, not efficiency, is the thing that breaks, and because the amplifier's output impedance is itself a design choice."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-matching-and-smith-chart.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Names where the one principle shows up: the antenna's feedpoint impedance must be matched to the line ([[The antenna as a transducer: radiation resistance, gain and polarisation]]), the match is measured as [[S-parameters, return loss and VSWR]] and built with [[Matching networks: L and pi sections and why they are narrow-band]]; the same rule is the series or parallel termination of a fast digital trace, where an unterminated end reflects the edge and produces ringing, and it is why every block in [[The transmit and receive chains]] is designed to a common 50 ohm."
    axes: {transfer: 1, structure: 1}
    must_not: false
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
  - id: m1
    text: "'matching the load to the source is how you get the most efficient transfer of power'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-matching-and-smith-chart.md
    source_confidence: solid
  - id: m2
    text: "'a load with the same resistance as the source is matched, whatever its reactance'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 900 MHz module reads 1.2 W into a dummy load but only 0.4 W reaches a field antenna, and the figure changes when the technician swaps a 1 m cable for a 1.5 m one. Explain what is physically happening and why the cable length matters."
  - lens: what_if
    text: "If a transmitter's output stage were redesigned to have an output impedance of nearly zero ohms, what would change about how much power the antenna receives and about what happens to any reflected wave?"
  - lens: why_not
    text: "Why do RF designers accept giving up half the available power at a matched interface, when a mains power supply would never be designed that way?"
---

# Maximum power transfer and the matched termination

**In one breath.** A source hands the most power to a load when the load matches it: equal resistance, opposite reactance. In RF the matched load matters for a second reason: anything it does not absorb comes back down the cable as a reflection.

**Why it exists.** Every source has internal impedance, so it can only give part of its available power away. At low frequency the rest just stays in the source. At radio frequencies the conductors are a fraction of a wavelength or longer, and power travels as waves. Power the load refuses travels back as a reflected wave. That wave is wasted power, it heats the amplifier, and the standing wave it sets up makes the impedance the source sees depend on cable length.

**How it works.** This is Jacobi's theorem. With a resistive source, delivered power peaks when load resistance equals source resistance. With reactance in the picture, the load must be the complex conjugate of the source, so the reactances cancel and only the resistances share the voltage. On a transmission line the same idea reads: terminate the line in its characteristic impedance. The reflection coefficient, (Z_L - Z_0)/(Z_L + Z_0), is then zero. You measure how close you got with [[S-parameters, return loss and VSWR]] and build the fix with [[Matching networks: L and pi sections and why they are narrow-band]].

**Where it breaks.** Maximum power is not maximum efficiency. At the matched point half the power burns in the source, so efficiency is 50 percent. A mains supply or audio amplifier wants a near-zero source impedance and a much larger load instead; Edison's engineers reached about 90 percent that way. RF matches to 50 ohm because reflection is what breaks things, and because the amplifier's output impedance is itself a design choice. The same rule shows up as the termination of a fast digital trace, where an unterminated end reflects the edge and rings. It is also why every block in [[The transmit and receive chains]] is designed to a common 50 ohm, and why the antenna feedpoint must be matched ([[The antenna as a transducer: radiation resistance, gain and polarisation]]).

**Nearest thing you already know.** A wave on a rope hitting a heavier or lighter rope reflects at the join. The analogy stops at the conjugate part: the rope shows reflection from a mismatch, but not that a reactive source needs the opposite reactance, not just the same resistance.

## Notes

Keysight AN 1287-1 (figure 7) and the TI antenna guide's matching section both state the theorem.

## Sources

- [Keysight AN 1287-1: Vector network analysis fundamentals](sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md)
- [Wikipedia bundle: matching and the Smith chart](sources/rf-engineering/wikipedia-matching-and-smith-chart.md)
- [TI AN058: Antenna selection guide](sources/rf-engineering/ti-swra161b-antenna-selection-guide.md)
