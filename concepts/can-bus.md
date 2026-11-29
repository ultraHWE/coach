---
slug: can-bus
name: "CAN: differential bus with dominant and recessive arbitration"
subjects: [embedded-interfaces]
kind: protocol
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Clocking, framing and addressing on serial links]]", "[[Differential signalling and common-mode rejection]]", "[[Arbitration as distributed priority]]"]
causes: []
neighbour: ["[[RS-232 and RS-485: electrical layers under the UART]]", "[[Termination as impedance matching]]", "[[CAN error detection and error confinement]]", "[[CAN FD: switching the bit rate after arbitration]]"]
same_principle: ["[[I2C clock stretching and multi-controller arbitration]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what CAN was built for: dozens of controllers in a vehicle must share one cheap twisted pair in an electrically hostile place, with messages of different urgency, no master, and the guarantee that an urgent message is never delayed by a less urgent one that happened to start first; that is why CAN addresses messages rather than nodes and lets the bus itself arbitrate."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'everyone shares two wires, every message carries a priority number, and when two start together the lower number wins without either being damaged'"
  - id: c2
    slot: mechanism
    text: "Explains the physical layer that makes arbitration possible: CANH and CANL both rest near 2.5 V (recessive, a 1), and a transmitter drives CANH to about 3.5 V and CANL to about 1.5 V for a dominant 0, so a dominant bit from any node overrides a recessive bit from every other, the transceiver's receiver is tied to its own driver so each node reads the bus while writing, and the 120 ohm twisted pair terminated at both ends keeps edges clean."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the frame and arbitration: after a dominant start-of-frame bit the 11-bit (or 29-bit extended) identifier is sent most-significant bit first; nodes that started together compare each bit with the bus, and the first node to send a recessive 1 and read a dominant 0 drops out, so the lowest identifier wins and continues without any bit being damaged (CSMA/CD+AMP); the frame then carries control bits, 0 to 8 data bytes, a 15-bit CRC, an acknowledge slot that every receiver overwrites with a dominant bit, and an end-of-frame."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the speed-length limit from the physics of arbitration: because a node must see another node's dominant bit within the same bit time to lose correctly, the round-trip propagation across the bus plus transceiver loop delay must fit inside a bit, so ISO 11898 gives 1 Mbit/s at 40 m with at most 30 nodes and stubs under 0.3 m, and longer buses must run slower; bit stuffing after five equal bits keeps edges available for resynchronisation, which is also what the error frame deliberately violates."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Places it in the graph: it is [[Differential signalling and common-mode rejection]] on the same 120 ohm pair as RS-485 ([[RS-232 and RS-485: electrical layers under the UART]]) with [[Termination as impedance matching]] at both ends, it is the clearest instance of [[Arbitration as distributed priority]] and the same wired-logic trick as [[I2C clock stretching and multi-controller arbitration]], and its robustness comes from [[CAN error detection and error confinement]], while [[CAN FD: switching the bit rate after arbitration]] relaxes the speed limit where arbitration no longer needs it."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: m1
    text: "a CAN identifier is the address of the node that should receive the message"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: m2
    text: "a CAN bus can run at 1 Mbit/s over any cable length as long as it is terminated"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two controllers on a vehicle bus both transmit a frame at the same instant: one with identifier 0x100 and one with 0x0F0. Walk through what each sees on the wire bit by bit, who stops, and what happens to the frame that stopped."
  - lens: what_if
    text: "If the bus were lengthened from 40 m to 400 m, what in the arbitration mechanism forces the bit rate down, and by roughly what factor?"
  - lens: why_not
    text: "Why does CAN put a priority number in every frame instead of a destination address, when every other bus here addresses a device?"
---

# CAN: differential bus with dominant and recessive arbitration

**In one breath.** CAN is the car's shared twisted pair: every controller talks on it, there is no master, and every frame carries a priority number so the urgent message always gets through first.

**Why it exists.** A vehicle has dozens of controllers, an electrically hostile environment and a budget for one cheap pair of wires. Messages differ in urgency, and an urgent one must never wait behind a routine one that happened to start first. So CAN addresses messages, not nodes, and lets the bus itself pick the winner. That makes it the cleanest case of [[Arbitration as distributed priority]].

**How it works.** The two wires, CANH and CANL, both rest near 2.5 V. That is recessive, a logic 1. To send a dominant 0, a node pulls CANH up to about 3.5 V and CANL down to about 1.5 V. Any node's dominant bit overrides everyone else's recessive bit, and each transceiver reads the bus while it writes. A frame opens with a dominant start bit, then the identifier, most significant bit first. Nodes that started together compare each bit with the bus. The first to send a 1 and read back a 0 drops out. The lowest identifier wins and carries on, nothing damaged. After that come the data (up to 8 bytes), a CRC, and an acknowledge slot that every receiver overwrites with a dominant bit. After five equal bits the sender stuffs an opposite one, so there are always edges to resync on.

**Where it breaks.** Losing correctly means seeing the other node's dominant bit inside the same bit time. So the round trip across the bus, plus transceiver delay, must fit in one bit. That gives 1 Mbit/s at 40 m, with a cap on node count and short stubs; a longer bus has to run slower, terminated or not. Robustness against the bad bits that still get through is the job of [[CAN error detection and error confinement]], and [[CAN FD: switching the bit rate after arbitration]] lifts the speed limit where arbitration no longer needs it.

**Nearest thing you already know.** Electrically it is RS-485's cousin: [[Differential signalling and common-mode rejection]] on the same 120 ohm pair as in [[RS-232 and RS-485: electrical layers under the UART]], with [[Termination as impedance matching]] at both ends. The edge: on RS-485 two drivers at once is bus contention you must avoid, while on CAN the recessive level is only the bus at rest, so a dominant bit wins any collision cleanly, the same wired-logic trick as [[I2C clock stretching and multi-controller arbitration]].

## Notes

Frame limits: 11-bit identifier (29-bit extended), 0 to 8 data bytes, 15-bit CRC. The 40 m figure comes with at most 30 nodes and stubs under 0.3 m. Arbitration method is called CSMA/CD+AMP in the TI note.

## Sources

- [TI SLOA101B: Introduction to the Controller Area Network](sources/embedded-interfaces/ti-sloa101-can-introduction.md), which cites ISO 11898 for the speed, length and node limits
- [Kvaser: CAN Error Handling](sources/embedded-interfaces/kvaser-can-error-handling.md)
