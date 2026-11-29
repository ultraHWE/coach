---
slug: loop-area-principle
name: "The loop-area principle: every current returns"
subjects: [power-electronics-and-protection, pcb-layout]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Physical layer]]"]
causes: []
neighbour: ["[[Grounding and shielding]]", "[[Common-mode and differential-mode noise and the input filter]]", "[[ESD immunity per IEC 61000-4-2: contact and air discharge]]", "[[The buck converter: inductor, switch, duty cycle and conduction modes]]", "[[PCB and chip antennas and their ground-plane dependence]]"]
same_principle: ["[[Differential signalling and common-mode rejection]]"]
analogy:
  - target: "[[A garden hose: water that goes out must come back, and a hose laid in a wide circle is a bigger obstacle than one doubled back on itself]]"
    breaks_where: "a hose does not care how far apart its two runs lie; a current loop's inductance, its emitted field and its pickup all grow with the area between the outgoing and return paths, and at high frequency the return current chooses the path of least inductance, directly under the trace, not the shortest wire"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the principle and why it is a principle: every current flows in a closed loop, the loop encloses magnetic flux, and both the loop's inductance and the field it radiates or receives scale with the enclosed area, so a loop is a magnetic-dipole antenna in both directions; the ESD layout guide gives the number that makes it concrete, an 8 kV strike's 30 A in 0.8 ns is di/dt = 4 x 10^10 A/s, 'so even with 0.25 nH of inductance an additional 10 V is presented to the system', and a few millimetres of loop is nanohenries."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'current has to come back somehow; the bigger the gap between the way out and the way back, the more it acts like an aerial'"
  - id: c2
    slot: mechanism
    text: "Explains where the return current actually goes and what breaks it: above a few tens of kilohertz the return follows the path of least impedance, which is least inductance, which is the smallest loop, so it runs in the plane directly under or beside the signal; a slot, split or missing plane forces a detour and enlarges the loop; in a switching supply the hot loop (input capacitor, switch, diode, output capacitor) carries the discontinuous current, so 'the inductor, output capacitors, and output diode should be as close to each other possible', their grounds 'connected close together directly to a ground plane', and the two half-cycle loops arranged to 'curl in the same direction' so the field does not reverse between them (TI AN-1149)."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-snva021-layout-guidelines.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Says what the principle does not fix: it governs magnetic (current-driven) coupling, whereas a fast-swinging switch node couples by its capacitance to everything near it (dV/dt x C), so the node area matters as well as the loop area; and it does nothing for conducted differential-mode emissions, which depend on the pulsating current and the input capacitor's impedance, 'PCB layout itself is not going to help reduce conducted EMI' (TI AN-2162); the loop rule is therefore the lever for radiated emissions, for ringing and for susceptibility, not for the LISN measurement."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-snva489-conducted-emi.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Lists the working rules it produces, each as a consequence: power traces short, direct and thick (15 mil per ampere), a via per 200 mA across layers, the feedback trace away from the inductor on the far side of a plane, closed-core inductors because open cores are the loop's own field spilling out, a ground plane on both sides to absorb it, a TVS beside the connector with the protected IC far away so that the path to the TVS has less inductance than the path to the IC, no stubs and no vias between connector and TVS, and the TVS-to-ground path shortest of all."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-snva021-layout-guidelines.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the principle: it is a [[Physical layer]] fact about how a signal's current returns on a medium; it is the same idea that makes a twisted pair work in [[Differential signalling and common-mode rejection]], where equal and opposite currents in adjacent wires cancel each other's field, and the return-path rule of high-speed design; [[Grounding and shielding]] and [[Common-mode and differential-mode noise and the input filter]] build on it; the discharge path in [[ESD immunity per IEC 61000-4-2: contact and air discharge]] is its most violent instance; and [[PCB and chip antennas and their ground-plane dependence]] shows the same dependence on the ground plane from the antenna's side."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/embedded-interfaces/ti-snla187-lvds-owners-manual.md
    source_confidence: solid
  - id: m1
    text: "'the return current takes the shortest path back to the source'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-snva021-layout-guidelines.md
    source_confidence: solid
  - id: m2
    text: "'a thicker ground wire fixes a ground-noise problem at high frequency'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A board fails radiated emissions between 150 and 300 MHz; the only change from a passing prototype is a mounting slot cut through the ground plane under the buck converter's hot loop. Explain why a slot, not a component, is the cause and what it did to the current."
  - lens: what_if
    text: "If a connector's ESD diode were moved 30 mm inboard to make room, with the same part and the same number of ground vias, what changes in the voltage the protected IC sees during an 8 kV strike?"
  - lens: why_not
    text: "Why not route every return current through one heavy star point, which keeps the grounds cleanly separated?"
---

# The loop-area principle: every current returns

**In one breath.** Every current goes out and comes back, and the area between the two paths is an antenna. Shrink that loop and you cut inductance, radiation and pickup at once.

**Why it exists.** People draw a signal trace and forget the return. But the current always closes a loop, the loop encloses magnetic flux, and inductance, emitted field and received field all grow with the enclosed area. A loop is a magnetic antenna both ways. The numbers get ugly fast. During an 8 kV ESD strike the current rises about 30 A in 0.8 ns, so even a quarter nanohenry, a few millimetres of loop, adds 10 V. A slot cut through the ground plane under a buck can be enough to fail radiated emissions.

**How it works.** Above a few tens of kilohertz the return current takes the path of least inductance, which means the smallest loop: in the plane right under the trace. A slot, split or missing plane forces it to detour and the loop grows. In a switching supply the hot loop is input capacitor, switch, diode and output capacitor, which carries the chopped current of [[The buck converter: inductor, switch, duty cycle and conduction modes]]. So you keep those parts tight, tie their grounds straight to one plane, and arrange the two half-cycle loops to curl the same way. Keep the feedback trace away from the inductor and use closed-core inductors. At a connector, put the ESD diode right there with the protected IC far behind, so the path to the clamp has less inductance than the path to the IC; this is the core of [[ESD immunity per IEC 61000-4-2: contact and air discharge]].

**Where it breaks.** It covers magnetic, current-driven coupling. A fast-swinging switch node also couples through its capacitance, so node area matters too. And layout does nothing for conducted differential-mode noise, which depends on current and input-capacitor impedance; that is the filter's job in [[Common-mode and differential-mode noise and the input filter]]. A thicker ground wire does not help at high frequency either: inductance follows loop area. The rule is your lever for radiated emissions, ringing and susceptibility, which is why [[Grounding and shielding]] builds on it.

**Nearest thing you already know.** It is a garden hose: what goes out must come back. The analogy breaks because a hose does not care how far apart its runs are, while a current loop's inductance and radiation grow with the area between them, and the return picks the path of least inductance, not the shortest wire.

## Notes

Shared principle. Henry Ott's grounding tech-tip and the Analog Devices "Staying Well Grounded" article could not be fetched; the TI layout and ESD notes carry the rules (TI AN-1149 for layout, TI AN-2162 for the conducted-noise limit). A high-speed-design subject, if added, should link here rather than duplicate the return-path idea. It is the same physics as the twisted pair in [[Differential signalling and common-mode rejection]], a [[Physical layer]] fact, and the antenna side is [[PCB and chip antennas and their ground-plane dependence]].

## Sources

- [TI AN-1149: layout guidelines for switching power supplies](sources/power-electronics-and-protection/ti-snva021-layout-guidelines.md)
- [TI system-level ESD guide and ESD layout guide](sources/power-electronics-and-protection/ti-esd-protection-guides.md)
- [TI AN-2162: conducted EMI from DC-DC converters](sources/power-electronics-and-protection/ti-snva489-conducted-emi.md)
- [TI SNLA187: LVDS owner's manual (field cancellation in a pair)](sources/embedded-interfaces/ti-snla187-lvds-owners-manual.md)
