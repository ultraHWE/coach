---
slug: spi-chip-select-scaling-and-daisy-chaining
name: "SPI chip select, device count and daisy chaining"
subjects: [embedded-interfaces]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[SPI: the four-wire synchronous bus]]"]
requires: ["[[SPI: the four-wire synchronous bus]]"]
causes: []
neighbour: ["[[I2C: the open-drain two-wire bus]]", "[[SPI clock polarity and phase (CPOL and CPHA)]]", "[[I3C: what it changes over I2C and why]]"]
same_principle: []
analogy:
  - target: "[[A bucket brigade versus calling each person by name]]"
    breaks_where: "in a bucket brigade every bucket really reaches the end; in an SPI daisy chain the master must clock the whole chain's worth of bits to reach the last device, and every device must support pass-through"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why SPI scales badly and why that is a direct consequence of its design: because SPI carries no address in the frame, the only way to pick a slave is a dedicated select line, so N slaves cost N master pins and N traces, and the shared MISO works only because unselected slaves tri-state their output; with many peripherals the pin budget, routing and the fan-out on the clock and data lines become the limit long before the bit rate does."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-spi.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'every extra chip needs its own select wire from the controller'"
  - id: c2
    slot: mechanism
    text: "Explains the independent-select topology: clock, MOSI and MISO are shared, each slave has its own SS, the master lowers exactly one SS per transfer, and because CPHA = 0 devices treat the SS edge as the start of clocking, the select must go high between transfers to re-arm them; the NXP training deck counts SPI as four wires plus a select and an interrupt wire per device, which is the pin cost I3C was designed to remove."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains daisy chaining as the alternative trade: each slave's data output feeds the next slave's input and the last returns to the master, so the chain behaves as one long shift register sharing a single select, and the master shifts N words to reach every device; it saves N - 1 pins at the cost of latency proportional to chain length, the requirement that every device pass data through, and the loss of the ability to talk to one device alone."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-spi.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Explains how to choose: independent selects when devices need individual, low-latency access or have different modes (a mixed-mode bus already forces the master to reconfigure between devices); daisy chain when the devices are identical, read or written together (LED drivers, shift-register expanders) and the pin budget is tight; and I2C or I3C when the count grows past a handful and the throughput of a shared two-wire bus is enough."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-spi.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it to the graph: it is the cost of answering the addressing question in [[SPI: the four-wire synchronous bus]] with a pin, which [[I2C: the open-drain two-wire bus]] answers with a 7-bit address on the wire and [[I3C: what it changes over I2C and why]] answers with dynamically assigned addresses and in-band interrupts, removing both the select and the interrupt wires per device."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md
    source_confidence: solid
  - id: m1
    text: "SPI slaves can share one select line because the master addresses them in the first byte"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/wikipedia-spi.md
    source_confidence: solid
  - id: m2
    text: "a daisy chain reaches any device in the chain with a single word of clocks"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/wikipedia-spi.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A board has twelve identical LED driver chips on SPI and the microcontroller has three spare pins. Lay out how you would wire them, what each transfer looks like from the master's side, and what you give up compared with wiring each driver separately."
  - lens: what_if
    text: "If one device in a chain of six were replaced by a part that does not pass data through to its output, what would the master see when it writes to the chain, and which devices would still be reachable?"
  - lens: why_not
    text: "Why does SPI not simply put a device address at the start of each transfer, the way the two-wire buses do, and save all those select pins?"
---

# SPI chip select, device count and daisy chaining

**In one breath.** SPI picks a chip with a wire, not an address, so every extra chip costs a pin; daisy chaining trades those pins for latency by turning all the chips into one long shift register.

**Why it exists.** SPI carries no address in the frame. The only way to choose a slave is its own select line. So N slaves cost N master pins and N traces. The shared MISO line only works because unselected slaves let go of their outputs. With many peripherals, pins, routing and fan-out on the clock and data lines run out long before the bit rate does.

**How it works.** The usual layout shares clock, MOSI and MISO, and gives each slave its own select. The master lowers exactly one per transfer. Devices that use the select edge to start clocking need it raised between transfers to re-arm. Counting honestly, SPI is four wires plus a select and often an interrupt line per device. The alternative is a daisy chain. Each slave's output feeds the next slave's input, and the last one returns to the master. The whole chain now acts as one long shift register with a single select. To reach every device, the master shifts one word per device in the chain, not one word total. That saves all but one of the select pins.

**Where it breaks.** A chain adds latency in proportion to its length. Every device in it must support passing data through. And you lose the ability to talk to one device alone. So choose by use. Independent selects suit devices that need individual, fast access or run different modes, which already forces the master to reconfigure between them. Chains suit identical parts written together, like LED drivers or shift-register expanders, when pins are tight. Past a handful of devices, a shared two-wire bus with addresses is usually the answer.

**Nearest thing you already know.** A bucket brigade versus calling each person by name. The edge: in a brigade every bucket really reaches the end, while the master must clock the whole chain's worth of bits to reach the last device, and every link must support pass-through. This is the cost of how [[SPI: the four-wire synchronous bus]] answers addressing, which [[I2C: the open-drain two-wire bus]] solves with an address on the wire and [[I3C: what it changes over I2C and why]] with assigned addresses and in-band interrupts, removing the select and interrupt wires per device.

## Notes

The daisy-chain description comes from the Wikipedia page only (AN991 shows independent selects and a software SPI); the criteria that rest on it are marked thin. The re-arming rule applies to CPHA = 0 devices. The four-wires-plus-select-and-interrupt count is from the NXP I3C training deck.

## Sources

- [Wikipedia: Serial Peripheral Interface](sources/embedded-interfaces/wikipedia-spi.md)
- [Motorola/NXP AN991: Using the Serial Peripheral Interface](sources/embedded-interfaces/nxp-an991-spi.md)
- [NXP TIP-1109: MIPI I3C training](sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md)
