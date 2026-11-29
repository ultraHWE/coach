---
slug: protection-robustness-vs-voltage-drop
name: "Protection robustness against voltage drop"
subjects: [power-electronics-and-protection]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]", "[[Reverse-polarity protection: diode versus ideal-diode MOSFET]]"]
causes: []
neighbour: ["[[Where the lost power goes: energy conservation in power conversion]]", "[[The TVS diode: breakdown, clamping voltage and peak pulse power]]", "[[The linear regulator and the LDO: dropout, dissipation and PSRR]]", "[[Automotive transients: load dump and cold crank]]", "[[Choosing between TCP and UDP]]"]
same_principle: []
analogy:
  - target: "[[An insurance premium: the more events covered, the higher the monthly cost even in years with no claim]]"
    breaks_where: "a premium is money; here the premium is voltage headroom, watts and junction temperature paid at every instant, and some protections make the rare event survivable only by making the normal case permanently worse"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the trade and where it bites: every series protective element drops voltage and dissipates in normal operation, a diode 0.4 to 0.7 V, a MOSFET rDS(on) x I, a fuse or PTC its resistance, a surge-sharing resistor or inductor its I x R and I^2 x R, and the drop is paid at every instant for an event that may never come; it bites hardest where headroom is scarce, an alkaline pair losing a third of its 1.8 V to a diode (TI SLVA139), a 3.3 V rail that cannot afford half a volt, or a downstream LDO pushed into dropout, and where current is high so the dissipation becomes a thermal problem of its own."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva139-reverse-polarity.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'anything you put in the way to stop a fault also gets in the way of the normal current, so the protection always costs a little all the time'"
  - id: c2
    slot: mechanism
    text: "Explains the two strategies and their opposite cost profiles: a shunt clamp (TVS) costs nothing in normal operation except leakage and capacitance, but must absorb the whole transient's energy and lets the circuit see VCLAMP above the working voltage; a series element (resistor, inductor, fuse, or a linear surge-stopper FET that limits or disconnects) costs drop and heat always but reduces what the clamp must take, converting the generator's current into a smaller clamp current (SLVAE37's 1 kV at 42 ohm is 24 A only because of the 40 ohm in series); the suppressed load dump shows both at once, a 35 V clamp in the alternator plus a 40 to 45 V-rated converter behind a TVS, or a series linear stage holding 37 to 40 V."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/mccsemi-iso16750-2-load-dump.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Says which wins where: long, high-energy events (load dump, 400 ms, over 10 J) favour series limiting that keeps the clamp small; fast, low-energy events (ESD, EFT) favour shunt-only protection because a series element adds inductance and does nothing against capacitively coupled edges; high-current rails cannot afford series drops, so the ideal-diode MOSFET recovers most of the diode's cost at the price of a controller and a gate to protect; and the thermal budget decides the rest, because a series element's steady dissipation and the clamp's pulse energy both end up as junction temperature."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/mps-cold-crank-to-load-dump-primer.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it requires [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]] and [[Reverse-polarity protection: diode versus ideal-diode MOSFET]] as its instances; [[Where the lost power goes: energy conservation in power conversion]] prices the cost and [[The TVS diode: breakdown, clamping voltage and peak pulse power]] is the shunt side; the headroom it consumes is dropout in [[The linear regulator and the LDO: dropout, dissipation and PSRR]]; [[Automotive transients: load dump and cold crank]] is where clamp-versus-series is decided in anger; and the structure, paying a continuous overhead for a rare guarantee, is the same shape as [[Choosing between TCP and UDP]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slvae37-surge-diode-selection.md
    source_confidence: solid
  - id: m1
    text: "'protection is free in normal operation; it only acts during the fault'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva139-reverse-polarity.md
    source_confidence: solid
  - id: m2
    text: "'the more series elements in the input path, the safer the design'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/mps-cold-crank-to-load-dump-primer.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two teams propose front ends for a 12 V marine sensor: one uses a Schottky, a 2 ohm series resistor and a 1.5 kW TVS; the other an ideal-diode MOSFET and a 5 kW TVS with no series element. Compare what each costs at 1 A continuous and what each survives."
  - lens: what_if
    text: "If a 3.3 V input rail had to be protected to the same surge level as a 24 V one, which protective elements become unusable and why?"
  - lens: why_not
    text: "Why not make every protection a shunt clamp, so that nothing is lost in normal operation?"
---

# Protection robustness against voltage drop

**In one breath.** Every protection part you put in series with the supply costs you volts and watts all the time, to cover an event that may never happen. Good protection design is deciding which of those costs you can afford.

**Why it exists.** Protection feels free because it only "acts" during a fault. It is not. A diode drops 0.4 to 0.7 V, a MOSFET drops its on-resistance times the current, a fuse or PTC has resistance, a surge-sharing resistor burns I squared R. Where headroom is scarce, that hurts. A two-cell alkaline pack loses a third of its 1.8 V to one diode. A 3.3 V rail cannot spare half a volt, and an LDO behind it may slip into dropout, as in [[The linear regulator and the LDO: dropout, dissipation and PSRR]]. At high current the drop becomes a heat problem of its own.

**How it works.** There are two strategies with opposite costs. A shunt clamp, the [[The TVS diode: breakdown, clamping voltage and peak pulse power]], costs nothing in normal operation beyond leakage and capacitance. But it must swallow the whole transient and lets the circuit see the clamp voltage. A series element, such as a resistor, inductor, fuse or linear surge-stopper FET, costs drop and heat always, but shrinks what the clamp must take. In a surge test, 1 kV becomes only 24 A because of 40 ohms in series. The suppressed load dump uses both: a 35 V clamp in the alternator, then 40 to 45 V parts behind a TVS, or a series stage holding 37 to 40 V.

**Where it breaks.** "More series elements means safer" is wrong. Long, high-energy events like load dump, 400 ms and more than 10 J, favour series limiting so the clamp stays small. Fast, low-energy events like ESD and EFT favour shunt-only, because series parts add inductance and do nothing against capacitively coupled edges. High-current rails cannot afford series drops, so the ideal-diode MOSFET from [[Reverse-polarity protection: diode versus ideal-diode MOSFET]] wins back most of the diode's cost, at the price of a controller and a gate to protect. In the end, steady dissipation and pulse energy both land as junction temperature.

**Nearest thing you already know.** It is an insurance premium: the more events covered, the more you pay every month, claim or no claim. The analogy breaks because this premium is paid in headroom, watts and temperature at every instant, and some protections make the rare event survivable only by making the normal case permanently worse.

## Notes

No user notes yet. The "surge stopper" linear series protector is described only indirectly (MCC Semi's 37 to 40 V linear clamp range); a vendor note on such devices was not fetched. Alkaline example from TI SLVA139; the 24 A surge example from TI SLVAE37. It is decided in anger in [[Automotive transients: load dump and cold crank]] and built in [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]].

## Sources

- [TI SLVA139: Reverse current and battery protection circuits](sources/power-electronics-and-protection/ti-slva139-reverse-polarity.md)
- [MCC Semi: ISO 16750-2 load dump and TVS calculation](sources/power-electronics-and-protection/mccsemi-iso16750-2-load-dump.md)
- [MPS: From cold crank to load dump](sources/power-electronics-and-protection/mps-cold-crank-to-load-dump-primer.md)
- [TI SLVAE37: How to select a surge diode](sources/power-electronics-and-protection/ti-slvae37-surge-diode-selection.md)
