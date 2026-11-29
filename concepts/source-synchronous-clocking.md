---
slug: source-synchronous-clocking
name: "Source-synchronous clocking: send the clock with the data"
subjects: [high-speed-digital-design]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Setup, hold and flight time: the common-clock timing budget]]"]
causes: []
neighbour: ["[[DDR signalling: strobe, double data rate and training]]", "[[SPI: the four-wire synchronous bus]]", "[[Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO)]]", "[[SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery]]", "[[Skew and length matching: why the rules are what they are]]"]
same_principle: []
analogy:
  - target: "[[Posting a letter with the time of posting written inside instead of relying on the receiver's clock]]"
    breaks_where: "the letter still has to be opened at the right moment: the receiver must place the forwarded clock's edge inside the data's valid window, which is what edge-aligned versus centre-aligned strobes and delay lines are about"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the principle and the problem it removes: in a common-clock bus the data's flight time and the clock's own distribution skew both sit inside one clock period, so the rate is capped by the trace length; if instead the sender launches a clock or strobe on a trace matched to the data, the two travel together and the receiver samples data against a clock that has suffered the same delay, so the absolute flight time drops out of the setup equation and only the relative skew between clock and data remains (the Electronic Design example gains 40 percent with one forwarded clock and 120 percent with one per device, at the cost of the extra clock lines)."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/source-synchronous-timing-bundle.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'send the tick along with the data on a wire of the same length, so however long the wire is, the tick and the data arrive together'"
  - id: c2
    slot: mechanism
    text: "Explains what still has to be right: the forwarded clock must arrive with its edge inside the data's valid window, so the sender either launches the clock edge-aligned with the data and the receiver delays it by a quarter period (DDR reads, where the strobe is delayed into the eye by the controller) or launches it centre-aligned so the receiver can sample directly (DDR writes, RGMII's 2 ns delay added on the board or in the PHY); the budget then has only clock-to-data skew at the sender, trace mismatch, receiver setup and hold, and jitter in it, and with double data rate the valid window is half a period, which is why DDR4 at 3200 MT/s has a 312 ps bit time and picosecond matching rules."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where the principle stops: it removes flight time but not skew, so it is only as good as the matching between the clock trace and each data trace, and as the bit time falls below the achievable matching (hundreds of picoseconds against tens of picoseconds of layer, via and weave variation) the receiver needs a trained delay per lane, which is DDR's write levelling and read training; it costs a clock wire per group of data lines and a clock domain crossing at the receiver, which is why each byte lane in DDR has its own strobe but a 64-bit bus does not have 64; and beyond a few gigabits per second even a per-lane clock cannot be matched, which is the point where the clock is embedded in the data and recovered instead."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it to the graph: it is the rewrite of [[Setup, hold and flight time: the common-clock timing budget]] that removes flight time; what remains is the skew that [[Skew and length matching: why the rules are what they are]] bounds; it is instantiated by [[SPI: the four-wire synchronous bus]] at low speed, by the RGMII clock delay in [[Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO)]], and by the per-byte strobe and training in [[DDR signalling: strobe, double data rate and training]]; and it is superseded at the highest rates by the embedded clock of [[SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/source-synchronous-timing-bundle.md
    source_confidence: solid
  - id: m1
    text: "a source-synchronous interface has no timing budget on the board because the clock travels with the data"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/source-synchronous-timing-bundle.md
    source_confidence: solid
  - id: m2
    text: "forwarding the clock removes the need for setup and hold times at the receiver"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/source-synchronous-timing-bundle.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A camera's parallel interface is moved from a 5 cm flex to a 40 cm cable; the design forwards a pixel clock with the data on the same cable and the image is still perfect, while a colleague's design that uses the host's own clock to sample the same data fails at that length. Reason through why one survives and what the surviving design still depends on."
  - lens: what_if
    text: "If a forwarded clock were routed on an outer layer while its eight data lines ran on an inner layer, all at exactly equal length, what would go wrong, by roughly how much per unit length, and at what bit time would it start to matter?"
  - lens: why_not
    text: "Why does DDR send one strobe per byte rather than one clock for the whole 64-bit bus, when the memory controller already distributes a clock to every chip?"
---

# Source-synchronous clocking: send the clock with the data

**In one breath.** Instead of sharing one clock across the board, the sender ships its own clock or strobe right next to the data. Both take the same trip, so the trip length stops mattering; only the mismatch between them does.

**Why it exists.** On a common-clock bus, the data's flight time and the clock's distribution skew both sit inside one period. Make the bus longer and the top clock rate falls. You cannot route around physics, so you change the reference instead.

**How it works.** The sender launches a clock or strobe on a trace matched to the data. The two suffer the same delay, so the receiver samples data against a clock that travelled with it. Absolute flight time drops out of the setup equation and only relative skew remains. One trade-press example gains 40 percent with one forwarded clock and 120 percent with one per device, paid for in extra clock lines. The clock edge still has to land inside the data's valid window. Either the sender launches it edge-aligned and the receiver delays it by a quarter period (DDR reads), or it launches centre-aligned so the receiver samples directly (DDR writes, RGMII's 2 ns delay). What is left in the budget: clock-to-data skew at the sender, trace mismatch, receiver setup and hold, and jitter. With double data rate the window is half a period: DDR4 at 3200 MT/s has a 312 ps bit time, hence picosecond matching rules.

**Where it breaks.** It removes flight time, not skew. It is only as good as the matching between the clock trace and each data trace. Once the bit time falls toward what matching can hold, the receiver needs a trained delay per lane: DDR's write levelling and read training. Each forwarded clock costs a wire and a clock-domain crossing at the receiver, which is why DDR has one strobe per byte lane, not one per bit. Beyond a few gigabits per second even a per-lane clock cannot be matched, and the clock gets embedded in the data and recovered.

**Nearest thing you already know.** Posting a letter with the time of posting written inside, instead of trusting the receiver's clock. The letter still has to be opened at the right moment: the receiver must place the clock edge inside the data's valid window.

## Notes

Proposed as a principle because it recurs in SPI, RGMII, DDR and every parallel camera or display interface. The RGMII 2 ns delay figure is from the existing Ethernet MAC/PHY concept's sources, not re-fetched here. The 40 and 120 percent gains are from the Electronic Design article.

## Sources

- [Electronic Design source-synchronous article; Static Timing by Example](sources/high-speed-digital-design/source-synchronous-timing-bundle.md)
- [Micron DDR4 datasheet (strobe alignment, write levelling)](sources/memory-technologies/micron-ddr4-datasheet.md)
