---
slug: dram-1t1c-cell
name: "DRAM: the one-transistor, one-capacitor cell"
subjects: [memory-technologies]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[Memory hierarchy and the density-speed trade-off]]"]
requires: ["[[Charge as a leaky store]]", "[[Memory hierarchy and the density-speed trade-off]]"]
causes: ["[[Sense amplifier, destructive read and write-back]]"]
neighbour: ["[[SRAM: the six-transistor cell]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what the cell is optimised for and why that shape follows: main memory needs the lowest possible cost per bit, so everything that can be shared across a row is moved out of the cell and what remains is one access transistor and one capacitor, giving a cell of about 6-8 F squared that is many times smaller than a latch, at the price that the bit is now a passive charge that leaks, reads weakly and reads destructively."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/wikipedia-dram.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'each bit is a tiny bucket of charge behind a tap; the tap is the transistor and the word line is the hand that opens it'"
  - id: c2
    slot: mechanism
    text: "Explains how a bit is stored and written: the capacitor sits between the transistor and a plate at mid-supply, a 1 is the capacitor charged to plus half the supply and a 0 to minus half; raising the word line turns the transistor on and connects the capacitor to its bit line, so a write is the bit-line driver charging or discharging the capacitor through the transistor, and lowering the word line traps whatever charge is there."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/wikipedia-dram.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the four costs that follow from a femtofarad store of a few tens of thousands of electrons: the charge leaks and must be refreshed within the guaranteed 64 ms; the signal when the cell is connected to a bit line is tens of millivolts and needs a sense amplifier; the read shares the charge with the bit line and so destroys the stored value, which must be written back; and the capacitor charges and discharges on an RC curve, so the row cannot be read in a cycle no matter how fast the interface runs."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains what scaling does to the cell: shrinking it reduces cost per bit but leaves less stored charge and brings neighbouring cells and word lines closer, so the noise margin falls and cells begin to interact electromagnetically, which is the physical root of disturbance errors such as row hammer; vendors answer with trench or stacked capacitors and a boosted word-line supply (VPP of 2.5 V on DDR4) to keep the stored charge up while the footprint shrinks."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/kim-isca14-rowhammer.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: the cell is [[Charge as a leaky store]] made concrete, it forces the existence of the [[Sense amplifier, destructive read and write-back]] and of [[DRAM refresh]], it is organised into the rows and columns of [[Row and column addressing and the open row]], and it fills the capacious level of the [[Memory hierarchy and the density-speed trade-off]] opposite [[SRAM: the six-transistor cell]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
  - id: m1
    text: "the transistor in the cell amplifies the stored charge so that it can be read"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/wikipedia-dram.md
    source_confidence: solid
  - id: m2
    text: "a DRAM cell is slower than an SRAM cell because it has fewer transistors to drive the output"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A memory vendor announces a new node with a 30 percent smaller cell but the same guaranteed retention time and the same access latency as before. Reason through what they must have changed inside the cell or around it to make both claims true at once."
  - lens: what_if
    text: "If the capacitor plate were tied to ground instead of to half the supply, what would change about the voltage the transistor has to pass during a write, the stress on its oxide, and the signal seen on the bit line?"
  - lens: why_not
    text: "Why not use a three-transistor cell, which reads non-destructively and needs no special capacitor process, now that transistors are so cheap?"
---

# DRAM: the one-transistor, one-capacitor cell

**In one breath.** A DRAM bit is a tiny capacitor behind one transistor. It is the cheapest bit anyone knows how to build, and every DRAM headache follows from how little is left in the cell.

**Why it exists.** Main memory has to be cheap per bit above everything else. So the designers moved everything that could be shared across a row out of the cell: the sense amplifier, the write-back, the refresh timer, the row decoder. What is left is one access transistor and one capacitor, about 6 to 8 F squared, many times smaller than a latch. That is why main memory is DRAM. It is [[Charge as a leaky store]] made concrete.

**How it works.** The capacitor sits between the transistor and a plate held at half the supply. A 1 is the capacitor charged to plus half the supply, a 0 to minus half. Raise the word line and the transistor connects the capacitor to its bit line. To write, the bit-line driver charges or discharges the capacitor through it. Lower the word line and whatever charge is there is trapped. To read, you open it again and the charge shares with the much bigger bit line. That nudges the bit line by tens of millivolts, and destroys the stored value in the process.

**Where it breaks.** The costs are physics, not design slack. The charge leaks, so [[DRAM refresh]] must rewrite every row within 64 ms. The signal is weak and destroyed by the read, which is why the [[Sense amplifier, destructive read and write-back]] has to exist. The capacitor settles on an RC curve, so no interface speed makes a row read in one cycle. Shrinking the cell cuts cost but leaves less charge and pushes neighbours closer, until cells disturb each other; that is the root of [[Row hammer]]. Vendors fight back with trench or stacked capacitors and a boosted word-line supply. The cells are arranged as in [[Row and column addressing and the open row]], and fill the big, slow level of the [[Memory hierarchy and the density-speed trade-off]], opposite [[SRAM: the six-transistor cell]].

**Nearest thing you already know.** Think of a bucket behind a tap, where the word line is the hand on the tap. It breaks at the transistor: a tap does nothing to the water, and the transistor does not amplify anything either; it only connects.

## Notes

DDR4 boosts the word line to a VPP of 2.5 V. A three-transistor cell reads without destroying the bit but is larger.

## Sources

- [Wikipedia: Dynamic random-access memory](sources/memory-technologies/wikipedia-dram.md)
- [Drepper, 2.1.2 Dynamic RAM](sources/memory-technologies/drepper-cpumemory.md)
- [Kim et al. ISCA 2014, introduction](sources/memory-technologies/kim-isca14-rowhammer.md)
- [Micron 8Gb DDR4 datasheet, features (VPP)](sources/memory-technologies/micron-ddr4-datasheet.md)
- [UCSB ECE 122A Lecture 16, 3T DRAM](sources/memory-technologies/ucsb-ece122a-lecture16-sram.md)
