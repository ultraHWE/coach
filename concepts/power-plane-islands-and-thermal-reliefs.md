---
slug: power-plane-islands-and-thermal-reliefs
name: "Power copper: plane islands, via arrays, voltage drop and thermal relief against thermal performance"
subjects: [pcb-layout]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Copper width, vias and current: IPC-2152 and why the inner layer needs more]]", "[[The stack-up: layer count, layer order and which plane each signal sees]]"]
causes: []
neighbour: ["[[Decoupling placement and mounting: via-first, short loops and when location matters]]", "[[Thermal layout: thermal vias, copper pours and the dissipation path into the board]]", "[[The linear regulator and the LDO: dropout, dissipation and PSRR]]", "[[Design for assembly and test: spacing, fiducials, panelisation and test points]]"]
same_principle: []
analogy:
  - target: "[[A town's water mains: a wide main to each district (plane island), several parallel pipes where the main changes level (via array), and a deliberately narrow service pipe to each house so the plumber can shut it off and work on it (thermal relief)]]"
    breaks_where: "the narrow service pipe only costs pressure; a thermal relief spoke also costs the heat path out of the part it feeds and adds inductance to a return current, so the same feature that helps the soldering iron hurts the regulator and the high-speed ground"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why power is distributed as copper areas rather than traces: a rail must deliver its current with a voltage drop the load tolerates (an LDO's dropout margin, a processor core's few percent) and must do it at every frequency, so a wide pour or a plane island has the lowest resistance and the lowest inductance, and NXP's rule is 'When possible, use a power plane to distribute power', with a two-layer board falling back to a star or grid from the bulk capacitor's positive terminal; the failure the pattern prevents is a rail that measures correctly at the regulator and sags, rings or heats on the way to the load."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'give each supply its own sheet of copper, bring it down through a cluster of holes, and only pinch it to a thin neck where someone has to solder'"
  - id: c2
    slot: mechanism
    text: "Explains the via array and the island: a via's barrel is a thin tube, so a current transition uses several vias in parallel, their resistances and inductances dividing (TI's rule of a via per 200 mA), placed so the current spreads rather than crowding into the nearest one; a split power plane with islands per rail is acceptable where a split ground plane is not, provided no high-speed signal references the power layer across the gap, because a signal referenced to a power island must return through the decoupling capacitors; and the island's own inductance to its capacitors is why the capacitors sit on the island, not on a trace from it."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-snva021-layout-guidelines.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the thermal-relief trade with numbers: a relief connects a pad to the plane through spokes so that the iron or the reflow profile can bring the joint above the solder's melting point before the plane drains the heat, and so that a small passive's two ends heat equally instead of tombstoning (IPC-2221B's practical floor is a 0.2 mm spoke, four spokes the usual maximum); the cost is a resistance of roughly 1-3 milliohm per four-spoke pad, which at 10 A is about 300 mW of heat in the spokes, and a thermal and electrical bottleneck, so above about 3 A continuous, under exposed pads (IPC-7093 asks for a direct connection with a via array), on regulator tabs, on RF reference pads and on high-speed ground vias the connection is solid and soldering is handled by preheat; in reflow the whole board approaches equilibrium so the relief buys little, which is why the trade falls differently for hand and wave soldering."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/jlcpcb-capabilities-stackups-thermal-relief.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the width and via count are sized by [[Copper width, vias and current: IPC-2152 and why the inner layer needs more]]; whether a rail gets a plane, an island or a pour is decided in [[The stack-up: layer count, layer order and which plane each signal sees]]; the island carries the capacitors of [[Decoupling placement and mounting: via-first, short loops and when location matters]]; the same copper and via arrays are the heat path of [[Thermal layout: thermal vias, copper pours and the dissipation path into the board]] and the dropout budget belongs to [[The linear regulator and the LDO: dropout, dissipation and PSRR]]; and the relief decision is one of the soldering constraints of [[Design for assembly and test: spacing, fiducials, panelisation and test points]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/jlcpcb-capabilities-stackups-thermal-relief.md
    source_confidence: solid
  - id: m1
    text: "'thermal reliefs are harmless; the CAD tool adds them to every plane connection and they can be left as they are'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/ti-powerpad-thermal-vias.md
    source_confidence: solid
  - id: m2
    text: "'splitting the power plane into islands is as harmful as splitting the ground plane'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 5 A buck regulator in a DPAK runs 30 C hotter on the production board than on the evaluation board, and its output rail sags 80 mV at the load. The production layout connected the tab and the output pad to the plane through the CAD tool's default four-spoke reliefs. Explain both symptoms from the copper geometry and say where reliefs should and should not have been used."
  - lens: what_if
    text: "If a designer replaced a 3.3 V plane island with a 2 mm trace of the same copper weight to free routing space, what changes for the rail at DC, at the regulator's switching frequency and at the load's clock harmonics?"
  - lens: why_not
    text: "Why not connect a 0402 capacitor's ground pad solidly to the plane as well, since a solid connection has the lowest inductance?"
---

# Power copper: plane islands, via arrays, voltage drop and thermal relief against thermal performance

**In one breath.** Carry power on wide copper, change layers through several vias at once, and think twice before letting the CAD tool put thermal-relief spokes on a high-current pad.

**Why it exists.** A rail has to reach the load with a voltage drop the load can live with: an LDO's dropout margin, a core supply's few percent. It has to do that at every frequency. The classic failure is a rail that measures fine at the regulator and sags, rings or heats on the way to the chip. Planes, islands and pours have the lowest resistance and the lowest inductance, so that is how power travels. A two-layer board falls back to a star or grid from the bulk capacitor's positive terminal.

**How it works.** A via barrel is a thin copper tube, so one via is a bottleneck. A current transition uses an array of vias in parallel, and their resistance and inductance divide; TI's rule is one via per 200 mA. Place them so the current spreads, not so it crowds into the nearest one. Splitting the power plane into an island per rail is fine, unlike splitting ground. The condition is that no fast signal references the power layer across a gap, since its return would have to detour through capacitors. Put the decoupling capacitors on the island itself, not on a trace hanging off it.

**Where it breaks.** Thermal reliefs connect a pad to the plane through thin spokes. That lets the iron bring the joint to melting before the plane drains the heat, and stops small parts tombstoning. The cost is roughly 1 to 3 milliohm per pad, about 300 mW of heat at 10 A, plus a bottleneck in the heat path. So above about 3 A, under exposed pads, on regulator tabs, on RF reference pads and on fast ground vias, connect solid and rely on preheat. In reflow the whole board heats up together, so reliefs buy less there than for hand or wave soldering.

**Nearest thing you already know.** It is a town's water mains: wide mains to each district, parallel pipes where the main changes level, and a narrow service pipe to each house so the plumber can work on it. The analogy breaks at that service pipe: a relief spoke costs not just pressure but the part's heat path and some return-path inductance.

## Notes

The thermal-relief numbers are a fabricator's restatement of IPC-2221B (0.2 mm spoke floor, four spokes usual maximum) and IPC-7093 (direct connection with a via array under exposed pads); the via-array and exposed-pad rules are confirmed by TI's PowerPAD documents, which forbid reliefs on thermal vias. Related: [[Copper width, vias and current: IPC-2152 and why the inner layer needs more]], [[The stack-up: layer count, layer order and which plane each signal sees]], [[Decoupling placement and mounting: via-first, short loops and when location matters]], [[Thermal layout: thermal vias, copper pours and the dissipation path into the board]], [[The linear regulator and the LDO: dropout, dissipation and PSRR]], [[Design for assembly and test: spacing, fiducials, panelisation and test points]].

## Sources

- [JLCPCB: capabilities, stackups, thermal relief](sources/pcb-layout/jlcpcb-capabilities-stackups-thermal-relief.md)
- [TI AN-1149: layout guidelines for switching power supplies](sources/power-electronics-and-protection/ti-snva021-layout-guidelines.md)
- [TI PowerPAD thermal design (no reliefs on thermal vias)](sources/pcb-layout/ti-powerpad-thermal-vias.md)
- [NXP AN10897 (power distribution)](sources/pcb-layout/nxp-an10897-esd-emc-layout.md)
- [TI SPRAAR7J (do not reference high-speed signals to power planes)](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
