---
slug: dram-row-and-column-addressing
name: "Row and column addressing and the open row"
subjects: [memory-technologies]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[DRAM: the one-transistor, one-capacitor cell]]", "[[Sense amplifier, destructive read and write-back]]"]
causes: []
neighbour: ["[[SDRAM command protocol and timing parameters]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the two scaling problems the organisation solves: a gigabit of cells cannot each have a select line, because a decoder for 30 address bits is enormous and slow, and a chip cannot afford 30 address pins when the controller must drive several chips in parallel, so the cells are laid out as a two-dimensional array selected by a row decoder and a column multiplexer of half the size each, and the address is sent in two halves over the same pins, the row first and then the column."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'you name the shelf first, then the position on the shelf, and once the shelf is pulled out you can take several things from it quickly'"
  - id: c2
    slot: mechanism
    text: "Explains the access as the hardware does it: the row address raises one word line, which connects every cell on that row to its bit line, and the sense amplifiers resolve and latch all of them at once (several kilobytes on a modern die), so after that the column address merely selects which group of latched bits to route to the data pins; the bits reach the pins from the amplifiers, not from the cells, and several chips do this in parallel to make up the bus width."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/wikipedia-dram.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what the open row buys and costs: while a row stays latched, further column accesses to it (a row hit, or page hit) skip the activate and the sensing delay and cost only the column latency, which is why sequential and cache-line-sized bursts are fast; but a request for a different row in the same bank (a row miss) must first precharge and then activate, paying tRP plus tRCD, so the controller's policy of leaving rows open or closing them early is a bet on locality, and a bad bet turns the memory into a sequence of full row cycles."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains how banks relax the limit and what they do not change: the array is split into independent banks (16 on an x8 DDR4 die, in four groups) each with its own open row and sense amplifiers, so the controller can overlap one bank's activate with another's data transfer and keep the bus busy, but each bank still has exactly one open row, the same word-line physics applies in every bank, and the pins are still shared, so interleaving raises throughput without touching the latency of any single row miss."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: the organisation follows from the [[DRAM: the one-transistor, one-capacitor cell]] and the per-row [[Sense amplifier, destructive read and write-back]]; its row-column-precharge rhythm is what the [[SDRAM command protocol and timing parameters]] names as ACTIVATE, READ or WRITE and PRECHARGE; the word-line toggling it entails is the lever of [[Row hammer]]; and a page in a serial [[PSRAM: DRAM behind an SRAM-like interface]] is the same open row seen from outside."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/kim-isca14-rowhammer.md
    source_confidence: solid
  - id: m1
    text: "the column address selects a cell and reads it from the array; the row address only narrows the search"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/wikipedia-dram.md
    source_confidence: solid
  - id: m2
    text: "more banks make each individual access faster"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two threads each stream through their own large buffer and together get far less bandwidth than either alone, although the bus is never saturated. Reason from how the array is organised to what the two streams are doing to each other and what mapping change would stop it."
  - lens: what_if
    text: "If a controller switched from leaving rows open to closing every row immediately after each access, which workloads would speed up, which would slow down, and what in the array explains the difference?"
  - lens: why_not
    text: "Why not give the chip enough pins to present the whole address at once and avoid the two-phase addressing altogether, given how cheap pins have become on a BGA package?"
---

# Row and column addressing and the open row

**In one breath.** You open a DRAM row first, then pick columns out of it. While the row stays open, reads from it are cheap; jumping to another row in the same bank is where the time goes.

**Why it exists.** A gigabit of cells cannot each get their own select line: a decoder for 30 address bits would be enormous and slow. A chip cannot afford 30 address pins either, when the controller drives several chips in parallel. So the cells sit in a grid, picked by a row decoder and a column multiplexer of half the size each. The address comes in two halves over the same pins, row first, then column.

**How it works.** The row address raises one word line. Every [[DRAM: the one-transistor, one-capacitor cell]] on that row dumps its charge onto its bit line, and the row's [[Sense amplifier, destructive read and write-back]] resolves and latches them all at once, several kilobytes. Now the row is open. The column address only chooses which latched bits go out to the pins. The data comes from the amplifiers, not the cells. Several chips do this side by side to fill the bus width. The [[SDRAM command protocol and timing parameters]] names this rhythm ACTIVATE, READ or WRITE, PRECHARGE.

**Where it breaks.** A hit on the open row skips the activate and pays only column latency, which is why sequential bursts fly. A different row in the same bank must precharge and activate first, paying the full row cycle. So leaving rows open or closing them early is a bet on locality, and a bad bet turns memory into a string of full row cycles. Banks soften this. A DDR4 die has several independent banks, each with its own open row, so the controller overlaps one bank's activate with another's transfer and keeps the bus busy. But each bank still has one open row and the pins are shared, so banks raise throughput without making any single row miss faster. The word-line toggling behind every activate is also the lever of [[Row hammer]].

**Nearest thing you already know.** It is like a library shelf: name the shelf, pull it out, then grab several books quickly. The analogy breaks on what pulling does: opening a DRAM row empties the cells into the amplifiers, so the row must be written back before you can open another.

## Notes

An x8 DDR4 die has 16 banks in four bank groups. A row miss costs tRP plus tRCD. A page in a serial [[PSRAM: DRAM behind an SRAM-like interface]] is the same open row seen from outside.

## Sources

- [Drepper, 2.1.3 DRAM access and 2.2.1 Read access protocol](sources/memory-technologies/drepper-cpumemory.md)
- [Wikipedia: Dynamic random-access memory](sources/memory-technologies/wikipedia-dram.md)
- [Micron 8Gb DDR4 datasheet, features and ACTIVATE command](sources/memory-technologies/micron-ddr4-datasheet.md)
- [Kim et al. ISCA 2014, section 2.2](sources/memory-technologies/kim-isca14-rowhammer.md)
