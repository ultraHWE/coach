---
slug: pcb-stack-up-selection
name: "The stack-up: layer count, layer order and which plane each signal sees"
subjects: [pcb-layout]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Core, prepreg and the dielectric constant: what the laminate sets and why symmetry matters]]", "[[Characteristic impedance: what the trace geometry and the dielectric set]]", "[[The return path: current returns under the signal at high frequency]]"]
causes: []
neighbour: ["[[The solid ground plane and stitching: giving every return current a path home]]", "[[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]]", "[[HDI and microvias as a black box: when pitch forces sequential lamination]]", "[[The system-on-module and its carrier board]]", "[[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]]"]
same_principle: []
analogy:
  - target: "[[A multi-storey car park where every floor of traffic needs a solid floor directly beneath it: add floors and you must add slabs, not just more traffic levels]]"
    breaks_where: "a car-park slab only has to be under the cars; a reference plane must be electrically continuous under the whole trace, close enough to set the impedance, and the same plane from the driver to the receiver, so two signal floors sharing one slab is a compromise, not a saving"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what the stack-up decides and why it comes before routing: it fixes which plane each signal layer references, how far away that plane is (and so the trace width for a given impedance), how much copper and how many layers the fab must press, and whether power and ground sit close enough to act as a capacitor; NXP's rule 'All high frequency signal traces must be on layers adjacent to a plane' and 'Above 25 MHz, PCBs should have two (or more) ground planes' are stack-up constraints, and a six-layer board with signal / signal / ground / power / signal / signal is rejected because 'it forms large current loops' for the outer signal layers that have no adjacent plane."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'decide how many layers you have and which ones are solid copper before drawing a single trace, because every fast trace needs a solid copper layer right next to it'"
  - id: c2
    slot: mechanism
    text: "Explains the usual four-layer compromise and its weakness: signal / ground / power / signal puts a plane next to each signal layer and keeps rework possible, which NXP prefers to ground / signal / signal / ground, whose outer planes make rework 'very difficult'; the thick core between the two planes (around 1 mm on a 1.6 mm board) gives almost no plane capacitance and, following Hubing's spacing rule, makes capacitor location matter again; and the bottom-layer signals reference the power plane, so their return current must cross to ground through decoupling capacitors, which is why TI tells designers not to reference high-speed signals to power planes."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the six- and eight-layer patterns as resolutions of that compromise: six layers allow signal / ground / signal / power / ground / signal (every signal layer next to a ground, better noise immunity) or signal / ground / signal / signal / power / signal (two buried routing layers, planes further apart, better for routing density); eight layers allow a tightly coupled power-ground pair for plane capacitance plus stripline pairs; the costs are press cycles, thinner dielectrics for the same total thickness, and the need to keep the build symmetric, and JLCPCB's warning is that a badly ordered eight-layer board 'gives the performance of 2 2-layer PCB'."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/jlcpcb-capabilities-stackups-thermal-relief.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the heights and dielectric constants come from [[Core, prepreg and the dielectric constant: what the laminate sets and why symmetry matters]] and set [[Characteristic impedance: what the trace geometry and the dielectric set]]; the reason each signal layer needs an adjacent plane is [[The return path: current returns under the signal at high frequency]]; the plane spacing decides whether decoupling placement matters in [[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]]; a carrier board for [[The system-on-module and its carrier board]] is where the layer-count decision is usually made under cost pressure; and the stack-up table is the first thing [[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]] hands to the fab."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/jlcpcb-capabilities-stackups-thermal-relief.md
    source_confidence: solid
  - id: m1
    text: "'on a four-layer board the two inner planes are far enough apart that it does not matter which one is ground and which is power'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
  - id: m2
    text: "'more layers always means better signal integrity'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/jlcpcb-capabilities-stackups-thermal-relief.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A cost-reduced carrier board moved from six layers to four, keeping the same component placement. The USB 2.0 pairs on the bottom layer now fail eye-diagram compliance while the identical pairs on the top layer pass. Work out what the bottom-layer pairs reference now, where their return current goes, and why the top-layer pairs were spared."
  - lens: what_if
    text: "If the core between the two inner planes of a four-layer board were replaced by a 0.1 mm dielectric with the outer dielectrics thickened to keep the total at 1.6 mm, what changes for the decoupling network and for the outer-layer trace widths?"
  - lens: why_not
    text: "Why not put the two planes on the outer layers of a four-layer board, where they would shield everything and give the inner signal layers a plane on each side?"
---

# The stack-up: layer count, layer order and which plane each signal sees

**In one breath.** The stack-up is the decision of how many layers you have and what goes on each. It sets which plane every signal returns on, and it has to be settled before you route a single trace.

**Why it exists.** A fast signal's return current runs in the nearest plane, as [[The return path: current returns under the signal at high frequency]] explains. If a signal layer has no plane next to it, the return wanders and the loops get big. The distance to that plane also sets how wide a trace must be for a given impedance. And whether power and ground sit close together decides if they act as a capacitor.
**How it works.** Start with the rules: every high-frequency signal layer sits next to a plane, and above about 25 MHz NXP wants two ground planes. The common four-layer board is signal, ground, power, signal. Each signal layer has a plane beside it and rework is still possible. But the core between the two planes is thick, about a millimetre on a standard board. So the planes give almost no capacitance, and decoupling placement matters again. The bottom signals reference the power plane, so their return must hop to ground through capacitors; TI says not to reference fast signals to power. Six layers fix this two ways. Signal, ground, signal, power, ground, signal puts a ground next to every signal layer. Signal, ground, signal, signal, power, signal buys two buried routing layers instead. Eight layers add a tightly coupled power-ground pair plus stripline pairs.

**Where it breaks.** More layers is not automatically better. Each costs press cycles and thinner dielectrics for the same board thickness, and the build must stay symmetric. Put signal layers next to each other with no plane and you build big loops; NXP rejects a six-layer board stacked that way. JLCPCB warns that a badly ordered eight-layer board performs like two two-layer boards. On a four-layer board it does matter which inner plane is ground.

**Nearest thing you already know.** It is a multi-storey car park where every floor of traffic needs a solid slab right under it. It breaks because a slab only has to be under the cars, while a reference plane must be continuous under the whole trace, close enough to set its impedance, and the same plane from driver to receiver.

## Notes

Henry Ott's PCB stack-up tech tips, the intended primary source for the layer-order arguments, returned HTTP 403; NXP AN10897 (recommended and rejected 4- and 6-layer builds) and JLCPCB's stack-up guide carry the same orderings with reasons, and TI SPRAAR7 supplies the power-plane reference rule. Related: [[Core, prepreg and the dielectric constant: what the laminate sets and why symmetry matters]], [[Characteristic impedance: what the trace geometry and the dielectric set]], [[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]], [[The system-on-module and its carrier board]], [[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]].

## Sources

- [NXP AN10897: A guide to designing for ESD and EMC](sources/pcb-layout/nxp-an10897-esd-emc-layout.md)
- [JLCPCB: capabilities, stackups, thermal relief](sources/pcb-layout/jlcpcb-capabilities-stackups-thermal-relief.md)
- [Hubing: Printed Circuit Board Decoupling](sources/pcb-layout/hubing-power-bus-decoupling.md)
- [TI SPRAAR7J High-Speed Interface Layout Guidelines](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
