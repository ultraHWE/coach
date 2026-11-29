---
slug: boost-and-buck-boost-converters
name: "The boost and the buck-boost: charging the inductor first"
subjects: [power-electronics-and-protection]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The buck converter: inductor, switch, duty cycle and conduction modes]]"]
causes: []
neighbour: ["[[The flyback and isolated supplies: why isolate and how a transformer does it]]", "[[Inductor saturation]]", "[[Reverse-polarity protection: diode versus ideal-diode MOSFET]]", "[[Automotive transients: load dump and cold crank]]", "[[Feedback control stability: phase margin and compensation]]"]
same_principle: []
analogy:
  - target: "[[A hydraulic ram pump that uses the momentum of flowing water to lift some of it higher than its source]]"
    breaks_where: "the ram pump wastes most of the flow; a boost delivers all the input energy minus losses, and its output current is the input current scaled down by (1 - D), which is why the inductor and switch carry more current than the load does"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why stepping up needs energy storage: no divider or switch arrangement can produce more volts than it is given, so the boost stores energy in the inductor from the input during the on-time and then releases it in series with the input during the off-time, giving D = 1 - VIN(min) x eta / VOUT (TI SLVA372, with 80 percent 'not unrealistic for a boost converter worst case efficiency'); the buck-boost does the same but discharges the inductor into the output alone, so it can produce a voltage above or below the input, inverted in the simplest form."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it winds the inductor up from the input and then lets it fling its energy on top of the input into the output'"
  - id: c2
    slot: mechanism
    text: "Walks through the boost cycle and its consequences for part sizing: with the switch on, the inductor is across the input and its current ramps at VIN / L; when the switch opens the inductor voltage flips, adds to VIN and forward-biases the diode into the output; during the on-time the output capacitor alone feeds the load, so COUT(min) = IOUT x D / (fS x dVOUT); the inductor carries the input current, IOUT / (1 - D) plus half the ripple, and the whole output current passes through the diode (IF = IOUT), which is why the switch, inductor and diode of a boost are rated well above the load current."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States what the topology cannot do and where its loop is harder: a boost cannot turn off, because the inductor and diode form a permanent path from input to output, so the output is never below the input and a shorted output is not protected by the switch; at low input the duty cycle rises and the peak current grows as 1 / (1 - D), tripping current limits first; and in continuous conduction the boost and buck-boost have a right-half-plane zero that forces a lower loop bandwidth, so their transient response is slower than a buck's (Wikipedia, flyback converter)."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/wikipedia-converters-and-stability-bundle.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the choice between the three: a boost when the source is always below the rail (one Li-ion or alkaline cell to 3.3 or 5 V, LED strings); a buck-boost, inverting or four-switch non-inverting, when the input straddles the output (a Li-ion cell from 4.2 V down to 3.0 V feeding 3.3 V, or an automotive 12 V rail that sags to a few volts in cold crank); and that the boost's output current, unlike the buck's, is pulsating, so its output-side noise needs filtering the way a buck's input does."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-snva489-conducted-emi.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it requires [[The buck converter: inductor, switch, duty cycle and conduction modes]] for the inductor, duty cycle and conduction-mode ideas; [[The flyback and isolated supplies: why isolate and how a transformer does it]] is a buck-boost with its inductor split into a transformer; its peak current is where [[Inductor saturation]] strikes first; the series diode of [[Reverse-polarity protection: diode versus ideal-diode MOSFET]] costs a boost its efficiency at low cell voltage; and the cold-crank case of [[Automotive transients: load dump and cold crank]] is what forces a buck-boost onto a 12 V rail."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva139-reverse-polarity.md
    source_confidence: solid
  - id: m1
    text: "'a boost converter can be switched off by holding its switch open'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md
    source_confidence: solid
  - id: m2
    text: "'in a boost the inductor's average current equals the output current, as in a buck'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A single-cell boost to 5 V works at 3.7 V but trips the IC's current limit at 3.0 V with the same 1 A load, and a short on its output destroyed the diode although the controller shut down. Explain both symptoms from the topology."
  - lens: what_if
    text: "If a supply had to produce 3.3 V from a Li-ion cell that ranges from 4.2 V down to 3.0 V, what changes about the topology choice compared with a fixed 5 V input, and what does each candidate cost?"
  - lens: why_not
    text: "Why not step a voltage up with a resistor network or a capacitor charge pump instead of storing energy in an inductor?"
---

# The boost and the buck-boost: charging the inductor first

**In one breath.** A boost gets more volts out than you put in by charging an inductor from the input, then stacking that inductor on top of the input to push into the output. A buck-boost does the same trick but dumps the inductor into the output alone, so it can go above or below the input.

**Why it exists.** No divider and no arrangement of switches gives you more voltage than the source. To step up you have to store energy and release it at a higher voltage, and the inductor is the store. Use a boost when the source is always below the rail, like one cell to 5 V or an LED string. Use a buck-boost when the input straddles the output: a cell going from 4.2 V to 3.0 V feeding 3.3 V, or a 12 V car rail that sags in cold crank.

**How it works.** Switch on: the inductor sits across the input and its current ramps up. Switch off: the inductor voltage flips, adds to the input and forward-biases the diode into the output. While the switch is on, the output capacitor alone feeds the load. The inductor carries the input current, which is the load current divided by (1 - D). The diode carries all of the output current. So every power part is sized well above the load current. The simple buck-boost inverts; the four-switch one does not.

**Where it breaks.** A boost cannot turn off. The inductor and diode always connect input to output, so the output never drops below the input and a short on it is not stopped by the switch. At low input the duty cycle climbs, peak current grows as 1 / (1 - D), and you hit the current limit first, which is also where [[Inductor saturation]] bites. A diode in series for [[Reverse-polarity protection: diode versus ideal-diode MOSFET]] costs a lot at low cell voltage. In continuous conduction both topologies have a right-half-plane zero that caps loop bandwidth, so transients are slower than a buck's (see [[Feedback control stability: phase margin and compensation]]). And the boost's output current is pulsed, so its output needs the filtering a buck's input does.

**Nearest thing you already know.** It is like a hydraulic ram pump, using flowing water's momentum to lift some of it higher. The analogy breaks on efficiency: a ram pump wastes most of the flow, while a boost delivers nearly all its input energy, with the input current scaled up to pay for the higher voltage.

## Notes

No user notes yet. The right-half-plane zero is sourced from the Wikipedia flyback page (which states it for continuous-mode flyback, a buck-boost derivative) rather than from a TI note. Duty cycle per TI SLVA372: D = 1 - VIN(min) x eta / VOUT. [[The buck converter: inductor, switch, duty cycle and conduction modes]] supplies the inductor and conduction-mode ideas, and [[The flyback and isolated supplies: why isolate and how a transformer does it]] is a buck-boost with its inductor split into a transformer.

## Sources

- [TI SLVA477C and SLVA372D: buck and boost power-stage calculations](sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md)
- [Wikipedia bundle: phase margin, flyback converter, magnetic saturation](sources/power-electronics-and-protection/wikipedia-converters-and-stability-bundle.md)
- [TI AN-2162: conducted EMI from DC-DC converters](sources/power-electronics-and-protection/ti-snva489-conducted-emi.md)
- [TI SLVA139: reverse current and battery protection](sources/power-electronics-and-protection/ti-slva139-reverse-polarity.md)
