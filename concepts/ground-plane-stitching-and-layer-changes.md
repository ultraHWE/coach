---
slug: ground-plane-stitching-and-layer-changes
name: "The solid ground plane and stitching: giving every return current a path home"
subjects: [pcb-layout]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The return path: current returns under the signal at high frequency]]", "[[The loop-area principle: every current returns]]"]
causes: []
neighbour: ["[[Return-path discontinuities: slots, splits and layer changes]]", "[[The stack-up: layer count, layer order and which plane each signal sees]]", "[[Mixed-signal grounding: one plane, partitioned, with AGND and DGND joined at the converter]]", "[[Grounding and shielding]]"]
same_principle: ["[[The return path: current returns under the signal at high frequency]]", "[[The loop-area principle: every current returns]]"]
analogy:
  - target: "[[A railway where every outbound line has its own return track laid beside it, and every bridge where the train changes level must carry the return track too]]"
    breaks_where: "a train that finds no return track simply stops; a return current that finds no plane under its via still flows, through the nearest decoupling capacitor or the next plane edge, and the detour is the problem rather than a halt"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the pattern and what it prevents: a solid, unbroken ground plane under every component and trace gives each high-frequency return current a path directly beneath its signal, so NXP's rule is 'A solid ground plane (or ground grid) should exist under all components and traces. Avoid splitting the ground plane', and the failure it prevents is the return detouring around a slot, split or void into a large loop that radiates, raises the trace's inductance and couples into neighbours; TI measures the consequence of a two-reference system in its EMC principle 'two references create a dipole antenna'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'one unbroken sheet of copper under everything, so every signal's current can come straight back under it'"
  - id: c2
    slot: mechanism
    text: "Explains the layer-change rule as the same physics: when a signal via moves a trace from a layer referenced to one plane to a layer referenced to another, the return current must also change planes, and the only ways it can are a ground stitching via (same net) or a capacitor (different nets) placed close to the signal via, so TI SPRAAR7 asks for stitching vias 'symmetrically within 200 mils (center-to-center, closer is better) of the signal transition vias' and, where a split cannot be avoided, stitching capacitors of 1 uF or less 'as close as possible to the plane crossing'; without them the return finds the nearest decoupling capacitor or plane edge and the loop becomes the board."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the limits and exceptions: the pattern is frequency-dependent, so at DC and audio the plane is just a low-resistance conductor and its noise currents spread, which is where the mixed-signal partitioning argument lives; where a split is unavoidable NXP's rule is a single bridge with every crossing trace routed over it; via fences along a plane edge or around a shield cavity must be spaced at a small fraction of the wavelength of concern (NXP's 1/20 of a wavelength for any ground loop, 5 cm at 300 MHz) or the gap between vias becomes a slot; floating copper islands store and re-radiate energy and must be tied down (one via at each end of any ground segment longer than 10:1); and a plane on a two-layer board degrades to a ground grid, useful only if the grid spacing is under about 13 mm."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it is the layout pattern that obeys [[The return path: current returns under the signal at high frequency]] and [[The loop-area principle: every current returns]]; its violation is catalogued as [[Return-path discontinuities: slots, splits and layer changes]]; the stack-up decides which plane is available in [[The stack-up: layer count, layer order and which plane each signal sees]]; [[Mixed-signal grounding: one plane, partitioned, with AGND and DGND joined at the converter]] is the case where people are tempted to break the pattern; and [[Grounding and shielding]] carries the same rule to the chassis and cable screen."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/ti-slyt499-mixed-signal-grounding.md
    source_confidence: solid
  - id: m1
    text: "'a ground via anywhere near the signal via is enough; the return current will find the plane'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: m2
    text: "'cutting a moat in the ground plane around a noisy circuit keeps its noise inside the moat'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/hubing-power-bus-decoupling.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 100 MHz clock is routed on layer 1 over the layer-2 ground, dives to layer 4 under a connector and comes back up, with one ground via about 15 mm away from each signal via. The board fails radiated emissions at 300 and 500 MHz. Trace the clock's return current through the layer changes and explain where the loop that radiates is formed."
  - lens: what_if
    text: "If a designer had to route three traces across a necessary plane split, what single change to how the two plane halves are joined, and to where the three traces cross, turns three large loops into three small ones?"
  - lens: why_not
    text: "Why not tie unused copper pours on the outer layers to nothing, leaving them as floating islands that at least add some shielding?"
---

# The solid ground plane and stitching: giving every return current a path home

**In one breath.** Keep one solid ground plane under everything, and whenever a signal changes layers, put a ground via right next to it so the return current can follow.

**Why it exists.** At high frequency the return current runs in the plane directly under its signal, as [[The return path: current returns under the signal at high frequency]] explains. Cut a slot, split or void under the trace and the return has to detour around it. That detour is a big loop. It radiates, raises the trace's inductance and couples into neighbours. Give a circuit two separate references and you have built a dipole antenna between them.

**How it works.** Picture a signal dropping through a via from a layer over one plane to a layer over another. The signal moves, so its return has to move planes too. It can only do that through a ground stitching via, if both planes are ground, or through a capacitor, if they are different nets. If neither is close, the return wanders and the loop becomes the whole board. So TI asks for stitching vias within about 200 mil of every signal transition via, closer being better. Where a split cannot be avoided, a stitching capacitor of 1 uF or less goes right at the crossing, or one bridge carries every crossing trace. Cutting a moat around a noisy circuit does not keep its noise inside.

**Where it breaks.** The rule is about high frequency. At DC and audio the plane is just a low-resistance conductor and noise currents spread through it; that is where the mixed-signal argument in [[Mixed-signal grounding: one plane, partitioned, with AGND and DGND joined at the converter]] lives. A via fence only works if the vias are close, a small fraction of a wavelength apart; otherwise the gaps act as slots. Floating copper stores and re-radiates energy, so tie it down at both ends. On a two-layer board the plane becomes a grid, useful only with spacing under about 13 mm.

**Nearest thing you already know.** It is a railway where every outbound line has its return track beside it, and every bridge that changes level carries the return track too. Where it stops: a train with no return track halts, but a return current with no plane still flows, through the nearest capacitor or plane edge, and that detour is the problem.

## Notes

Shares its principle with the high-speed subject's return-path concept and the power subject's loop-area principle ([[The loop-area principle: every current returns]]); this file carries the layout rules (stitching distance, bridge, fence spacing, grid spacing) rather than the physics. NXP's fence figure is 1/20 of a wavelength (5 cm at 300 MHz); its floating-copper rule is one via at each end of any ground segment longer than 10:1. Related: [[Return-path discontinuities: slots, splits and layer changes]], [[The stack-up: layer count, layer order and which plane each signal sees]], [[Grounding and shielding]].

## Sources

- [NXP AN10897: A guide to designing for ESD and EMC](sources/pcb-layout/nxp-an10897-esd-emc-layout.md)
- [TI SPRAAR7J High-Speed Interface Layout Guidelines](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
- [TI SLYT499: Grounding in mixed-signal systems demystified](sources/pcb-layout/ti-slyt499-mixed-signal-grounding.md)
- [Hubing: Printed Circuit Board Decoupling (do not moat the ground plane)](sources/pcb-layout/hubing-power-bus-decoupling.md)
