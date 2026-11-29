---
slug: flyback-and-isolated-supplies
name: "The flyback and isolated supplies: why isolate and how a transformer does it"
subjects: [power-electronics-and-protection]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The boost and the buck-boost: charging the inductor first]]"]
causes: []
neighbour: ["[[Ethernet magnetics and galvanic isolation]]", "[[Common-mode and differential-mode noise and the input filter]]", "[[Feedback control stability: phase margin and compensation]]", "[[Inductor saturation]]", "[[Grounding and shielding]]"]
same_principle: []
analogy:
  - target: "[[A bucket brigade passing water over a wall: the water crosses, the people and the ground they stand on do not]]"
    breaks_where: "the wall in a flyback is the core gap and the insulation, and energy crosses only when the primary switch opens; the brigade also has no parasitic capacitance, whereas the transformer's interwinding capacitance lets fast common-mode currents leak straight across the barrier"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why a supply is isolated at all: isolation 'is a means of preventing DC and unwanted AC currents between two parts of a system, while allowing signal and power transfer', and it is required 'to prevent electrical shock to human operators', to keep high voltage away from expensive processors, to break ground loops in communication networks and to reach devices riding on a high-side potential (TI SLYY063); a mains supply is isolated because the law and physics of shock demand it, a 48 V telecom or industrial supply because the two grounds cannot be trusted to agree."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slyy063-isolation.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'there is no wire between the two sides, only a magnetic field, so a fault on one side cannot push current into the other'"
  - id: c2
    slot: mechanism
    text: "Describes the flyback as the simplest way to do it: it 'is a buck-boost converter with the inductor split to form a transformer, so that the voltage ratios are multiplied with an additional advantage of isolation'; with the switch on 'the primary current and magnetic flux in the transformer increases, storing energy in the transformer' (in the core's gap) while the secondary diode is reverse-biased and the output capacitor feeds the load; when the switch opens the flux falls, the secondary voltage reverses, the diode conducts and 'the energy from the transformer core recharges the capacitor and supplies the load'; the turns ratio sets the voltage, and extra windings give extra outputs cheaply."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/wikipedia-converters-and-stability-bundle.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States where the flyback stops being the right choice and why: because the core must store every joule each cycle it is 'commonly used at the 50 to 100 W power range', with discontinuous mode suffering high peak and RMS currents and continuous mode a right-half-plane zero and the need for slope compensation; leakage inductance throws a voltage spike at the switch that a clamp must absorb; and the loop must cross the barrier, by an optocoupler (tight regulation, but it ages and adds a pole), by an auxiliary winding relying on cross-regulation, or by primary-side sensing at the 'knee point' when the secondary current is zero."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/wikipedia-converters-and-stability-bundle.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains how isolation is graded and what leaks through it: functional, basic (shock protection while intact), double and reinforced (one barrier with the strength and reliability of two), with withstand voltage VISO (60 s rms test, for example 5700 Vrms), transient VIOTM and working VIORM/VIOWM checked by partial-discharge tests and, for reinforced parts, accelerated-stress data for 1.2 x VIOWM over 37.5 years, the minima set by system standards such as IEC 60664-1 by line voltage; yet the barrier is not perfect for fast signals, because the transformer's interwinding capacitance passes common-mode current across it, so 'you need to limit the value of the interwinding capacitance' and sometimes add a stitch capacitor to give that current a controlled path (TI SLYY202)."
    axes: {transfer: 1, accuracy: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slyy063-isolation.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it requires [[The boost and the buck-boost: charging the inductor first]] because it is that topology with a split inductor; [[Ethernet magnetics and galvanic isolation]] uses the same transformer idea for signals at 1500 Vrms; its interwinding capacitance is the source of the common mode in [[Common-mode and differential-mode noise and the input filter]]; its optocoupler is the extra pole in [[Feedback control stability: phase margin and compensation]]; its gapped core is the answer to [[Inductor saturation]]; and the ground loops it breaks are the subject of [[Grounding and shielding]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slyy202-emi-isolated-dcdc.md
    source_confidence: solid
  - id: m1
    text: "'a flyback transformer transfers energy from primary to secondary while the switch is on, like a mains transformer'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/wikipedia-converters-and-stability-bundle.md
    source_confidence: solid
  - id: m2
    text: "'isolation is only about safety; a DC-DC converter between two grounded boards gains nothing from it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slyy063-isolation.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "An isolated 48 V to 12 V module passes the differential-mode part of conducted emissions but fails badly between 10 and 30 MHz on the common-mode measurement; its datasheet lists a few tens of picofarads of primary-to-secondary capacitance. Explain the path the noise takes and two things that would reduce it."
  - lens: what_if
    text: "If a flyback designed for 60 W were asked to deliver 300 W by scaling up its switch and core, what gets worse first, and why do designers change topology instead?"
  - lens: why_not
    text: "Why not sense the output voltage directly with a wire back to the primary-side controller, which would be cheaper and more accurate than an optocoupler?"
---

# The flyback and isolated supplies: why isolate and how a transformer does it

**In one breath.** An isolated supply moves power across a gap with no copper path, so a fault on one side cannot reach the person or the processor on the other. Below about 100 W, the flyback is the usual way to build one.

**Why it exists.** Isolation blocks DC and unwanted AC current between two parts of a system while still passing power and signals. You need it to keep mains away from a user's fingers, to keep high voltage off an expensive processor, to break ground loops between boxes, and to drive circuits riding on a high-side potential. A mains supply is isolated because shock demands it. A 48 V industrial supply is isolated because its two grounds cannot be trusted to agree.

**How it works.** Take [[The boost and the buck-boost: charging the inductor first]] and split its inductor into a transformer. Switch on: primary current and flux build up, storing energy in the core's gap. The secondary diode is reverse-biased, and the output capacitor feeds the load. Switch off: the flux falls, the secondary voltage flips, the diode conducts, and the stored energy recharges the capacitor. The turns ratio sets the voltage, and extra windings give extra outputs cheaply. Isolation itself is graded: functional, basic, double, and reinforced, one barrier as strong as two, each with withstand, transient and working voltage ratings.

**Where it breaks.** The core must store every joule each cycle, which is why flybacks live in the 50 to 100 W range. Leakage inductance throws a spike at the switch that a clamp must absorb. Continuous mode brings a right-half-plane zero; discontinuous mode brings high peak currents. Feedback has to cross the barrier, by optocoupler (tight but ageing, and an extra pole in [[Feedback control stability: phase margin and compensation]]), by an auxiliary winding, or by sensing on the primary side. And the barrier leaks at high frequency: interwinding capacitance passes common-mode current, so isolated converters are the usual source of the common mode in [[Common-mode and differential-mode noise and the input filter]].

**Nearest thing you already know.** It is a bucket brigade passing water over a wall: the water crosses, the people and their ground do not. The analogy breaks twice: energy crosses only when the switch opens, not continuously, and a real barrier has stray capacitance that lets fast currents leak straight across.

## Notes

No user notes yet. Forward, half-bridge and LLC topologies are not covered; the flyback is treated as the representative isolated stage, as the brief asked. Isolation ratings (VISO, VIOTM, VIORM/VIOWM) are defined by IEC 60747-5-5, VDE 0884-10 and UL 1577, with minimum distances set by system standards such as IEC 60664-1. [[Ethernet magnetics and galvanic isolation]] uses the same transformer idea for signals.

## Sources

- [TI SLYY063: high-voltage reinforced isolation](sources/power-electronics-and-protection/ti-slyy063-isolation.md)
- [Wikipedia bundle: phase margin, flyback converter, magnetic saturation](sources/power-electronics-and-protection/wikipedia-converters-and-stability-bundle.md)
- [TI SLYY202: EMI requirements for an isolated DC/DC converter](sources/power-electronics-and-protection/ti-slyy202-emi-isolated-dcdc.md)
