---
slug: field-containment-principle
name: "Keep the energy where it belongs: fields, currents and the return conductor"
subjects: [pcb-layout]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Physical layer]]"]
causes: []
neighbour: ["[[The loop-area principle: every current returns]]", "[[The return path: current returns under the signal at high frequency]]", "[[Grounding and shielding]]", "[[PCB and chip antennas and their ground-plane dependence]]", "[[Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes]]"]
same_principle: ["[[The loop-area principle: every current returns]]", "[[Differential signalling and common-mode rejection]]"]
analogy:
  - target: "[[Plumbing with the return pipe strapped to the supply pipe: nothing spills as long as the two run together, and every place they part is a place the system leaks]]"
    breaks_where: "water stays in a pipe by itself; electromagnetic energy stays near the conductors only because the return current cancels the signal's field, so a gap between them does not just lose a little, it turns the gap into an antenna in both directions"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the principle in its own words: the energy of a signal travels in the field between the signal conductor and its return, not inside the copper, so layout is the art of keeping that field in a small, controlled space; NXP's note names the three ways it escapes, the dipole formed by a cable, the loop formed by a trace and a distant return, and the slot formed by a split plane, and gives the scale that makes a structure efficient at radiating or receiving, a quarter wavelength or, during an ESD edge equivalent to 300 MHz, a lambda/20 trace of 5 cm."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'signals live in the gap between the wire and its return; keep the gap small and nothing leaks out or in'"
  - id: c2
    slot: mechanism
    text: "Explains why cancellation is the mechanism: equal and opposite currents close together produce fields that cancel at a distance, which is why a plane under a trace, a twisted pair and a differential pair all work the same way; TI's mixed-signal article turns it into the two EMC principles, 'Currents should be returned to their sources locally and as compactly as possible. If not, a loop antenna should be created' and 'A system should have only one reference plane, as two references create a dipole antenna', and the return-current density formula i(D) proportional to 1 / (1 + (D/h)^2) shows the return hugging the trace within a few trace heights."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/ti-slyt499-mixed-signal-grounding.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States where the principle is frequency-dependent and where it conflicts with other goals: below a few tens of kilohertz current takes the resistive path, so DC and audio return currents spread across the plane and the principle says nothing about them; it governs magnetic (current-driven) coupling and radiation, whereas a fast-swinging node couples capacitively by its area, and it gives no help with conducted differential-mode noise, which is a matter of current and filter impedance; and the same low-impedance planes that contain fields also let an IC draw faster current edges, which Hubing lists as a disadvantage of power planes, so containment is traded against the energy the planes make available."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/hubing-power-bus-decoupling.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects the principle across the graph: it is the layout form of [[The loop-area principle: every current returns]] and of [[Differential signalling and common-mode rejection]]; [[The return path: current returns under the signal at high frequency]] is its high-speed statement; [[Grounding and shielding]] applies it at the enclosure; [[PCB and chip antennas and their ground-plane dependence]] is the deliberate violation, an antenna is a structure built to let the field escape; and the layout concepts of this subject, the stack-up, the solid ground plane, placement by function and the I/O entry point, are all ways of obeying it."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
  - id: m1
    text: "'the signal energy travels inside the copper trace, so the return conductor only matters for DC continuity'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/ti-slyt499-mixed-signal-grounding.md
    source_confidence: solid
  - id: m2
    text: "'a second reference plane with its own ground name gives the sensitive circuit a cleaner reference'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/ti-slyt499-mixed-signal-grounding.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A two-layer board passes its radiated emissions test on the bench but fails by 12 dB once a 1.5 m sensor cable is plugged into its connector; nothing on the board changed. Explain, in terms of where the signal's energy is and what structure it found, why the cable made the difference."
  - lens: what_if
    text: "If every trace on a board had its return conductor routed within one trace width of it on the adjacent layer, which of the board's EMC and signal problems would shrink and which would stay exactly as they were?"
  - lens: why_not
    text: "Why does a wide, low-resistance copper strap from the analogue section back to the supply not keep the analogue signals clean, when it is obviously the lowest-resistance return available?"
---

# Keep the energy where it belongs: fields, currents and the return conductor

The energy of a signal travels in the field between the signal conductor and its return, not inside the copper. Layout is the art of keeping that field in a small, controlled space: when the return runs close to the signal the two fields cancel at a distance, which is why a plane under a trace, a twisted pair and a differential pair all work. NXP's ESD and EMC note names the three ways the field escapes, the dipole formed by a cable, the loop formed by a trace with a distant return, and the slot formed by a split plane, and gives the scale that makes a structure efficient: a quarter wavelength, or a lambda/20 trace of 5 cm at the 300 MHz equivalent of an ESD edge. TI's mixed-signal article states the two principles that follow: return every current locally and compactly, and keep one reference plane, because two references make a dipole. The principle is frequency-dependent (low-frequency currents spread resistively), governs magnetic rather than capacitive coupling, and is traded against the faster edges that low-impedance planes make possible.

## Notes

Shared principle for this subject. Hubing's "PCB EMC Design Guidelines: A Brief Annotated List" (IEEE EMC Symposium 2003), the intended primary statement, sits behind a bot wall on the Scholars' Mine repository; NXP AN10897 and TI SLYT499 carry the same content with numbers.

## Sources

- [NXP AN10897: A guide to designing for ESD and EMC](sources/pcb-layout/nxp-an10897-esd-emc-layout.md)
- [TI SLYT499: Grounding in mixed-signal systems demystified](sources/pcb-layout/ti-slyt499-mixed-signal-grounding.md)
- [Hubing: Printed Circuit Board Decoupling](sources/pcb-layout/hubing-power-bus-decoupling.md)
