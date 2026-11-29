---
slug: assembly-and-test-dfa-dft
name: "Design for assembly and test: spacing, fiducials, panelisation and test points"
subjects: [pcb-layout]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]]"]
causes: []
neighbour: ["[[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]", "[[Thermal layout: thermal vias, copper pours and the dissipation path into the board]]", "[[Power copper: plane islands, via arrays, voltage drop and thermal relief against thermal performance]]", "[[Routing rules and their reasons: width, spacing, impedance, pairs, matching and the bend myth]]"]
same_principle: []
analogy:
  - target: "[[A kitchen designed for the cooks who will use it, not just the diners: landmarks so the robot can find its way, room to reach every pot, and a tasting spoon at every stage]]"
    breaks_where: "a tasting spoon costs nothing; a test point on a high-speed pair is a stub that damages the signal, and a probe pad takes board area, so test access is a budget traded against signal integrity and density rather than a free addition"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why assembly and test shape the layout: a pick-and-place machine, a stencil printer, a reflow oven, a wave or hand-solder station and a test fixture each need geometry the schematic never mentions, and a board that ignores them yields badly or cannot be tested; the assembler's demands are fiducials because machine vision 'can't rely on board edges, silkscreen, or routed outlines because fabrication, panelization, and depanelization introduce variation', component spacing for the placement head and for rework, a panel with rails for the conveyor, and probe access to every net."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/assembly-test-and-panelisation-bundle.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'the machines that build and check the board need their own landmarks, elbow room and places to touch, and those have to be drawn in'"
  - id: c2
    slot: mechanism
    text: "Explains the fiducial and panel rules by their purpose: three non-collinear bare-copper global fiducials (1-2 mm pads with 2-4 mm mask clearance) let the machine solve translation, rotation and scale of the board, two diagonal local fiducials beside any fine-pitch part (0.5 mm pitch or below) correct the local stretch, and silkscreen marks are useless because they are printed in a separate, less accurate step; panels carry their own fiducials for the stencil and board fiducials for placement after depanelling; V-scoring (a cut to a third of the thickness on each face) is cheapest but only cuts straight lines, while tab routing with perforated tabs follows any outline and lets a connector overhang, at the cost of panel area and a 6.5 mm keep-out from each tab because breaking the tab flexes the board and cracks nearby ceramic capacitors and solder joints."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/assembly-test-and-panelisation-bundle.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "States the test-point rules and the trades they make: for in-circuit or flying-probe test every net gets a probeable pad, 1 mm (40 mil) is the comfortable size and 25 mil the floor, on a 2.54 mm (100 mil) pitch, all on one side so the fixture is single-sided, uniformly spread, away from tall parts and 3 mm or more from the edge, unmasked, with power and ground nodes independently accessible and resets driveable through a resistor; the trades are that a test point on a high-speed pair is a stub, so TI forbids probe points on such pairs and boundary scan (JTAG) replaces physical access for the digital nets, that a bed-of-nails fixture costs $25-50k and tolerates only small layout changes, and that tented vias save mask but close off nets, so the DFT rule is to leave vias unmasked where no dedicated pad exists."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/assembly-test-and-panelisation-bundle.md
    source_confidence: thin
  - id: c4
    slot: connection
    text: "Connects it: it is the assembler's and tester's half of [[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]]; boundary scan as the substitute for probe access is [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]; the soldering constraints it imposes (thermal reliefs, via size under pads, voiding) are those of [[Power copper: plane islands, via arrays, voltage drop and thermal relief against thermal performance]] and [[Thermal layout: thermal vias, copper pours and the dissipation path into the board]]; and the no-test-point rule for pairs comes from [[Routing rules and their reasons: width, spacing, impedance, pairs, matching and the bend myth]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/assembly-test-and-panelisation-bundle.md
    source_confidence: thin
  - id: m1
    text: "'the silkscreen corner marks and the board outline are enough for the placement machine to align the board'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/assembly-test-and-panelisation-bundle.md
    source_confidence: thin
  - id: m2
    text: "'every net should get a test pad, including the high-speed differential pairs'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A first production run of 500 boards shows a 0.4 mm pitch BGA with bridged balls on about a tenth of the boards, cracked 0603 capacitors next to one corner, and an in-circuit test program that cannot reach a third of the nets. The board has one fiducial, is tab-routed with a tab at that corner, and has tented vias everywhere. Explain how each layout decision produced each symptom."
  - lens: what_if
    text: "If a product's USB 3 connector had to overhang the board edge, what changes in how the panel is built, and what new keep-out appears on the board because of it?"
  - lens: why_not
    text: "Why not give every net a 1 mm test pad on a 100 mil grid as a matter of policy, so the test engineer never has to ask?"
---

# Design for assembly and test: spacing, fiducials, panelisation and test points

**In one breath.** The machines that build and check your board need landmarks, elbow room and places to touch, and none of that is in the schematic. If you do not draw it in, the board yields badly or cannot be tested.

**Why it exists.** A stencil printer, a pick-and-place machine, a reflow oven, a solder station and a test fixture each handle the board their own way. Fabrication and depanelling each add a little error. So the placement camera cannot trust the board edge or the silkscreen to find a 0.5 mm pitch part. This is the assembler's half of [[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]].

**How it works.** First the camera finds three bare-copper fiducials, not in a line, and works out the board's shift, rotation and stretch. Next to any fine-pitch part, two more fiducials on the diagonal correct the local stretch. Silkscreen marks are no use here because they are printed in a separate, less accurate step. Boards travel in a panel with rails for the conveyor and fiducials of their own. V-scoring is the cheapest way to split the panel, but it only cuts straight lines. Tab routing follows any outline and lets a connector hang over the edge. The catch is a 6.5 mm keep-out round each tab, because snapping it flexes the board and cracks nearby ceramics. For in-circuit or flying-probe test, every net gets a pad on one side of the board, on a 2.54 mm grid, unmasked and away from tall parts and the edge.

**Where it breaks.** Test access is a budget, not a free extra. A test pad on a high-speed pair is a stub, so you leave those nets bare and lean on boundary scan from [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]] instead. A bed-of-nails fixture costs tens of thousands and survives only small layout changes. Tented vias save mask but close off nets, so leave them open where no pad exists.

**Nearest thing you already know.** It is a kitchen built for the cooks as well as the diners: landmarks for the robot, room to reach every pot, a tasting spoon at each stage. The analogy stops at the spoon, which is free, while a test pad costs board area and can damage the signal it touches.

## Notes

Thin: IPC-7351 and the assemblers' DFA documents are paid or proprietary; the rules come from two assemblers' articles and a reference site that agree on the 2.54 mm pitch, the 25-40 mil pad and the one-side rule but give different fiducial sizes. The user's own contract manufacturer's DFA sheet should take precedence.

## Sources

- [Nexlogic DFT; Electronics Notes ICT; Advanced PCB fiducials; VSE panelisation](sources/pcb-layout/assembly-test-and-panelisation-bundle.md)
- [TI SPRAAR7J (no test points on high-speed pairs)](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
