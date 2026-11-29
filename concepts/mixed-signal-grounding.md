---
slug: mixed-signal-grounding
name: "Mixed-signal grounding: one plane, partitioned, with AGND and DGND joined at the converter"
subjects: [pcb-layout]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The solid ground plane and stitching: giving every return current a path home]]", "[[Placement before routing: partition by function and keep noisy and sensitive apart]]"]
causes: []
neighbour: ["[[ADC basics]]", "[[Grounding and shielding]]", "[[Guard rings: diverting leakage from high-impedance nodes]]", "[[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]]"]
same_principle: ["[[The loop-area principle: every current returns]]"]
analogy:
  - target: "[[A library with a reading room and a loading bay under one roof: you do not build a wall through the floor, you put the reading room at one end, the bay at the other, and the only door between them where the books actually pass]]"
    breaks_where: "a wall through a library floor is merely inconvenient; a split in a ground plane under a signal trace turns that trace into a loop antenna and a crosstalk source, so the split is worse than the problem it was meant to solve"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem and the two readings of the pin names: fast digital return currents flowing in a shared ground develop voltage across its inductance (TI's figure, 20 nH and 10 A in 10 ns is 20 V; a sigma-delta converter's digital filter draws real current), and a single-ended analogue input referenced to that ground sees the noise added to its signal; AGND and DGND 'refer to what's going on inside the component and do not necessarily imply what one should do with the grounds externally', and because 'a data converter is analog!' both pins are joined with minimum lead length to the analogue (quiet) ground, since extra impedance in the DGND return couples more digital noise into the analogue section through the stray capacitance inside the package."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/ti-slyt499-mixed-signal-grounding.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the chip's analogue and digital ground pins are named for what is inside the chip; outside, both go to the same quiet copper right at the chip'"
  - id: c2
    slot: mechanism
    text: "Explains why a split plane is the wrong instinct and partitioning the right one: above a few tens of kilohertz the return current follows the trace, spreading only a few trace heights either side, so 'digital ground currents resist flowing through the analog portion of the ground plane' by themselves, and NXP concludes 'it is unnecessary to split the ground to prevent the digital current from doing something that it will not do'; the method is one plane, analogue parts and traces confined to the analogue region on every layer, digital to the digital region, the converter on the boundary, the digital transient currents closed in the small loop between the digital supply pin, its local capacitor and DGND, and an RC or ferrite between the analogue and digital supplies so the only thing crossing the boundary is the converter's data."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States when a split or a star is still used and what it costs: with high internal digital current, where the DC and low-frequency part of the digital return cannot be kept in the capacitor loop, TI's alternative puts DGND on a digital plane and AGND on an analogue plane, which isolates the digital current but applies the inter-plane noise directly across the device's AGND-DGND pins, so the planes are joined at the converter and protected by back-to-back Schottky diodes or a ferrite that keep the difference under 0.3 V, with straps or jumpers to try both; Johnson's single-point version joins the regions directly under the ADC with analogue on one side and digital on the other, and works only when the analogue input is floating, because a chassis-referenced input gives stray current a second way in; a star ground is correct for low-level circuits below about 1 MHz and for earth bonds, and NXP notes it fails under ESD 'due to high ground impedance'."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/ti-slyt499-mixed-signal-grounding.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it is the mixed-signal case of [[The solid ground plane and stitching: giving every return current a path home]] and depends on [[Placement before routing: partition by function and keep noisy and sensitive apart]] having kept the regions apart; it is where [[The loop-area principle: every current returns]] is argued most often; the converter in question is [[ADC basics]]; the ferrite-and-capacitor filter between supplies is the analogue-rail case of [[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]]; the leakage rather than noise problem of the analogue region is [[Guard rings: diverting leakage from high-impedance nodes]]; and the earth-bond star and the chassis question belong to [[Grounding and shielding]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/johnson-bends-and-adc-grounding.md
    source_confidence: solid
  - id: m1
    text: "'connect AGND to the analogue ground plane and DGND to the digital ground plane, as the pin names say'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/ti-slyt499-mixed-signal-grounding.md
    source_confidence: solid
  - id: m2
    text: "'a slot cut through the ground plane between the analogue and digital halves stops digital noise reaching the ADC'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 24-bit ADC board was laid out with the ground plane slotted between an analogue half and a digital half, joined by a 2 mm neck under the converter. The SPI traces from the converter to the microcontroller cross the slot 30 mm from the neck. The noise floor is worse than the evaluation board's and the board radiates at the SPI clock harmonics. Explain what the slot did to the SPI return current and why the evaluation board, with one solid plane, is quieter."
  - lens: what_if
    text: "If a design moved from a SAR ADC with a few microamps of digital current to a sigma-delta part whose digital filter draws 30 mA with low-frequency content, which grounding decisions would you revisit and what new risk does the alternative bring to the converter's own pins?"
  - lens: why_not
    text: "Why not run every ground return from the analogue section back to the regulator on its own trace, star fashion, so nothing shares a path with the digital currents?"
---

# Mixed-signal grounding: one plane, partitioned, with AGND and DGND joined at the converter

**In one breath.** Use one ground plane, keep analogue parts on one side and digital on the other, put the converter on the line between, and tie both its ground pins to the quiet side. Do not cut the plane.

**Why it exists.** Fast digital return currents flowing in a shared ground create voltage across its inductance. TI's number: 20 nH carrying 10 A in 10 ns is 20 V. A single-ended analogue input referenced to that ground sees the noise added to its signal. The instinct is to split the ground, and the pin names AGND and DGND seem to agree. But they describe the inside of the chip, not the board.

**How it works.** Above a few tens of kilohertz a return current follows its own trace, spreading only a few trace heights either side. Digital returns do not wander into the analogue region on their own, so no wall is needed. Instead, partition by placement, which [[Placement before routing: partition by function and keep noisy and sensitive apart]] sets up: analogue parts and traces in the analogue region on every layer, digital in the digital region, the converter on the boundary. A converter is an analogue part, so both AGND and DGND go straight to the quiet ground. Impedance in the DGND path couples digital noise inside the package. The digital transients close in the small loop between the digital supply pin, its capacitor and DGND. A ferrite or RC separates the supplies, so only data crosses.

**Where it breaks.** A slot through the plane makes any crossing trace a loop antenna. When a chip has a lot of internal digital current, TI's fallback is separate planes joined at the converter, with back-to-back Schottky diodes or a ferrite to keep the difference small. That puts plane-to-plane noise across the chip's ground pins; leave jumpers to try both. Johnson's single-point join under the ADC works only when the analogue input floats. A star ground suits low-level circuits below about 1 MHz and earth bonds, and fails under ESD.

**Nearest thing you already know.** A library with a reading room and a loading bay under one roof: reading room at one end, bay at the other, one door where the books pass. It breaks at the wall: a wall through a library floor is only inconvenient, but a split under a signal trace turns the trace into an antenna.

## Notes

ADI MT-031 "Grounding Data Converters and Solving the Mystery of AGND and DGND", the classic text, timed out on every analog.com host, and Ott's partitioning article returned 403; TI SLYT499 cites Ott and restates the same method, NXP AN10897 gives the single-plane argument, and Johnson's column gives the single-point variant. Related: [[The solid ground plane and stitching: giving every return current a path home]], [[The loop-area principle: every current returns]], [[ADC basics]], [[Guard rings: diverting leakage from high-impedance nodes]], [[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]], [[Grounding and shielding]].

## Sources

- [TI SLYT499: Grounding in mixed-signal systems demystified](sources/pcb-layout/ti-slyt499-mixed-signal-grounding.md)
- [NXP AN10897: A guide to designing for ESD and EMC](sources/pcb-layout/nxp-an10897-esd-emc-layout.md)
- [Howard Johnson: ADC Grounding](sources/pcb-layout/johnson-bends-and-adc-grounding.md)
