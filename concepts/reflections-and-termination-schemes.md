---
slug: reflections-and-termination-schemes
name: "Reflections and the termination schemes: series, parallel, Thevenin and AC"
subjects: [high-speed-digital-design]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Characteristic impedance: what the trace geometry and the dielectric set]]", "[[Termination as impedance matching]]"]
causes: []
neighbour: ["[[S-parameters, return loss and VSWR]]", "[[Measuring the channel: TDR and the oscilloscope bandwidth rule]]", "[[DDR board design: fly-by, length matching and on-die termination]]", "[[Simulating the channel: IBIS models, S-parameter channels and IBIS-AMI]]"]
same_principle: ["[[Maximum power transfer and the matched termination]]"]
analogy:
  - target: "[[A wave on a rope tied to a wall comes back inverted; on a free end it comes back upright; held by a hand that moves with it, it does not come back]]"
    breaks_where: "the rope shows the sign of the reflection but not the series-termination trick, where a deliberate half-amplitude launch is doubled by the open far end to make the full swing"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem from the physics: when a wave on a line of impedance Z0 meets an end of impedance Zt, the fraction (Zt minus Z0) over (Zt plus Z0) of its voltage is reflected, so an unterminated CMOS input (nearly open) doubles the arriving step and sends the surplus back, a short inverts it, and the reflected wave then meets the driver, which is itself mismatched, and bounces again; the result is the stair-step or ringing waveform at the receiver, which can cross the threshold twice (false clocks, double-counted edges) or arrive late at its final value (setup violations), and it only matters when the line is electrically long enough that the reflections arrive after the edge is over."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-transmission-line-physics.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'whatever energy the far end does not take comes back along the trace and can look like a second edge'"
  - id: c2
    slot: mechanism
    text: "Explains the two basic places to absorb the wave and why each works: parallel (end) termination puts a resistor equal to Z0 at the receiver so the arriving wave sees no change of impedance and is absorbed (full swing at the load, but the driver must source DC current into Z0 for every logic high, about 100 mA for 5 V into 50 ohm); series (source) termination puts a resistor at the driver so that resistor plus the driver's output impedance equals Z0, which launches a half-amplitude step that the open far end doubles back to full swing, and the reflection coming back is absorbed at the source because it now sees a matched end; series termination costs no DC power and limits current into capacitive loads but slows the edge and only works for a single load at the end of the line."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains the two variants of end termination and the price each pays: Thevenin termination replaces the single resistor with a pull-up and a pull-down whose parallel combination equals Z0, which halves the current the driver must supply (each resistor is at least twice Z0) and sets a mid-rail bias (why PECL and DDR's VTT-referenced address bus use it), at the cost of static current through the divider even when the line is idle; AC termination puts a capacitor in series with the end resistor so no DC flows, but the RC time constant must exceed about twice the line delay (hence 0.1 uF-class capacitors) and the line then droops during long runs of one level, which is why it suits clocks (DDR4's clock pair ends in an AC termination) and not data with long identical runs."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Explains the limits and the modern answer: any discrete termination is itself a discontinuity (pads, stubs, the via to a plane), so it must sit within a fraction of the edge length of the pin it protects; multi-drop buses with loads along the line cannot be fixed by series termination at all; and at gigabit rates the resistors moved into the silicon as on-die termination that can be switched per transaction (DDR4's pseudo-open-drain ODT to VDDQ, which only draws current when driving low, and the 100 ohm differential terminations inside every SerDes receiver), which is why a PCIe or DDR4 data trace carries no resistor and TI's DDR4 guide forbids a series resistor at the driver."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it needs [[Characteristic impedance: what the trace geometry and the dielectric set]] (the mismatch is against Z0) and [[Termination as impedance matching]] (why a matched resistor absorbs a wave); it is the same condition as [[Maximum power transfer and the matched termination]] in the RF subject and is measured as [[S-parameters, return loss and VSWR]] there and as steps on a [[Measuring the channel: TDR and the oscilloscope bandwidth rule]] trace here; [[DDR board design: fly-by, length matching and on-die termination]] applies every scheme on one interface, and the series resistor value comes from the driver model in [[Simulating the channel: IBIS models, S-parameter channels and IBIS-AMI]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md
    source_confidence: solid
  - id: m1
    text: "a series termination resistor halves the signal that the receiver sees"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md
    source_confidence: solid
  - id: m2
    text: "AC termination is the best general choice because it costs no power and works for any data pattern"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 33 ohm resistor was added at an FPGA output to tame ringing on a 25 cm clock trace to one ADC; it worked. The next revision fans the same clock out to three ADCs spaced along the trace and the ringing is back, worse at the middle device. Reason through why the fix stopped working and what arrangement would work for three loads."
  - lens: what_if
    text: "If the end resistor on a long single-ended data line were replaced by the same resistor in series with a 100 pF capacitor to save power, what changes in the waveform the receiver sees when the data holds one level for a long time, and why?"
  - lens: why_not
    text: "Why does a modern memory or SerDes interface put its terminations inside the chips instead of using resistors on the board as older buses did?"
---

# Reflections and the termination schemes: series, parallel, Thevenin and AC

**In one breath.** A wave that hits an impedance change bounces back. Termination is a resistor placed so the wave meets its own impedance and stops bouncing.

**Why it exists.** At the end of a line, part of the wave reflects: the fraction (Zt minus Z0) over (Zt plus Z0). A CMOS input is nearly open, so it doubles the step and sends the surplus back; a short inverts it. The reflection then hits the driver, which is also mismatched, and bounces again. At the receiver you see stair-steps or ringing. That can cross the threshold twice and clock a counter twice, or settle late and break setup. It only matters once the line is long enough that the bounces arrive after the edge.

**How it works.** You absorb the wave at one end. Parallel termination puts a resistor equal to Z0 at the receiver; the wave sees no change and is absorbed. You get full swing, but the driver sources DC current into Z0 for every high. Series termination puts a resistor at the driver so that it plus the driver's own impedance equals Z0. That launches a half-amplitude step; the open far end doubles it to full swing, and the reflection dies when it reaches the matched source. No DC cost, but slower edges and only one load, at the end. Thevenin splits the end resistor into a pull-up and pull-down, halving driver current and setting a mid-rail bias, at the price of static divider current. AC termination adds a capacitor so no DC flows, but the RC must exceed about twice the line delay, and long runs of one level droop. So it suits clocks.

**Where it breaks.** A discrete resistor is itself a discontinuity, so it has to sit close to the pin it protects. Series termination cannot fix loads spread along a line. At gigabit rates the resistors moved into the silicon as switchable on-die termination. That is why PCIe and DDR4 data traces carry no resistors, and TI's DDR4 guide forbids a series resistor at the driver.

**Nearest thing you already know.** A wave on a rope: tied to a wall it comes back inverted, on a free end it comes back upright, held by a hand that moves with it it does not come back. The rope shows the sign of the reflection but not the series trick, where a half-height launch is doubled by the open far end.

## Notes

Altera's layout chapter, the intended primary source for the four schemes, was not reachable; the scheme descriptions rest on the Altium article, the Q-Tech note and the search index's summary of a termination application note (parallel current, Thevenin resistor values, AC time constant), corroborated by TI's DDR4 guide for ODT, VTT and the AC-terminated clock. The reflection coefficient and the open/short behaviour are from the Wikipedia TDR page.

## Sources

- [Altium termination methods; Q-Tech QTAN105](sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md)
- [Wikipedia TDR (reflection coefficient)](sources/high-speed-digital-design/wikipedia-transmission-line-physics.md)
- [TI SPRACU1A DDR4 guide (ODT, VTT, no series termination)](sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md)
- [TI SLLA272D RS-485 Design Guide (via the existing termination concept)](sources/embedded-interfaces/ti-slla272-rs485-design-guide.md)
