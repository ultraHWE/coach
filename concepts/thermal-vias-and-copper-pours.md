---
slug: thermal-vias-and-copper-pours
name: "Thermal layout: thermal vias, copper pours and the dissipation path into the board"
subjects: [pcb-layout]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Thermal resistance and junction temperature as the limit]]"]
causes: []
neighbour: ["[[The linear regulator and the LDO: dropout, dissipation and PSRR]]", "[[Copper width, vias and current: IPC-2152 and why the inner layer needs more]]", "[[Power copper: plane islands, via arrays, voltage drop and thermal relief against thermal performance]]", "[[Design for assembly and test: spacing, fiducials, panelisation and test points]]"]
same_principle: ["[[Thermal resistance and junction temperature as the limit]]"]
analogy:
  - target: "[[A stove whose only exit for heat is its feet: the floor under the feet must be stone, not carpet, and the stone must be joined to the rest of the floor]]"
    breaks_where: "a stove's feet are fixed; the designer chooses how many thermal vias to drill and how big, and beyond a handful more vias barely help because the spreading in the plane, not the vias, becomes the bottleneck, while vias that are too big drain the solder that joins the feet to the stone"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: an exposed-pad package (PowerPAD, QFN, DPAK) has a very low thermal resistance from junction to the pad on its underside, so nearly all its heat must leave through the board, and the datasheet's theta-JA is measured on a defined test board with a defined copper area, so 'the user must characterize the thermal performance of the PCB'; without a thermal land, thermal vias and copper area the junction temperature rises until the part derates or fails, which is the limit the thermal-resistance concept describes."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/ti-powerpad-thermal-vias.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the chip's belly is its radiator, and the board under it has to carry the heat away, so you solder it to copper and drill small holes down to a big copper sheet'"
  - id: c2
    slot: mechanism
    text: "Explains the path and its elements: the pad is soldered to a thermal land on the surface, the land is drilled with an array of plated vias that conduct heat down to an internal or bottom plane, and the plane spreads it to the air; TI's data (SLMA002 figures 8 and 9) show thermal resistance falling with via count 'to a point of diminishing returns', with five to nine vias adequate for a small die, a pattern of 0.33 mm (13 mil) vias on about 1 mm pitch giving a barrel copper cross-section of about 1% of the land area, and the vias connecting to the plane with 'a complete connection around the entire circumference of the plated-through hole', never a thermal-relief web, because a spoke in the heat path is a series thermal resistance."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/ti-powerpad-thermal-vias.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the assembly trade and the other limits: a large open via wicks solder away from the pad during reflow, leaving voids that 'severely affect thermal conductivity' and bumps on the far side that misalign the stencil, so vias are kept at 0.3 mm or smaller, or capped with mask on the far side, or filled and plated at extra cost, and the reflowed pad is x-rayed for under 50% voiding; copper pours on the outer layers help most when they are large and connected, but exposing the bottom pour has 'minimal impact'; thin boards or larger vias force the vias outside the pad at a thermal penalty; and the plane that spreads the heat is often the ground plane, so a hot part's heat path is also a return-current path and the two uses must not fight (the pad net must be electrically correct)."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/ti-powerpad-thermal-vias.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it applies [[Thermal resistance and junction temperature as the limit]] on the board side of the junction; the part most often in question is [[The linear regulator and the LDO: dropout, dissipation and PSRR]]; the copper that carries the heat is sized by [[Copper width, vias and current: IPC-2152 and why the inner layer needs more]] and shaped by [[Power copper: plane islands, via arrays, voltage drop and thermal relief against thermal performance]], whose thermal-relief rule is inverted here; and the via size, mask capping and voiding limit are assembly questions of [[Design for assembly and test: spacing, fiducials, panelisation and test points]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/ti-powerpad-thermal-vias.md
    source_confidence: solid
  - id: m1
    text: "'more thermal vias always means a cooler part, so fill the pad with as many as will fit'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/ti-powerpad-thermal-vias.md
    source_confidence: solid
  - id: m2
    text: "'the datasheet theta-JA tells you the junction temperature on your board'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/ti-powerpad-thermal-vias.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A QFN regulator reaches thermal shutdown on the production board at a load the evaluation board handles with margin. The production pad has nine 0.6 mm vias, the CAD tool's default reliefs connect them to the inner ground plane, and x-ray shows the pad 60% void. Explain each contribution to the extra thermal resistance and what the via pattern should have been."
  - lens: what_if
    text: "If a two-layer board had no inner plane to receive the heat, what changes about where the copper has to go, and why does exposing that bottom copper to the air help less than people expect?"
  - lens: why_not
    text: "Why not use large-diameter thermal vias, since a bigger barrel conducts more heat?"
---

# Thermal layout: thermal vias, copper pours and the dissipation path into the board

**In one breath.** An exposed-pad part dumps almost all its heat into the board through the pad underneath. Your job is to give that heat a short, solid path: land, vias, plane, air.

**Why it exists.** Packages like PowerPAD, QFN and DPAK have a very low thermal resistance from the die to the pad on their underside. So the heat goes down into your board. The datasheet's junction-to-air figure was measured on a defined test board, and TI says you must characterise your own. Skip the thermal land, the vias or the copper, and the junction climbs until the part derates or fails, the limit in [[Thermal resistance and junction temperature as the limit]].

**How it works.** The pad is soldered to a thermal land on the surface. The land is drilled with an array of plated vias that carry heat down to an inner or bottom plane. The plane spreads it out to the air. More vias help, up to a point. For a small die, five to nine vias do the job; a typical pattern is about 0.33 mm vias on about a 1 mm pitch. The vias join the plane all the way round. No thermal-relief spokes here, because a spoke in the heat path is a series resistance. That is the opposite of the soldering habit in [[Power copper: plane islands, via arrays, voltage drop and thermal relief against thermal performance]].

**Where it breaks.** Open vias wick solder away from the pad during reflow. That leaves voids that wreck the thermal contact, and bumps on the far side that upset the stencil. So keep vias at 0.3 mm or smaller, cap them with mask on the far side, or pay to fill them. X-ray the pad for under 50% voiding. Large connected copper pours help; exposing the bottom pour barely does. Thin boards or big vias push the vias outside the pad, at a thermal cost. And the spreading plane is usually ground, so the pad net has to be electrically right too.

**Nearest thing you already know.** It is a stove whose only exit for heat is its feet: the floor beneath must be stone, joined to the rest of the floor. It breaks because you choose how many feet to drill, and past a handful more barely help, while holes that are too big drain the solder joining feet to stone.

## Notes

Three TI documents agree on the numbers; the via spacing of 1 mm is SLOA120's, the 13 mil diameter SLMA002's, the 0.254 mm and 13-hole pattern the THS3091 datasheet's. Related: [[The linear regulator and the LDO: dropout, dissipation and PSRR]], [[Copper width, vias and current: IPC-2152 and why the inner layer needs more]], [[Design for assembly and test: spacing, fiducials, panelisation and test points]].

## Sources

- [TI SLMA002H, SLOA120 and THS3091 PowerPAD layout](sources/pcb-layout/ti-powerpad-thermal-vias.md)
- [JLCPCB thermal relief (IPC-7093 via array and voiding)](sources/pcb-layout/jlcpcb-capabilities-stackups-thermal-relief.md)
