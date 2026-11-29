---
slug: ddr-signalling-and-training
name: "DDR signalling: strobe, double data rate and training"
subjects: [memory-technologies]
kind: interface
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[SDRAM command protocol and timing parameters]]"]
causes: []
neighbour: ["[[Physical layer]]", "[[Serial PSRAM for microcontrollers]]"]
same_principle: ["[[Layering and abstraction]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem the interface solves: the array cannot be read faster than its RC and sensing times allow, yet the processor wants more bandwidth each generation, so the interface must move more bits per array access rather than access the array faster, and at the resulting pin rates (3200 MT/s, a 312 ps bit time on DDR4) the flight-time differences between traces, chips and board layers are larger than the data eye, so a single shared clock can no longer tell the receiver when to sample."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the memory core is slow, so the chip fetches a wide chunk at once and squirts it out fast, and because fast signals arrive at different times the chip sends a timing marker along with the data'"
  - id: c2
    slot: mechanism
    text: "Explains double data rate and prefetch as one mechanism: the device reads 8 bits per data pin from the array in one slow core cycle (8n prefetch) into a buffer, then shifts them out on both edges of a clock four times the core frequency, so a burst of eight transfers on each of 64 bus lines delivers a cache line per array access; and because the data lines change on both edges, each byte lane carries its own bidirectional differential strobe DQS that the sender launches with the data, edge-aligned on reads so the receiver delays it into the eye, centre-aligned on writes so the device can sample directly."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains why the link must be trained at every power-up and cannot be fixed by layout alone: command, address and clock run as a fly-by chain past each device with termination at the end, which removes stubs but means each chip sees the clock at a different time relative to the strobe the controller sends, so the device offers a write-leveling mode in which it samples the clock with the controller's strobe and reports the level, letting the controller walk its strobe delay per lane; read training finds the strobe gate and the data eye centre; VrefDQ training moves the receiver threshold, which depends on drive strength, termination and trace impedance; and ZQ calibration trims drivers and on-die termination against an external resistor and must be repeated because they drift with voltage and temperature."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the board-level consequences and the residual risk: the data group is point-to-point with each lane length-matched to its own strobe, the address group is matched to the clock at every device with picosecond budgets, impedances are held to about 40 ohm single-ended and 80 ohm differential, and the DDR4 pseudo-open-drain drivers terminate to VDDQ so that only driving low draws current; a board that violates these does not fail outright but shrinks the eye until training finds no window at speed, which is why memory faults so often appear as marginal, temperature-dependent errors rather than as a dead interface."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/ti-spracu1-ddr4-layout.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: this is the physical layer of the memory channel, playing for the [[SDRAM command protocol and timing parameters]] the role that the [[Physical layer]] plays for a data link, turning commands and bursts into signals and isolating the board-specific timing behind a trained interface, which is the [[Layering and abstraction]] principle; its opposite number at the low-pin-count end is [[Serial PSRAM for microcontrollers]], which trades most of this machinery for a slow serial clock; the subject high-speed design, when it exists, is the place where signal integrity itself belongs."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/ti-spracu1-ddr4-layout.md
    source_confidence: solid
  - id: m1
    text: "DDR4-3200 memory runs its cells at 3200 MHz"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
  - id: m2
    text: "if the traces are length-matched carefully enough, no training is needed at start-up"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A new board revision moved one DRAM chip 15 mm further along the address chain and nothing else; the memory now trains at a lower speed grade than before. Reason through what changed electrically, which calibration step would be the first to run out of range, and why the data lanes are unaffected."
  - lens: what_if
    text: "If the per-lane timing marker were removed and the receiver sampled data on the shared clock instead, how far could the data rate rise before the first bit errors, and what on the board would set that limit?"
  - lens: why_not
    text: "Why does the interface fetch eight bits per pin from the core and serialise them, rather than simply clocking the core itself eight times faster now that logic is so fast?"
---

# DDR signalling: strobe, double data rate and training

**In one breath.** DDR is how you get more bandwidth out of a memory core that refuses to get faster: fetch a wide chunk once, then push it out fast on both clock edges, with a timing marker riding alongside the data.

**Why it exists.** The array cannot be read faster than its RC and sensing times allow. The processor still wants more bandwidth. So the interface moves more bits per array access instead of accessing the array faster. And once the pins run that fast, a bit lasts only a few hundred picoseconds. Trace, chip and board-layer differences then exceed the data eye, and one shared clock can no longer tell every receiver when to sample.

**How it works.** In one slow core cycle the device reads eight bits per data pin into a buffer. The buffer shifts them out on both edges of a clock four times the core frequency. A burst of eight on a 64-bit bus is one cache line per array access. Each byte lane carries its own differential strobe, launched by whoever is sending, so the timing reference travels with the data. That is [[Source-synchronous clocking: send the clock with the data]]. On reads the strobe arrives edge-aligned and the controller delays it into the eye; on writes it arrives centred so the device samples directly.

**Where it breaks.** Layout alone cannot fix the timing. Clock and address run as a fly-by chain past each chip, which removes stubs but means each chip sees the clock at a different moment relative to its strobe. So the controller trains the link at every power-up. It walks each lane's strobe delay until the chip reports the clock edge, finds the read gate and eye centre, moves the data reference voltage, and trims drivers and termination against an external resistor. That last step repeats as voltage and temperature drift. A board that misses its impedance and length budgets does not die; the eye shrinks until training finds no window at speed, so you get marginal, temperature-dependent errors.

**Nearest thing you already know.** This is the [[Physical layer]] of the memory channel, carrying the [[SDRAM command protocol and timing parameters]] and hiding board-specific timing behind a trained interface, which is [[Layering and abstraction]] again. Unlike most physical layers, it re-learns its own wiring at every boot. At the other end of the pin-count scale sits [[Serial PSRAM for microcontrollers]], which drops nearly all of this for a slow serial clock.

## Notes

DDR4-3200 means 3200 mega-transfers per second on the pins; the cells do not run at 3200 MHz. Board budgets for DDR4 are about 40 ohm single-ended and 80 ohm differential impedance; its pseudo-open-drain drivers terminate to VDDQ, so only driving low draws current. Signal integrity itself (reflections, eye diagrams) is left to a future high-speed design subject.

## Sources

- [Micron 8Gb DDR4 datasheet, DQS, write leveling, read preamble training, VREFDQ, ZQ, ODT](sources/memory-technologies/micron-ddr4-datasheet.md)
- [TI SPRACU1A, sections 1.3, 2.1, 2.13, 2.14, 2.16](sources/memory-technologies/ti-spracu1-ddr4-layout.md)
- [Drepper, 2.2.4 Memory types](sources/memory-technologies/drepper-cpumemory.md)
