---
slug: tvs-diode-clamping
name: "The TVS diode: breakdown, clamping voltage and peak pulse power"
subjects: [power-electronics-and-protection]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Where the lost power goes: energy conservation in power conversion]]"]
causes: []
neighbour: ["[[Surge immunity per IEC 61000-4-5: the combination wave]]", "[[ESD immunity per IEC 61000-4-2: contact and air discharge]]", "[[Automotive transients: load dump and cold crank]]", "[[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]", "[[Thermal resistance and junction temperature as the limit]]", "[[CAN: differential bus with dominant and recessive arbitration]]"]
same_principle: []
analogy:
  - target: "[[A pressure relief valve that cracks open at a set pressure and vents hard enough to hold the pipe below its rating]]"
    breaks_where: "a relief valve holds a nearly constant pressure; a TVS's clamp voltage rises with current through its dynamic resistance, and the valve never has to hold the vented steam as heat inside its own body"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what the part does and names its three voltages correctly: it protects against overvoltage by 'shunting excess current when the induced voltage exceeds the avalanche breakdown potential' and 'automatically resets when the overvoltage goes away'; the reverse standoff (working) voltage VRWM is 'the voltage below which no significant conduction occurs' and must sit above the circuit's normal maximum to avoid leakage, the breakdown voltage VBR is where it starts to conduct, and the clamping voltage VCLAMP is what the protected circuit actually sees at the rated surge current; it is faster than a varistor (which degrades and needs fusing) or a gas tube (slow, 50 to 2500 surges), and it comes unidirectional or bidirectional."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/wikipedia-protection-bundle.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it does nothing until the voltage gets too high, then it conducts hard and holds the line down, and the number that matters is how far down'"
  - id: c2
    slot: mechanism
    text: "Explains why the clamp voltage, not the breakdown, is the design number: 'All diodes have some internal resistance', so VCLAMP = VBR + ISURGE x RDYN, and 'If VCLAMP violates the absolute maximum voltage of your input circuitry system, failures can occur even if the TVS diode is shunting current'; TI's worked example shows an SMAJ33A at 24 A clamping at 59.8 V nominal and, with the breakdown temperature coefficient of 10 x 10^-4 per C, 63.4 V at 85 C against a 60 V absolute maximum, failing, while a lower-RDYN part clamps at 54 V and a 60 milliohm flat-clamp device at 39 V; and because the diode's power is IPP x VCLAMP, lower RDYN both protects better and dissipates less (936 W against 1543 W for the same 24 A pulse)."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slvae37-surge-diode-selection.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the rating rules and their physics: peak pulse current and power are specified against a named waveform, 8/20 us for IEC 61000-4-5 or 10/1000 us for telecom, and 'It is worthless to choose a protection defined by a 10/1000 us surge ... when the standard requires to comply with 8/20 us'; the energy is stored as heat in the die, so the rating is derated with temperature (roughly halved at 85 C) and long pulses such as a 400 ms load dump need devices in the kilowatt-for-milliseconds class; capacitance loads high-speed lines (0.13 to 0.3 pF for antenna parts, 10 pF acceptable for audio); and leakage near VRWM wastes battery current."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/st-an4275-iec61000-4-5-overview.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains that placement is part of the device: the voltage at the protected node is VESD = Vbr + RDYN x I + L x di/dt, and for an ESD edge the inductance of a few millimetres of trace or a via can add tens of volts, so the TVS goes beside the connector with the shortest possible path to ground, the protected IC sits far behind it, and a TVS at the input of the equipment 'has to withstand the complete surge' while one mid-board sees a different, smaller pulse; a series impedance in front of the clamp shares the current and lets a smaller part survive."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it requires [[Where the lost power goes: energy conservation in power conversion]] because the joules decide its size; it is the clamp in [[Surge immunity per IEC 61000-4-5: the combination wave]], [[ESD immunity per IEC 61000-4-2: contact and air discharge]] and [[Automotive transients: load dump and cold crank]]; it is one stage of [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]; [[Thermal resistance and junction temperature as the limit]] derates it; and the 24 V working-voltage parts on [[CAN: differential bus with dominant and recessive arbitration]] lines show the standoff rule in a bus that may be miswired to the battery."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
  - id: m1
    text: "'a TVS holds the line at its breakdown voltage during the surge'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slvae37-surge-diode-selection.md
    source_confidence: solid
  - id: m2
    text: "'a 1500 W TVS can absorb any 1500 W pulse regardless of its duration'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/st-an4275-iec61000-4-5-overview.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 24 V input rated to 40 V absolute maximum is protected by a 33 V TVS and still fails the 1 kV, 42 ohm surge test at 85 C although the diode survives. Walk through the numbers that explain the failure and what to change."
  - lens: what_if
    text: "If the same TVS were moved from a 24 V power input to a 100 Mbit/s Ethernet pair, which of its parameters would start to matter that did not before, and why?"
  - lens: why_not
    text: "Why not use a metal-oxide varistor everywhere, since it absorbs more energy per unit cost than a TVS?"
---

# The TVS diode: breakdown, clamping voltage and peak pulse power

**In one breath.** A TVS (transient voltage suppression) diode sits across a line, does nothing in normal use, and avalanches to dump current to ground when a spike comes in. The number that matters is not where it starts conducting but how high the voltage climbs while it is conducting.

**Why it exists.** Surges, ESD and load dumps push voltages your parts cannot take, and you need something that shunts the excess fast. A varistor degrades and needs fusing; a gas tube is slow and survives a limited number of hits. The TVS is fast, resets cleanly, and comes in one-way or two-way versions.

**How it works.** Keep three voltages apart. Standoff is the voltage below which it barely conducts; it must sit above your circuit's normal maximum, or it leaks. Breakdown is where it starts to conduct. Clamping voltage is what your circuit actually sees at the surge current: breakdown plus current times the diode's dynamic resistance. In TI's example a 33 V part at 24 A clamps at about 60 V. Breakdown rises with temperature, so at 85 C it is 63.4 V against a 60 V absolute maximum, and the circuit dies while the diode survives. Lower dynamic resistance fixes it, clamping at 54 V, or 39 V for a flat-clamp part, and heats the diode less.

**Where it breaks.** Ratings are tied to a waveform. A part rated for a 10/1000 us telecom pulse tells you nothing useful for an 8/20 us surge test. The energy ends up as heat in the die, so the rating roughly halves at 85 C, per [[Thermal resistance and junction temperature as the limit]]. A "1500 W" part cannot take a 1500 W pulse of any length: a 400 ms load dump needs a much bigger device. Capacitance loads fast lines; leakage drains batteries. Placement is part of the part. A few millimetres of trace or one via adds tens of volts on an ESD edge, so put it beside the connector with the shortest path to ground. A series impedance in front shares the current and lets a smaller part survive. The joules, per [[Where the lost power goes: energy conservation in power conversion]], decide its size.

**Nearest thing you already know.** It is a pressure relief valve that cracks open at a set pressure and vents hard to keep the pipe below its rating. The analogy breaks twice: the TVS's clamp voltage rises with current instead of holding steady, and it must hold the vented energy as heat inside its own body.

## Notes

No user notes yet. Worked example: TI SLVAE37 (SMAJ33A, breakdown coefficient 10 x 10^-4 per C, 936 W against 1543 W for the same 24 A pulse). 8/20 us is the IEC 61000-4-5 waveform; the warning against 10/1000 us ratings is ST AN4275. It is the clamp in [[Surge immunity per IEC 61000-4-5: the combination wave]], [[ESD immunity per IEC 61000-4-2: contact and air discharge]] and [[Automotive transients: load dump and cold crank]].

## Sources

- [TI SLVAE37: How to select a surge diode](sources/power-electronics-and-protection/ti-slvae37-surge-diode-selection.md)
- [ST AN4275: IEC 61000-4-5 overview (protection devices)](sources/power-electronics-and-protection/st-an4275-iec61000-4-5-overview.md)
- [Wikipedia bundle: TVS diode, fuse, load dump](sources/power-electronics-and-protection/wikipedia-protection-bundle.md)
- [TI system-level ESD guide and ESD layout guide](sources/power-electronics-and-protection/ti-esd-protection-guides.md)
