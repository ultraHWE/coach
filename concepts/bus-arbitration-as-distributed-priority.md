---
slug: bus-arbitration-as-distributed-priority
name: "Arbitration as distributed priority"
subjects: [embedded-interfaces]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Clocking, framing and addressing on serial links]]"]
causes: []
neighbour: ["[[MAC and LLC sublayers]]", "[[I2C clock stretching and multi-controller arbitration]]", "[[CAN: differential bus with dominant and recessive arbitration]]"]
same_principle: []
analogy:
  - target: "[[A meeting where everyone starts talking and whoever is saying the lowest number keeps going]]"
    breaks_where: "people notice they lost only after a word or two; a bus node notices within the same bit, and no part of the winner's message is damaged"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the problem: when several transmitters share wires and may start at the same instant, something must decide who continues, and a central arbiter would add a device, wires and a single point of failure, so the buses in this subject let the wire itself decide by giving one logic level physical priority over the other."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'everyone starts talking, and the wire lets the most urgent message win without anyone being in charge'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism: each transmitter drives a bit and reads the wire back in the same bit time; because the wire is wired-AND (open-drain I2C: any device pulling low wins) or dominant-over-recessive (CAN: a dominant 0 overwrites a recessive 1), a node that sent the losing level sees the other level, knows it has lost, and stops driving, while the winner's bits are untouched, so arbitration is non-destructive and costs no bus time."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains why this makes priority a property of the message, not the node: the comparison runs bit by bit from the first bit sent, so whatever those first bits are (the CAN identifier, the I2C target address, the I3C dynamic address in an in-band interrupt) becomes a priority code in which the lowest numeric value wins, and the designer assigns urgency by assigning identifiers."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the limits: it works only while every node can see every other node's bit within the same bit time, so the propagation delay across the bus bounds the bit rate (CAN's 1 Mbps at 40 m), it needs a driver type that can be overridden (open-drain or dominant/recessive, which is also what limits rise time), and it gives no fairness, so a low-priority message can be starved under load."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it is the medium-access function the [[MAC and LLC sublayers]] describe, realised in [[I2C clock stretching and multi-controller arbitration]], [[CAN: differential bus with dominant and recessive arbitration]] and I3C's in-band interrupts; it depends on the framing rules in [[Clocking, framing and addressing on serial links]] because the compared bits must be aligned to a shared start condition."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md
    source_confidence: solid
  - id: m1
    text: "when two nodes collide on a CAN or I2C bus both messages are corrupted and both retry later"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: m2
    text: "the node with the higher identifier number wins arbitration"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "On a vehicle bus a diagnostic message that is sent every 10 ms gets through on the bench but is sometimes delayed by hundreds of milliseconds in the car, with no errors logged anywhere. Explain what is happening on the wire and what the designer chose, perhaps without noticing, that caused it."
  - lens: what_if
    text: "If a shared bus were driven with ordinary push-pull outputs instead of a wire type where one level can override the other, what would two nodes starting together do to each other's bits, and what would the bus then need instead?"
  - lens: why_not
    text: "Why do these buses let the message's first bits settle who continues, rather than adding a small controller chip that grants the bus in turn?"
---

# Arbitration as distributed priority

**In one breath.** On I2C and CAN nobody hands out the bus. Everyone who wants it just starts talking, and the wire itself lets the lowest number win, without damaging the winner's message.

**Why it exists.** Put several transmitters on shared wires and sooner or later two of them start at the same instant. Something has to decide who keeps going. A central arbiter would work, but it costs an extra device, extra wires and a single point of failure. These buses skip it by giving one logic level physical priority over the other.

**How it works.** Each transmitter drives a bit and reads the wire back in the same bit time. On I2C the data line is open-drain, so any device pulling low wins. On CAN a dominant 0 overwrites a recessive 1. A node that sent the losing level sees the other level, knows it lost, and stops driving. The winner never notices; its bits went through untouched, so the collision cost no bus time. The comparison starts at the first bit sent, so whatever comes first becomes a priority code: the CAN identifier, the I2C target address, the I3C dynamic address in an in-band interrupt. Lowest value wins. You set urgency by handing out identifiers. All of this rides on the framing in [[Clocking, framing and addressing on serial links]], because the compared bits must line up behind a shared start.

**Where it breaks.** Every node has to see every other node's bit within one bit time. So propagation delay across the bus caps the bit rate; CAN gets 1 Mbps at 40 m and has to slow down beyond that. The drivers must be overridable (open-drain or dominant/recessive), and that is also why rising edges are slow. And there is no fairness: under load, a low-priority message can be starved. This is the medium-access job the [[MAC and LLC sublayers]] describe, done in [[I2C clock stretching and multi-controller arbitration]] and [[CAN: differential bus with dominant and recessive arbitration]].

**Nearest thing you already know.** A meeting where everyone starts talking at once and whoever is saying the lowest number keeps going. The edge: people notice they lost only after a word or two, and the winner's sentence gets trampled. A bus node notices within the same bit, and the winner's message is intact.

## Notes

Shared principle across I2C, I3C and CAN.

## Sources

- [TI SLOA101B: Introduction to the Controller Area Network](sources/embedded-interfaces/ti-sloa101-can-introduction.md)
- [NXP UM10204: I2C-bus specification and user manual](sources/embedded-interfaces/nxp-um10204-i2c-spec.md)
- [NXP TIP-1109: MIPI I3C training](sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md)
