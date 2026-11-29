---
slug: ddr-fly-by-length-matching-and-odt
name: "DDR board design: fly-by, length matching and on-die termination"
subjects: [high-speed-digital-design]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[DDR signalling: strobe, double data rate and training]]", "[[Reflections and the termination schemes: series, parallel, Thevenin and AC]]", "[[Skew and length matching: why the rules are what they are]]"]
causes: []
neighbour: ["[[Source-synchronous clocking: send the clock with the data]]", "[[Return-path discontinuities: slots, splits and layer changes]]", "[[SDRAM command protocol and timing parameters]]", "[[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]]"]
same_principle: []
analogy:
  - target: "[[A postal round that visits each house in turn down one street, with the van turning round at the end, instead of a central depot sending a separate van to each house]]"
    breaks_where: "the round's houses receive the post at different times, which the fly-by chain also does, but the analogy has no equivalent of the end termination that stops the van's wave bouncing back, nor of the levelling that lets each house pretend it was served first"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the board problem DDR sets: a controller must drive address, command and clock to several memory chips and exchange data with each at bit times of a few hundred picoseconds, so the layout must keep every reflection, skew and coupling inside a budget that the chips' training can then absorb; TI's rule set is a direct expression of that: strip-line routing for all DDR signals, a solid ground reference with stitching at every layer change, 40 ohm single-ended and 80 ohm differential impedance within 10 percent, spacing by distance to the plane with extra room for clocks and strobes, no stubs and no test points on data nets, and skew tables in picoseconds."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the memory wires are so fast that every bounce and every millimetre of mismatch counts, so the board follows a strict recipe and the chips tune out what is left'"
  - id: c2
    slot: mechanism
    text: "Explains fly-by and why it replaced the balanced tree: DDR2 split the address bus into a symmetric tree so that every chip saw the clock at the same time, but each branch is a stub that reflects and the branches load the driver, and at DDR3 rates those reflections closed the eye; fly-by instead routes clock, address and command as one line past each chip in turn with a short stub at each and a termination at the far end (Thevenin to VTT for address and command, AC termination for the clock pair), which gives one clean transmission line at the price that each chip sees the signal later than the one before it, and that deliberate skew is what write levelling exists to measure and remove, so fly-by and levelling are one decision."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the terminations electrically: the data group is point-to-point with no board termination because both the controller and each SDRAM contain switchable on-die termination, which puts the matched resistor at the receiving pin itself (no stub) and lets the controller select the value per chip and per direction so that the chip being written to terminates while the others present a high impedance; DDR4's pseudo-open-drain driver terminates to VDDQ instead of a mid-rail VTT, so current flows only when driving low and the low level is a divider between drive strength and ODT value, which is why the data reference voltage VREFDQ is generated inside each chip and trained, and why ZQ calibration against an external resistor must be repeated as temperature drifts the drivers and terminations."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the length rules and their reasoning: each byte lane's data lines are matched to that lane's own strobe within about 2 ps (10 mils) because the strobe is the clock for those eight bits and nothing else, while lanes need not match each other because training delays each strobe separately; address and command are matched to the clock at every chip within about 3 ps per segment because they share the clock and are not levelled; lengths on different layers are converted to a stripline-equivalent length before matching because microstrip is faster; the clock pair is held to 0.4 ps between its halves; and the tables are tight because what matching leaves is taken from the training's range, so a board that exceeds them does not fail at once but trains with a smaller window and fails at temperature."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it is the board under [[DDR signalling: strobe, double data rate and training]] and applies [[Reflections and the termination schemes: series, parallel, Thevenin and AC]] (fly-by with Thevenin and AC end terminations, on-die termination for data, no series resistors) and [[Skew and length matching: why the rules are what they are]] (per-lane matching to the strobe); its strobe-per-byte is [[Source-synchronous clocking: send the clock with the data]]; its stitching rules are the cure for [[Return-path discontinuities: slots, splits and layer changes]]; the extra spacing for clock and strobe nets is [[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]] applied where a glitch costs most; and the timing it must leave room for is [[SDRAM command protocol and timing parameters]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: m1
    text: "all 64 data lines of a DDR bus must be length-matched to each other"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md
    source_confidence: solid
  - id: m2
    text: "a DDR4 data line should have a series resistor at the controller to damp reflections, as a parallel bus would"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A four-chip DDR4 layout trains and runs at room temperature but throws correctable errors at 70 C, and the errors cluster in the two chips furthest from the controller along the address chain. Reason through what the fly-by chain and its termination do to those two chips, which trained quantity is drifting, and why the nearer chips are spared."
  - lens: what_if
    text: "If a designer removed the end termination on the address and command fly-by chain to save a VTT regulator, what would the last chip on the chain see on each address edge, and why would the first chip also be affected?"
  - lens: why_not
    text: "Why does DDR route the address bus as a chain past each chip, deliberately giving each one a different arrival time, rather than as a balanced tree that would deliver the clock to all chips at once?"
---

# DDR board design: fly-by, length matching and on-die termination

**In one breath.** DDR layout is about keeping reflections, skew and coupling small enough that the memory's own training can mop up the rest. Fly-by routing, terminations in the chips and per-byte matching are how you get there.

**Why it exists.** A controller drives address, command and clock to several memory chips and swaps data with each at bit times of a few hundred picoseconds. Every reflection, skew and coupling has to fit a budget. TI's rules say it directly: stripline for all DDR signals, solid ground with stitching at every layer change, 40 ohm single-ended and 80 ohm differential within 10 percent, extra spacing for clocks and strobes, no stubs or test points on data, skew tables in picoseconds.

**How it works.** DDR2 used a balanced tree so every chip saw the clock at the same time. But each branch is a stub that reflects, and at DDR3 rates those reflections closed the eye. Fly-by routes clock, address and command as one line past each chip in turn, a short stub at each, a termination at the far end: Thevenin to VTT for address and command, AC for the clock pair. You get one clean line, but each chip sees the signal later than the one before. Write levelling measures and removes exactly that skew, so fly-by and levelling are one decision. Data is point-to-point with no board resistors. Controller and SDRAM both carry switchable on-die termination at the pin, so the chip being written terminates and the others float. DDR4 terminates to VDDQ, so current flows only when driving low. That is why the data reference voltage is generated inside each chip and trained, and why ZQ calibration repeats as temperature drifts.

**Where it breaks.** Matching follows who clocks whom. Each byte lane matches its own strobe within about 2 ps, because that strobe is the clock for those eight bits; lanes need not match each other, since training delays each strobe separately. Address and command match the clock within about 3 ps per segment, because they are not levelled. Lengths go through stripline-equivalent conversion first. Miss the tables and the board still boots; it trains with a smaller window and fails at temperature.

**Nearest thing you already know.** A postal round down one street, van turning at the end, instead of a separate van per house. The analogy has no end termination that stops the wave bouncing back, and no levelling that lets each house pretend it was served first.

## Notes

Division of labour with the memory subject's DDR concept: the strobe, the training steps and the DDR4 I/O changes are there; the topology, the terminations' electrical reasoning and the derivation of the matching rules are here. Micron TN-40-40 was blocked; TI SPRACU1 and the Micron datasheet (already cached under memory-technologies) carry the concept.

## Sources

- [TI SPRACU1A DDR4 Board Design and Layout Guidelines](sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md)
- [Micron 8Gb DDR4 datasheet (fly-by, write levelling, ODT, ZQ; via the memory subject)](sources/memory-technologies/micron-ddr4-datasheet.md)
