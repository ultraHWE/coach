---
slug: switching-vs-linear-regulation
name: "Switching versus linear regulation: efficiency against ripple, noise and complexity"
subjects: [power-electronics-and-protection]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The linear regulator and the LDO: dropout, dissipation and PSRR]]", "[[The buck converter: inductor, switch, duty cycle and conduction modes]]"]
causes: []
neighbour: ["[[Where the lost power goes: energy conservation in power conversion]]", "[[Thermal resistance and junction temperature as the limit]]", "[[Common-mode and differential-mode noise and the input filter]]", "[[Charger ICs and power-path management]]"]
same_principle: ["[[The power amplifier: linearity against efficiency]]"]
analogy:
  - target: "[[A dimmer that burns off the excess as heat against one that chops the mains rapidly]]"
    breaks_where: "the chopping dimmer has no filter because the lamp averages the pulses itself; a switching regulator must add an inductor and capacitor to do the averaging, and that filter is where its ripple, size and loop-stability problems come from"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the trade in one line with its physics: a linear regulator dissipates the whole drop, (Vi - Vo) x Io, so its efficiency can never exceed Vo / Vi (TI SLVA079), while a switching regulator stores energy and transfers it, so its losses come only from imperfections (RDS(on), diode drop, switching, ESR) and sit at 85 to 95 percent almost regardless of the drop (TI SLVA477 assumes 90 percent for a buck); the decision therefore starts from the product of drop and current and the package that must absorb it."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva079-ldo-terms.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the linear one is quiet and simple but burns the difference as heat; the switching one saves the energy but is noisy and fiddly'"
  - id: c2
    slot: mechanism
    text: "Lists what switching costs and why each cost is intrinsic: the output carries ripple at the switching frequency and its harmonics; the input current of a buck is discontinuous, so conducted emissions appear 'due to the switching actions of the semiconductor devices and resulting discontinuous currents' and an input filter is usually needed to meet the limits (TI AN-2162); the fast edges and the hot loop radiate; the inductor and capacitors take space and cost; a feedback loop must be compensated for the chosen L and C; and the noise it puts on the rail is exactly in the 100 kHz to 1 MHz band where an LDO's rejection is weakest."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-snva489-conducted-emi.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Gives the working rule and its exceptions: go linear when drop times current fits the package (a few hundred milliwatts in a small part), when the current is tiny so a 17 uA quiescent LDO beats a switcher's own overhead, or when a clean, low-noise rail matters (references, radios, ADCs); go switching when the drop is large at any real current or when battery life is the product; and expect the hybrid, a buck set just above the LDO's dropout feeding an LDO, when both efficiency and cleanliness are wanted, accepting that the LDO cleans only the low-frequency part and capacitors must do the rest."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva079-ldo-terms.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Shows the trade decided the other way in a familiar part: a single-cell linear charger such as the BQ2407x accepts (VIN - VBAT) x ICHG of dissipation (up to about 3 W at 5 V in, 3 V cell and 1.5 A) for simplicity and low noise, and lives with it only by thermal regulation that folds the current back as the die approaches 125 C, which is the linear choice made consciously with the thermal limit as the price."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-bq24075-charger-power-path.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it weighs [[The linear regulator and the LDO: dropout, dissipation and PSRR]] against [[The buck converter: inductor, switch, duty cycle and conduction modes]]; the watts are counted by [[Where the lost power goes: energy conservation in power conversion]] and bounded by [[Thermal resistance and junction temperature as the limit]]; the switcher's tax is paid in [[Common-mode and differential-mode noise and the input filter]]; [[Charger ICs and power-path management]] is the linear choice made deliberately; and [[The power amplifier: linearity against efficiency]] is the same trade at radio frequency, where a linear class A stage buys fidelity with dissipation and a switching class buys efficiency with distortion."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-snva489-conducted-emi.md
    source_confidence: solid
  - id: m1
    text: "'an LDO after a buck converter is pointless because the buck already regulates'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva079-ldo-terms.md
    source_confidence: solid
  - id: m2
    text: "'a switching regulator is always more efficient than a linear one'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva079-ldo-terms.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A product powers a 3.3 V GNSS receiver from a 3.7 V cell through a buck converter at 92 percent efficiency, and the receiver's sensitivity is 6 dB worse than on the evaluation board, which used an LDO. Argue what the right power tree is and what each choice costs."
  - lens: what_if
    text: "If the input of a 3.3 V, 500 mA rail rose from 5 V to 12 V, what changes in the linear-versus-switching decision, and which single number drives it?"
  - lens: why_not
    text: "Why not put a cheap LDO after every switching regulator to get the best of both worlds?"
---

# Switching versus linear regulation: efficiency against ripple, noise and complexity

**In one breath.** A linear regulator is quiet and simple but burns the voltage drop as heat. A switcher is efficient almost regardless of the drop, but pays in ripple, noise, parts and a loop to tune.

**Why it exists.** Every rail needs a regulator, and the two families fail in opposite ways. [[The linear regulator and the LDO: dropout, dissipation and PSRR]] dissipates the whole drop times the current, so its efficiency can never beat output over input. [[The buck converter: inductor, switch, duty cycle and conduction modes]] stores energy and moves it, so it loses only to imperfections: switch resistance, diode drop, switching edges, capacitor ESR. That puts it around 85 to 95 percent whatever the drop. So the choice starts with one product, drop times current, and the package that must absorb it.

**How it works.** Go linear when drop times current fits the package, a few hundred milliwatts in a small part. Go linear when the load is tiny, so an LDO's microamps of quiescent current beat a switcher's overhead. Go linear when the rail must be clean, for references, radios and ADCs. Go switching when the drop is large at any real current, or when battery life is the product. When you want both, use the hybrid: a buck set just above the LDO's dropout, feeding the LDO.

**Where it breaks.** "A switcher is always more efficient" is wrong at tiny loads and tiny drops. And the switcher's tax is real. The output carries ripple at the switching frequency and its harmonics. A buck's input current is chopped, which becomes conducted emissions and usually needs a filter, see [[Common-mode and differential-mode noise and the input filter]]. The hot loop radiates. The inductor and capacitors cost space and money, and the loop must be compensated for them. Worst, the switcher's noise sits at 100 kHz to 1 MHz, exactly where an LDO's rejection is weakest, so the hybrid cleans low-frequency noise but leaves capacitors to deal with the ripple. Sometimes the trade goes linear on purpose: a single-cell linear charger accepts about 3 W of heat for simplicity, and survives only by folding current back as the die nears 125 C.

**Nearest thing you already know.** It is a dimmer that burns off the excess as heat versus one that chops the mains rapidly. The analogy breaks because the chopping dimmer needs no filter, since the lamp averages the pulses itself; a switching regulator must add an inductor and capacitor, and that filter is where its ripple, size and stability problems come from.

## Notes

No user notes yet. Linear efficiency bound per TI SLVA079; TI SLVA477 assumes 90 percent for a buck; conducted-emission origin per TI AN-2162; the charger example is the TI BQ2407x (5 V in, 3 V cell, 1.5 A). The losses are counted in [[Where the lost power goes: energy conservation in power conversion]] and bounded by [[Thermal resistance and junction temperature as the limit]]; [[Charger ICs and power-path management]] is the linear choice made deliberately, and [[The power amplifier: linearity against efficiency]] is the same trade at radio frequency.

## Sources

- [TI SLVA079: LDO terms and definitions](sources/power-electronics-and-protection/ti-slva079-ldo-terms.md)
- [TI SLVA477C and SLVA372D: buck and boost power-stage calculations](sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md)
- [TI AN-2162: conducted EMI from DC-DC converters](sources/power-electronics-and-protection/ti-snva489-conducted-emi.md)
- [TI BQ2407x datasheet](sources/power-electronics-and-protection/ti-bq24075-charger-power-path.md)
