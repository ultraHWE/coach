---
slug: placement-by-function
name: "Placement before routing: partition by function and keep noisy and sensitive apart"
subjects: [pcb-layout]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The loop-area principle: every current returns]]", "[[The loop-area principle: every current returns]]"]
causes: []
neighbour: ["[[The connector and its cable as the antenna: filter and clamp at the entry point]]", "[[Mixed-signal grounding: one plane, partitioned, with AGND and DGND joined at the converter]]", "[[The buck converter: inductor, switch, duty cycle and conduction modes]]", "[[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]]"]
same_principle: []
analogy:
  - target: "[[Zoning a town: the foundry, the hospital and the harbour each get their own district, and the roads between districts are the only places the traffic mixes]]"
    breaks_where: "a town's districts only need distance; circuit blocks also need their currents to return without crossing each other's ground, so a block placed far away but whose return current flows under the sensitive block is still in the wrong place"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the pattern and why it comes before routing: coupling between circuits falls with distance and rises with shared conductors, so the board is divided into functional groups, NXP's 'analog, digital, power supply, high noise, and IO groups', each placed in its own region with 'Traces of a given group should not cross over to a different group unless it is an interface trace between the groups', and the reference designators carry the group so the layout engineer knows the zoning; placement fixes the loop areas and the lengths before any trace exists, which is why a good placement routes itself and a bad one cannot be rescued by routing."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'decide where each block of the circuit lives before drawing wires; noisy things in one corner, delicate things in another, the connectors on one edge'"
  - id: c2
    slot: mechanism
    text: "Explains the placement rules as consequences of where currents flow: the switching regulator's hot loop (input capacitor, switch, diode, output capacitor) is placed tight with its grounds on one plane because its di/dt loop radiates in proportion to its area; the crystal and clock driver sit against the chip they serve, over solid ground, with 'No traces other than ground ... under crystals', because the clock is the strongest periodic source; high-speed digital buses are grouped 'as far from the I/O connector as possible' and analogue or peripheral circuitry 'as close to the I/O connector as possible'; and NXP's separation rule of thumb between a high-frequency block whose signals stay on the board and the I/O area is 50 mm."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the conflicts placement must resolve: a high-frequency circuit whose signal leaves the board (a PHY, a video encoder) must sit near the I/O despite being noisy, so that its loop to the connector is short (NXP Figure 16 against 17); thermal placement wants hot parts spread and near the edge or the heatsink while electrical placement wants them tight; mechanical constraints (connector positions, mounting holes, the enclosure) are fixed first and the partition must bend to them; and partitioning by function is what makes a single ground plane work for mixed-signal boards, which means the pattern's value is lost if a digital trace is later routed through the analogue region on any layer."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it is the first application of [[The loop-area principle: every current returns]] and [[The loop-area principle: every current returns]] in a layout; the hot loop it places tightly is [[The buck converter: inductor, switch, duty cycle and conduction modes]]; the connector edge it reserves is [[The connector and its cable as the antenna: filter and clamp at the entry point]]; the single-plane mixed-signal method it enables is [[Mixed-signal grounding: one plane, partitioned, with AGND and DGND joined at the converter]]; and the spacing it buys is the first defence against [[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
  - id: m1
    text: "'placement is cosmetic; the autorouter will find a way and the result is electrically the same'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
  - id: m2
    text: "'put every noisy circuit as far from the connectors as possible, including the Ethernet PHY and the video driver'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A board's layout engineer placed the microcontroller and its crystal in the centre, the buck converter next to the ADC front end because the regulator feeds it, and the connectors wherever the enclosure put them. The ADC shows a spur at the switching frequency and the board fails radiated emissions at the crystal's harmonics. Explain which placement decisions caused each symptom and what the zoning should have been."
  - lens: what_if
    text: "If the Gigabit Ethernet PHY, the noisiest high-speed part on a board, were moved to the far corner from its RJ45 jack to keep noise away from the connector, what gets worse and why?"
  - lens: why_not
    text: "Why not fix a poorly partitioned board by routing the sensitive analogue traces on an inner layer, sandwiched between two ground planes, instead of moving the parts?"
---

# Placement before routing: partition by function and keep noisy and sensitive apart

**In one breath.** Group the board into analogue, digital, power, noisy and I/O zones before you route anything. A good placement nearly routes itself; a bad one cannot be rescued by routing.

**Why it exists.** Coupling between circuits falls with distance and rises with shared copper. Placement decides the loop areas and the trace lengths before a single trace exists, per [[The loop-area principle: every current returns]]. NXP's method is groups of analogue, digital, power supply, high noise and I/O, each in its own region. Only interface traces cross between groups, and the reference designators carry the group so the layout engineer can see the zoning.

**How it works.** Place each block around where its currents flow. The switching regulator's hot loop, from [[The buck converter: inductor, switch, duty cycle and conduction modes]], goes tight with its grounds on one plane, because that loop radiates in proportion to its area. The crystal and clock driver sit right against the chip they serve, over solid ground, with no other traces underneath. The clock is the strongest periodic source on the board. High-speed digital buses go as far from the I/O connectors as you can. Analogue and peripheral circuits go near their connectors. NXP's rule of thumb is about 50 mm between a fast block whose signals stay on the board and the I/O area.

**Where it breaks.** Some noisy blocks have to sit by the edge. An Ethernet PHY or a video encoder drives a cable, so it goes near its jack to keep that loop short. Thermal placement wants hot parts spread out and near the edge or heatsink; electrical placement wants them tight. Connectors, mounting holes and the enclosure are fixed first, and the zones bend around them. Partitioning is also what makes a single ground plane work in [[Mixed-signal grounding: one plane, partitioned, with AGND and DGND joined at the converter]]. One digital trace routed through the analogue region on any layer throws that away.

**Nearest thing you already know.** It is zoning a town: the foundry, the hospital and the harbour each get a district, and traffic mixes only on the roads between. It breaks because districts only need distance, while a block placed far away whose return current still flows under the sensitive block is in the wrong place.

## Notes

Henry Ott's "Partitioning and layout of a mixed-signal PCB" (Printed Circuit Design, 2001), the reference text for this pattern, returned HTTP 403; NXP AN10897 restates it with the grouping diagram and the 50 mm rule. Related: [[The connector and its cable as the antenna: filter and clamp at the entry point]], [[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]].

## Sources

- [NXP AN10897: A guide to designing for ESD and EMC](sources/pcb-layout/nxp-an10897-esd-emc-layout.md)
- [TI AN-1149 (hot-loop placement rules)](sources/power-electronics-and-protection/ti-snva021-layout-guidelines.md)
- [TI SLYT499 (partitioning rather than splitting)](sources/pcb-layout/ti-slyt499-mixed-signal-grounding.md)
