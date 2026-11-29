---
slug: common-mode-and-differential-mode-noise
name: "Common-mode and differential-mode noise and the input filter"
subjects: [power-electronics-and-protection]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The loop-area principle: every current returns]]", "[[The buck converter: inductor, switch, duty cycle and conduction modes]]"]
causes: []
neighbour: ["[[Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes]]", "[[Grounding and shielding]]", "[[The flyback and isolated supplies: why isolate and how a transformer does it]]", "[[Feedback control stability: phase margin and compensation]]", "[[Ethernet magnetics and galvanic isolation]]"]
same_principle: ["[[Differential signalling and common-mode rejection]]"]
analogy:
  - target: "[[Two rowers: a push on both oars together moves the boat, a push on them in opposite directions spins it]]"
    breaks_where: "the oars have two obvious modes; on a cable the common-mode current needs a third conductor (earth or the chassis) to return through, which is why a two-wire non-isolated converter has no common-mode noise at all and an isolated one almost always does"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains where the two kinds of noise come from and why they are separated: switching currents are discontinuous ('at the input side of buck converters, the output side of boost converters and at both input and output ports of flyback and buck-boost topologies'), so the ripple they leave on the input capacitor appears between line and return as differential-mode noise, VDIFF = (V1 - V2) / 2; when a third conductor exists (earth, chassis, the far side of an isolation barrier) the fast switch-node edges also drive current through parasitic capacitance in phase on both lines, common-mode noise VCOMM = (V1 + V2) / 2; they 'are similarly measured but controlled through different methods' (TI AN-2162), and in a two-wire non-isolated converter 'the common mode noise VCOMM will always be zero'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-snva489-conducted-emi.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'some noise goes out one wire and back the other, some goes out both wires together and back through the ground; you need different filters for each'"
  - id: c2
    slot: mechanism
    text: "Describes the differential-mode filter and its design logic: an LC stage between source and converter with the inductor on the hot line, Lf typically 1 to 10 uH, Cf chosen both so that the filter resonance sits at least a decade below the switching frequency and so that the attenuation at the fundamental equals the gap between the measured ripple, 20 log(Vripple / 1 uV), and the limit; the fundamental is the worst case because the low-pass filter attenuates the harmonics more; and because the filter is a resonant tank feeding a converter whose input looks like a negative resistance, a damping capacitor Cd of at least 4 x CIN with ESR about sqrt(Lf / CIN) is added so the filter's output impedance does not 'significantly affect the loop gain of the SMPS'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-snva489-conducted-emi.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Describes the common-mode side: the current leaves through the transformer's interwinding capacitance or a heatsink and returns through earth, so the cable becomes 'a dipole antenna' and the fix is to limit the parasitic capacitance, give the current a short controlled return (a stitch capacitor across the barrier), and oppose it with a common-mode choke, whose two windings on one core present a high impedance to currents flowing the same way on both lines while the opposite differential currents cancel in the core; capacitors from each line to earth (Y capacitors) complete the path, limited in value by the leakage current safety allows, and capacitors between the lines (X capacitors) serve the differential mode."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slyy202-emi-isolated-dcdc.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "States what helps and what does not: conducted emissions 'are only related to the current level, not the voltage level', so the same power at a lower input voltage is worse; layout does not reduce conducted differential noise; a switching frequency near 70 kHz keeps the first two harmonics below the 150 kHz start of the CISPR measurement at the cost of larger passives; spread-spectrum modulation lowers the peaks by spreading them; and the filter itself can destabilise the converter if left undamped, so the EMI filter and the control loop are one design, not two."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slyy202-emi-isolated-dcdc.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it requires [[The buck converter: inductor, switch, duty cycle and conduction modes]] for the pulsating current and [[The loop-area principle: every current returns]] for why the common-mode path exists; the limits it must meet are [[Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes]]; the interwinding capacitance comes from [[The flyback and isolated supplies: why isolate and how a transformer does it]]; the damping requirement is [[Feedback control stability: phase margin and compensation]]; the common-mode choke is the same device as in [[Ethernet magnetics and galvanic isolation]]; and separating what is common to both wires from what differs between them is exactly [[Differential signalling and common-mode rejection]] applied to currents."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-snva489-conducted-emi.md
    source_confidence: solid
  - id: m1
    text: "'a tighter PCB layout removes conducted differential-mode emissions'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-snva489-conducted-emi.md
    source_confidence: solid
  - id: m2
    text: "'common-mode noise can appear on a two-wire non-isolated converter that has no earth or chassis connection'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-snva489-conducted-emi.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 24 V input buck module fails conducted emissions by 12 dB at its 400 kHz fundamental and its third harmonic, and the engineer proposes a tighter layout. Say whether that will help, what will, and how to size the fix from an oscilloscope measurement."
  - lens: what_if
    text: "If a damped LC input filter were added but the damping capacitor omitted to save board area, what can happen to the converter, and why does the filter's output impedance matter?"
  - lens: why_not
    text: "Why not raise the switching frequency until all the noise sits above the measurement range and avoid the filter altogether?"
---

# Common-mode and differential-mode noise and the input filter

**In one breath.** A switching converter leaks noise back onto its supply lines in two ways: differential mode, between the line and its return, and common mode, the same on both lines and returning through earth. You fix them with different parts, so you have to know which one you are looking at.

**Why it exists.** The current at a buck's input, or a boost's output, or both ports of a flyback, is chopped. The ripple it leaves on the input capacitor shows up between line and return; that is differential-mode noise, and it comes straight from [[The buck converter: inductor, switch, duty cycle and conduction modes]]. If there is a third conductor, such as earth, a chassis or the far side of an isolation barrier, the fast switch-node edges also push current through stray capacitance onto both lines at once. That is common-mode noise. With only two wires and no third path, there is no common-mode noise, which is [[The loop-area principle: every current returns]] at work.

**How it works.** Both are measured the same way, through a LISN (line impedance stabilisation network). For differential mode you put an LC filter between source and converter. You size it from the measured ripple at the switching fundamental: how far above the limit it is sets the attenuation you need. Put the resonance at least a decade below the switching frequency. Then add a damping capacitor, or the filter rings. For common mode, current leaves through a transformer's interwinding capacitance or a heatsink, and the cable radiates like a dipole. You cut the stray capacitance, give the current a short return across the barrier, and add a common-mode choke. Its two windings cancel for differential current but block current flowing the same way on both lines.

**Where it breaks.** Conducted noise follows current, not voltage, so the same power at lower input voltage is worse. A tighter layout does not cure differential-mode conducted noise; only the filter does. Switching near 70 kHz keeps the first two harmonics below the 150 kHz start of the measurement, at the price of bigger parts. And an undamped filter can destabilise the converter behind it, so filter and loop are one design (see [[Feedback control stability: phase margin and compensation]]).

**Nearest thing you already know.** It is like two rowers: both oars pushing together move the boat, opposite pushes spin it. The analogy breaks because common-mode current needs a third conductor to return through, which is why an isolated converter almost always has it and a two-wire non-isolated one never does.

## Notes

Criterion c3 is marked thin: the X and Y capacitor roles and the common-mode choke's winding arrangement are stated from general knowledge and the TI sources' description of the common-mode path, because the Wikipedia line-filter page carries no circuit detail and the IEC 60939 text is paywalled. Filter sizing follows TI AN-2162; the common-mode path follows TI SLYY202. The limits themselves are in [[Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes]].

## Sources

- [TI AN-2162: Simple success with conducted EMI from DC-DC converters](sources/power-electronics-and-protection/ti-snva489-conducted-emi.md)
- [TI SLYY202: EMI requirements for an isolated DC/DC converter](sources/power-electronics-and-protection/ti-slyy202-emi-isolated-dcdc.md)
