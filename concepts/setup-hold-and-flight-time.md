---
slug: setup-hold-and-flight-time
name: "Setup, hold and flight time: the common-clock timing budget"
subjects: [high-speed-digital-design]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[When a trace becomes a transmission line: electrical length and the critical length rule]]"]
causes: []
neighbour: ["[[Source-synchronous clocking: send the clock with the data]]", "[[Skew and length matching: why the rules are what they are]]", "[[Jitter: random, deterministic and total jitter at a BER]]", "[[SDRAM command protocol and timing parameters]]", "[[SPI clock polarity and phase (CPOL and CPHA)]]"]
same_principle: []
analogy:
  - target: "[[Catching a ball thrown on a count: the throw must leave early enough to arrive before 'three' and must not arrive before the catcher's hands are up]]"
    breaks_where: "the count is heard by both at once; on a board the clock itself takes time to reach each chip, so the two sides are not counting together, which is the skew term the analogy omits"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the two constraints and what breaks: a flip-flop needs its data stable for a setup time before the clock edge and a hold time after it, and if the data changes inside that window the output can take a metastable or wrong value; on a bus between two chips the data leaves the driver a clock-to-out delay after its clock edge, travels for a flight time along the trace, and must arrive at the receiver before the receiver's next clock edge minus setup (setup check) yet not change before the receiver's current edge plus hold (hold check), so the board adds its delays and its clock skew to delays that the chips' datasheets specify."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/source-synchronous-timing-bundle.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the data has to arrive early enough for the next tick and must not change too soon after the last one, and the trace delay and the clock's own delay are part of that arithmetic'"
  - id: c2
    slot: mechanism
    text: "Explains the two inequalities and why they pull opposite ways: setup margin equals the clock period minus clock skew minus maximum clock-to-out minus maximum flight time minus crosstalk-induced delay minus the receiver's setup time, so it shrinks as the clock speeds up, as the trace lengthens and as the driver slows; hold margin equals minimum clock-to-out plus minimum flight time minus clock skew minus the receiver's hold time, so it is independent of the clock rate and gets worse when the path is too fast or when the clock reaches the receiver late; the worst case for setup is the slowest data against the fastest clock, for hold the fastest data against the slowest clock, which is why min and max values of every delay are needed."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/source-synchronous-timing-bundle.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the limit this puts on a common-clock bus and the ways out: because flight time sits inside the period, the maximum clock rate falls as the bus gets longer (the Electronic Design example: a GTLP backplane runs out of setup margin at just over 50 MHz), and widening the bus is the only way to raise bandwidth without raising the clock; the escapes are to send a clock or strobe with the data (source-synchronous, which removes flight time from the equation), to embed the clock in the data (SerDes), or to let the receiver train a delay line per lane at start-up (DDR), each of which turns an absolute timing budget into a relative one between clock and data."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/source-synchronous-timing-bundle.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it to the graph: flight time is the propagation delay from [[When a trace becomes a transmission line: electrical length and the critical length rule]]; the way out of the flight-time limit is [[Source-synchronous clocking: send the clock with the data]]; the skew term is what [[Skew and length matching: why the rules are what they are]] controls and the uncertainty term is [[Jitter: random, deterministic and total jitter at a BER]]; at the memory pin the setup and hold terms are tDS and tDH in [[SDRAM command protocol and timing parameters]], and [[SPI clock polarity and phase (CPOL and CPHA)]] is the same launch-edge and capture-edge decision at low speed."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: m1
    text: "a hold violation can be fixed by lowering the clock frequency"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/source-synchronous-timing-bundle.md
    source_confidence: solid
  - id: m2
    text: "as long as the data trace is shorter than the clock trace, timing is guaranteed"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/source-synchronous-timing-bundle.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A parallel camera interface works at 24 MHz pixel clock but produces corrupted columns at 48 MHz, and a longer cable makes it worse at both rates while a slower pixel clock fixes it. Reason through which constraint is being violated, which terms of the budget the cable length and the clock rate each touch, and why the fix that works tells you which it is."
  - lens: what_if
    text: "If a new silicon revision halved the driver's minimum clock-to-out delay but left the maximum unchanged, what happens to the setup margin and the hold margin of a bus that was passing, and what on the board could now be at risk?"
  - lens: why_not
    text: "Why is widening a common-clock bus the usual way to get more bandwidth out of it, rather than clocking it faster?"
---

# Setup, hold and flight time: the common-clock timing budget

**In one breath.** On a shared-clock bus, the data has to cross the board and settle inside one clock period. Setup says "not too late", hold says "not too early", and the trace length sits in the middle of both.

**Why it exists.** A flip-flop needs its data stable for a setup time before the clock edge and a hold time after it. If the data moves inside that window, the output can go wrong or metastable. Between two chips the data leaves the driver a clock-to-out delay after its edge. It then spends a flight time on the trace. It must arrive before the receiver's next edge minus setup, and must not change before the current edge plus hold. The board adds its delays and its clock skew to numbers the datasheets fix.

**How it works.** Two inequalities pull opposite ways. Setup margin is the period minus clock skew, maximum clock-to-out, maximum flight time, crosstalk delay and setup time. It shrinks with a faster clock, a longer trace or a slower driver. Hold margin is minimum clock-to-out plus minimum flight time, minus clock skew and hold time. The period is not in it at all. So hold fails when a path is too fast or the clock reaches the receiver late, and slowing the clock will not fix it. Check setup with the slowest data against the fastest clock, hold with the fastest data against the slowest clock. That is why you need min and max for every delay.

**Where it breaks.** Flight time lives inside the period, so a common-clock bus gets slower as it gets longer. One backplane example runs out of setup margin just over 50 MHz. Widening the bus is the only way to more bandwidth without a faster clock. The escapes all turn an absolute budget into a relative one between clock and data: send the clock with the data, embed the clock in the data, or train a delay per lane at start-up.

**Nearest thing you already know.** Catching a ball thrown on a count: it must leave early enough to land before "three", and not arrive before the catcher's hands are up. Where it stops: both hear the count at once, but on a board the clock itself takes time to reach each chip, so the two sides are not counting together.

## Notes

The equations are from a trade-press article built around a TI bus transceiver and from an open timing-analysis tutorial; both are secondary but state the standard relations. Common-clock timing is the baseline that the next three concepts (source-synchronous, skew, jitter) modify. The backplane example is a GTLP bus in the Electronic Design article.

## Sources

- [Electronic Design source-synchronous article; Static Timing by Example](sources/high-speed-digital-design/source-synchronous-timing-bundle.md)
- [Micron DDR4 datasheet (tDS, tDH, via the memory subject)](sources/memory-technologies/micron-ddr4-datasheet.md)
