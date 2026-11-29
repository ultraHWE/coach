---
slug: differential-signalling
name: "Differential signalling and common-mode rejection"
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
neighbour: ["[[Termination as impedance matching]]", "[[RS-232 and RS-485: electrical layers under the UART]]", "[[CAN: differential bus with dominant and recessive arbitration]]", "[[USB signalling and speed tiers]]"]
same_principle: []
analogy:
  - target: "[[Weighing a parcel on a ship by comparing it with a known mass on the same deck]]"
    breaks_where: "the ship's motion is identical for both pans, which is the common-mode idea, but a balance has no bandwidth limit, whereas a receiver only rejects common-mode noise within its common-mode range and frequency"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the problem a single-ended signal cannot solve: a receiver that measures a wire against its own ground sees every ground-potential difference and every field that couples into the wire as signal, and over a long cable or a noisy plant those can exceed a logic swing, so the physics forces either a huge swing (RS-232's plus and minus volts) or a different way of carrying the bit."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'send the bit as the difference between two wires so that noise hitting both wires equally cancels out'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism: the driver puts equal and opposite signals on two adjacent wires and the receiver responds only to their difference, so noise coupled from crosstalk or EMI appears on both wires and cancels, while the equal and opposite currents cancel each other's fields and so emit little (TI LVDS manual); twisting the pair keeps the coupling equal, which is why RS-485, CAN, USB and Ethernet all run on twisted pairs."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-snla187-lvds-owners-manual.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Gives the numbers that show why the swing can be small: LVDS drives 3.5 mA into a 100 ohm termination for a nominal 350 mV and the receiver resolves 100 mV or less over a 0 to 2.4 V common-mode range; RS-485 drivers guarantee 1.5 V across 54 ohms and receivers detect 200 mV over a -7 V to +12 V common-mode range, and that margin, not the swing, is why RS-485 reaches about 1200 m."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains where it stops working: rejection holds only while the common-mode voltage stays inside the receiver's input range, so a ground-potential difference beyond it (the RS-485 guide warns designers to assume large ones on remote links) saturates the receiver, and the remedy is isolation (transformers, optocouplers) rather than more differential swing; it also costs two pins and a matched pair per signal, which is why on-board short links stay single-ended."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it is a [[Physical layer]] technique that [[RS-232 and RS-485: electrical layers under the UART]], [[CAN: differential bus with dominant and recessive arbitration]], [[USB signalling and speed tiers]] and the Ethernet PHY all rely on, it almost always comes with [[Termination as impedance matching]] because the same long pairs that need noise immunity are also transmission lines, and the same common-mode idea reappears in the [[Ethernet magnetics and galvanic isolation]] choke."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: m1
    text: "a differential receiver rejects any noise because it ignores ground entirely"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: solid
  - id: m2
    text: "differential signalling needs a large voltage swing to be noise-immune"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-snla187-lvds-owners-manual.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 300 m sensor link works on the bench but in the factory the receiver reports errors every time a nearby motor starts, even though an oscilloscope shows the two signal wires each swinging by several volts in step. Explain what is and is not going wrong at the receiver, and what decides whether the link survives."
  - lens: what_if
    text: "If the two wires of a pair were routed a few centimetres apart instead of twisted together, what changes about the noise that reaches the receiver, and why?"
  - lens: why_not
    text: "Why do long industrial links carry a few hundred millivolts on two wires rather than simply driving one wire with a bigger voltage?"
---

# Differential signalling and common-mode rejection

**In one breath.** Send the bit as the difference between two wires twisted together, so noise that hits both wires equally just cancels out at the receiver.

**Why it exists.** A single-ended receiver measures one wire against its own ground. Every ground-potential difference and every field that couples into the wire looks like signal. Over a long cable or in a noisy plant, that noise can be bigger than the logic swing. You either shout with a huge swing, the way RS-232 does with plus and minus volts, or you carry the bit a different way.

**How it works.** The driver puts equal and opposite signals on two adjacent wires. The receiver responds only to their difference. Crosstalk or interference lands on both wires about equally, so it drops out. The opposite currents also cancel each other's fields, so the pair radiates little. Twisting keeps the coupling equal on both wires. Because the receiver only cares about the difference, the swing can be small. LVDS drives about 350 mV and the receiver resolves 100 mV. RS-485 guarantees 1.5 V at the driver and detects 200 mV at the receiver. That margin, not the swing, is why RS-485 reaches about 1200 m. It is a [[Physical layer]] trick that [[RS-232 and RS-485: electrical layers under the UART]], [[CAN: differential bus with dominant and recessive arbitration]], [[USB signalling and speed tiers]] and Ethernet all lean on.

**Where it breaks.** The receiver does not ignore ground. It rejects common-mode noise only while that voltage stays inside its input range: 0 to 2.4 V for LVDS, -7 V to +12 V for RS-485. A remote link with a bigger ground difference saturates the receiver, and the fix is isolation (transformers, optocouplers), not more swing. It also costs two pins and a matched pair per signal, which is why short on-board links stay single-ended. The long pairs that need this are also transmission lines, so it nearly always travels with [[Termination as impedance matching]].

**Nearest thing you already know.** Weighing a parcel on a ship by balancing it against a known mass on the same deck: the ship's heave moves both pans equally and drops out. The edge: a balance has no bandwidth or range limit, while a receiver only rejects common-mode noise within its common-mode range and frequency.

## Notes

LVDS figures: 3.5 mA into a 100 ohm termination. RS-485 driver figure is 1.5 V across 54 ohms. The same common-mode idea, applied to currents, reappears in the choke inside [[Ethernet magnetics and galvanic isolation]].

## Sources

- [TI SNLA187: LVDS Owner's Manual](sources/embedded-interfaces/ti-snla187-lvds-owners-manual.md)
- [TI SLLA272D: The RS-485 Design Guide](sources/embedded-interfaces/ti-slla272-rs485-design-guide.md)
- [TI SLOA101B: Introduction to the Controller Area Network](sources/embedded-interfaces/ti-sloa101-can-introduction.md)
