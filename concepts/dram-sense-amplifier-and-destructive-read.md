---
slug: dram-sense-amplifier-and-destructive-read
name: "Sense amplifier, destructive read and write-back"
subjects: [memory-technologies]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[DRAM: the one-transistor, one-capacitor cell]]"]
causes: ["[[Row and column addressing and the open row]]"]
neighbour: ["[[SRAM: the six-transistor cell]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem the amplifier solves: a cell's femtofarad capacitor connected to a bit line of far larger capacitance shifts the line by only a few tens of millivolts (0.45 V or 0.54 V against a 0.50 V reference in the textbook example), which no logic gate can read, and the act of sharing the charge has already erased the cell, so something must both decide the bit from that sliver of voltage and put the full value back before the row is closed."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/wikipedia-dram.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the bucket is so small that pouring it into the pipe barely changes the level, so you need a sensitive gauge and then you refill the bucket from the pipe'"
  - id: c2
    slot: mechanism
    text: "Explains the sequence with its causes: first the bit-line pair is precharged to exactly the midpoint and the amplifier is disconnected, so the only thing that can move one line relative to the other is the cell; the word line then connects the capacitor, charge-sharing moves that line up or down slightly; the amplifier, a pair of cross-coupled inverters, is then enabled and its positive feedback drives whichever line was higher to the full rail and the other to ground, and because the cell is still connected the full rail now flows back into the capacitor and restores it."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/wikipedia-dram.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what the mechanism costs in time and why it sets the timing parameters: the row cannot be used until the amplifiers have resolved (that is the row-to-column delay tRCD, about 13-14 ns on DDR4), the row must stay open long enough for the write-back to complete (tRAS), and before another row can be opened the lines must be equalised to the midpoint again (the precharge time tRP), so every row change pays roughly 40 ns of array time that no faster bus can hide."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the design consequence of the midpoint reference: the two bit lines are a differential pair and the amplifier can only tell them apart, so a cell whose charge has leaked towards the midpoint gives a smaller and slower swing until, past the noise of the amplifier, it is read as the wrong value; this is the moment at which a leaked or disturbed cell becomes an error, and why retention, refresh period and disturbance thresholds are all defined in terms of the amplifier's ability to resolve the cell."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/kim-isca14-rowhammer.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: the amplifier is the same cross-coupled latch as [[SRAM: the six-transistor cell]], shared across a whole row instead of built into every bit; the row it has latched is the open row of [[Row and column addressing and the open row]]; opening a row is exactly a [[DRAM refresh]] of that row; and the write-back's dependence on sensing margin is where [[Row hammer]] and [[Soft errors and ECC]] turn charge loss into wrong bits."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/kim-isca14-rowhammer.md
    source_confidence: solid
  - id: m1
    text: "the read is destructive because the sense amplifier drains the cell; a gentler amplifier would avoid the write-back"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
  - id: m2
    text: "there is one sense amplifier per cell"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/wikipedia-memory-refresh.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A memory controller reports that a row-to-row access pattern is achieving a fraction of the bandwidth that sequential access gets, even though the bus is idle most of the time. Trace what the array is doing between the two accesses and name where the time goes."
  - lens: what_if
    text: "If the bit-line capacitance were doubled by making the array taller, what would change about the signal the amplifier sees, the time it takes to resolve, and the risk of misreading a weak cell?"
  - lens: why_not
    text: "Why do the two bit lines have to start at exactly the same voltage before the cell is connected, rather than one of them simply being held at a fixed reference?"
---

# Sense amplifier, destructive read and write-back

**In one breath.** A DRAM cell is too weak to read directly, so a latch at the end of the bit line blows its tiny signal up to a full logic level, and in doing so refills the cell the read just emptied.

**Why it exists.** Connect a femtofarad cell to a bit line many times bigger and the line moves by a few tens of millivolts. No logic gate can read that. Worse, sharing the charge has already wiped the cell. So something has to decide the bit from that sliver of voltage and put the full value back before the row closes.

**How it works.** First the bit-line pair is precharged to exactly the midpoint, with the amplifier off, so the lines differ by nothing. Then the word line connects the cell, and charge sharing nudges its line slightly up for a 1 or down for a 0. Now the amplifier switches on. It is two cross-coupled inverters, and positive feedback drives the higher line to the full rail and the other to ground. The cell is still connected, so that full rail flows back into the capacitor and restores it. One amplifier serves a whole column of cells, and a row's worth fire together. That latched row is the open row of [[Row and column addressing and the open row]], and opening a row this way is exactly a [[DRAM refresh]] of it.

**Where it breaks.** Each step costs time no bus can hide. You wait for the amplifiers to resolve before reading columns, keep the row open until the write-back completes, and re-equalise the lines before the next row. That is roughly 40 ns of array time per row change. The amplifier only compares two lines against each other. A cell that has leaked toward the midpoint gives a smaller, slower swing, and once it drops below the amplifier's noise it reads as the wrong value. That is the moment leakage, [[Row hammer]] or a particle strike from [[Soft errors and ECC]] becomes a wrong bit. Retention and disturbance limits are all defined by that margin.

**Nearest thing you already know.** It is the same cross-coupled latch as [[SRAM: the six-transistor cell]], shared across a row instead of built into every bit. The comparison stops at storage: the SRAM latch holds the bit for good, while this one only holds it while the row is open.

## Notes

Textbook example: the line reads 0.45 V or 0.54 V against a 0.50 V reference. On DDR4 the sense time tRCD is about 13-14 ns; the restore window is tRAS and the equalise time tRP. The read is destructive because of charge sharing with the bit line, not because the amplifier drains the cell. This concept builds on [[DRAM: the one-transistor, one-capacitor cell]].

## Sources

- [Wikipedia: Dynamic random-access memory](sources/memory-technologies/wikipedia-dram.md)
- [Drepper, 2.1.2 Dynamic RAM](sources/memory-technologies/drepper-cpumemory.md)
- [Kim et al. ISCA 2014, sections 2.2 and 2.4](sources/memory-technologies/kim-isca14-rowhammer.md)
- [Micron 8Gb DDR4 datasheet, Table 1](sources/memory-technologies/micron-ddr4-datasheet.md)
- [Wikipedia: Memory refresh](sources/memory-technologies/wikipedia-memory-refresh.md)
