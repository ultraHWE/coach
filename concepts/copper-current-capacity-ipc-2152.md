---
slug: copper-current-capacity-ipc-2152
name: "Copper width, vias and current: IPC-2152 and why the inner layer needs more"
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
neighbour: ["[[Power copper: plane islands, via arrays, voltage drop and thermal relief against thermal performance]]", "[[Thermal layout: thermal vias, copper pours and the dissipation path into the board]]", "[[Where the lost power goes: energy conservation in power conversion]]", "[[Power over Ethernet]]"]
same_principle: ["[[Thermal resistance and junction temperature as the limit]]"]
analogy:
  - target: "[[A road that is rated not by how many cars fit on it but by how hot the tarmac gets: a wide road sheds heat to the air, a tunnel of the same width does not]]"
    breaks_where: "a road's limit is set by the vehicles; a trace's limit is a temperature rise that depends on everything around it, so the same trace carries more current next to a copper plane and less in a vacuum, and the standard's charts are a starting point, not a rating stamped on the copper"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what is being limited and why it is a temperature, not a current: copper has resistance, I^2 R heats the trace, and the trace is rated by the temperature rise it may reach (a 10 C rise above the local board temperature is the usual allowance) because the laminate's glass-transition temperature, the solder joints and the neighbouring parts are what fail, not the copper; the old IPC-2221 formula I = k x deltaT^0.44 x A^0.725 (k = 0.048 external, 0.024 internal, A in square mils) gives about 12 mil of 1 oz copper for 1 A at 10 C on an outer layer and about 31 mil on an inner layer."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/sierra-ipc-2152-trace-current.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a trace is a heater; the question is how wide it must be so that it does not get more than about ten degrees warmer than the board around it'"
  - id: c2
    slot: mechanism
    text: "Explains why inner and outer traces differ and why IPC-2152 replaced the formula: an outer trace sheds heat by convection and radiation to the air as well as by conduction into the laminate, an inner trace only by conduction, so the 2221 formula halved the inner-layer constant; IPC-2152's measured charts, with correction factors for copper weight, board thickness, material, nearby planes and air against vacuum, found that laminate and adjacent copper spread heat far better than the old test boards (a lone trace on a thick board) suggested, so Altium's reading of the 2221 appendix is that 'The IPC results greatly overestimate the expected temperature rise for all current values', and Sierra's is that with 2152 internal traces 'can carry higher currents, which are close to external traces'; the physical lesson is that the trace's thermal environment, not its cross-section alone, sets its rating."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/altium-fab-classes-current-and-stackup.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the limits of the charts and the via problem: the charts assume still air at standard conditions and no neighbouring heat sources, so a trace beside a hot regulator starts from a higher local temperature; thin boards (about 30 mil or less) are derated more; adjacent parallel traces can be treated as one wide trace and planes raise the capacity; and neither standard rates vias, whose plated barrel is a thin copper tube (1 oz surface plating is about 25-35 um in the barrel) so several vias in parallel are used for a power transition, with the trace width rule used to size the total barrel area, while Sierra notes a via runs cooler than a trace of the same cross-section because the surrounding copper 'can act as a small heat sink'; TI's switching-supply guide gives the working rules of 15 mil per ampere and a via per 200 mA."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-snva021-layout-guidelines.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the limit is the same thermal-resistance idea as [[Thermal resistance and junction temperature as the limit]], applied to copper rather than a die; the heat is the I^2 R term of [[Where the lost power goes: energy conservation in power conversion]]; the plane islands, via arrays and reliefs that carry the current are [[Power copper: plane islands, via arrays, voltage drop and thermal relief against thermal performance]]; the same copper doubles as the heat path in [[Thermal layout: thermal vias, copper pours and the dissipation path into the board]]; and a connector carrying [[Power over Ethernet]] current must be sized by the same charts."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/sierra-ipc-2152-trace-current.md
    source_confidence: solid
  - id: m1
    text: "'a 1 oz trace carries 1 A per 10 mil of width, full stop'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/sierra-ipc-2152-trace-current.md
    source_confidence: solid
  - id: m2
    text: "'a via carries the same current as the trace it joins, because it is the same copper weight'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/sierra-ipc-2152-trace-current.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 3 A rail is routed as a 1.5 mm trace on the top layer, which the calculator approved, then drops through a single 0.3 mm via to an inner-layer trace of the same width beside a regulator that runs at 90 C. Thermal imaging shows two hot spots. Work out where they are and why the calculator did not see either."
  - lens: what_if
    text: "If the same 1 A trace were moved from the outer layer to an inner layer sandwiched between two ground planes, how does its allowable width change under the old formula and under the measured data, and what physical difference explains the disagreement?"
  - lens: why_not
    text: "Why not size every power trace by its resistance and voltage drop alone, since that is what the load actually cares about?"
---

# Copper width, vias and current: IPC-2152 and why the inner layer needs more

**In one breath.** A trace is a heater. You size it so it stays about 10 degrees warmer than the board around it, and how hot it gets depends as much on what surrounds it as on how wide it is.

**Why it exists.** Copper has resistance, so current heats the trace by I squared R, the same loss as in [[Where the lost power goes: energy conservation in power conversion]]. The copper survives the heat; the laminate, the solder joints and the parts next door fail first. So the rating is a temperature rise, not a current, which makes it the same idea as [[Thermal resistance and junction temperature as the limit]] applied to copper instead of a die.

**How it works.** An outer trace loses heat three ways: into the air, by radiation, and down into the laminate. An inner trace can only conduct into the laminate, so the old formula halved the inner-layer constant. For 1 A at a 10 degree rise in 1 oz copper, that gives about 12 mil outside and about 31 mil inside. The newer measured charts disagree. The old test boards held one lone trace on a thick board. Real boards have laminate and nearby copper planes that spread heat well. With those included, the old formula overestimates the rise, and inner traces can carry nearly what outer ones do. The charts add corrections for copper weight, board thickness, material, nearby planes and air against vacuum.

**Where it breaks.** The charts assume still air and no hot neighbour, so a trace beside a regulator starts from a higher temperature. Thin boards get derated more. Parallel traces act like one wide trace, and planes raise capacity. Vias are rated by neither standard. A via barrel is a thin copper tube, so a power transition uses several in parallel, sized by total barrel area. TI's working rules are 15 mil per ampere and one via per 200 mA. [[Power over Ethernet]] connectors are sized the same way.

**Nearest thing you already know.** It is like rating a road by how hot the tarmac gets: an open road sheds heat, a tunnel of the same width does not. Where it stops: a road's limit comes from its traffic, while a trace's limit moves with everything near it, so the chart is a starting point, not a stamp on the copper.

## Notes

The old formula is IPC-2221's I = k x deltaT^0.44 x A^0.725 (k = 0.048 external, 0.024 internal, A in square mils); the measured charts are IPC-2152. IPC-2152 itself is paid; the formula and its constants come from two secondary restatements that agree, and the 1 A widths are computed from the formula here. The barrel-plating thickness is a general figure, not from these sources. Placement of the copper that carries the current is [[Power copper: plane islands, via arrays, voltage drop and thermal relief against thermal performance]]; the same copper as heat path is [[Thermal layout: thermal vias, copper pours and the dissipation path into the board]].

## Sources

- [Sierra Circuits: IPC-2152 trace sizing](sources/pcb-layout/sierra-ipc-2152-trace-current.md)
- [Altium: IPC-2221 calculator and its caveats](sources/pcb-layout/altium-fab-classes-current-and-stackup.md)
- [TI AN-1149: layout guidelines for switching power supplies](sources/power-electronics-and-protection/ti-snva021-layout-guidelines.md)
