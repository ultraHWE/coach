---
slug: sram-6t-cell
name: "SRAM: the six-transistor cell"
subjects: [memory-technologies]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[Memory hierarchy and the density-speed trade-off]]"]
requires: ["[[Memory hierarchy and the density-speed trade-off]]"]
causes: []
neighbour: ["[[DRAM: the one-transistor, one-capacitor cell]]", "[[Sense amplifier, destructive read and write-back]]"]
same_principle: ["[[DRAM: the one-transistor, one-capacitor cell]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what the cell is for and why it is built the way it is: the levels of the hierarchy closest to the processor need a bit that can be read in about a cycle, needs no refresh and sits on the same logic process as the core, so the cell is made from the processor's own building block, two inverters cross-coupled into a bistable latch, which holds its state for as long as power is applied because each inverter continuously drives the other."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/wikipedia-sram.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'two inverters hold hands and keep each other in the same state until the power goes off'"
  - id: c2
    slot: mechanism
    text: "Explains the three operations through the transistors: in standby the word line is low and the two access transistors isolate the latch from the bit lines; to read, both bit lines are precharged high, the word line connects them to the latch, the inverter storing 0 pulls its bit line down slightly and a differential sense amplifier resolves which line moved; to write, the bit-line drivers, which are far stronger than the cell's transistors, force the two nodes to the new values through the access transistors and the latch snaps over."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/wikipedia-sram.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains why the cell is fast and why that costs area and power: because the bit lines are actively driven by the cell's own inverters the output is available almost as soon as the word line rises, with no RC wait and no write-back, but six transistors per bit make the cell many times larger than a capacitor cell, and the latch draws leakage current in both active and idle states, rising exponentially with temperature, so large arrays burn static power even when nothing is accessed."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the sizing constraint that bounds the cell: a read lifts the node storing 0 through the access transistor, so the pull-down must be stronger than the access device or the lifted node reaches the other inverter's trip point and the read flips the cell, while a write needs the access device to overpower the pull-up (pull-up ratio below about 1.8), and these opposing demands plus process variation set the [[Static noise margin: the SRAM cell's stability limit]] and hence the lowest supply voltage the array can run at."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/ucsb-ece122a-lecture16-sram.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: the cell fills the fast levels of the [[Memory hierarchy and the density-speed trade-off]] (register files, L1-L3 caches, the 32 bytes to a megabyte of RAM in a microcontroller), it is the opposite design choice to [[DRAM: the one-transistor, one-capacitor cell]], and the same cross-coupled pair reappears as the [[Sense amplifier, destructive read and write-back]] inside every DRAM, where it is used once per row instead of once per bit."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/wikipedia-sram.md
    source_confidence: solid
  - id: m1
    text: "SRAM keeps its data without power because it is static"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
  - id: m2
    text: "an SRAM cell consumes no power when it is not being accessed"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/wikipedia-sram.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A low-power microcontroller holds its RAM contents through a sleep mode in which the core clock is stopped, yet the datasheet still shows a few microamps of sleep current that rises steeply with temperature. Explain where that current goes and why it cannot be removed without losing the data."
  - lens: what_if
    text: "If a designer made the access transistors of the cell much wider to speed up writes, what would happen during a read, and which figure of merit would show the damage first?"
  - lens: why_not
    text: "Why does the cell need two access transistors and two bit lines, when a single transistor and a single line would be enough to connect one node to the outside?"
---

# SRAM: the six-transistor cell

**In one breath.** An SRAM bit is a tiny latch, two inverters holding each other in place. It answers almost instantly and never needs refresh, but it is big and leaks power all the time, so you only use it where speed matters most.

**Why it exists.** The memory closest to the processor has to answer in about a cycle, without refresh, on the same logic process as the core. So the cell is built from the core's own building block. Two inverters are cross-coupled into a latch with two stable states. Each keeps driving the other, so the bit holds for as long as there is power. That is why it fills the fast levels of the [[Memory hierarchy and the density-speed trade-off]]: register files, caches, and the on-chip RAM of a microcontroller.

**How it works.** Two access transistors connect the latch's two nodes to a pair of bit lines when the word line goes high. In standby the word line is low and the latch is cut off. To read, both bit lines are precharged high and the word line opens. The side storing 0 pulls its line down a little, and a differential sense amplifier decides which line moved. To write, the bit-line drivers, much stronger than the cell, force the nodes to the new values and the latch snaps over.

**Where it breaks.** Speed costs area and power. The cell drives its own outputs, so there is no capacitor to settle and no write-back. But six transistors per bit make it many times bigger than a [[DRAM: the one-transistor, one-capacitor cell]]. Every cell leaks all the time, more when hot, so a big array burns power sitting idle. Then there is sizing. During a read the 0 node gets lifted, so the pull-down must beat the access transistor or the read flips the cell. A write needs the access transistor to beat the pull-up. Those opposing demands, plus process variation, set the [[Static noise margin: the SRAM cell's stability limit]] and the lowest voltage the array runs at.

**Nearest thing you already know.** It is a light switch: flip it and it stays. The analogy breaks on power: a switch stays put with the power off, but an SRAM cell loses its bit the moment power goes. The same cross-coupled pair shows up as the [[Sense amplifier, destructive read and write-back]] in every DRAM, used once per row instead of once per bit.

## Notes

Textbook sizing: pull-up ratio below about 1.8 for writability, from a classic process; FinFET and advanced-node cells use quantised widths and assist circuits, but each constraint points the same way. Microcontroller SRAM ranges from 32 bytes to about a megabyte.

## Sources

- [Wikipedia: Static random-access memory](sources/memory-technologies/wikipedia-sram.md)
- [Drepper, 2.1.1 Static RAM](sources/memory-technologies/drepper-cpumemory.md)
- [UCSB ECE 122A Lecture 16](sources/memory-technologies/ucsb-ece122a-lecture16-sram.md)
