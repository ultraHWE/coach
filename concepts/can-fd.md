---
slug: can-fd
name: "CAN FD: switching the bit rate after arbitration"
subjects: [embedded-interfaces]
kind: protocol
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[CAN: differential bus with dominant and recessive arbitration]]"]
causes: []
neighbour: ["[[CAN error detection and error confinement]]", "[[Arbitration as distributed priority]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the problem and the insight: classical CAN's 1 Mbit/s and 8-byte payload were set by arbitration, which needs every node to see every other node's bit within one bit time across the whole bus, but once arbitration is won only one node transmits and the rest merely synchronise to it, so the propagation constraint no longer applies and the bits can be made shorter for the rest of the frame."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/kvaser-can-fd-tutorial.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the slow part is only needed while nodes are competing; after one wins, the bus speeds up for the data and slows down again for the acknowledge'"
  - id: c2
    slot: mechanism
    text: "Explains where the switch happens and why there: the FDF bit, placed after the identifier so it stays out of arbitration, marks an FD frame; if the BRS bit is recessive the bit time shortens at the BRS sample point and the data, DLC and CRC run at the data rate (typically 2 to 8 times nominal, up to 8 Mbit/s), then at the CRC delimiter's sample point the bus returns to the nominal rate so that the acknowledge slot, where many nodes drive at once, is again under the propagation rule."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/kvaser-can-fd-tutorial.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the payload and CRC changes as consequences: the DLC keeps its 4 bits but above 8 maps to 12, 16, 20, 24, 32, 48 and 64 bytes, and because longer frames with more stuff bits weakened the old 15-bit CRC, ISO CAN FD uses a 17-bit CRC up to 16 bytes and 21-bit above, includes the stuff bits in the calculation and sends a 3-bit stuff-bit count ahead of the CRC."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/kvaser-can-fd-tutorial.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the limits of the faster phase: the switch must land on a common sample point, and a 20 percent sample-point error tolerated at the nominal rate becomes 40 percent of a bit at twice the rate, so bit-timing configuration, oscillator quality, cable length and layout, transceiver choice and EMC filters all cap the data rate, and mismatched bit timing is the most common field fault; every node on the bus must be FD-capable or at least FD-tolerant, since a classical controller sees the fast bits as errors."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/kvaser-can-fd-tutorial.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it keeps the physical layer and arbitration of [[CAN: differential bus with dominant and recessive arbitration]] unchanged, it is a direct consequence of understanding what in [[Arbitration as distributed priority]] actually requires the slow bit, and it revises [[CAN error detection and error confinement]]'s CRC because the longer frames exposed a weakness in the stuffing-plus-CRC combination."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/kvaser-can-fd-tutorial.md
    source_confidence: solid
  - id: m1
    text: "CAN FD raises the arbitration bit rate as well as the data bit rate"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/kvaser-can-fd-tutorial.md
    source_confidence: solid
  - id: m2
    text: "the acknowledge slot in a CAN FD frame is sent at the fast data rate"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/kvaser-can-fd-tutorial.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A fleet upgrade sets every node to 500 kbit/s nominal and 4 Mbit/s data; it works on a 5 m bench harness and throws CRC and bit errors on the 30 m vehicle harness, while the same vehicle is clean with the data rate set equal to nominal. Explain which phase of the frame is failing and what, physically, changed between bench and vehicle."
  - lens: what_if
    text: "If the acknowledge slot were also sent at the fast data rate, what would go wrong on a long bus, and why does it not go wrong for the data bytes?"
  - lens: why_not
    text: "Why did the designers make the faster phase start after the identifier rather than simply defining a new, faster CAN with a shorter maximum cable?"
---

# CAN FD: switching the bit rate after arbitration

**In one breath.** CAN FD keeps the slow bit only for the part of the frame where nodes compete, sprints through the data, then slows down again for the acknowledge.

**Why it exists.** Classical CAN tops out around 1 Mbit/s and 8 bytes per frame. That ceiling comes from arbitration: every node has to see every other node's bit within one bit time across the whole bus. But once arbitration is won, only one node is transmitting and the rest just sync to it. The propagation rule no longer applies, so the bits can get shorter for the rest of the frame.

**How it works.** A flag bit placed after the identifier, so it stays out of arbitration, marks the frame as FD. If the bit-rate-switch bit is recessive, the bit time shortens at its sample point. The length code, the data and the CRC then run at the data rate, typically 2 to 8 times nominal and up to 8 Mbit/s. At the CRC delimiter's sample point the bus drops back to the nominal rate. That matters because in the acknowledge slot many nodes drive at once, and the propagation rule is back. With the faster phase, the payload grows: the 4-bit length code now reaches 64 bytes. Longer frames with more stuff bits weakened the old CRC, so FD uses a longer one, counts the stuff bits into it, and sends a stuff-bit count ahead of it.

**Where it breaks.** The switch has to land on a common sample point. A 20 percent sample-point error you could live with at the nominal rate becomes 40 percent of a bit at twice the rate. So bit-timing settings, oscillator quality, cable length and layout, transceiver choice and EMC filters all cap the data rate, and mismatched bit timing is the most common field fault. Every node on the bus must be FD-capable or at least FD-tolerant; a classical controller reads the fast bits as errors.

**Nearest thing you already know.** A one-lane bridge with traffic lights: crossing order is settled slowly and carefully, then the winner floors it. The edge: the speed-up only works because nobody else is driving during the fast part, which is exactly what [[Arbitration as distributed priority]] guarantees and why the shared acknowledge goes slow again. Physical layer and arbitration stay those of [[CAN: differential bus with dominant and recessive arbitration]]; the CRC change revises [[CAN error detection and error confinement]].

## Notes

Field names: FDF marks the FD frame, BRS switches the rate, DLC is the length code (above 8 it maps to 12, 16, 20, 24, 32, 48, 64 bytes). ISO CAN FD (ISO 11898-1:2015) uses a 17-bit CRC up to 16 bytes and 21-bit above, replacing classical CAN's 15-bit CRC.

## Sources

- [Kvaser: CAN FD Protocol Tutorial](sources/embedded-interfaces/kvaser-can-fd-tutorial.md)
- [TI SLOA101B: Introduction to the Controller Area Network](sources/embedded-interfaces/ti-sloa101-can-introduction.md)
