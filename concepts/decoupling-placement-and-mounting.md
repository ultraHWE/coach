---
slug: decoupling-placement-and-mounting
name: "Decoupling placement and mounting: via-first, short loops and when location matters"
subjects: [pcb-layout]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[What a decoupling capacitor supplies and why its connection inductance sets its bandwidth]]", "[[The stack-up: layer count, layer order and which plane each signal sees]]"]
causes: []
neighbour: ["[[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]]", "[[HDI and microvias as a black box: when pitch forces sequential lamination]]", "[[Power copper: plane islands, via arrays, voltage drop and thermal relief against thermal performance]]"]
same_principle: ["[[The loop-area principle: every current returns]]"]
analogy:
  - target: "[[A fire bucket placed at the door of the room that might catch fire, with the shortest possible run from bucket to flames]]"
    breaks_where: "a bucket's usefulness depends only on distance; a capacitor's depends on the loop its current must traverse, so a capacitor 2 mm away through a long trace is worse than one 10 mm away with vias in its pads, and on a board with closely spaced planes distance barely matters at all"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the pattern and why it exists: because the connection inductance, not the capacitance, sets how high in frequency a capacitor works, placement and mounting are the lever, and TI's summary makes it the first rule, 'Shortening the cap traces to/from the ground/power plane is THE MOST IMPORTANT concern for making a low inductance connection', with 'Placement in relation to the BGA ... secondary'; the ordering that follows is pad to via to plane, with the IC's power and ground pins also going straight to the planes, never pin to capacitor to plane, because that adds the capacitor's trace inductance in series with the pin."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/ti-sprabv2-bga-decoupling.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'put the capacitor's holes right in or beside its pads and let the copper sheets do the carrying; a long thin track to the capacitor throws away what the capacitor is for'"
  - id: c2
    slot: mechanism
    text: "Gives the measured geometry effects and explains them by loop area: on Axotron's test board a 0402 with 0.8 mm tracks to its vias measured 0.56-0.63 nH, via-in-pad 0.44 nH (15-30% lower), a reverse-geometry 0306 with via-in-pad 0.28 nH, and every layout roughly doubled (1.0-1.35 nH) when mounted on the face far from the plane pair because the current had to traverse 900 um more of via; wider tracks helped slightly, closer vias helped most on the far side, and two 0402s beat one 0306 per via and per dollar; the loop is pad, body, pad, via down to the first plane, across the dielectric, via back up, so every millimetre of trace and of via depth is inductance."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/axotron-decoupling-layout-inductance.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States when location matters and when it does not, as a function of plane spacing: Hubing's group shows that with power and ground planes closer than about 0.25-0.3 mm 'the location of the decoupling capacitors is not critical' because the plane pair's inductance is negligible and all capacitors are shared, so the rules are mount them wherever convenient, on the face nearest the planes, with no traces on the pads; with planes 0.5 mm or more apart (every ordinary four-layer board) the mutual inductance between the IC's vias and the capacitor's vias draws most of the current from the nearest capacitor, so local capacitors must sit as close as possible to the pin that connects to the more distant plane, and a capacitor on the opposite face must not share the IC's vias; the 'within one transition-time wavelength' rule is a myth, since on closely spaced planes no capacitor responds within the edge anyway."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/hubing-power-bus-decoupling.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it is the practical half of [[What a decoupling capacitor supplies and why its connection inductance sets its bandwidth]] and an instance of [[The loop-area principle: every current returns]]; the plane spacing that decides the regime is set by [[The stack-up: layer count, layer order and which plane each signal sees]]; the BGA via-sharing trick (two balls per via so that 0402s fit under the part) and via-in-pad connect it to [[HDI and microvias as a black box: when pitch forces sequential lamination]]; and the bulk capacitors that these local parts recharge are placed by [[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/ti-sprabv2-bga-decoupling.md
    source_confidence: solid
  - id: m1
    text: "'route the power pin to the capacitor first and then on to the plane, so the chip is forced to draw from the capacitor'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/hubing-power-bus-decoupling.md
    source_confidence: solid
  - id: m2
    text: "'a decoupling capacitor must be within a few millimetres of the pin or it does nothing, whatever the stack-up'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/hubing-power-bus-decoupling.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two revisions of a four-layer board use the same capacitors in the same positions, but revision B moved them from the top side next to the processor to the bottom side directly beneath it, sharing the processor's ground vias to save space. Revision B shows more supply noise. Explain, in terms of the current loop and the plane spacing, why the move hurt."
  - lens: what_if
    text: "If the same board were rebuilt with a 0.1 mm dielectric between its power and ground planes, which of the placement rules you would normally apply stop mattering, and which one still matters?"
  - lens: why_not
    text: "Why not run a short trace from the IC's power pin to the capacitor pad and from there to the via, so the pin can only reach the plane through the capacitor?"
---

# Decoupling placement and mounting: via-first, short loops and when location matters

**In one breath.** Put the vias in or right beside the capacitor's pads and let the planes do the carrying. A long thin track to the capacitor throws away the thing you placed it for.

**Why it exists.** A capacitor's useful frequency range is capped by the inductance of its connection, not by its value, as [[What a decoupling capacitor supplies and why its connection inductance sets its bandwidth]] explains. So mounting is your lever. TI puts it bluntly: the short path from capacitor to plane matters most; position relative to the chip comes second.

**How it works.** Follow the current. It leaves the plane, climbs a via, crosses a pad, goes through the capacitor body, out the other pad, and down a via to the other plane. Every millimetre of trace and every millimetre of via depth adds inductance. So the order is pad to via to plane, with the chip's own power and ground pins also going straight to the planes. Axotron measured it: a 0402 with short tracks to its vias came out around 0.6 nH. Via-in-pad cut that to about 0.44 nH. A reverse-geometry 0306 with via-in-pad reached about 0.28 nH. Mounting any of them on the face far from the planes roughly doubled the number, because the current had a longer via to climb.
**Where it breaks.** Whether location matters depends on the [[The stack-up: layer count, layer order and which plane each signal sees]]. With power and ground planes closer than about 0.3 mm, the plane pair adds almost no inductance. Every capacitor is shared; mount them where convenient, on the near face, with no pad traces. With planes 0.5 mm or more apart, as on an ordinary four-layer board, coupling between the chip's vias and the capacitor's vias makes the nearest capacitor do most of the work. Then the capacitor must sit at the pin that reaches the farther plane. A capacitor on the opposite face must not share the chip's vias. And the old "within one edge-time wavelength" rule is a myth.

**Nearest thing you already know.** It is a fire bucket by the door of the room that might burn. The analogy stops at distance: a capacitor 2 mm away through a long trace is worse than one 10 mm away with vias in its pads, and over closely spaced planes distance barely matters.

## Notes

Axotron also found two 0402s beat one 0306 per via and per dollar. The plane-spacing thresholds (0.25, 0.3, 0.33, 0.5 mm) differ slightly across Hubing's slides and the Kwak paper; all agree that below about 0.3 mm location is not critical and above about 0.5 mm it is. The rule "pin to capacitor to plane" is wrong because it puts the capacitor's trace inductance in series with the pin. Related: [[The loop-area principle: every current returns]], [[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]], [[HDI and microvias as a black box: when pitch forces sequential lamination]] (via-in-pad, shared BGA vias).

## Sources

- [TI SPRABV2: BGA decoupling](sources/pcb-layout/ti-sprabv2-bga-decoupling.md)
- [Axotron: inductance of some decoupling layouts](sources/pcb-layout/axotron-decoupling-layout-inductance.md)
- [Hubing: Printed Circuit Board Decoupling; Fan et al.; Kwak et al.](sources/pcb-layout/hubing-power-bus-decoupling.md)
