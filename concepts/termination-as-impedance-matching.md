---
slug: termination-as-impedance-matching
name: "Termination as impedance matching"
subjects: [embedded-interfaces]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Physical layer]]"]
causes: []
neighbour: ["[[Differential signalling and common-mode rejection]]", "[[RS-232 and RS-485: electrical layers under the UART]]", "[[CAN: differential bus with dominant and recessive arbitration]]", "[[Ethernet magnetics and galvanic isolation]]"]
same_principle: []
analogy:
  - target: "[[A wave running down a rope whose far end is tied to a wall versus held by a hand that moves with it]]"
    breaks_where: "a rope reflects energy visibly; on a bus the reflection arrives as a false logic level at a sampling instant, and it only matters when the rope is long compared with the wave"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the problem from the physics: a cable or trace is a transmission line with a characteristic impedance (120 ohm for RS-485 and CAN twisted pair, 100 ohm differential for LVDS and Ethernet, 90 ohm for USB 2.0), and an edge that reaches an end whose impedance differs is partly reflected back, so without a matched load each edge bounces between the ends and the receiver may sample the reflection instead of the bit."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/ti-snla187-lvds-owners-manual.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a resistor at the end of a long wire swallows the signal so it cannot bounce back and confuse the receiver'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism: a resistor equal to the line's characteristic impedance across the far end makes the line look infinitely long to the arriving wave, so the energy is absorbed rather than reflected; on a multi-drop bus the trunk has two ends and both carry a terminator (two 120 ohm resistors on RS-485 and CAN, which also sets the 54 to 60 ohm load the driver must swing 1.5 V across), while a point-to-point link terminates at the receiver only."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains when it is needed and when it is not: reflections matter only when the line is electrically long compared with the edge, so the RS-485 guide bounds unterminated stubs to about one tenth of the driver's rise time times the propagation velocity (stub length in feet about tr in ns times velocity factor times 0.1 times c), which is why slow-edge drivers tolerate longer stubs and why short on-board links often skip termination."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the costs and the common mistakes: a terminator is a DC load, so it halves the driver's available swing and burns power (which is why LVDS uses a current-mode driver and a small swing), a bus with terminators at more than two points or in the middle has impedance steps that reflect, and a bus with none at a short stub works at low speed and then fails when the data rate or cable length grows, which makes under-termination a classic field failure."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it is a [[Physical layer]] rule that [[RS-232 and RS-485: electrical layers under the UART]], [[CAN: differential bus with dominant and recessive arbitration]], USB and Ethernet each apply (Ethernet puts the 100 ohm match on the PHY side of the transformer and a 75 ohm common-mode network on the centre taps, see [[Ethernet magnetics and galvanic isolation]]); it accompanies [[Differential signalling and common-mode rejection]] because the long pairs that need noise immunity are the same lines that need matching."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-snla079-phyter-design-guide.md
    source_confidence: solid
  - id: m1
    text: "every node on a multi-drop bus should carry its own termination resistor"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: solid
  - id: m2
    text: "termination is only needed when the cable is longer than a few metres, whatever the edge rate"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A CAN network ran for two years; after a new node was added at the end of a 15 m branch the bus began logging errors, and removing the new node fixes it even though the node itself passes every bench test. Explain what the branch did to the signal and what a correct installation would have changed."
  - lens: what_if
    text: "If a driver's edges were made ten times slower, what happens to the maximum length of an unterminated stub, and what else is lost?"
  - lens: why_not
    text: "Why does a bus put a matched resistor at each end of the trunk rather than simply using a stronger driver to overpower whatever bounces back?"
---

# Termination as impedance matching

**In one breath.** Put a resistor matching the cable's impedance at the far end and the edge gets absorbed instead of bouncing back and being read as a false bit.

**Why it exists.** A cable or a board trace is a transmission line with its own characteristic impedance: about 120 ohm for RS-485 and CAN twisted pair, 100 ohm differential for LVDS and Ethernet, 90 ohm for USB. When an edge reaches an end with a different impedance, part of it reflects. Without a matched load each edge rattles back and forth between the ends, and the receiver may sample the echo instead of the bit.

**How it works.** A resistor equal to the line's impedance, across the far end, makes the line look infinitely long to the arriving wave. The energy goes into the resistor instead of coming back. A point-to-point link terminates at the receiver. A multi-drop trunk has two ends, so it gets a terminator at each, and only there. On RS-485 and CAN those two 120 ohm resistors also form the load the driver has to swing its 1.5 V across.

**Where it breaks.** Reflections only matter when the line is long compared with the edge. The RS-485 guide keeps unterminated stubs to about a tenth of the driver's rise time in travel distance, which is why slow-edged drivers tolerate longer stubs and short on-board links often skip termination. Termination is also a DC load: it eats driver swing and burns power, which is one reason LVDS uses a current-mode driver and a small swing. The classic mistakes are a terminator on every node, a terminator in the middle, or none at all. Each leaves impedance steps that reflect, and the last works fine at low speed, then fails in the field when the rate or the cable grows.

**Nearest thing you already know.** A wave running down a rope whose far end is tied to a wall, versus held by a hand that moves with it and soaks up the wave. The edge: a rope's reflection is visible, while on a bus it arrives as a false level at a sampling instant, and it only matters when the rope is long compared with the wave. It is a [[Physical layer]] rule that [[RS-232 and RS-485: electrical layers under the UART]], [[CAN: differential bus with dominant and recessive arbitration]] and [[Ethernet magnetics and galvanic isolation]] all apply, and it travels with [[Differential signalling and common-mode rejection]] because the long pairs that need noise immunity are the same lines that need matching.

## Notes

The USB figure is for USB 2.0. The RS-485 trunk load is 54 to 60 ohm. The stub rule: stub length in feet is about rise time in ns times velocity factor times 0.1 times c. Ethernet puts its 100 ohm match on the PHY side of the transformer and a 75 ohm common-mode network on the centre taps.

## Sources

- [TI SLLA272D: The RS-485 Design Guide](sources/embedded-interfaces/ti-slla272-rs485-design-guide.md)
- [TI SNLA187: LVDS Owner's Manual](sources/embedded-interfaces/ti-snla187-lvds-owners-manual.md)
- [TI SLOA101B: Introduction to the Controller Area Network](sources/embedded-interfaces/ti-sloa101-can-introduction.md)
- [TI SNLA079D: PHYTER Design and Layout Guide](sources/embedded-interfaces/ti-snla079-phyter-design-guide.md)
