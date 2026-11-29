---
slug: charge-storage-and-leakage
name: "Charge as a leaky store"
subjects: [memory-technologies]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[Memory hierarchy and the density-speed trade-off]]"]
requires: []
causes: ["[[DRAM refresh]]"]
neighbour: ["[[DRAM: the one-transistor, one-capacitor cell]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why charge is used as a store at all: a bit held as charge on a capacitor needs no active circuit to hold it, so the cell shrinks to one access transistor and one capacitor, the smallest footprint any storage cell has reached, and that economy is the whole reason dynamic memory, sample-and-hold stages and floating-gate flash exist."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a bit is stored like water in a bucket with a tap, and the bucket is tiny so you can have billions of them'"
  - id: c2
    slot: mechanism
    text: "Explains the physics of the loss: no insulator or switched-off transistor is a perfect open circuit, so the stored charge Q decays through a finite leakage resistance as Q0 times e to the minus t over RC, with mechanisms such as subthreshold conduction and gate-induced drain leakage, and because the DRAM capacitor is in the femtofarad range holding only tens of thousands of electrons, even a resistance of teraohms gives a time constant of seconds, not years."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/kim-isca14-rowhammer.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what sets the usable retention time and why it is not the typical value: leakage rises exponentially with temperature and varies widely from cell to cell through process variation, so although most cells hold data for 1-10 seconds, the guaranteed figure must cover the weakest cell at the hottest allowed temperature, which is why JEDEC specifies 64 ms up to 85 C and halves it to 32 ms between 85 C and 95 C."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the second cost of a small charge: the same tiny Q that makes the cell cheap makes its signal weak, so reading it needs a sense amplifier to resolve a few tens of millivolts, the read itself consumes the charge and must be followed by a write-back, and the RC settling of the capacitor sets a floor on access time that no faster interface can remove."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: this principle is the reason [[DRAM refresh]] exists and sets its period, it is what [[Row hammer]] accelerates and what a radiation strike overwhelms in [[Soft errors and ECC]], and it is the opposite design choice to [[SRAM: the six-transistor cell]], which spends transistors to restore its own state continuously instead of storing charge passively."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/kim-isca14-rowhammer.md
    source_confidence: solid
  - id: m1
    text: "a DRAM capacitor loses its data because reading it is destructive; if nothing reads it the charge stays"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/wikipedia-memory-refresh.md
    source_confidence: solid
  - id: m2
    text: "the 64 ms refresh interval is how long a typical cell can hold its charge"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/wikipedia-memory-refresh.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A board that passed every test in the lab starts corrupting a frame buffer in the field, only in summer, only in the enclosure without a fan. Reason from the physics of the storage cell to the two most likely explanations and the measurement that separates them."
  - lens: what_if
    text: "If a process shrink halved the storage capacitance of every cell while leaving the leakage path unchanged, what would change about the guaranteed retention time, the read signal and the refresh cost, and which of those would the controller notice first?"
  - lens: why_not
    text: "Why do memory vendors guarantee tens of milliseconds of retention when measurements show most cells hold data for seconds? Explain what the specification has to cover that the measurement does not."
---

# Charge as a leaky store

**In one breath.** If you keep a bit as charge on a capacitor, the cell gets tiny, but the charge drains away on its own. Everything odd about DRAM, from refresh to the sense amplifier, comes from that one trade.

**Why it exists.** A latch holds a bit by actively driving it, and that takes several transistors per bit. Charge on a capacitor needs nothing to hold it. So the cell shrinks to one switch and one capacitor, smaller than any latch can be. That economy is why main memory is dynamic. Sample-and-hold stages, dynamic logic and the floating gates of flash run on the same idea.

**How it works.** Close the switch and the charge is trapped. But no insulator and no switched-off transistor is a perfect open circuit, so the charge leaks out exponentially through whatever resistance is left. The time constant is capacitance times leakage resistance. A DRAM capacitor is femtofarads, tens of thousands of electrons, so even teraohms of leakage give you seconds, not years. Heat makes it much worse: leakage climbs steeply with temperature.

**Where it breaks.** The typical cell is not the number that matters. Cells vary a lot from process variation, and the guarantee has to cover the weakest one at the hottest allowed temperature. So most cells hold data for seconds, yet the standard says rewrite every row within 64 ms, halved to 32 ms above 85 C. The small charge has a second cost: the read signal is weak, reading drains the cell so it must be written back, and the capacitor's RC settling puts a floor on access time that no faster interface removes. That is why [[DRAM refresh]] exists, why [[Row hammer]] works by speeding the leak, and why a particle strike can flip a cell in [[Soft errors and ECC]]. [[SRAM: the six-transistor cell]] makes the opposite choice: it spends transistors to keep restoring its own state. The [[DRAM: the one-transistor, one-capacitor cell]] is this principle in silicon.

**Nearest thing you already know.** It is a bucket with a slow leak: cheap and small, but someone has to top it up before it runs dry. The analogy stops at reading: you can look into a bucket without emptying it, but reading a DRAM cell drains it.

## Notes

Common misreading: the data is not lost only because reads are destructive; an untouched cell still leaks.

## Sources

- [Drepper, 2.1.2 Dynamic RAM](sources/memory-technologies/drepper-cpumemory.md)
- [Kim et al. ISCA 2014, section 2.4](sources/memory-technologies/kim-isca14-rowhammer.md)
- [Micron 8Gb DDR4 datasheet, refresh requirement](sources/memory-technologies/micron-ddr4-datasheet.md)
- [Wikipedia: Memory refresh](sources/memory-technologies/wikipedia-memory-refresh.md)
- JEDEC specifies the 64 ms and 32 ms retention windows (via the Micron datasheet).
