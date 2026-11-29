---
slug: surge-immunity-iec-61000-4-5
name: "Surge immunity per IEC 61000-4-5: the combination wave"
subjects: [power-electronics-and-protection]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The TVS diode: breakdown, clamping voltage and peak pulse power]]"]
causes: []
neighbour: ["[[ESD immunity per IEC 61000-4-2: contact and air discharge]]", "[[Electrical fast transients per IEC 61000-4-4]]", "[[Automotive transients: load dump and cold crank]]", "[[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]", "[[IEC 60945: what maritime equipment must survive beyond the generic standard]]", "[[Power over Ethernet]]"]
same_principle: []
analogy:
  - target: "[[A storm-surge test for a sea wall: a defined wave, repeated a set number of times from each direction]]"
    breaks_where: "a sea wall is tested by the water's height alone; the surge generator is defined by both an open-circuit voltage and a short-circuit current, so what the equipment actually sees depends on its own impedance and on the coupling resistor the standard inserts"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what the test imitates and how severe it is: lightning (direct strokes, induced voltages, ground currents flowing through the installation's earthing) and power-system switching (capacitor banks, inductive loads, faults) put microsecond-scale, high-energy surges onto power and signal lines; IEC 61000-4-5 models them with installation classes from 0 (25 V, well protected) through 1 (500 V), 2 (1 kV), 3 (2 kV, cables in parallel) to 4 (4 kV, outdoor cables with power), and 'Starting at a 500 V surge, it is generally required to protect the equipment with a specific device'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/st-an4275-iec61000-4-5-overview.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it is the standard that imitates a nearby lightning strike or a big switch opening, a short but very energetic kick on the cable'"
  - id: c2
    slot: mechanism
    text: "Describes the generator and the coupling, which decide the current the protection must carry: a combination wave generator gives a 1.2/50 us open-circuit voltage and an 8/20 us short-circuit current with an effective 2 ohm source; the surge is coupled line-to-line through the bare 2 ohm (differential mode, modelling the mains itself), line-to-earth on power ports through 12 ohm (10 + 2, the mains to ground), and on all other lines through 42 ohm (40 + 2), so a 1 kV test means 500 A into a short at 2 ohm, 84 A at 12 ohm and 24 A at 42 ohm; a decoupling network keeps the surge off the mains, pulses come no faster than one per minute, five of each polarity, and the pass criterion is B, a self-recovering upset with no change of state or data."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/st-an4275-iec61000-4-5-overview.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains how a front end survives it as three elements working together: the TVS must have an 8/20 us peak pulse current above the coupled current and a clamping voltage below the circuit's maximum; a series impedance between the port and the clamp (resistor, inductor, fuse resistance, PTC) converts the generator's current into a smaller clamp current and shares the energy, which is what lets a small part pass a 42 ohm signal-line test; and bulk capacitance after the clamp absorbs the charge that gets through, dV = Q / C, so the converter behind sees a bump rather than a spike; 'If the protection device is directly located at the input of the equipment, the protection device has to withstand the complete surge'."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slvae37-surge-diode-selection.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Lists why designs still fail with a clamp fitted: the clamp voltage at the test current and at temperature exceeds the absolute maximum (SLVAE37's 63.4 V against 60 V); the part was rated for 10/1000 us rather than 8/20 us; its power rating was read at 25 C; the fuse in front opened on the surge because its I2t was too small; or the test level the product-family standard demands was missed, the marine standard asking 1 kV line-to-earth and 0.5 kV line-to-line on AC and DC power ports."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it requires [[The TVS diode: breakdown, clamping voltage and peak pulse power]]; it is integrated in [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]; its neighbours are [[ESD immunity per IEC 61000-4-2: contact and air discharge]] (nanoseconds, little energy, inductance-dominated) and [[Electrical fast transients per IEC 61000-4-4]] (repetitive, low energy, upset not damage), while [[Automotive transients: load dump and cold crank]] is the same clamping problem with a thousand times the duration; [[IEC 60945: what maritime equipment must survive beyond the generic standard]] sets its level for ships; and the 42 ohm signal-line case is what [[Power over Ethernet]] port protection is sized for."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/st-an4275-iec61000-4-5-overview.md
    source_confidence: solid
  - id: m1
    text: "'the 1 kV surge level means the equipment sees 1 kV across its input'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/st-an4275-iec61000-4-5-overview.md
    source_confidence: solid
  - id: m2
    text: "'a device rated for 8 kV ESD will also pass a 1 kV surge because 8 kV is bigger'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A sensor's RS-485 port passes the 1 kV surge test on its power pins but the transceiver dies on the signal pins at the same level, although the same TVS part protects both. Explain what differs between the two tests and what the numbers say about the fix."
  - lens: what_if
    text: "If the surge test level on a power port were raised from class 2 to class 3, what changes in the peak current the clamp must carry, the energy it absorbs and the clamping voltage the circuit will see?"
  - lens: why_not
    text: "Why not protect against surge with a large input capacitor alone, since a capacitor absorbs charge and smooths voltage?"
---

# Surge immunity per IEC 61000-4-5: the combination wave

**In one breath.** The surge test hits your power and signal ports with a lightning-style pulse lasting tens of microseconds and carrying real energy. The headline voltage matters less than the current the test setup pushes into your clamp.

**Why it exists.** Lightning strikes nearby, induces voltages in cables or pushes current through the building's earth. Utilities switch capacitor banks and big inductive loads, and faults happen. All of that lands on your lines as microsecond-scale, high-energy surges. The standard grades installations from well protected (25 V) up to outdoor cables run with power (4 kV). From about 500 V up, you generally need a dedicated protection device.

**How it works.** A combination wave generator produces a 1.2/50 us voltage into an open circuit and an 8/20 us current into a short, from an effective 2 ohm source. How it is coupled sets the current. Line-to-line on power ports it goes through the bare 2 ohm, line-to-earth through 12 ohm, and on signal lines through 42 ohm. So a 1 kV test means 500 A, 84 A or 24 A, depending on the port. Five pulses per polarity, no faster than one a minute, and a self-recovering upset is allowed. Surviving takes three parts together. [[The TVS diode: breakdown, clamping voltage and peak pulse power]] must carry the coupled current at the 8/20 us rating and clamp below your circuit's maximum. A series impedance in front shares the current, which is how a small part passes the 42 ohm test. Bulk capacitance after the clamp turns the remaining charge into a small bump.

**Where it breaks.** "1 kV surge means the input sees 1 kV" is wrong; what the circuit sees is the clamp voltage at the coupled current. Designs with a clamp still fail. The clamp voltage at test current and temperature can exceed the absolute maximum, like 63.4 V against 60 V. The part may be rated for a 10/1000 us telecom pulse instead of 8/20 us, or its power read at 25 C. The fuse in front can open on the surge because its I2t was too small. An ESD rating is no guide either: [[ESD immunity per IEC 61000-4-2: contact and air discharge]] is nanoseconds and little energy. At the other extreme, [[Automotive transients: load dump and cold crank]] is the same clamping problem a thousand times longer.

**Nearest thing you already know.** It is a storm-surge test for a sea wall: a defined wave, repeated a set number of times from each direction. The analogy breaks because the wave here is defined by both voltage and current, so what your equipment sees depends on its own impedance and on the coupling resistor the standard inserts.

## Notes

The standard itself is paywalled; the generator and coupling come from ST's AN4275 and Wikipedia, the pulse count and marine levels from IACS UR E10 (1 kV line-to-earth, 0.5 kV line-to-line on power ports, criterion B), which cites IEC 61000-4-5 as its procedure. The 63.4 V example is TI SLVAE37. Installation classes 0 to 4 run 25 V, 500 V, 1 kV, 2 kV, 4 kV. It sits inside [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]; its other neighbours are [[Electrical fast transients per IEC 61000-4-4]], [[IEC 60945: what maritime equipment must survive beyond the generic standard]] and [[Power over Ethernet]].

## Sources

- [ST AN4275: IEC 61000-4-5 standard overview](sources/power-electronics-and-protection/st-an4275-iec61000-4-5-overview.md)
- [TI SLVAE37: How to select a surge diode](sources/power-electronics-and-protection/ti-slvae37-surge-diode-selection.md)
- [Wikipedia bundle: IEC 61000-4-x and shielding](sources/power-electronics-and-protection/wikipedia-emc-immunity-bundle.md)
- [IACS UR E10: marine type-approval tests](sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md)
- [TI system-level ESD guide](sources/power-electronics-and-protection/ti-esd-protection-guides.md)
