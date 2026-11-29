---
slug: tdr-and-oscilloscope-bandwidth
name: "Measuring the channel: TDR and the oscilloscope bandwidth rule"
subjects: [high-speed-digital-design]
kind: tool
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Reflections and the termination schemes: series, parallel, Thevenin and AC]]", "[[Edge rate against margin: rise time, not clock rate, sets the problem]]"]
causes: []
neighbour: ["[[The vector network analyser]]", "[[S-parameters, return loss and VSWR]]", "[[Characteristic impedance: what the trace geometry and the dielectric set]]", "[[Simulating the channel: IBIS models, S-parameter channels and IBIS-AMI]]", "[[Eye diagrams, bathtub curves and BER]]"]
same_principle: ["[[Maximum power transfer and the matched termination]]"]
analogy:
  - target: "[[Tapping a water pipe and listening for the echo to find where it narrows]]"
    breaks_where: "a pipe echo tells you where; a TDR also tells you how much and which way, from the sign and size of the step, because the reflection coefficient is a signed ratio"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what a TDR does and why a board needs it: it launches a fast step into the trace and records what comes back against time, so each impedance change along the path returns a step whose sign and size give the new impedance (positive for higher, negative for lower, a full upright step for an open, an inverted one for a short) and whose arrival time, through the propagation velocity, gives its distance, which turns the abstract requirement of a 100 ohm pair into a measurement that shows the connector, each via, the capacitor pads and the trace itself as a profile along the length; it is the standard way to check a fabricator's impedance coupon and to find a fault in a built board."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-transmission-line-physics.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'send a sharp step down the trace and watch the echoes come back; where and how big they are tells you where the trace changes and by how much'"
  - id: c2
    slot: mechanism
    text: "Explains the resolution and the relation to the VNA: the TDR can only separate two discontinuities further apart than about half the spatial length of its step (the step's rise time combined with the sampler's), so a 35 ps system resolves a few millimetres while a 1 ns pulse tester resolves tens of centimetres, and the reflection it shows is the time-domain form of what a vector network analyser measures as S11 against frequency, the two being Fourier transforms of each other, so a channel can be characterised either way and converted; the TDR is more intuitive for locating a fault, the VNA more accurate for a loss budget, and modern instruments do both."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-transmission-line-physics.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the oscilloscope bandwidth rule and why it exists: a scope is itself a low-pass channel with a rise time of about 0.35 (to 0.45 above 1 GHz) divided by its bandwidth, and the rise time it displays is roughly the root of the sum of the squares of the signal's and its own, so a scope whose bandwidth equals the signal's 0.35 over rise time displays an edge about 40 percent too slow and an amplitude 30 percent too low at that frequency, while a scope with five times the bandwidth is within about 2 percent, which is the five-times rule; the probe adds its own bandwidth and its ground lead's inductance, so a long ground clip rings and a fast edge needs a short spring ground or a low-capacitance active probe, and the sample rate must be at least 2.5 times the bandwidth for the interpolator to reconstruct the edge."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/tektronix-eye-diagram-and-scope-bandwidth.md
    source_confidence: thin
  - id: c4
    slot: connection
    text: "Connects it to the graph: it reads the reflections of [[Reflections and the termination schemes: series, parallel, Thevenin and AC]] and the profile of [[Characteristic impedance: what the trace geometry and the dielectric set]]; it is the time-domain face of the RF subject's [[S-parameters, return loss and VSWR]] as measured on [[The vector network analyser]], and it uses the mismatch condition of [[Maximum power transfer and the matched termination]] as a probe; the bandwidth rule is [[Edge rate against margin: rise time, not clock rate, sets the problem]] applied to the instrument and it governs how honest an [[Eye diagrams, bathtub curves and BER]] is; and measurement is the check on [[Simulating the channel: IBIS models, S-parameter channels and IBIS-AMI]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
  - id: m1
    text: "a 1 GHz oscilloscope shows a 1 GHz digital signal accurately"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/tektronix-eye-diagram-and-scope-bandwidth.md
    source_confidence: solid
  - id: m2
    text: "a TDR measures the DC resistance of a trace along its length"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/wikipedia-transmission-line-physics.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A TDR plot of a PCIe trace from connector to chip shows a dip to 85 ohm for about 100 ps at 15 cm from the connector and a hump to 120 ohm for 50 ps right at the end. Reason through what physical features those two signatures most plausibly are, which one the receiver cares about more, and how you would confirm each."
  - lens: what_if
    text: "If an engineer measured a 300 ps edge first with a 350 MHz scope and then with a 2 GHz scope, what rise time and amplitude would each report, and which of the two readings is closer to what the receiver on the board actually sees?"
  - lens: why_not
    text: "Why would you characterise a channel with a frequency-sweeping analyser when a time-domain reflectometer shows the discontinuities directly along the trace?"
---

# Measuring the channel: TDR and the oscilloscope bandwidth rule

**In one breath.** A TDR fires a fast step down a trace and reads the echoes to show you its impedance along its length. The bandwidth rule says your scope needs about five times the signal's bandwidth or it lies about the edge.

**Why it exists.** "100 ohm differential" is a number on a drawing. You need to check the board actually hit it, and find where it did not. You also need to trust the instrument drawing your eyes and edges, which is itself a channel with its own limits.

**How it works.** The TDR launches a step and records what comes back against time. Every impedance change returns a step. Its sign and size tell you the new impedance: up for higher, down for lower, a full upright step for an open, an inverted one for a short. Its arrival time, through the propagation velocity, tells you where. So you get a profile showing the connector, each via, the capacitor pads and the trace. It is how you check a fabricator's coupon and find a fault on a built board. It separates two discontinuities only if they are further apart than about half the step's spatial length. What it shows is the time-domain form of the S11 a vector network analyser measures against frequency. The TDR is more intuitive for finding a fault; the VNA is more accurate for a loss budget.

**Where it breaks.** The scope is a low-pass channel with a rise time of about 0.35 over its bandwidth (up to 0.45 above 1 GHz). The rise time you see is roughly the root sum of squares of the signal's and the scope's. Match the scope's bandwidth to the signal's and the edge shows about 40 percent too slow. Give it five times the bandwidth and you are within about 2 percent. The probe adds its own limits: a long ground clip rings, so fast edges need a short spring ground or a low-capacitance active probe. And sample at least 2.5 times the bandwidth so the interpolator can rebuild the edge.

**Nearest thing you already know.** Tapping a water pipe and listening for the echo to find where it narrows. A pipe echo tells you where; a TDR also tells you how much and which way, because the reflection is a signed ratio.

## Notes

The quadrature rise-time combination and its worked numbers (c3) are from a Siglent note surfaced by the search and from general practice, so c3 is marked thin; the Tektronix chapter gives the 5x rule, the K constant and the sample-rate rule. The TDR-to-S11 Fourier relation is standard and stated in the RF subject's Keysight VNA note.

## Sources

- [Wikipedia TDR](sources/high-speed-digital-design/wikipedia-transmission-line-physics.md)
- [Tektronix XYZs of Oscilloscopes, chapter 3; Anatomy of an Eye Diagram](sources/high-speed-digital-design/tektronix-eye-diagram-and-scope-bandwidth.md)
- [Bogatin rule of thumb](sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md)
- [Keysight AN 1287-1 (via the RF subject)](sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md)
