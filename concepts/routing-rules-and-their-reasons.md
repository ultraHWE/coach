---
slug: routing-rules-and-their-reasons
name: "Routing rules and their reasons: width, spacing, impedance, pairs, matching and the bend myth"
subjects: [pcb-layout]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Characteristic impedance: what the trace geometry and the dielectric set]]", "[[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]]", "[[Differential pairs on a board: coupling, differential impedance and intra-pair skew]]", "[[Skew and length matching: why the rules are what they are]]", "[[The solid ground plane and stitching: giving every return current a path home]]"]
causes: []
neighbour: ["[[Via design: the barrel, the anti-pad, the stub and back-drilling]]", "[[Termination as impedance matching]]", "[[DDR board design: fly-by, length matching and on-die termination]]", "[[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]]"]
same_principle: []
analogy:
  - target: "[[A traffic code where each rule exists for one named hazard: lane width for the vehicle, lane separation for sideswipes, matched routes for a convoy arriving together]]"
    breaks_where: "traffic rules are the same on every road; routing rules change their numbers with the stack-up, the edge rate and the interface, so a rule copied from one board without its reason is as likely to waste space as to protect the signal"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the pattern: every routing rule in a constraint set exists for one physical reason, and the reason sets the number, so trace width is either a current rating, an impedance (width and height above the plane, which is why the same 50 ohm is 6 mil on one stack-up and 12 mil on another) or a fab minimum; spacing is a crosstalk budget set by spacing relative to trace height rather than trace width, which is LearnEMC's objection to the 3W rule, 'setting the spacing based on the trace width makes no sense'; and clearance to the reference-plane edge (TI asks for 90 mil for high-speed pairs) exists because the return current spreads a few trace heights either side and the plane edge is a discontinuity."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/learnemc-connection-inductance-and-myths.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'every number in the routing rules is there for one reason; if you cannot name the reason you cannot know when the number is wrong'"
  - id: c2
    slot: mechanism
    text: "Explains the high-speed rules from the mechanism: a differential pair is routed with constant width and gap over a solid ground because its differential impedance depends on both, its members are matched (5 mil intra-pair for USB 3, SATA and PCIe in TI's table) because intra-pair skew converts differential signal into common mode, pairs are kept 50 mil from clocks and periodic signals, components on the pair are at most 0603 (0402 preferred) with the plane voided under the pads to cancel their capacitance, no stubs and no test points are allowed on the pair, and the via count is kept equal on both members; length matching between pairs (550 mil between PCIe lanes) is a budget against the receiver's deskew; and series termination at a clock driver (33-70 ohm in NXP's note) slows the edge and absorbs the reflection."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Knows which rules are myths and where they become true: a right-angle bend in an 8 mil 50 ohm microstrip adds about 0.012 pF, about 1 ps of delay and a 0.3% reflection for a 100 ps edge, 'too small to worry about' below about 10 Gbps, and bends do not radiate or cause acid traps in modern etching, so the 45-degree habit is a style, not a rule, until microwave frequencies where a mitred corner matters; the 3W rule and the 20-H rule are also myths; whereas orthogonal routing on adjacent signal layers, keeping the full length over one reference, and the 1.5 trace-width clearance from any plane void (TI) are real because they follow from the return path; and the rules that must be checked rather than copied are the fab's minimum width, spacing and annular ring, which change with copper weight."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/johnson-bends-and-adc-grounding.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the width-for-impedance rule is [[Characteristic impedance: what the trace geometry and the dielectric set]]; the spacing rule is [[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]]; the pair rules are [[Differential pairs on a board: coupling, differential impedance and intra-pair skew]] and the matching rules are [[Skew and length matching: why the rules are what they are]], applied in [[DDR board design: fly-by, length matching and on-die termination]]; the reference rules are [[The solid ground plane and stitching: giving every return current a path home]]; the termination rule is [[Termination as impedance matching]]; the via rules are [[Via design: the barrel, the anti-pad, the stub and back-drilling]]; and the fab minima are [[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: m1
    text: "'right-angle corners in traces radiate and reflect, so every bend must be 45 degrees or curved'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/johnson-bends-and-adc-grounding.md
    source_confidence: solid
  - id: m2
    text: "'keeping traces three widths apart (the 3W rule) guarantees acceptable crosstalk on any stack-up'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/learnemc-connection-inductance-and-myths.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A reviewer rejects a layout for three things: a 90-degree bend in a 100 MHz SPI clock, two 1 Gbps differential pairs that run 4 mm apart, and a 0.5 mm trace carrying 2 A on an inner layer. Rank the three by how much they actually matter, and give the physical reason for each ranking."
  - lens: what_if
    text: "If a board's dielectric between the top layer and the ground plane were halved to make room for an extra layer, which routing rules would have to change their numbers, which way, and which rules would stay as they were?"
  - lens: why_not
    text: "Why not keep one proven set of routing rules from a previous board and apply it unchanged to the next one, which uses the same interfaces at the same data rates?"
---

# Routing rules and their reasons: width, spacing, impedance, pairs, matching and the bend myth

**In one breath.** Every routing rule exists for one physical reason, and the reason sets the number. If you cannot name the reason, you cannot tell whether the rule applies to your board.

**Why it exists.** Constraint sets get copied between boards without their reasons. Then 50 ohms means 6 mil on one stack-up and 12 mil on another, and the copied number is wrong. Or a habit like 45-degree corners eats time for nothing, while a real rule gets dropped.

**How it works.** Width is one of three things: a current rating, an impedance, or the fab's minimum. The impedance depends on width against height above the plane, per [[Characteristic impedance: what the trace geometry and the dielectric set]]. Spacing is a crosstalk budget, and it scales with height above the plane, not trace width. That is why the 3W rule makes no sense. Clearance from a plane edge exists because the return current spreads a few heights either side, and the edge cuts it off. Differential pairs keep constant width and gap over solid ground, because both set the differential impedance. Their two halves are length-matched, since skew inside a pair turns signal into common-mode noise. No stubs, no test points, no parts bigger than 0603 on a pair, and void the plane under any pads. Matching between pairs is a budget against what the receiver can deskew. A series resistor at a clock driver slows the edge and soaks up the reflection.

**Where it breaks.** The bend myth: a right-angle corner on an 8 mil microstrip adds about 0.012 pF, about 1 ps of delay and a 0.3% reflection on a 100 ps edge. That is invisible below about 10 Gbps. Corners do not radiate, and modern etching leaves no acid traps. So 45 degrees is style until microwave frequencies. The 3W and 20-H rules are myths too. The real ones follow from the return path: orthogonal routing on adjacent layers, one continuous reference for the whole length, and 1.5 widths of clearance from any plane void. Fab minimums are checked, not copied, because they change with copper weight.

**Nearest thing you already know.** It is a traffic code where each rule names one hazard: lane width for the vehicle, lane spacing for sideswipes. It breaks because traffic rules are the same on every road, while routing numbers shift with the stack-up, edge rate and interface.

## Notes

The pair numbers are TI's for its own SoCs and are device-dependent; the point of the concept is the reasoning behind each class of rule, not the numbers. TI's table gives 5 mil intra-pair matching for USB 3, SATA and PCIe, 550 mil between PCIe lanes, 50 mil from clocks, 90 mil from the plane edge; NXP gives 33-70 ohm clock series termination. Related: [[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]], [[Differential pairs on a board: coupling, differential impedance and intra-pair skew]], [[Skew and length matching: why the rules are what they are]], [[The solid ground plane and stitching: giving every return current a path home]], [[Termination as impedance matching]], [[Via design: the barrel, the anti-pad, the stub and back-drilling]].

## Sources

- [TI SPRAAR7J High-Speed Interface Layout Guidelines](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
- [Howard Johnson: Who's Afraid of the Big Bad Bend?](sources/pcb-layout/johnson-bends-and-adc-grounding.md)
- [LearnEMC: EMC design myths (3W, 20-H, corners)](sources/pcb-layout/learnemc-connection-inductance-and-myths.md)
- [NXP AN10897 (clock series termination, guard traces)](sources/pcb-layout/nxp-an10897-esd-emc-layout.md)
