---
slug: dfm-rules-tolerances-and-fab-documentation
name: "Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say"
subjects: [pcb-layout]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The stack-up: layer count, layer order and which plane each signal sees]]", "[[Via design: the barrel, the anti-pad, the stub and back-drilling]]"]
causes: []
neighbour: ["[[Core, prepreg and the dielectric constant: what the laminate sets and why symmetry matters]]", "[[Design for assembly and test: spacing, fiducials, panelisation and test points]]", "[[HDI and microvias as a black box: when pitch forces sequential lamination]]", "[[Characteristic impedance: what the trace geometry and the dielectric set]]"]
same_principle: []
analogy:
  - target: "[[An architect's drawing set: the plans say what to build, the specification says how good it must be, and the structural notes say which dimensions are load-bearing and which the builder may adjust]]"
    breaks_where: "a builder cannot change a wall's thickness to hit a load; a fabricator routinely changes trace widths to hit an impedance, so the drawing must say explicitly which number governs, the width or the ohms, or two correct documents will contradict each other"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why DFM is a design question: every feature is produced by a process with a tolerance, etching undercuts traces, drills wander, layers misregister, prepreg presses to a thickness the fab controls, and plating varies, so a design drawn at the process limits has no margin and a design drawn without knowing the limits may be unbuildable; a mainstream fab's limits make it concrete, 0.09-0.10 mm trace and space at 1 oz but 0.15-0.16 mm at 2 oz (thicker copper undercuts more), 0.15 mm minimum drill, annular ring 0.15-0.25 mm, 0.10 mm solder-mask bridge, plus or minus 10% thickness and plus or minus 10% impedance as standard."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/jlcpcb-capabilities-stackups-thermal-relief.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the fab cannot make lines thinner than a certain width or holes smaller than a certain drill, and whatever it makes will be a little off, so you leave room for the error'"
  - id: c2
    slot: mechanism
    text: "Explains the IPC classes as the agreed level of that margin: IPC-6012 defines Class 1 (general), Class 2 (dedicated service, the commercial default) and Class 3 (high reliability: aerospace, medical life support, defence), and the annular ring is the clearest example, Class 2 allowing 90-degree breakout of the drill from the pad while Class 3 requires 2 mil of ring left on outer layers and 1 mil on inner layers, with hole-wall plating 0.8 mil for Classes 1 and 2 and 1 mil for Class 3; the pad-size formula L = a + 2b + c (hole, twice the minimum ring, fabrication allowance of about 8 mil for drill wander) shows the designer paying for the class in pad diameter, via diameter plus 10 mil for Class 3 against plus 8 mil for Class 2, and the class also tightens registration, bow and twist, inspection and traceability rather than requiring different machines."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/altium-fab-classes-current-and-stackup.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States what the fab drawing must say and why each item is there: the stack-up drawing with layer order, copper weight per layer, dielectric material and thickness (or the Dk the design assumed, with prepreg thicknesses left to the fab's press-out), the finished thickness and its tolerance; an impedance table with, per layer and geometry, target ohms, tolerance, trace width and pair spacing, and the reference layer; a note saying whether impedance or width governs and whether the fab may adjust widths, because material substitutions 'could require changes to the trace widths in your design in order to hit impedance goals'; the class, the surface finish, via fill and capping layers, back-drill depths, and the coupon and test method if impedance is to be measured; the limit of all this is that the fab's confirmed stack-up must exist before routing, since the impedance widths depend on it, and a drawing that states nominal widths and an impedance without saying which governs produces boards that match one and not the other."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/altium-fab-classes-current-and-stackup.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the stack-up it documents is [[The stack-up: layer count, layer order and which plane each signal sees]] built from [[Core, prepreg and the dielectric constant: what the laminate sets and why symmetry matters]]; the impedance table restates [[Characteristic impedance: what the trace geometry and the dielectric set]] in the fab's terms; the drill, ring and aspect-ratio limits are those of [[Via design: the barrel, the anti-pad, the stub and back-drilling]] and, at the small end, [[HDI and microvias as a black box: when pitch forces sequential lamination]]; and the assembler's half of the same conversation is [[Design for assembly and test: spacing, fiducials, panelisation and test points]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/altium-fab-classes-current-and-stackup.md
    source_confidence: solid
  - id: m1
    text: "'the Gerbers are the complete specification; the fab builds exactly what is drawn'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/altium-fab-classes-current-and-stackup.md
    source_confidence: solid
  - id: m2
    text: "'Class 3 is built on different, better machines than Class 2'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/altium-fab-classes-current-and-stackup.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A board ordered as Class 2 from a new fab, with the old fab's Gerbers and a drawing that lists 50 ohm single-ended on 6 mil traces, comes back with 6 mil traces that measure 56 ohm and several inner-layer vias with the drill broken out of the pad. The design was fine at the previous fab. Explain what the drawing failed to say and what the new fab did that was nevertheless within its rights."
  - lens: what_if
    text: "If a 0.25 mm drill with a 0.5 mm pad were kept but the order were changed from Class 2 to Class 3, what has to change in the design to stay compliant, and what else does the class change about the board that the designer never draws?"
  - lens: why_not
    text: "Why not design every board at the fab's published minimum trace width and spacing, since the fab has promised it can make them?"
---

# Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say

**In one breath.** The fab cannot make lines thinner or holes smaller than its process allows, and whatever it makes will be a little off. You design with room for that error, and you write down which numbers it must hit.

**Why it exists.** Every feature comes out of a process with a tolerance. Etching eats under the edges of traces. Drills wander. Layers land slightly out of register. Prepreg presses to whatever thickness the fab controls, and plating varies. Draw at the limit and you have no margin; draw blind and it may be unbuildable. A mainstream fab makes it concrete: about 0.1 mm trace and space in 1 oz copper, wider in 2 oz because thick copper undercuts more, a 0.15 mm smallest drill, and plus or minus 10% on thickness and impedance.

**How it works.** The IPC class is the agreed margin above that floor. Class 2 is the commercial default; Class 3 is for aerospace, medical life support and defence. Take the annular ring: Class 2 lets the drill break partly out of the pad. Class 3 wants a ring left all the way round and thicker plating in the hole. You pay for that in pad size: hole, plus twice the ring, plus an allowance for drill wander. The class also tightens registration, bow and twist, inspection and traceability. It does not mean different machines. The fab drawing carries the stack-up from [[The stack-up: layer count, layer order and which plane each signal sees]], an impedance table per layer, the class, finish, via fill, back-drill depths and the test coupon.

**Where it breaks.** The Gerbers are not the whole spec. If the drawing lists 50 ohms on 6 mil traces and does not say which one governs, a fab that substitutes material can hit one and miss the other. So say whether impedance or width governs and whether the fab may adjust widths. Get the fab's confirmed stack-up before you route, because the impedance widths depend on it. The drill and ring limits come from [[Via design: the barrel, the anti-pad, the stub and back-drilling]].

**Nearest thing you already know.** An architect's drawing set: plans, specification, and notes on which dimensions are load-bearing. Where it breaks: a builder never changes a wall to hit a load, but a fab routinely changes trace widths to hit an impedance, so you must say which number rules.

## Notes

IPC-6012, IPC-2221 and IPC-2152 are paid standards; the numbers come from an EDA-vendor restatement and a fab's capability page, which agree. The classes are IPC-6012's; Class 3 asks 2 mil of ring on outer layers and 1 mil inner, and the pad formula is L = a + 2b + c with about 8 mil allowance. The user may prefer their own fab's capability sheet as the primary source. Related: [[Core, prepreg and the dielectric constant: what the laminate sets and why symmetry matters]], [[Characteristic impedance: what the trace geometry and the dielectric set]], [[HDI and microvias as a black box: when pitch forces sequential lamination]], [[Design for assembly and test: spacing, fiducials, panelisation and test points]].

## Sources

- [Altium: IPC-6012 classes and annular ring; specifying impedance; prepreg vs core](sources/pcb-layout/altium-fab-classes-current-and-stackup.md)
- [JLCPCB rigid PCB capabilities](sources/pcb-layout/jlcpcb-capabilities-stackups-thermal-relief.md)
- [PCD&F: Balancing stackups and circuitry](sources/pcb-layout/pcdandf-balancing-stackups.md)
