---
slug: i2c-clock-stretching-and-arbitration
name: "I2C clock stretching and multi-controller arbitration"
subjects: [embedded-interfaces]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[I2C: the open-drain two-wire bus]]"]
requires: ["[[I2C: the open-drain two-wire bus]]"]
causes: []
neighbour: ["[[I2C stuck bus]]", "[[Arbitration as distributed priority]]", "[[Sliding window and flow control]]"]
same_principle: ["[[Arbitration as distributed priority]]", "[[Sliding window and flow control]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the two problems the wired-AND solves for free: a target that receives a byte faster than it can store it needs a way to make the controller wait without any extra wire, and two controllers that start within the same hold time need a way to decide who continues without corrupting either transfer; both exist because the bus is shared and neither needs a third party."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a slow device can hold the clock down to say wait, and if two masters start together the one sending a zero where the other sends a one keeps the bus'"
  - id: c2
    slot: mechanism
    text: "Explains clock stretching as flow control: after acknowledging a byte a target may hold SCL low, and because SCL is wired-AND the controller's clock cannot rise until the target releases it, so the controller is forced into a wait state until the target is ready; this works at byte level (the common case) or at bit level (a slow microcontroller stretching every clock), is optional, and most targets cannot do it because they have no SCL driver at all."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains clock synchronisation and arbitration: competing controllers' clocks are wired-AND so the low period is set by the longest low and the high period by the shortest high, giving one synchronised SCL; then bit by bit, while SCL is high, each controller compares SDA with what it sent, and the first one to send a high and read a low has lost, switches off its SDA driver and must retry later, while the winner continues untouched, so no information is lost and no priority order or central controller exists."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the limits and the edge cases: arbitration is decided purely by the bytes sent, so two controllers sending identical transactions both complete without noticing; a controller that loses during the address phase must switch to target mode at once because the winner may be addressing it; the spec declares the outcome undefined if one controller sends a repeated START or STOP while the other is still sending data; and in High-speed mode arbitration and stretching exist only in the preamble, bit-level stretching being impossible at 3.4 Mbit/s."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: both mechanisms are consequences of the open-drain wire in [[I2C: the open-drain two-wire bus]]; stretching is the one-hop, hardware form of the receiver-paces-sender idea in [[Sliding window and flow control]], arbitration is an instance of [[Arbitration as distributed priority]] shared with CAN and I3C, and a target that stretches forever is one route into [[I2C stuck bus]], which is why I3C forbids stretching."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md
    source_confidence: solid
  - id: m1
    text: "when two I2C controllers collide, both transfers are corrupted and both must retry"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: m2
    text: "every I2C target can stretch the clock"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A controller that uses a push-pull clock output to save a pull-up works with ten sensors but locks up the moment an EEPROM is added that takes a few milliseconds to write a page. Explain what the EEPROM is trying to do, why the controller cannot see it, and what the cost of the fix is."
  - lens: what_if
    text: "If two controllers happened to send byte-for-byte identical transactions at the same moment, what would each observe on the bus and at what point, if any, would either learn that the other existed?"
  - lens: why_not
    text: "Why does this bus let a slow target hold the clock rather than having the controller poll a status bit, which would also work?"
---

# I2C clock stretching and multi-controller arbitration

**In one breath.** Because any I2C device can hold a line low, a slow target can make the controller wait just by sitting on the clock, and two controllers that start together sort out who goes first without wrecking either transfer.

**Why it exists.** Two problems come with a shared bus. A target may get bytes faster than it can store them and needs to say "wait" with no extra wire. And two controllers may start within the same moment and need to decide who continues without corrupting anything. The wired-AND of [[I2C: the open-drain two-wire bus]] solves both for free, with no third party.

**How it works.** Stretching first. After acknowledging a byte, a target may hold SCL low. The controller lets go of its clock, but the line cannot rise until the target lets go too. So the controller is stuck in a wait state until the target is ready. That can happen per byte (the usual case) or on every bit (a slow microcontroller). Arbitration next. Competing controllers' clocks merge on the wire: the longest low sets the low time, the shortest high sets the high time. Then, bit by bit while SCL is high, each controller compares SDA with what it sent. The first one to send a high and read a low has lost. It switches off its data driver and tries again later. The winner carries on untouched. No priority table, no central controller; the bytes decide.

**Where it breaks.** Stretching is optional, and most targets cannot do it at all because they have no clock driver. A controller with a push-pull clock never sees a stretch. Two controllers sending identical bytes both finish without ever noticing each other. A controller that loses during the address must switch to target mode at once, since the winner may be addressing it. If one sends a repeated START or STOP while the other is still sending data, the spec calls the outcome undefined. In High-speed mode both mechanisms exist only in the preamble. And a target that stretches forever is one road into [[I2C stuck bus]], which is why I3C forbids stretching.

**Nearest thing you already know.** Stretching is the receiver pacing the sender, the one-hop hardware form of [[Sliding window and flow control]]; arbitration is [[Arbitration as distributed priority]], shared with CAN. The edge: a sliding window lets the sender keep several frames in flight, while a stretched I2C controller is frozen mid-bit with nothing in flight at all.

## Notes

The clock-synchronisation and arbitration rules are in the spec's sections on clock synchronisation, arbitration and clock stretching. Bit-level stretching is impossible at 3.4 Mbit/s.

## Sources

- [NXP UM10204: I2C-bus specification and user manual, 3.1.7 to 3.1.9](sources/embedded-interfaces/nxp-um10204-i2c-spec.md)
- [NXP TIP-1109: MIPI I3C training](sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md)
