---
slug: eft-burst-iec-61000-4-4
name: "Electrical fast transients per IEC 61000-4-4"
subjects: [power-electronics-and-protection]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Surge immunity per IEC 61000-4-5: the combination wave]]"]
causes: []
neighbour: ["[[ESD immunity per IEC 61000-4-2: contact and air discharge]]", "[[Common-mode and differential-mode noise and the input filter]]", "[[IEC 60945: what maritime equipment must survive beyond the generic standard]]", "[[Grounding and shielding]]"]
same_principle: []
analogy:
  - target: "[[Hail on a roof: thousands of tiny impacts rather than one boulder]]"
    breaks_where: "hail damages by accumulated dents; EFT pulses carry almost no energy and damage nothing, they upset by coupling fast edges into logic, so the failure is a reset or a corrupted bit, not a hole"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what it imitates and how the test is defined: 'arcs generated when actuating electrical contacts', the bounce of relays and switches on inductive loads, which put bursts of very fast pulses onto nearby cables; IEC 61000-4-4 uses pulses of 5 ns rise and 50 ns width, repeated at 5 kHz or 100 kHz in bursts of 15 ms every 300 ms, at 0.5, 1, 2 or 4 kV, applied for minutes per polarity (the marine version: 2 kV on power ports, 1 kV on signal and control ports, 5 minutes each polarity)."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it is the crackle a relay makes when it opens, fed onto your cables as thousands of tiny fast spikes'"
  - id: c2
    slot: mechanism
    text: "Explains how it couples and why it upsets rather than destroys: on signal lines the bursts are injected through a capacitive coupling clamp, a metal trough a metre long around the cable, so the pulses arrive in common mode through capacitance, not through the conductors; each 50 ns pulse carries negligible energy, so the hazard is not a burnt part but a fast edge that a clock, reset or data input mistakes for a signal; the remedies are therefore common-mode chokes and ferrites, filtering on inputs, a solid chassis ground for the fast return, and firmware that tolerates a corrupted frame, with performance criterion B allowing a self-recovering upset but no change of state or stored data."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/wikipedia-emc-immunity-bundle.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Places it against its neighbours by time and energy: ESD is a single nanosecond-scale event with tens of amperes, where inductance in the clamp path decides; surge is a microsecond-scale, kiloampere-capable event where the clamp's energy rating decides; EFT is nanosecond pulses in long repetitive bursts with almost no energy, where filtering and grounding decide; so a TVS sized for surge does nothing useful against EFT, while a ferrite that is useless against surge is the EFT cure, and the three standards are listed together as the three surge families for exactly this reason (ST AN4275)."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/st-an4275-iec61000-4-5-overview.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it is defined against [[Surge immunity per IEC 61000-4-5: the combination wave]] and sits beside [[ESD immunity per IEC 61000-4-2: contact and air discharge]]; its coupling is the common mode of [[Common-mode and differential-mode noise and the input filter]]; its cure is [[Grounding and shielding]]; and its levels for ships are set in [[IEC 60945: what maritime equipment must survive beyond the generic standard]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md
    source_confidence: solid
  - id: m1
    text: "'EFT bursts destroy input circuitry just as surges do'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/st-an4275-iec61000-4-5-overview.md
    source_confidence: solid
  - id: m2
    text: "'EFT reaches the circuit through the wires, so a series diode or fuse stops it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/wikipedia-emc-immunity-bundle.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A PLC resets whenever a nearby contactor opens, though it passes its surge and ESD tests, and the resets stop when the sensor cable is passed through a ferrite. Explain which phenomenon this is and why the ferrite works where the input TVS did nothing."
  - lens: what_if
    text: "If the burst repetition were changed from 5 kHz to 100 kHz at the same voltage, what changes in the stress on the equipment, and why does the standard offer both?"
  - lens: why_not
    text: "Why not test fast-transient immunity with one big pulse of the same total energy, which would be simpler?"
---

# Electrical fast transients per IEC 61000-4-4

**In one breath.** EFT (electrical fast transient) is the test for the crackle a relay or contactor makes when it switches an inductive load: bursts of tiny, very fast pulses that reset your processor rather than burn anything. You fix it with ferrites and grounding, not with a bigger clamp.

**Why it exists.** Open a contact on a motor or a coil and it arcs and bounces. Each bounce throws a sharp edge onto every cable nearby. A PLC (programmable logic controller) next to a contactor can reset every time the contactor opens, even though it passed its surge and ESD tests. The standard reproduces that so you find the weakness on the bench.

**How it works.** The generator fires pulses with a 5 ns rise and 50 ns width, repeated at 5 kHz or 100 kHz, in 15 ms bursts every 300 ms, at levels from 0.5 to 4 kV. It runs for minutes per polarity. Power ports get the pulses directly. Signal and control cables are laid in a capacitive coupling clamp, a metal trough about a metre long, so the pulses arrive in common mode through capacitance rather than through the wires. Each pulse carries almost no energy. The danger is a clock, reset or data input that mistakes a fast edge for a real signal.

**Where it breaks.** People size a TVS for surge and expect it to cover EFT. It does not: the energy is negligible and the edges come in through capacitance, so a series diode or fuse never sees them. The cure is the opposite kit: common-mode chokes and ferrites, input filtering, a solid chassis ground for the fast return (see [[Grounding and shielding]]), and firmware that shrugs off a corrupted frame. The pass mark allows a self-recovering upset but no change of state or lost data. That is the common mode of [[Common-mode and differential-mode noise and the input filter]] showing up as an immunity problem.

**Nearest thing you already know.** It is hail on a roof: thousands of small impacts instead of one boulder. The analogy breaks on damage: hail dents the roof, but EFT pulses damage nothing; they upset logic, so the failure is a reset or a flipped bit, not a hole.

## Notes

The standard is paywalled; the pulse and burst parameters are taken from the IACS UR E10 table that cites it (marine levels: 2 kV on power ports, 1 kV on signal and control ports, 5 minutes per polarity, performance criterion B), with Wikipedia and the VDE table of contents confirming the 5/50 ns waveform and the 5/100 kHz repetition. ST AN4275 groups ESD, EFT and surge as three families split by time and energy scale: [[ESD immunity per IEC 61000-4-2: contact and air discharge]] is one nanosecond-scale hit, [[Surge immunity per IEC 61000-4-5: the combination wave]] is microsecond-scale and energetic. Ship levels are set in [[IEC 60945: what maritime equipment must survive beyond the generic standard]].

## Sources

- [IACS UR E10: marine type-approval tests](sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md)
- [Wikipedia bundle: IEC 61000-4-x and shielding](sources/power-electronics-and-protection/wikipedia-emc-immunity-bundle.md)
- [ST AN4275: IEC 61000-4-5 overview (the three surge families)](sources/power-electronics-and-protection/st-an4275-iec61000-4-5-overview.md)
