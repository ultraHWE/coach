---
slug: characteristic-impedance-and-stackup
name: "Characteristic impedance: what the trace geometry and the dielectric set"
subjects: [high-speed-digital-design]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[When a trace becomes a transmission line: electrical length and the critical length rule]]"]
causes: []
neighbour: ["[[The return path: current returns under the signal at high frequency]]", "[[Differential pairs on a board: coupling, differential impedance and intra-pair skew]]", "[[S-parameters, return loss and VSWR]]", "[[Measuring the channel: TDR and the oscilloscope bandwidth rule]]"]
same_principle: []
analogy:
  - target: "[[A hose: the pressure needed to push a given flow depends on the pipe's bore, not on what is at the far end, until the first reflection comes back]]"
    breaks_where: "a hose has one bore; a trace's impedance depends on a return conductor it does not visibly include, so cutting the plane under the trace changes the 'bore' without touching the trace"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what the number is and why a board needs to control it: the characteristic impedance is the ratio of voltage to current that a wave travelling along the trace must have, set by the inductance and capacitance per unit length of the trace and its return conductor together, so it is a property of the geometry (width, height above the plane, copper thickness) and of the dielectric constant, not of what is connected at the ends; every interface specifies it (PCIe 100 ohm differential with 90 to 110 ohm allowed in TI's tables, USB 2.0 90 ohm, DDR4 40 ohm single-ended and 80 ohm differential) because the drivers, terminations and connectors are all designed against one value."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'how hard the trace pushes back on a fast edge, fixed by its width and how far it is from the ground copper under it'"
  - id: c2
    slot: mechanism
    text: "Explains the dependencies with their direction and reason: a wider trace has more capacitance to the plane and less inductance, so impedance falls as width grows; a thicker dielectric (trace further from its plane) raises inductance and lowers capacitance, so impedance rises with height; a higher dielectric constant raises capacitance and lowers impedance and also slows the wave (delay about 85 times the square root of the effective dielectric constant in ps per inch); a microstrip on an outer layer has part of its field in air, so its effective dielectric constant is between the laminate's and 1, which makes it faster and higher in impedance than the same trace buried as stripline between two planes."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-transmission-line-physics.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the tolerances and what breaks them: fabricators hold impedance to about plus or minus 10 percent (TI's DDR4 stack-up table asks for Z plus or minus 10 percent), and the main threats are things that change the geometry or the dielectric locally, such as a width change after the BGA escape, a via (TI: a capacitive and/or inductive discontinuity whose stub resonates and adds insertion loss, keep stubs under 15 mils or back-drill), a surface-mount pad (void the plane under it), a void or edge in the reference plane (stay 1.5 widths from a void and 90 mils from the plane edge), the solder mask and copper roughness, and glass-weave variation in the laminate; the number is also frequency dependent because the effective dielectric constant rises with frequency."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it to the graph: it presupposes [[When a trace becomes a transmission line: electrical length and the critical length rule]] (a lumped wire has no characteristic impedance), it is defined jointly with the return conductor described in [[The return path: current returns under the signal at high frequency]], it extends to pairs in [[Differential pairs on a board: coupling, differential impedance and intra-pair skew]], it is the target that [[Reflections and the termination schemes: series, parallel, Thevenin and AC]] match to, it is what [[Measuring the channel: TDR and the oscilloscope bandwidth rule]] reads along the trace, and the RF subject's [[S-parameters, return loss and VSWR]] is the same quantity seen from the frequency domain."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-transmission-line-physics.md
    source_confidence: solid
  - id: m1
    text: "the characteristic impedance of a trace is the resistance you would measure between its two ends with a multimeter"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/wikipedia-transmission-line-physics.md
    source_confidence: solid
  - id: m2
    text: "making a trace wider raises its impedance because there is more copper"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/wikipedia-transmission-line-physics.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A fabricator quotes 100 ohm differential pairs but the new revision came back at 112 ohm on the coupon, and the only process change was a thicker prepreg under the top layer. Reason through why the number moved in that direction and what single layout change would bring it back without changing the stack-up."
  - lens: what_if
    text: "If a 50 ohm trace on the top layer dives through a via to a stripline layer and keeps the same width, what happens to its impedance and to the delay per unit length, and why?"
  - lens: why_not
    text: "Why is the impedance of a trace specified together with its reference plane rather than as a property of the copper strip alone?"
---

# Characteristic impedance: what the trace geometry and the dielectric set

**In one breath.** Characteristic impedance is how hard a trace pushes back on a fast edge. It is fixed by the trace's width, its height above the plane and the dielectric, not by what hangs on the ends.

**Why it exists.** Once a trace behaves as a transmission line, a travelling wave on it must keep one ratio of voltage to current. If drivers, terminations and connectors are all built for one value and the trace is something else, you get reflections. So every interface names a number: PCIe 100 ohm differential (TI allows 90 to 110), USB 2.0 90 ohm, DDR4 40 ohm single-ended and 80 ohm differential. The board has to hit it.

**How it works.** The number comes from the inductance and capacitance per unit length of the trace and its return conductor together. Widen the trace and it gains capacitance to the plane and loses inductance, so impedance falls. Move it further from its plane and inductance rises while capacitance drops, so impedance rises. A higher dielectric constant adds capacitance, lowers impedance and slows the wave. A microstrip on an outer layer has part of its field in air. That makes it faster and higher in impedance than the same trace buried as stripline between two planes.

**Where it breaks.** Fabricators hold about plus or minus 10 percent. What breaks the number is anything that changes geometry or dielectric locally: a width change after the BGA escape, a via and its stub, a surface-mount pad, a void or edge in the plane, solder mask, copper roughness, the laminate's glass weave. TI's fixes are concrete: keep via stubs under 15 mils or back-drill, void the plane under pads, stay 1.5 widths from a void and 90 mils from the plane edge. The value also drifts with frequency, because the effective dielectric constant does.

**Nearest thing you already know.** A hose: the pressure needed to push a given flow depends on the bore, not on the far end, until the first reflection comes back. Where it stops: a hose has one bore, but a trace's impedance depends on a return conductor you cannot see, so cutting the plane under the trace changes the "bore" without touching the trace.

## Notes

The microstrip and stripline formulas are not reproduced; the dependencies are stated in words because the user is expected to reason, not calculate. ADI MT-094 would have been the primary source for the formulas and the delay figures; it could not be fetched, so the Wikipedia microstrip page and TI's numbers carry the concept.

## Sources

- [TI SPRAAR7J High-Speed Interface Layout Guidelines](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
- [TI SPRACU1A DDR4 Board Design and Layout Guidelines](sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md)
- [Wikipedia: microstrip, skin effect, dielectric loss, TDR](sources/high-speed-digital-design/wikipedia-transmission-line-physics.md)
