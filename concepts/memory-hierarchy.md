---
slug: memory-hierarchy
name: "Memory hierarchy and the density-speed trade-off"
subjects: [memory-technologies]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Layering and abstraction]]"]
causes: []
neighbour: ["[[SRAM: the six-transistor cell]]", "[[DRAM: the one-transistor, one-capacitor cell]]"]
same_principle: ["[[Layering and abstraction]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem from first principles: a program wants a large memory that answers in one processor cycle, but no single technology gives both, because the fastest cells (six-transistor SRAM driven by its own inverters) are the largest and most expensive per bit, while the densest cells (one transistor and one capacitor) are slow to read and leak, so a machine built from only one technology would be either tiny or slow, and Drepper's answer to 'why is not all RAM SRAM' is simply cost."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'fast memory is expensive and small, cheap memory is big and slow, so computers use a little of the fast kind in front of a lot of the slow kind'"
  - id: c2
    slot: mechanism
    text: "Explains how the hierarchy turns that trade-off into an illusion of one memory: levels of increasing size and latency (registers under 1 ns, SRAM caches around 5 ns and a few MB, DRAM around 100 ns and tens of GB, flash at 0.1-1 ms, disk at 5-10 ms) are stacked, and because programs show temporal and spatial locality, the data in active use migrates to the small fast levels while the rest sits in the large slow ones, so the processor sees close to the speed of the top level at close to the cost per bit of the bottom."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/dive-into-systems-memory-hierarchy.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where the illusion breaks: the hierarchy only pays off when locality holds, and the same N-squared loop runs about five times slower when it walks a matrix column-wise instead of row-wise because every access misses the cache block it was given, and more generally any working set larger than a level falls through to the next level's latency, which is why the ESP32 guide warns that data sets over 32 KB in PSRAM drop to raw PSRAM speed."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/dive-into-systems-memory-hierarchy.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the physical root of the trade-off rather than treating it as a market fact: a cell that stores a bit in a self-restoring latch needs several transistors and constant power but answers immediately, a cell that stores a bit as charge on a femtofarad capacitor is many times smaller but must be sensed through an RC settling time and refreshed, and every other technology sits somewhere on the same curve, so density and speed are bought with the same transistors and cannot both be maximised."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: the hierarchy is the memory system's instance of [[Layering and abstraction]], each level presenting the same byte-addressed abstraction while hiding a different technology, with [[SRAM: the six-transistor cell]] filling the fast levels and [[DRAM: the one-transistor, one-capacitor cell]] the capacious one, and [[PSRAM: DRAM behind an SRAM-like interface]] being the case where the hiding is done inside one chip."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
  - id: m1
    text: "SRAM is used for caches because it is a newer or better technology than DRAM, not because of a cost trade-off"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
  - id: m2
    text: "the hierarchy speeds up every program equally, regardless of its access pattern"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/dive-into-systems-memory-hierarchy.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A colleague benchmarks two versions of the same image filter; both do exactly the same number of multiply-adds, yet one runs several times slower. Walk through what is probably happening between the processor and the memory, level by level."
  - lens: what_if
    text: "If a new cell technology appeared that was as dense as today's capacitive cells but answered in one processor cycle, which levels of a typical machine would disappear, which would remain, and why?"
  - lens: why_not
    text: "A chip designer proposes dropping the capacitive main memory and simply using a very large on-die latch-based array instead. What does that proposal get wrong about where the cost of a bit comes from?"
---

# Memory hierarchy and the density-speed trade-off

**In one breath.** No memory is both fast and cheap per bit, so a computer stacks several kinds and keeps the data you are using in the small fast ones. When locality holds, it feels like one big fast memory; when it does not, you feel every level.

**Why it exists.** A program wants a huge memory that answers in one cycle. No single technology gives you that. The fastest cell, [[SRAM: the six-transistor cell]], holds its bit in a latch: six transistors and constant power per bit, so a processor can afford kilobytes to a few megabytes. The densest cell, [[DRAM: the one-transistor, one-capacitor cell]], is many times smaller but slow to read and leaky. Build a machine from just one and it is either tiny or slow. Why not make all RAM SRAM? Cost.

**How it works.** Levels are stacked by latency: registers, SRAM caches, DRAM main memory, then flash and disk. Each step is bigger and slower, from under a nanosecond at the top to milliseconds at the bottom. Programs reuse recent data and touch neighbouring addresses. So the active data migrates up to the fast levels and the rest sits below. The processor sees close to top-level speed at close to bottom-level cost per bit. Every level presents the same byte-addressed view while hiding a different technology, which is [[Layering and abstraction]] applied to storage.

**Where it breaks.** It only pays off while locality holds. Walk a matrix column-wise instead of row-wise and the same loop runs about five times slower, because every access misses the block it was just given. Any working set bigger than a level falls through to the next level's latency. On an ESP32, data sets over 32 KB in PSRAM drop to raw PSRAM speed. And the trade-off is physical, not a market quirk: density and speed are bought with the same transistors, so you cannot max both.

**Nearest thing you already know.** It is your desk, your bookshelf and the archive in the basement: what you use often ends up within reach. The analogy breaks on who moves things: you choose what goes on your desk, but caches move data automatically, on access patterns, and a bad pattern defeats them without warning.

## Notes

Rough figures from a 2020 workstation: registers under 1 ns; SRAM caches about 5 ns and a few MB; DRAM about 100 ns and tens of GB; flash 0.1-1 ms; disk 5-10 ms. Absolute values drift, the ordering and orders of magnitude do not. [[PSRAM: DRAM behind an SRAM-like interface]] is the case where the hiding happens inside one chip.

## Sources

- [Drepper, What Every Programmer Should Know About Memory, 2.1](sources/memory-technologies/drepper-cpumemory.md)
- [Dive into Systems, ch. 11](sources/memory-technologies/dive-into-systems-memory-hierarchy.md)
- [Wikipedia: Dynamic random-access memory](sources/memory-technologies/wikipedia-dram.md)
- [Espressif: Support for External RAM](sources/memory-technologies/espressif-esp32s3-external-ram.md)
