---
slug: rs232-and-rs485
name: "RS-232 and RS-485: electrical layers under the UART"
subjects: [embedded-interfaces]
kind: interface
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[UART: asynchronous framing on an agreed baud rate]]", "[[Differential signalling and common-mode rejection]]"]
causes: []
neighbour: ["[[Termination as impedance matching]]", "[[CAN: differential bus with dominant and recessive arbitration]]", "[[Ethernet magnetics and galvanic isolation]]"]
same_principle: ["[[Differential signalling and common-mode rejection]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why the UART needs an electrical layer and why there are two: a UART's logic levels survive a few centimetres of board, and to cross a room or a plant the bits need a swing and a noise margin the chip cannot give; RS-232 (1962) answered with large single-ended swings between two devices, and RS-485 answered later with a small differential signal on a twisted pair that many devices can share over long distances."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'RS-232 is the big plus-and-minus-volts version for one cable between two boxes; RS-485 is the two-wire version that goes far and lets many devices share'"
  - id: c2
    slot: mechanism
    text: "Explains RS-232's mechanism and its limits: the driver inverts and level-shifts the UART's logic so a 1 is a negative voltage and a 0 a positive one on the wire, the receiver thresholds against its own ground, so every volt of ground difference eats margin, and the slew-rate rule of at most 4 percent of a bit period is hard to meet on long capacitive runs at 192 kbit/s, which is why RS-232 stays short and point to point."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains RS-485's mechanism with the standard's numbers: a driver must put at least 1.5 V differential across a 54 ohm load and a receiver must detect 200 mV, over a common-mode range of -7 V to +12 V, which is the margin that lets 120 ohm twisted pair reach about 1200 m before the cable's resistance halves the signal; up to 32 unit loads of 12 kohm each may hang on the trunk (256 nodes with 1/8-UL transceivers), and because many drivers share the pair each one has an enable so that exactly one drives at a time."
    axes: {mechanism: 1, accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the practical design rules and what breaks them: the trunk is terminated with 120 ohm at each end only, stubs must be electrically short (under a tenth of the driver rise time in flight time, so slow-edged drivers allow longer stubs), an idle bus floats inside the 200 mV dead band so failsafe biasing (about 523 ohm resistors around the terminator at 5 V) is needed to define a level, and large ground-potential differences on remote links demand isolation rather than reliance on the earth path."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Places it in the graph: it is the physical layer under [[UART: asynchronous framing on an agreed baud rate]], an application of [[Differential signalling and common-mode rejection]] and [[Termination as impedance matching]], and the nearest relative of [[CAN: differential bus with dominant and recessive arbitration]], which uses the same 120 ohm twisted pair but adds dominant/recessive levels so that the bus itself arbitrates instead of software policing the driver enables."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: m1
    text: "RS-485 is just RS-232 with the voltages changed"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: solid
  - id: m2
    text: "an RS-485 node should be fitted with its own 120 ohm terminator wherever it sits on the bus"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 500 m RS-485 network of 20 meters reads reliably by day but shows corrupted frames at night when nothing on the line changes except that the building's lighting switches over. Explain what the receivers are seeing and which two design rules decide whether this network survives it."
  - lens: what_if
    text: "If an RS-485 bus were left with no biasing resistors at all, what would receivers report between frames, and why does the standard's threshold make that unavoidable?"
  - lens: why_not
    text: "Why did industry move from large single-ended swings to a signal of a few hundred millivolts on two wires for long links, when the bigger swing seems to offer more margin?"
---

# RS-232 and RS-485: electrical layers under the UART

**In one breath.** The UART decides the bits; RS-232 and RS-485 decide what voltages carry them down a cable. RS-232 is the old point-to-point serial port, RS-485 the twisted-pair bus you run across a factory.

**Why it exists.** A UART's logic levels survive a few centimetres of board. To cross a room or a plant, the bits need more swing and noise margin than the chip can give. RS-232 answered with big single-ended swings between two devices. RS-485 came later with a small differential signal on a twisted pair that many devices can share over long distances. It is not RS-232 with the voltages changed.

**How it works.** An RS-232 driver inverts and level-shifts the logic, so a 1 is a negative voltage on the wire and a 0 a positive one. The receiver compares against its own ground, so every volt of ground difference eats margin. RS-485 drives the difference between two wires instead, the idea in [[Differential signalling and common-mode rejection]]. The driver guarantees at least 1.5 V of difference and the receiver needs only 200 mV, anywhere across a wide common-mode range. That margin carries twisted pair about 1200 m before cable resistance halves the signal. Up to 32 standard loads share the trunk, more with lighter-load transceivers. Since many drivers share one pair, each has an enable, and exactly one may drive at a time.

**Where it breaks.** RS-232's slew-rate rule is hard to meet on long, capacitive runs at high baud rates, so it stays short and point to point. RS-485 has its own rules. Terminate the trunk with 120 ohm at each end only, not at every node; see [[Termination as impedance matching]]. Keep stubs electrically short; slow-edged drivers allow longer ones. An idle bus floats inside the 200 mV dead band, so the receivers' output is undefined between frames unless failsafe biasing sets a level. And on remote links with big ground differences, use isolation rather than trusting the earth path, the same problem [[Ethernet magnetics and galvanic isolation]] solves for Ethernet.

**Nearest thing you already know.** [[CAN: differential bus with dominant and recessive arbitration]] is the closest relative: same 120 ohm twisted pair. The edge: on RS-485 two drivers at once is contention, so software must police the enables, while CAN's dominant and recessive levels let the bus arbitrate itself. Both sit under the framing of [[UART: asynchronous framing on an agreed baud rate]] or its equivalent.

## Notes

RS-232 details come from the Maxim note's background section only (marked thin); the RS-485 numbers are from the TI design guide. RS-232 dates from 1962 (EIA); its slew limit is 4 percent of a bit period, quoted at 192 kbit/s. RS-485 figures: 1.5 V across 54 ohms, 200 mV threshold, -7 V to +12 V common mode, 32 unit loads of 12 kohm each (256 nodes with 1/8-UL parts), stubs under a tenth of the driver rise time in flight time, failsafe bias of about 523 ohm around the terminator at 5 V.

## Sources

- [TI SLLA272D: The RS-485 Design Guide](sources/embedded-interfaces/ti-slla272-rs485-design-guide.md)
- [Maxim AN2141: Determining Clock Accuracy Requirements for UART Communications](sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md)
- [TI SLOA101B: Introduction to the Controller Area Network](sources/embedded-interfaces/ti-sloa101-can-introduction.md)
