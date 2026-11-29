---
slug: power-loss-and-energy-conservation
name: "Where the lost power goes: energy conservation in power conversion"
subjects: [power-electronics-and-protection]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Maximum power transfer and the matched termination]]"]
causes: []
neighbour: ["[[Thermal resistance and junction temperature as the limit]]", "[[The linear regulator and the LDO: dropout, dissipation and PSRR]]", "[[Switching versus linear regulation: efficiency against ripple, noise and complexity]]", "[[The TVS diode: breakdown, clamping voltage and peak pulse power]]"]
same_principle: ["[[The power amplifier: linearity against efficiency]]"]
analogy:
  - target: "[[A water bill where every litre that never reached the tap leaked somewhere in the pipes]]"
    breaks_where: "water lost from a pipe is gone; lost electrical power is not gone but turns into heat inside the box, which must then be carried away, so the accounting has a second half the water bill lacks"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why accounting for lost power is the first question in any supply or protection design: the input delivers a power Pin, the load receives Pout, and the difference does not vanish but is dissipated as heat in whatever stands between them; in a linear regulator that is simply (Vi - Vo) x Io (TI SLVA079), so dropping 12 V to 3.3 V at 1 A dissipates 8.7 W to deliver 3.3 W, and no small package survives that, which is why the accounting decides whether a linear stage is even possible before any part is chosen."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva079-ldo-terms.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'whatever the load does not get turns into heat in the regulator, so first work out how many watts that is'"
  - id: c2
    slot: mechanism
    text: "Names where the watts go in a switching stage and why each loss exists: conduction loss I^2 x RDS(on) in the switch and I^2 x DCR in the inductor because both are resistors while conducting; the catch diode's VF x IF, which a synchronous buck replaces with a second MOSFET precisely because its drop is lower (TI SLVA057); switching loss because voltage and current overlap at every edge and the gate charge is thrown away each cycle; ripple current through the capacitor's ESR; and the controller's own quiescent current; TI's sizing formula D = VOUT / (VIN x eta) builds this in because 'the converter also has to deliver the energy dissipated' (SLVA477)."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Extends the same accounting to transients and shows why it sets the size of protection parts: a TVS clamping a 24 A, 8/20 us surge at 54 V absorbs about 1.3 kW for tens of microseconds and, because 'all of the energy is initially stored internally as heat', peak pulse power is rated against a named waveform and derated with temperature (TI SLVAE37: 4000 W at 25 C derating to 2000 W at 85 C), while a load-dump clamp holding 35 V at 16.5 A for hundreds of milliseconds needs a device in the 6.6 kW class; the joules decide the package, not the volts."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slvae37-surge-diode-selection.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "States the efficiency consequence and where it bites: efficiency is Pout / (Pout + Ploss), so a linear regulator's efficiency is bounded by Vo / Vi whatever the load (SLVA079: 73 percent at 4.5 V in for a 3.3 V output, 82.5 percent at 4 V in), whereas a switching stage's losses are fixed and resistive terms that fall as the drop no longer matters; and the lost fraction counts twice, once as battery energy not delivered and once as heat that raises the junction temperature through the thermal resistance, which is why TI assumes 90 percent for a buck and 80 percent for a boost when sizing the stage."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva079-ldo-terms.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the principle to the graph: [[Maximum power transfer and the matched termination]] is its first instance, since at the matched point half the power is lost in the source and that is why a supply is designed for a near-zero source impedance rather than a match; [[Thermal resistance and junction temperature as the limit]] turns the lost watts into degrees; [[The linear regulator and the LDO: dropout, dissipation and PSRR]] and [[Switching versus linear regulation: efficiency against ripple, noise and complexity]] are the two answers to where the drop goes; [[The TVS diode: breakdown, clamping voltage and peak pulse power]] is the transient form; and [[The power amplifier: linearity against efficiency]] is the same accounting at radio frequency."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/wikipedia-matching-and-smith-chart.md
    source_confidence: solid
  - id: m1
    text: "'a linear regulator only wastes its quiescent current; the rest of the input power reaches the load'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva079-ldo-terms.md
    source_confidence: solid
  - id: m2
    text: "'a switching regulator is lossless because its switch is always either fully on or fully off'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva057-buck-power-stages.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 24 V industrial input feeds a 5 V, 2 A rail through a single regulator IC in a small surface-mount package, and the part reaches 150 C within a minute on the bench although the load current is inside its rating. Account for every watt and say what the designer got wrong."
  - lens: what_if
    text: "If the switching frequency of a buck converter were doubled with everything else unchanged, which loss terms change, in which direction, and why does the inductor get smaller at the same time?"
  - lens: why_not
    text: "Why not clamp an automotive load dump with the same small part that protects a signal line against a lightning-induced surge, when both are rated in kilowatts?"
---

# Where the lost power goes: energy conservation in power conversion

**In one breath.** Power in minus power out is heat, somewhere in your box. Every supply and every protection circuit starts with that accounting, before you pick a single part.

**Why it exists.** Drop 12 V to 3.3 V at 1 A through a linear regulator and you burn 8.7 W to deliver 3.3 W. No small package survives that. The power did not vanish; it went into whatever sits between source and load. If you skip the accounting you find out on the bench when a regulator hits 150 C inside a minute.

**How it works.** In a linear regulator the loss is simple: the drop times the current, so efficiency can never beat output over input. In a switching stage the watts go to several places. The switch and inductor are resistors while conducting. The catch diode burns its forward drop times current, which is why a synchronous buck swaps it for a second MOSFET. Every edge overlaps voltage and current, and the gate charge is thrown away each cycle. Ripple current heats the capacitor's ESR, and the controller draws its own current. TI's duty-cycle formula includes efficiency because the converter also has to deliver the energy it dissipates. Transients follow the same rule: a TVS absorbing a surge stores it as heat first, so it is rated in watts against a named pulse and derated when hot. A surge clamp absorbs about 1.3 kW for tens of microseconds; a load-dump clamp needs a 6.6 kW-class part because it holds on for hundreds of milliseconds. The joules pick the package, not the volts.

**Where it breaks.** Lost power counts twice: once as battery energy you never delivered, and once as heat pushed out through [[Thermal resistance and junction temperature as the limit]]. "A switcher is lossless because its switch is fully on or off" is wrong; conduction and switching losses are real, which is why designers assume about 90 percent for a buck and 80 percent for a boost. A linear regulator's efficiency is capped by the voltage ratio whatever the load.

**Nearest thing you already know.** It is a water bill where every litre that never reached the tap leaked somewhere in the pipes. The analogy breaks because leaked water is gone, while lost electrical power stays inside the box as heat that must be carried away. The same accounting explains why [[Maximum power transfer and the matched termination]] is a theorem about power, not efficiency: at the matched point half the power is lost in the source.

## Notes

Shared principle. The RF subject's power amplifier concept applies the same accounting (class A dissipates most of its supply power at all times); a thermal or mechanical subject, if added, should link here rather than duplicate it. Sources for the pieces: linear loss and efficiency TI SLVA079; D = VOUT / (VIN x eta) TI SLVA477; TVS heat and derating TI SLVAE37 (4000 W at 25 C to 2000 W at 85 C).

## Sources

- [TI SLVA079: LDO terms and definitions](sources/power-electronics-and-protection/ti-slva079-ldo-terms.md)
- [TI SLVA477C and SLVA372D: buck and boost power-stage calculations](sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md)
- [TI SLVA057: buck power stages](sources/power-electronics-and-protection/ti-slva057-buck-power-stages.md)
- [TI SLVAE37: how to select a surge diode](sources/power-electronics-and-protection/ti-slvae37-surge-diode-selection.md)
- [Wikipedia bundle: matching and the Smith chart (maximum power transfer)](sources/rf-engineering/wikipedia-matching-and-smith-chart.md)
