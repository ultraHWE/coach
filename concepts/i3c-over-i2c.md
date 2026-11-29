---
slug: i3c-over-i2c
name: "I3C: what it changes over I2C and why"
subjects: [embedded-interfaces]
kind: interface
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[I2C: the open-drain two-wire bus]]", "[[I2C bus capacitance as the speed limit]]"]
causes: []
neighbour: ["[[I2C stuck bus]]", "[[I2C clock stretching and multi-controller arbitration]]", "[[SPI chip select, device count and daisy chaining]]"]
same_principle: ["[[Arbitration as distributed priority]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the problem I3C was built for: a phone with a dozen sensors on I2C needs, besides the two bus wires, a dedicated interrupt wire and often enable or reset wires per sensor, which costs SoC pins and board layers, and the open-drain bus tops out near 1 Mbit/s with 3 Mbit/s of real data even in High-speed mode; MIPI wanted the two-wire footprint with the side wires gone and ten times the throughput."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'I2C's two wires, but faster, with the interrupt wires folded into the bus and addresses handed out at start-up'"
  - id: c2
    slot: mechanism
    text: "Explains the speed change and its cause: I3C keeps open-drain signalling only for the address phase, where arbitration needs it, and once the address is acknowledged the controller switches SDA to push-pull and the clock to 12.5 MHz, so the rising edge is a driven edge rather than an RC ramp; SCL is push-pull from the controller at all times, which is also why targets may not stretch the clock and why the bus cannot hang the way I2C can."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains dynamic addressing and in-band interrupts as one mechanism: at start-up the controller broadcasts the ENTDAA command and each target answers with its 48-bit provisioned ID, arbitrated bit by bit on the open-drain line so every target eventually receives a 7-bit dynamic address; later a target raises an interrupt by pulling SDA low during a bus-free time and sending that address, and because the same arbitration applies, the lowest dynamic address wins, so assigning addresses is assigning interrupt priority."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Explains the compatibility limits: a legacy I2C target can sit on an I3C bus only if it has the 50 ns spike filter (the I3C high period is under 45 ns, so such a target never sees the fast clock) and never stretches the clock, and no I3C target may stretch; the 12.5 MHz SDR rate gives about 10 to 11 Mbit/s of data after the ninth bit, with HDR modes roughly doubling it, and the extra logic (CCC commands, mandated error detection) is still only about 2 K gates for a small target."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it to the graph: it inherits the framing of [[I2C: the open-drain two-wire bus]], directly attacks [[I2C bus capacitance as the speed limit]] with push-pull drive, removes [[I2C stuck bus]] by forbidding stretching, replaces the per-device wires that make [[SPI chip select, device count and daisy chaining]] expensive, and reuses [[Arbitration as distributed priority]] for both address assignment and interrupts."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md
    source_confidence: thin
  - id: m1
    text: "I3C is just I2C run at a higher clock on the same open-drain drivers"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md
    source_confidence: thin
  - id: m2
    text: "any existing I2C device works unchanged on an I3C bus"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A sensor hub has eight sensors each with its own interrupt line to the SoC, and the next revision has to lose six pins. Explain which feature of the newer two-wire bus makes that possible and what the sensors must now do differently when they have data."
  - lens: what_if
    text: "If targets on this bus were allowed to hold the clock low, which two of its design goals would be lost, and why?"
  - lens: why_not
    text: "Why does the newer bus keep open-drain signalling for the address phase instead of going fully push-pull from the first bit?"
---

# I3C: what it changes over I2C and why

**In one breath.** I3C is I2C's two wires with the slow edges and the extra interrupt wires taken away: push-pull once the address is done, and sensors that raise interrupts over the bus itself.

**Why it exists.** Put a dozen sensors on I2C in a phone and you need more than two wires. Each sensor wants its own interrupt line to the SoC, often an enable or reset line too. That costs pins and board layers. And the open-drain bus tops out near 1 Mbit/s, about 3 Mbit/s of data even in High-speed mode. The goal was to keep the two-wire footprint, lose the side wires, and get ten times the throughput.

**How it works.** I3C keeps open-drain only for the address phase, where arbitration needs it. Once the address is acknowledged, the controller drives SDA push-pull and runs the clock at 12.5 MHz. Now every rising edge is driven, not an RC ramp through a pull-up. SCL is push-pull from the controller all the time, so no target can stretch it, and the bus cannot hang the way I2C can. Addresses are handed out at start-up. The controller broadcasts a command, and each target answers with its 48-bit provisioned ID, arbitrated bit by bit on the open-drain line, until every target has a 7-bit dynamic address. Later, a target with news pulls SDA low while the bus is free and sends that address. The same arbitration applies, so the lowest dynamic address wins. Assigning addresses is assigning interrupt priority.

**Where it breaks.** Old I2C parts can share the bus only under two conditions. They need the 50 ns spike filter, because I3C's clock high time is under 45 ns and a filtered part never sees it. And they must never stretch the clock. So not every I2C part works unchanged. Real throughput at 12.5 MHz is about 10 to 11 Mbit/s after the ninth bit, roughly double in the faster modes. The extra logic is small, about 2 K gates for a simple target.

**Nearest thing you already know.** It is to [[I2C: the open-drain two-wire bus]] what a negotiated fast mode is to any link: agree slowly, then sprint. The edge: the slow phase is not only for agreement, it is also where interrupts and address assignment compete, using [[Arbitration as distributed priority]]. It attacks [[I2C bus capacitance as the speed limit]] with push-pull drive, removes the [[I2C stuck bus]] by banning stretching (see [[I2C clock stretching and multi-controller arbitration]]), and replaces the per-device wires that make [[SPI chip select, device count and daisy chaining]] expensive.

## Notes

Source confidence is thin: the only cached source is NXP's training deck plus a short TI overview; the MIPI specification itself is behind membership. Numbers (12.5 MHz, 45 ns, 50 ns, 48-bit ID, 2 K gates) are the deck's. The address-assignment command is ENTDAA; the data rate is SDR, the faster modes HDR.

## Sources

- [NXP TIP-1109: MIPI I3C training](sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md)
