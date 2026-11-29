---
slug: transmission-line-critical-length
name: "When a trace becomes a transmission line: electrical length and the critical length rule"
subjects: [high-speed-digital-design]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Edge rate against margin: rise time, not clock rate, sets the problem]]"]
causes: []
neighbour: ["[[Characteristic impedance: what the trace geometry and the dielectric set]]", "[[Reflections and the termination schemes: series, parallel, Thevenin and AC]]", "[[Termination as impedance matching]]", "[[Setup, hold and flight time: the common-clock timing budget]]"]
same_principle: []
analogy:
  - target: "[[Shouting across a valley: a short valley gives you the echo while you are still speaking the word, a long one gives it back as a separate word]]"
    breaks_where: "the echo picture hides that on a trace the reflection is a voltage added to the signal at a sampling instant, and that the rule is a continuum (10 percent mismatch at a tenth of a wavelength), not a cliff"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: a wire is only a wire while the edge is slow compared with the time it takes to travel the wire, because then every point on the trace is at nearly the same voltage at once and the lumped picture (a bit of capacitance, a bit of resistance) holds; once the edge is short compared with the propagation delay, different parts of the trace are at different points of the edge at the same instant, the trace stores and transports energy as a wave, and the driver sees not the receiver's input but the trace's own characteristic impedance."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'if the signal takes longer to get to the far end than it takes to switch, the wire behaves like a pipe with waves in it, not like a piece of metal'"
  - id: c2
    slot: mechanism
    text: "Explains the rule and its numbers: propagation delay on FR-4 is about 85 times the square root of the dielectric constant in picoseconds per inch (about 180 ps/in in stripline, 140 to 150 ps/in on an outer layer where part of the field is in air), so the electrical length of an edge is its rise time divided by that delay (a 1 ns edge is about 6 in long on an inner layer); the usual rule treats a trace as a transmission line when it is longer than a fraction of that length, one sixth in the NI and Micron notes (so a 1 ns edge makes a 1 in trace a line), and the reasoning is that a reflection from a trace shorter than that returns while the edge is still rising and is absorbed into the edge rather than appearing as a separate step."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "Explains why the fraction is a judgement, not a law: published rules range from one half to one twentieth of the rise time (Altium lists 1/2, 1/3, 1/4, 1/5, 1/6, 1/8, 1/10, 1/12 and 1/20) and cannot all be true, because the real criterion is how much ringing or impedance deviation the receiver can tolerate (about 10 percent impedance deviation at a tenth of a wavelength for a 50 ohm line), so the honest answer is either to pick the fraction from an allowed mismatch or to sidestep the question by designing every trace to a controlled impedance; the rule also assumes a single lumped load, and a trace with several loads or a stub is a line at shorter lengths."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it to the graph: it follows from [[Edge rate against margin: rise time, not clock rate, sets the problem]] (the edge, not the clock, sets the electrical length), it is the condition under which [[Characteristic impedance: what the trace geometry and the dielectric set]] and [[Reflections and the termination schemes: series, parallel, Thevenin and AC]] matter at all, it is the board-level statement of the stub rule in [[Termination as impedance matching]] (a tenth of the rise time for RS-485 stubs), and its propagation delay is the flight time in [[Setup, hold and flight time: the common-clock timing budget]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: solid
  - id: m1
    text: "a trace shorter than a few centimetres can never behave as a transmission line"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md
    source_confidence: solid
  - id: m2
    text: "the critical length is a fixed fraction of the wavelength of the clock frequency"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two identical SPI links run at the same clock: one is 3 cm long and works, the other is 12 cm long and shows a double step on the clock edge at the slave, with occasional extra clock counts. Reason through what the longer trace does differently and what the second step on the edge is."
  - lens: what_if
    text: "If the same 12 cm trace were moved from an outer layer to an inner stripline layer with no other change, what happens to the delay along it and to the length at which it starts to behave as a line, and why?"
  - lens: why_not
    text: "Why do layout guides give a critical length as a fraction of the edge's length rather than simply saying 'everything above 5 cm is a transmission line'?"
---

# When a trace becomes a transmission line: electrical length and the critical length rule

**In one breath.** A trace stops being "just a wire" once the edge is shorter than the time it takes to run down the trace. Past that point the driver sees the trace's own impedance, not the receiver, and reflections show up.

**Why it exists.** While the edge is slow, every point on the trace sits at nearly the same voltage at once. You can treat it as a bit of capacitance and a bit of resistance and move on. Make the edge fast enough and different parts of the trace are at different points of the edge at the same instant. Now the trace carries energy as a wave, and the driver pushes into the trace's characteristic impedance. You need a quick test for which traces need that treatment.

**How it works.** Start with delay. On FR-4 it is about 85 times the square root of the dielectric constant, in picoseconds per inch: roughly 180 ps/in in stripline, 140 to 150 ps/in on an outer layer where some of the field is in air. Divide the rise time by that delay and you get the edge's electrical length; a 1 ns edge is about 6 in long on an inner layer. The common rule says a trace longer than about a sixth of that is a line, so a 1 ns edge makes a 1 in trace a line. The reasoning: on a shorter trace the reflection comes back while the edge is still rising and just merges into it.

**Where it breaks.** The fraction is a judgement, not a law. Published rules run from a half to a twentieth of the rise time, and they cannot all be right. The real test is how much ringing or impedance mismatch the receiver can live with: about 10 percent deviation at a tenth of a wavelength on a 50 ohm line. So either pick the fraction from an allowed mismatch, or skip the question and route everything at controlled impedance. The rule also assumes one lumped load; several loads or a stub make a trace a line at shorter lengths.

**Nearest thing you already know.** Shouting across a valley: a short valley returns the echo while you are still saying the word, a long one sends it back as a separate word. The picture hides that on a trace the echo is a voltage added at the sampling instant, and that the change is gradual, not a cliff.

## Notes

The delay-per-inch figures rest on the Intel AN 958 formula as reported by the search index and on the Wikipedia microstrip page; ADI MT-094, the intended primary source, could not be fetched. The one-sixth rule is quoted from NI and Micron documentation via the search index and corroborated by Altium's list of fractions.

## Sources

- [Altium: Why is there a transmission line critical length; termination methods; crosstalk](sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md)
- [Wikipedia: microstrip, skin effect, dielectric loss, TDR](sources/high-speed-digital-design/wikipedia-transmission-line-physics.md)
- [Bogatin and Johnson](sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md)
- [TI SLLA272D RS-485 Design Guide (stub rule)](sources/embedded-interfaces/ti-slla272-rs485-design-guide.md)
