---
slug: guard-rings-and-leakage
name: "Guard rings: diverting leakage from high-impedance nodes"
subjects: [pcb-layout]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Mixed-signal grounding: one plane, partitioned, with AGND and DGND joined at the converter]]"]
causes: []
neighbour: ["[[ADC basics]]", "[[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]]", "[[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]]"]
same_principle: []
analogy:
  - target: "[[A moat kept at exactly the water level of the pond it surrounds: water cannot flow between two surfaces at the same height, so whatever seeps in from outside falls into the moat and never reaches the pond]]"
    breaks_where: "a moat works by gravity on one plane; leakage on a board flows along the surface, through the laminate and between layers, so the guard must be a three-dimensional shell (both faces, inner layer, via fence) and its level must be held by a low-impedance driver, not just drawn as copper"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem and its scale: a high-impedance node (a femtoampere op-amp input, a photodiode, a pH or charge sensor) is corrupted by currents far smaller than a logic designer ever meets, and the board is not an insulator at that scale, since 'Every insulator, including PCB material, has a finite resistance that can become a path for current', so a supply trace a few millimetres away through 10^11 ohm of laminate and flux residue injects tens of picoamps, orders of magnitude above a 1 fA input bias; the failure is a slow drift or offset that changes with humidity and temperature and is absent on the evaluation board."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/ti-guard-rings-opa928-lmc6035.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'at these currents the board itself is a leaky resistor, so you surround the delicate node with copper held at the same voltage, and the leak flows into that copper instead'"
  - id: c2
    slot: mechanism
    text: "Explains how the guard works: current flows between two points only if there is a potential difference, so a copper ring held at the same potential as the node ('no leakage current can flow between two points at the same potential') and driven from a low impedance collects any leakage from the outside and sinks it harmlessly; the LMC6035 datasheet gives the arithmetic, a guard 'held within 5 mV of the inputs' through 10^11 ohm passes only 0.05 pA; the guard potential is a buffered copy of the input (the inverting input's virtual ground, the non-inverting input's buffered output, or the follower's output), so the connection differs by amplifier configuration, and where both inputs are high-impedance a ground guard still helps."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/ti-guard-rings-opa928-lmc6035.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States what the guard must cover and where it stops helping: leakage runs along the surface, so the guard is on both faces with solder mask and silkscreen removed over it (mask holds surface charge and its own leakage paths) and the board cleaned of flux; it runs through and between layers, so the OPA928 guidance adds guard copper on the next layer down and a via fence around the node; the guard must enclose every terminal of every part connected to the node, from source to pin, and extend to the midpoint of the feedback network; the limits are that a guard adds capacitance to the node (so it is kept close but not wide), that a guard driven by the amplifier can destabilise it, that a via dropped through the guard ring breaks it, and that the guard does nothing for the noise and crosstalk that a ground guard trace addresses, which is a different mechanism."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/ti-guard-rings-opa928-lmc6035.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it lives inside the analogue region established by [[Mixed-signal grounding: one plane, partitioned, with AGND and DGND joined at the converter]], since the guard potential must be the local analogue reference or a buffered copy of the input; the node it protects usually feeds [[ADC basics]]; it is the leakage counterpart of the ground guard trace discussed in [[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]], which fights coupling rather than conduction; and the mask opening, cleaning and finish it needs are called out through [[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/ti-guard-rings-opa928-lmc6035.md
    source_confidence: solid
  - id: m1
    text: "'a guard ring is a ground ring around the input that shields it from noise'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/ti-guard-rings-opa928-lmc6035.md
    source_confidence: solid
  - id: m2
    text: "'solder mask over the guard ring protects it, so leave the mask in place'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/ti-guard-rings-opa928-lmc6035.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A photodiode transimpedance amplifier with a 1 G-ohm feedback resistor reads a dark current that doubles when the lab's humidity rises and triples after the board is hand-reworked. A guard ring is present on the top layer, under solder mask, with the 5 V supply via passing through its gap. Explain where the current is coming from and which three things about the guard defeat it."
  - lens: what_if
    text: "If the guard ring around a non-inverting input were connected to ground instead of to the amplifier's output, what leakage current would now flow into the input through 10^11 ohm from a 1 V signal, and in which configuration would a ground guard have been acceptable?"
  - lens: why_not
    text: "Why not solve input leakage by moving the supply and digital traces far from the input, since distance raises the insulation resistance?"
---

# Guard rings: diverting leakage from high-impedance nodes

**In one breath.** A guard ring is copper around a sensitive input, driven to the same voltage as the input, so stray leakage current has nowhere to flow into it.

**Why it exists.** A femtoampere op-amp input, a photodiode or a charge sensor gets corrupted by currents a logic designer never thinks about. At that scale the board is not an insulator. A supply trace a few millimetres away, through about 10^11 ohm of laminate and flux residue, pushes in tens of picoamps. That swamps a 1 fA input bias. You see slow drift that moves with humidity and temperature and was absent on the evaluation board.

**How it works.** Current only flows between two points at different voltages. So surround the node with copper held at the node's own voltage, from a low-impedance source. Leakage coming in from outside lands on the guard and gets sunk harmlessly. Nothing flows from guard to node, because there is no voltage across that gap. A guard held within 5 mV of the input through 10^11 ohm lets only 0.05 pA through. The guard voltage is a buffered copy of the input, so where you connect it depends on the amplifier configuration. Leakage runs along the surface, through the laminate and between layers. So the guard goes on both faces, with mask and silkscreen removed, and again on the next layer down, with a via fence around the node. It wraps every terminal of every part on the node, out to the midpoint of the feedback network.

**Where it breaks.** The guard adds capacitance to the node, so keep it close but not wide. A guard driven by the amplifier can make it unstable. One via dropped through the ring breaks it. Leaving solder mask over it adds its own leakage and surface charge. And it does nothing for noise coupling; that is the job of the ground guard trace in [[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]], a different mechanism.

**Nearest thing you already know.** It is a moat kept at exactly the water level of the pond inside it: whatever seeps in falls into the moat and never reaches the pond. It stops at gravity: board leakage flows along the surface, through the laminate and between layers, so the guard is a 3-D shell whose level an amplifier must hold.

## Notes

Both sources are TI datasheets; they agree on the mechanism and the three-dimensional guard. National Semiconductor's AN-241, the classic reference, was not fetched. The guard sits inside the analogue region of [[Mixed-signal grounding: one plane, partitioned, with AGND and DGND joined at the converter]]; the node usually feeds [[ADC basics]]; the mask opening and cleaning go on the fab notes of [[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]].

## Sources

- [TI OPA928 and LMC6035 datasheets, guarding sections](sources/pcb-layout/ti-guard-rings-opa928-lmc6035.md)
