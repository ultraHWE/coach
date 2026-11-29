---
slug: emc-driven-layout-edges-and-20h
name: "EMC-driven layout: loop area, board edges and the 20-H rule"
subjects: [pcb-layout]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: conflicting
is_a: []
part_of: []
requires: ["[[The loop-area principle: every current returns]]", "[[The loop-area principle: every current returns]]", "[[Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes]]"]
causes: []
neighbour: ["[[Grounding and shielding]]", "[[PCB and chip antennas and their ground-plane dependence]]", "[[The connector and its cable as the antenna: filter and clamp at the entry point]]", "[[Conducted versus radiated testing and the anechoic chamber]]", "[[Common-mode and differential-mode noise and the input filter]]"]
same_principle: ["[[The loop-area principle: every current returns]]"]
analogy:
  - target: "[[Soundproofing a room: the leaks are the doors, the gaps under them and the ducts, and moving the furniture an inch from the wall does nothing]]"
    breaks_where: "sound leaks through openings only; a board's plane pair also radiates from its own edges as a resonant cavity, and the fix for that is to short the two plates together along the edge, not to shrink one of them, which is where the 20-H intuition goes wrong"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what EMC-driven layout is for and what it attacks: the board must pass radiated and conducted limits and survive ESD, EFT and surge, and the layout's levers are the loop areas of the fastest currents, the structures that act as antennas (cables, slots, plane edges), and the paths by which noise reaches the cable; the hierarchy Hubing teaches is source, coupling path, victim, and the layout rules that matter are the ones that shrink the source's loop, break the coupling path or keep the victim's reference quiet, not a checklist, since 'Some of the worst printed circuit board design choices are made by engineers who are trying to comply' with one."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/learnemc-connection-inductance-and-myths.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'find the fastest currents, make their loops tiny, and keep anything that could be an aerial, especially the cables, away from them'"
  - id: c2
    slot: mechanism
    text: "Explains the edge-of-board rules by their mechanism: a signal trace near a plane edge has its return-current spread cut off on one side, raising its inductance and letting its field fringe off the edge, so NXP keeps 'high-speed traces, control signals, interrupts and reset signals away from the edge of a PCB' and TI asks 90 mil from the reference-plane edge for high-speed pairs; the power-ground plane pair is a parallel-plate cavity whose resonances are driven by the IC's switching current and radiate from the open edges, and the fix that the measurements support is stitching the ground planes together along the edge with a via fence (gaps a small fraction of the shortest wavelength of concern) and placing the decoupling so the plane noise is low, which also keeps the edge field from reaching the cables and the chassis seams."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the 20-H rule and why it is contested: the rule pulls the power plane back from the ground plane's edge by 20 times the plane spacing so that the fringing field terminates on ground; NXP AN10897 still recommends it ('ground planes should extend beyond power planes and any traces by at least 20 times the height of the layer spacing'), but Shim and Hubing's 2001 test boards found that the near field is better contained while 'the radiation from a board implementing the 20-H rule is actually slightly higher', because the pull-back shifts the cavity's resonant frequency without lowering its peak and the edge emission was never significant when the planes are well decoupled near the edge, so LearnEMC's verdict is that 'Adhering to a 20-H rule is more likely to create a problem than it is to prevent one'; the honest position is that the pull-back costs routing and plane area for no measured gain, while edge stitching and decoupling are what the measurements support."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/learnemc-connection-inductance-and-myths.md
    source_confidence: conflicting
  - id: c4
    slot: connection
    text: "Connects it: it applies [[The loop-area principle: every current returns]] and [[The loop-area principle: every current returns]] to pass [[Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes]], which are measured in [[Conducted versus radiated testing and the anechoic chamber]]; the cable it most wants to keep quiet is [[The connector and its cable as the antenna: filter and clamp at the entry point]]; the enclosure and screen rules continue in [[Grounding and shielding]]; the differential-mode half that layout cannot fix is [[Common-mode and differential-mode noise and the input filter]]; and a deliberate radiator placed at a plane edge is [[PCB and chip antennas and their ground-plane dependence]], which needs exactly the edge field this concept suppresses."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
  - id: m1
    text: "'pulling the power plane back from the board edge by twenty times the plane spacing reduces radiated emissions'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/learnemc-connection-inductance-and-myths.md
    source_confidence: conflicting
  - id: m2
    text: "'a board that meets every rule on an EMC layout checklist will pass the chamber'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/learnemc-connection-inductance-and-myths.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A board fails radiated emissions at 480 MHz and 960 MHz, harmonics of nothing on the schedule of clocks, and the levels change when a hand is placed near the board's long edge. The power plane is pulled back 2 mm from the ground plane edge per an old checklist, there are no edge vias, and the decoupling is at the regulator. Explain what structure is radiating, why its frequencies are what they are, and which of the three layout facts matters."
  - lens: what_if
    text: "If a reset line were routed along the outer 1 mm of a board for its whole length, with a solid plane beneath it, what changes about its return current and its field compared with the same trace 10 mm inboard, and which EMC test would show it first?"
  - lens: why_not
    text: "Why not treat the power-ground plane pair as a perfect capacitor with no edges, given that it is two large sheets of copper separated by a thin dielectric?"
---

# EMC-driven layout: loop area, board edges and the 20-H rule

**In one breath.** EMC layout is about three things: keep the fastest current loops small, stop accidental antennas, and keep noise off the cables. Checklists help only when you know which of those three a rule serves.

**Why it exists.** The board has to pass radiated and conducted emissions limits and survive ESD, fast transients and surge. Think of it as source, coupling path, victim. The layout can shrink the source's loop, per [[The loop-area principle: every current returns]], break the path, or keep the victim's reference quiet. Hubing's warning is that some of the worst boards come from engineers ticking off a checklist without that reasoning.

**How it works.** Start at the edge of a plane. A trace running inboard has return current spreading on both sides beneath it. Near the edge, one side is cut off. The inductance goes up and the field fringes off the board. So fast lines, resets and interrupts stay away from the edge; TI asks 90 mil for high-speed pairs. Next, the power and ground planes form a parallel-plate cavity. The chip's switching current rings that cavity at its resonances, and it radiates from the open edges. What the measurements support is a fence of vias stitching the ground planes along the edge, gaps a small fraction of a wavelength, plus decoupling that keeps the plane noise low. That also keeps the edge field away from cables and chassis seams.

**Where it breaks.** The 20-H rule pulls the power plane back from the ground edge by twenty times the plane spacing, so the fringing field lands on ground. NXP still recommends it. Shim and Hubing tested it and found the near field better contained but the radiation slightly higher. The pull-back shifts the cavity resonance without lowering its peak. With planes decoupled near the edge, edge emission was never the problem. So the rule costs plane and routing area for no measured gain. And passing every checklist item does not mean passing the chamber.

**Nearest thing you already know.** It is like soundproofing a room: the leaks are the doors, the gaps and the ducts, and nudging the furniture does nothing. It breaks because the plane pair also radiates from its own edges as a resonant cavity, and the fix is to short the two plates together along the edge, not to shrink one of them.

## Notes

Conflicting: NXP AN10897 (2010) recommends extending ground 20 times the layer spacing beyond power planes; Shim and Hubing (IEEE EMC 2001) measured slightly higher radiation with the rule applied, and LearnEMC calls it a myth. The concept follows the measurement and records NXP's position so the user can argue both. The full text of the Shim and Hubing paper was not available (repository placeholder); the abstract carries the finding. Related: [[The connector and its cable as the antenna: filter and clamp at the entry point]], [[Grounding and shielding]], [[Common-mode and differential-mode noise and the input filter]], [[PCB and chip antennas and their ground-plane dependence]].

## Sources

- [LearnEMC: EMC design myths; Shim and Hubing 20-H abstract](sources/pcb-layout/learnemc-connection-inductance-and-myths.md)
- [NXP AN10897: A guide to designing for ESD and EMC](sources/pcb-layout/nxp-an10897-esd-emc-layout.md)
- [TI SPRAAR7J (plane-edge clearance)](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
- [Hubing: power bus resonances](sources/pcb-layout/hubing-power-bus-decoupling.md)
