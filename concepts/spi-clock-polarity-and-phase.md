---
slug: spi-clock-polarity-and-phase
name: "SPI clock polarity and phase (CPOL and CPHA)"
subjects: [embedded-interfaces]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[SPI: the four-wire synchronous bus]]"]
requires: ["[[SPI: the four-wire synchronous bus]]"]
causes: []
neighbour: ["[[SPI chip select, device count and daisy chaining]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why the modes exist at all: a shift register can be built to change its output on one clock edge and capture its input on the other, and nothing in SPI's origin fixed which edge is which or which level the clock rests at, so chips from different vendors made different choices and the master must be told, per slave, the idle level (CPOL) and which edge samples (CPHA) to talk to it."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/nxp-an991-spi.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'CPOL says whether the clock rests low or high, CPHA says whether data is read on the first edge or the second'"
  - id: c2
    slot: mechanism
    text: "Explains the two bits as AN991 does: CPOL is equivalent to an inverter in series with SCK (idle low when clear, idle high when set), while CPHA chooses one of two genuinely different protocols: with CPHA = 0 the transfer begins as soon as SS falls and the first clock edge samples data, so the slave must have its first bit ready before any clock; with CPHA = 1 the first edge shifts data out and the second samples it, and SS acts only as an output enable."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-an991-spi.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Can state the resulting rule for the four modes: data is sampled on the leading edge (the edge away from idle) when CPHA = 0 and on the trailing edge when CPHA = 1, so mode 0 and mode 3 both sample on the rising edge, which is why they are the two modes most devices support and why a part that works in mode 0 often also works in mode 3."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-spi.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains what a mismatch does and why it is hard to see: with the wrong phase the receiver samples while the line is changing, so it reads the previous bit, a shifted byte or metastable garbage, and because SPI has no acknowledge or check field nothing reports the error, the transfer simply yields wrong data; a bus with slaves of different modes forces the master to reconfigure between transfers, which slows it and is a reason to avoid mixing them."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-spi.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it to the parent: the mode question only exists because [[SPI: the four-wire synchronous bus]] has a clock wire and no standard, and it interacts with [[SPI chip select, device count and daisy chaining]] because CPHA = 0 uses the select edge as part of the clocking, so a daisy chain or a shared select must respect it."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-an991-spi.md
    source_confidence: solid
  - id: m1
    text: "CPOL and CPHA together just set which clock edge is used; the select line plays no part"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/nxp-an991-spi.md
    source_confidence: solid
  - id: m2
    text: "a wrong SPI mode produces a bus error the master can detect"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/wikipedia-spi.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A new ADC returns values that are exactly half of what the reference meter shows, consistently, with no error flags. Explain what on the clock could do that and how you would confirm it with a scope."
  - lens: what_if
    text: "If a slave needed one clock edge to prepare its first bit before anything could be read, which of the two phase choices would still work with it, and why?"
  - lens: why_not
    text: "Why did SPI end up with four clocking variants rather than one fixed edge convention like most later standards?"
---

# SPI clock polarity and phase (CPOL and CPHA)

**In one breath.** SPI chips disagree on which clock edge to sample and where the clock rests, so you set two bits per device, polarity and phase, and get them wrong and you read garbage with no error.

**Why it exists.** A shift register can change its output on one clock edge and capture its input on the other. Nothing in SPI's origin fixed which edge does which, or whether the clock idles high or low. So vendors made different choices. The master has to be told, per slave, the idle level (CPOL) and which edge samples (CPHA).

**How it works.** Polarity is the easy one: it is just an inverter on the clock line. Clear, the clock idles low; set, it idles high. Phase is two genuinely different protocols. With CPHA = 0, the transfer starts the moment select falls, and the very first clock edge samples data. So the slave must have its first bit on the line before any clock arrives, and the select edge is part of the clocking. With CPHA = 1, the first edge shifts data out and the second samples it; select only enables the output. The rule that falls out: sample on the leading edge (away from idle) when CPHA = 0, on the trailing edge when CPHA = 1. So modes 0 and 3 both sample on the rising edge. That is why they are the two modes most parts support, and why a part that works in mode 0 often works in mode 3 too.

**Where it breaks.** With the wrong phase, the receiver samples while the line is changing. It reads the previous bit, a shifted byte, or noise. SPI has no acknowledge and no check field, so nothing flags it; the data is just wrong. Mixing slaves of different modes on one bus forces the master to reconfigure between transfers, which slows it down. And because CPHA = 0 uses the select edge, shared selects and daisy chains in [[SPI chip select, device count and daisy chaining]] must respect it.

**Nearest thing you already know.** Two people agreeing to hand over a note "on the beat": one means the downbeat, the other the upbeat. The edge: people notice a fumble, while an SPI master happily takes whatever bit happened to be on the wire. The question only exists because [[SPI: the four-wire synchronous bus]] has a clock wire and no standard behind it.

## Notes

AN991 describes CPOL as equivalent to an inverter in series with SCK, and for CPHA = 0 the shift clock as the OR of SCK with SS.

## Sources

- [Motorola/NXP AN991: Using the Serial Peripheral Interface](sources/embedded-interfaces/nxp-an991-spi.md)
- [Wikipedia: Serial Peripheral Interface](sources/embedded-interfaces/wikipedia-spi.md)
