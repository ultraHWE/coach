---
slug: buck-converter
name: "The buck converter: inductor, switch, duty cycle and conduction modes"
subjects: [power-electronics-and-protection]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Where the lost power goes: energy conservation in power conversion]]"]
causes: ["[[Common-mode and differential-mode noise and the input filter]]"]
neighbour: ["[[The boost and the buck-boost: charging the inductor first]]", "[[The linear regulator and the LDO: dropout, dissipation and PSRR]]", "[[Switching versus linear regulation: efficiency against ripple, noise and complexity]]", "[[Inductor saturation]]", "[[Feedback control stability: phase margin and compensation]]"]
same_principle: []
analogy:
  - target: "[[Pulsing a tap on and off into a bucket with a slow outlet to hold a steady level]]"
    breaks_where: "a bucket only stores; the inductor also opposes any change in its current, which is why current keeps flowing through the diode after the switch opens and why it is the current, not the level, that ramps up and down each cycle"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the idea and why it is efficient: to step a voltage down without dissipating the difference, chop the input with a switch at a duty cycle D and let an LC filter average the pulses, so VO = VI x D with losses ignored; the switch is either on (small RDS(on)) or off (no current), so ideally nothing is dissipated, and the filter can average because its cutoff 'usually between 500 Hz and 5 kHz' is far below the switching frequency 'usually between 100 kHz and 500 kHz' (TI SLVA057), the output voltage being simply the average of the switch-node voltage."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva057-buck-power-stages.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it switches the input on and off very fast and smooths the result, so the average is lower but almost no power is wasted'"
  - id: c2
    slot: mechanism
    text: "Walks through one cycle with the causes: while the switch is on the inductor sees VI - VO and its current ramps up linearly; when the switch opens the current 'cannot change instantaneously', so it commutates into the catch diode (or the synchronous low-side MOSFET), the inductor voltage reverses to -VO and the current ramps down; in steady state the rise equals the fall, which is volt-second balance ('a physical necessity and should be comprehended at least as well as Ohms Law'), and it gives VO = VI x D; the ripple is dIL = (VIN - VOUT) x D / (fS x L), chosen at 20 to 40 percent of the load current, and the peak current IOUT + dIL / 2 is what the switch, inductor and diode must withstand (TI SLVA477)."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva057-buck-power-stages.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains continuous versus discontinuous conduction and why designers pin the mode: below the critical load IO(crit) = dIL / 2 the diode blocks reverse current, the inductor current rests at zero for part of the cycle, and the conversion ratio then depends on L, fS and the load, not just D, while the frequency response 'changes significantly between the two modes'; so the inductance is chosen (Lmin, worst case at maximum input) to stay continuous above 5 to 10 percent of full load; a synchronous buck can carry negative inductor current and so stays continuous, at the price of deadtime to prevent shoot-through and of the body diode's reverse recovery."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva057-buck-power-stages.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Names what the efficiency costs: the input current is 'discontinuous or pulsating', jumping from zero to IO every cycle, so the input capacitor must supply those pulses and the resulting ripple is conducted noise; the output has ripple dV = dIL / (8 x fS x C) plus ESR x dIL and its response to a load step is limited by how fast the inductor current can slew, so capacitance is often set by overshoot rather than ripple; ceramic capacitors lose capacitance with DC bias unless X5R or better; and the whole thing needs a control loop whose compensation depends on the chosen L and C."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it requires [[Where the lost power goes: energy conservation in power conversion]] to say why switching wins; its pulsating input current is the origin of [[Common-mode and differential-mode noise and the input filter]]; its peak current is what [[Inductor saturation]] is measured against; its loop is the plant in [[Feedback control stability: phase margin and compensation]]; and [[The boost and the buck-boost: charging the inductor first]] rearranges the same three parts for the other direction, with [[The linear regulator and the LDO: dropout, dissipation and PSRR]] as the alternative weighed in [[Switching versus linear regulation: efficiency against ripple, noise and complexity]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-snva489-conducted-emi.md
    source_confidence: solid
  - id: m1
    text: "'the output voltage of a buck is set by the inductor and capacitor values'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva057-buck-power-stages.md
    source_confidence: solid
  - id: m2
    text: "'a buck converter's input current is as smooth as its output current'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva057-buck-power-stages.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 12 V to 3.3 V converter regulates perfectly at 2 A, but at 50 mA its output ripple changes character and the loop responds differently to a load step. What has changed inside the power stage, and why do designers usually prevent it?"
  - lens: what_if
    text: "If the inductance in a buck were halved with the switching frequency unchanged, what happens to the ripple current, the peak switch current, the output capacitor requirement and the load at which the converter leaves continuous conduction?"
  - lens: why_not
    text: "Why not replace the catch diode with a second MOSFET in every buck converter, if its drop is lower?"
---

# The buck converter: inductor, switch, duty cycle and conduction modes

**In one breath.** A buck steps voltage down by switching the input on and off fast and smoothing the result with an inductor and a capacitor. The output is the input times the duty cycle, and almost nothing is burned on the way.

**Why it exists.** A linear regulator drops the difference across a transistor and turns it into heat. The buck avoids that: its switch is either fully on, with a tiny resistance, or fully off, with no current. Neither state dissipates much, which is the whole argument in [[Where the lost power goes: energy conservation in power conversion]]. The LC filter can average the pulses because its cutoff, typically 500 Hz to 5 kHz, sits far below a switching frequency of typically 100 to 500 kHz. The output is just the average of the switch-node voltage.

**How it works.** Switch on: the inductor sees input minus output and its current ramps up. Switch off: inductor current cannot stop instantly, so it swings into the catch diode, or into a second MOSFET in a synchronous buck, and ramps down. In steady state the rise must equal the fall. That is volt-second balance, and it gives Vout = Vin x D. You pick the inductor so the ripple is 20 to 40 percent of load current. The peak, load current plus half the ripple, is what the switch, diode and inductor must survive.

**Where it breaks.** At light load, below half the ripple current, a diode buck goes discontinuous: the inductor current sits at zero for part of the cycle. Then the output depends on L, frequency and load, not just D, and the loop responds differently. So you size L to stay continuous above 5 to 10 percent of full load. A synchronous buck stays continuous but needs deadtime against shoot-through. The input current is pulsed, zero to full load every cycle, and that is your conducted noise, the root of [[Common-mode and differential-mode noise and the input filter]]. Output ripple, ceramics losing capacitance under DC bias, and a loop to compensate in [[Feedback control stability: phase margin and compensation]] are the rest of the bill.

**Nearest thing you already know.** It is like pulsing a tap into a bucket with a slow outlet to hold a steady level. The analogy breaks at the inductor: a bucket only stores, but the inductor fights any change in current, which is why current keeps flowing through the diode after the switch opens.

## Notes

No user notes yet. The synchronous buck's deadtime and body-diode recovery are mentioned in SLVA057 section 4.1; current-mode versus voltage-mode control is left to the feedback concept. The ripple and peak-current rules are from TI SLVA477.

## Sources

- [TI SLVA057: Understanding buck power stages](sources/power-electronics-and-protection/ti-slva057-buck-power-stages.md)
- [TI SLVA477C and SLVA372D: buck and boost power-stage calculations](sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md)
- [TI AN-2162: conducted EMI from DC-DC converters](sources/power-electronics-and-protection/ti-snva489-conducted-emi.md)
