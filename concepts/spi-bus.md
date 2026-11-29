---
slug: spi-bus
name: "SPI: the four-wire synchronous bus"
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
neighbour: ["[[I2C: the open-drain two-wire bus]]", "[[UART: asynchronous framing on an agreed baud rate]]", "[[SPI clock polarity and phase (CPOL and CPHA)]]", "[[SPI chip select, device count and daisy chaining]]"]
same_principle: []
analogy:
  - target: "[[Two people passing beads along a string, one bead per tick of a metronome]]"
    breaks_where: "the beads move both ways at once on SPI, and the metronome belongs to one side only"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why SPI exists: a microcontroller needs a cheap way to move bytes to and from peripherals on the same board at tens of megabits, and the simplest hardware that does it is two shift registers clocked together, which needs no addressing, no acknowledgement and no pull-up network, so Motorola's SPI is essentially that: one master supplies the clock, a slave select, and the two data directions."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/nxp-an991-spi.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'four wires: a clock, a select line, data out and data in; the master clocks bits out while bits come back on the other wire'"
  - id: c2
    slot: mechanism
    text: "Explains the exchange mechanism: on each clock pulse one bit leaves the master on MOSI and one bit leaves the slave on MISO, so after eight clocks the two shift registers have swapped contents, which is why SPI is full duplex by construction and why a master must clock out dummy bytes to read, and why there is no acknowledge, the slave simply shifts whatever it holds."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-an991-spi.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the role of slave select as both addressing and framing: the active-low SS enables exactly one slave's shift register and its tri-state MISO driver, and its falling edge is the only frame delimiter SPI has, so a transfer is whatever happens between SS low and SS high; AN991 notes that a master seeing its own SS pulled low is demoted to slave, which is how a multi-master system is guarded."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-an991-spi.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the limits and their cause: there is no standard body behind SPI, so there is no defined maximum clock (each slave's datasheet sets it, and the slave must be able to shift at least as fast as the master clocks), no flow control, no error detection, no hot plugging and no interrupt path, and every slave needs its own select pin, so SPI trades every convenience for speed and simplicity on a short board-level link."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-spi.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Places it in the graph: it is a synchronous instance of [[Clocking, framing and addressing on serial links]] that answers the clock question with a wire and the addressing question with a pin, which is exactly what [[I2C: the open-drain two-wire bus]] avoids and [[UART: asynchronous framing on an agreed baud rate]] handles with a start bit; its two configuration gotchas are [[SPI clock polarity and phase (CPOL and CPHA)]] and the pin budget in [[SPI chip select, device count and daisy chaining]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-spi.md
    source_confidence: solid
  - id: m1
    text: "an SPI slave acknowledges each byte so the master knows it was received"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/wikipedia-spi.md
    source_confidence: solid
  - id: m2
    text: "SPI has a fixed maximum clock rate defined by the standard"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/wikipedia-spi.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A firmware engineer reads a register from an SPI flash by sending the command byte and then reading the data register once, and always gets back the command byte's echo. Explain what the hardware did and what the correct sequence has to be."
  - lens: what_if
    text: "If the select line were removed and the clock alone marked activity, what would the slave lose the ability to know, and how would a transfer's boundaries have to be recovered instead?"
  - lens: why_not
    text: "Why does SPI leave out an acknowledge and a check field when adding them would cost only a few gates?"
---

# SPI: the four-wire synchronous bus

**In one breath.** SPI is the fast, dumb board-level bus: a clock, a select line, and two data wires, with no addresses, no acks and no rules beyond what each chip's datasheet says.

**Why it exists.** A microcontroller needs a cheap way to move bytes to and from chips on the same board at tens of megabits. The simplest hardware that does that is two shift registers clocked together. No addressing, no acknowledge, no pull-ups. Motorola's SPI is that idea with a few wires attached: the master supplies the clock, a slave select, and one data line each way.

**How it works.** On every clock pulse, one bit leaves the master on MOSI and one bit leaves the slave on MISO. After eight clocks the two shift registers have swapped contents. So SPI is full duplex whether you want it or not. To read, the master has to clock out dummy bytes; whatever it sends with the command, the reply comes on the following clocks. Slave select does two jobs at once. It enables exactly one slave's shift register and output driver, which is the addressing. And its edges are the only frame markers SPI has: a transfer is whatever happens between select going low and going high. A master that sees its own select pulled low gets demoted to slave, which is how multi-master setups are guarded.

**Where it breaks.** No standards body stands behind SPI. There is no defined top clock; each slave's datasheet sets it, and the slave must shift at least as fast as the master clocks. There is no acknowledge: the slave just shifts out whatever it holds, so the master never learns whether a byte landed. No error check, no flow control, no hot plugging, no interrupt path. Every slave costs another select pin, the subject of [[SPI chip select, device count and daisy chaining]], and the clock edge convention varies by chip, the subject of [[SPI clock polarity and phase (CPOL and CPHA)]].

**Nearest thing you already know.** Two people passing beads along a string, one bead per tick of a metronome. The edge: on SPI beads move both ways at once, and the metronome belongs to one side only. In terms of [[Clocking, framing and addressing on serial links]], SPI answers the clock question with a wire and the addressing question with a pin, which [[I2C: the open-drain two-wire bus]] avoids with an address on the wire and [[UART: asynchronous framing on an agreed baud rate]] handles with a start bit.

## Notes

Signal names: SCK, MOSI, MISO, active-low SS. Motorola's AN991 is the origin document for the 68HC05 SPI block; the Wikipedia page is used only for the limitations list and the statement that no formal standard exists (marked thin).

## Sources

- [Motorola/NXP AN991: Using the Serial Peripheral Interface](sources/embedded-interfaces/nxp-an991-spi.md)
- [Wikipedia: Serial Peripheral Interface](sources/embedded-interfaces/wikipedia-spi.md)
