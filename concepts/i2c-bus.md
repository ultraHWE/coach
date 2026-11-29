---
slug: i2c-bus
name: "I2C: the open-drain two-wire bus"
subjects: [embedded-interfaces]
kind: interface
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Clocking, framing and addressing on serial links]]"]
causes: []
neighbour: ["[[SPI: the four-wire synchronous bus]]", "[[I3C: what it changes over I2C and why]]", "[[I2C clock stretching and multi-controller arbitration]]", "[[I2C bus capacitance as the speed limit]]", "[[I2C stuck bus]]", "[[Addressing at each layer]]"]
same_principle: []
analogy:
  - target: "[[A party line telephone where anyone can pull the line down but only a spring pulls it up]]"
    breaks_where: "on a party line talkers interrupt each other; on I2C a controller addresses one target and the ninth clock asks it to confirm"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why I2C exists: Philips wanted many ICs on one board to be controlled over as few pins and tracks as possible, so the bus uses two shared wires, puts a 7-bit address in the frame instead of a select pin per device, and makes every device's output open-drain so that any number of them can share the wire without ever driving against each other."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'two wires shared by everything; devices can only pull the wires down, resistors pull them up, and each device has an address'"
  - id: c2
    slot: mechanism
    text: "Explains the electrical mechanism and its consequence: with open-drain outputs and a pull-up per line the bus is a wired-AND, high only when nobody pulls low, which is what makes it safe to share, lets a target hold the clock (clock stretching) and lets two controllers arbitrate without damage, but it also means every rising edge is the pull-up charging the bus capacitance, so edges are slow and the pull-up must be sized between the 3 mA sink limit and the rise-time limit."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slva704-i2c.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains framing and addressing: data on SDA may change only while SCL is low, so an SDA edge while SCL is high is impossible as data and is used as the delimiter (high-to-low is START, low-to-high is STOP, a repeated START keeps the bus without releasing it); the first byte after START is the 7-bit address plus a read/write bit, and every byte is followed by a ninth clock in which the transmitter releases SDA and the receiver pulls it low to acknowledge, a high meaning NACK."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains what NACK means and the bus's limits: UM10204 lists five reasons for a NACK (no device at the address, device busy, data not understood, cannot take more bytes, controller-receiver ending a read), so a NACK is a protocol signal rather than an error flag; the speed grades are 100 kbit/s Standard, 400 kbit/s Fast, 1 Mbit/s Fast-mode Plus and 3.4 Mbit/s High-speed, the bus has no CRC, and the capacitance limit of 400 pF, not an address count, bounds how many devices it can carry."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Places it in the graph: it answers the addressing question of [[Clocking, framing and addressing on serial links]] in the frame rather than with a pin, which is what [[SPI: the four-wire synchronous bus]] cannot do, its address is a link-local one in the sense of [[Addressing at each layer]], its open-drain wire is what enables [[I2C clock stretching and multi-controller arbitration]] and what causes [[I2C bus capacitance as the speed limit]] and [[I2C stuck bus]], and [[I3C: what it changes over I2C and why]] exists to keep the two wires while removing those costs."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: m1
    text: "a NACK on the I2C bus always means a transmission error"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: m2
    text: "I2C devices drive SDA high and low like any logic output"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-slva704-i2c.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A board with eight sensors on one two-wire bus works at 100 kHz but at 400 kHz the controller reports that every device stops responding, and a scope shows the clock's rising edges look like ramps. Explain what the ramps are, why the devices stop responding, and what the two possible fixes are."
  - lens: what_if
    text: "If devices on this bus had ordinary push-pull outputs instead of open-drain ones, what would happen the first time two devices disagreed about the line, and which features of the bus would become impossible?"
  - lens: why_not
    text: "Why does the bus signal the start of a frame with a data-line edge during the clock-high period rather than with a dedicated start bit, as a UART does?"
---

# I2C: the open-drain two-wire bus

**In one breath.** I2C is the two-wire bus you hang sensors and small chips on: every device shares the same clock and data line, and you pick one by sending its address.

**Why it exists.** Philips wanted many chips on one board controlled over as few pins and tracks as possible. So I2C puts a 7-bit address in the frame, uses two shared wires, SDA and SCL, and makes every output open-drain. That way any number of devices can share a wire without ever driving against each other.

**How it works.** Each line has a pull-up. Devices can only pull low or let go. The line is high only when nobody pulls it down, a wired-AND. That is what makes sharing safe. Framing uses the one thing data never does. Data on SDA only changes while SCL is low, so an SDA edge while SCL is high must be a delimiter. Falling means START, rising means STOP, and a repeated START keeps the bus without letting go. The first byte is the address plus a read/write bit. After every byte comes a ninth clock: the transmitter lets go of SDA and the receiver pulls it low to acknowledge.

**Where it breaks.** Every rising edge is just the pull-up charging the bus capacitance, so edges are slow. The pull-up has to sit between the 3 mA sink limit and the rise-time limit, and the speed grades follow: 100 kbit/s, 400 kbit/s, 1 Mbit/s and 3.4 Mbit/s. The 400 pF capacitance limit, not the address space, caps how many devices fit; see [[I2C bus capacitance as the speed limit]]. A high in the acknowledge slot, a NACK, is a normal protocol signal with five defined meanings, not an error flag. No CRC either. The same open-drain wire gives you [[I2C clock stretching and multi-controller arbitration]] and also the [[I2C stuck bus]], and [[I3C: what it changes over I2C and why]] keeps the two wires while removing those costs.

**Nearest thing you already know.** A party-line telephone where anyone can pull the line down but only a spring pulls it up. The edge: on a party line talkers interrupt each other; on I2C one controller addresses one target and the ninth clock asks it to confirm. It answers the addressing question of [[Clocking, framing and addressing on serial links]] in the frame rather than with a pin, which [[SPI: the four-wire synchronous bus]] cannot do, and its address is link-local in the sense of [[Addressing at each layer]].

## Notes

The spec uses controller/target; older texts and the TI note use master/slave. The criteria follow the spec's terms. Rise-time limits: 1000 ns, 300 ns and 120 ns for Standard, Fast and Fast-mode Plus. The five NACK reasons: no device at the address, device busy, data not understood, cannot take more bytes, controller-receiver ending a read.

## Sources

- [NXP UM10204: I2C-bus specification and user manual](sources/embedded-interfaces/nxp-um10204-i2c-spec.md), Rev. 7
- [TI SLVA704: Understanding the I2C Bus](sources/embedded-interfaces/ti-slva704-i2c.md)
