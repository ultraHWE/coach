---
slug: linear-regulator-and-ldo
name: "The linear regulator and the LDO: dropout, dissipation and PSRR"
subjects: [power-electronics-and-protection]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Thermal resistance and junction temperature as the limit]]", "[[Where the lost power goes: energy conservation in power conversion]]"]
causes: []
neighbour: ["[[Switching versus linear regulation: efficiency against ripple, noise and complexity]]", "[[The buck converter: inductor, switch, duty cycle and conduction modes]]", "[[Feedback control stability: phase margin and compensation]]", "[[Charger ICs and power-path management]]", "[[The LNA, the noise-figure cascade and receiver sensitivity]]"]
same_principle: []
analogy:
  - target: "[[A valve throttling a high-pressure main down to tap pressure]]"
    breaks_where: "the valve dissipates the pressure drop in the water and can always open fully; an LDO needs a minimum drop (the dropout) to keep regulating, and below it the pass element is just a resistor and the output follows the input"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what the part is for and what its defining number means: a load needs a steady rail from a higher, noisier, varying source, so a pass element in series is controlled by a loop that compares the output with a reference; the drop across the pass element is dissipated; and the dropout voltage is 'the input-to-output differential voltage at which the circuit ceases to regulate against further reductions in input voltage', where the pass element 'is simply a resistor' so V_dropout = Io x Ron (350 mV at 1 A for TI's TPS76733, which regulates only above 3.65 V in and is nonfunctional below about 2 V)."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva079-ldo-terms.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it is a smart resistor that burns off the extra volts, and it needs a little extra on top to keep control'"
  - id: c2
    slot: mechanism
    text: "Explains power supply rejection as a frequency-dependent property of the loop, not a fixed number: PSRR 'measures the LDO regulator's ability to prevent the regulated output voltage fluctuating caused by input voltage variations' over the whole spectrum; it is strong (about -60 dB) at low frequency where loop gain is high and falls toward nothing past about 1 MHz as the gain runs out, so an LDO after a switching converter removes mains hum and low-frequency bounce but the converter's own ripple sits in the 100 kHz to 1 MHz band 'where the figure does not seem to show a good PSRR performance', and only low ESR, large output and bypass capacitance help there."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva079-ldo-terms.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the dissipation limit with its numbers and the choice it implies: PD = (Vi - Vo) x Io, efficiency at best Vo / Vi (73 percent at 4.5 V in for 3.3 V out), and the package allows only PD(max) = (TJmax - TA) / R_thetaJA, so a linear stage is the right answer when the drop times the current is small, when the current is small, or when noise and transient cleanliness matter more than the watts, and the wrong one when the drop is large at any real current."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva079-ldo-terms.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the output-capacitor stability window and quiescent current as the two traps: older LDOs are stable only if the compensation series resistance (the capacitor's ESR plus any added resistor) lies in a band, 0.2 to 9 ohm for the TPS763xx with 4.7 uF, the 'tunnel of death', because the ESR zero is part of the loop compensation, so a low-ESR ceramic can make a tantalum-designed part oscillate unless the regulator is specified ceramic-stable; and quiescent current is nearly constant for a MOS pass element but rises with load for a bipolar one, which matters for battery life at light load (17 uA in the TPS76933 example)."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva079-ldo-terms.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it requires [[Thermal resistance and junction temperature as the limit]] and [[Where the lost power goes: energy conservation in power conversion]] to be sized; it is chosen against [[The buck converter: inductor, switch, duty cycle and conduction modes]] in [[Switching versus linear regulation: efficiency against ripple, noise and complexity]]; its ESR window is the simplest instance of [[Feedback control stability: phase margin and compensation]]; a linear charger such as the BQ2407x in [[Charger ICs and power-path management]] is an LDO with a current limit and the cell as its load; and its noise and PSRR are why it feeds the clean rails of [[The LNA, the noise-figure cascade and receiver sensitivity]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-bq24075-charger-power-path.md
    source_confidence: solid
  - id: m1
    text: "'an LDO regulates with any input voltage above its output voltage'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva079-ldo-terms.md
    source_confidence: solid
  - id: m2
    text: "'an LDO after a switching regulator removes all of the switching ripple'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva079-ldo-terms.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 1.8 V regulator fed from a 3.3 V buck output switching at 1 MHz shows the switching ripple almost unattenuated on its output, while a 50 Hz hum on the input disappears completely. Explain what the regulator is and is not doing, and what would fix the ripple."
  - lens: what_if
    text: "If the output capacitor of an older regulator were swapped from a 4.7 uF tantalum to a 4.7 uF ceramic of the same value and voltage rating, what could change about the regulator's behaviour and why?"
  - lens: why_not
    text: "Why not use a linear regulator everywhere, given that it is cheaper, quieter and simpler than a switcher?"
---

# The linear regulator and the LDO: dropout, dissipation and PSRR

**In one breath.** A linear regulator is a transistor in series with the load, throttled by a loop so the output stays put. Whatever voltage it drops, times the current, turns into heat; an LDO is just one that keeps regulating with very little headroom.

**Why it exists.** Your load wants a steady rail, but the source is higher, noisier and wanders. The simplest fix is a pass element in series, with an amplifier comparing the output against a reference and opening or closing it. No inductor, no switching noise. The cost is in [[Where the lost power goes: energy conservation in power conversion]]: the drop across the pass element is burned, so efficiency can never beat output over input. At 4.5 V in and 3.3 V out that is 73 percent.

**How it works.** The loop drives the pass element harder as the input falls. Dropout is the point where it cannot drive any harder: the pass element is fully on, acts as a plain resistor, and the output simply follows the input down. An LDO uses a pass element that stays a low resistance, so dropout is small, for example 350 mV at 1 A. The loop also rejects ripple on the input, and that rejection (PSRR, power supply rejection ratio) comes from loop gain. So it is strong at low frequency, about 60 dB, and fades toward nothing above about 1 MHz.

**Where it breaks.** Three traps. First, heat: drop times current must fit what the package can shed, set by [[Thermal resistance and junction temperature as the limit]]. A big drop at any real current rules a linear stage out. Second, PSRR: an LDO after a switcher wipes out mains hum but barely touches the switcher's own ripple at 100 kHz to 1 MHz; only output and bypass capacitance help there. Third, stability: older LDOs need the output capacitor's ESR inside a window, the "tunnel of death", because that ESR is part of the loop compensation. Swap a tantalum for a ceramic and the part can oscillate, which is the simplest case of [[Feedback control stability: phase margin and compensation]]. Watch quiescent current too: steady for a MOS pass element, rising with load for a bipolar one.

**Nearest thing you already know.** It is a valve throttling a high-pressure main down to tap pressure. The analogy breaks at the bottom: a valve can always open fully, but an LDO needs a minimum drop to keep regulating, and below it the output just follows the input.

## Notes

No user notes yet. Modern ceramic-stable LDOs move the compensation inside the part; the ESR-window criterion describes the classic case and the reason it mattered. Example numbers from TI SLVA079 (TPS76733 dropout; 0.2 to 9 ohm window for the TPS763xx with 4.7 uF). It is weighed against [[The buck converter: inductor, switch, duty cycle and conduction modes]] in [[Switching versus linear regulation: efficiency against ripple, noise and complexity]].

## Sources

- [TI SLVA079: Understanding the terms and definitions of LDO voltage regulators](sources/power-electronics-and-protection/ti-slva079-ldo-terms.md)
- [TI BQ2407x datasheet: linear charger with power path](sources/power-electronics-and-protection/ti-bq24075-charger-power-path.md)
- [TI SPRA953D: thermal metrics](sources/power-electronics-and-protection/ti-spra953-thermal-metrics.md)
