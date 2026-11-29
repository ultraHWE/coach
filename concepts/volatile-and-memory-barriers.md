---
slug: volatile-and-memory-barriers
name: "volatile, compiler reordering and memory barriers"
subjects: [embedded-firmware]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The memory map and memory-mapped registers as the API]]"]
causes: []
neighbour: ["[[The interrupt service routine as a callback that preempts you mid-statement]]", "[[The ISR-to-main race: atomicity, critical sections and disabling interrupts]]", "[[Undefined behaviour with nothing underneath to catch it]]"]
same_principle: []
analogy:
  - target: "[[A database query planner that reorders and caches reads it can prove are equivalent]]"
    breaks_where: "the planner is told about triggers and external writers by the schema; the C compiler has no idea a hardware register or an interrupt handler exists, so volatile is the only way to tell it, and even then it orders only volatile accesses against each other, never against ordinary memory, which is what a barrier is for"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem from the compiler's side: C is defined against an abstract machine in which 'issues of optimization are irrelevant', and an implementation 'need not evaluate part of an expression if it can deduce that its value is not used and that no needed side effects are produced', so a loop that waits for a flag the compiler never sees written, or a sequence of stores to the same address, is legally collapsed to one read or one store; a hardware register changing by itself and a global changed by an interrupt are exactly the cases the abstract machine does not model, and without a declaration that an object is volatile the compiler will optimise the program into one that never sees the change."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/iso-c11-n1570-excerpts.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the compiler assumes it is the only thing that writes your variables; volatile tells it that hardware or an interrupt can write them too, so it must really read them every time'"
  - id: c2
    slot: mechanism
    text: "Explains what volatile actually promises and what it does not: the standard requires that 'accesses to volatile objects are evaluated strictly according to the rules of the abstract machine' and counts each such access as a side effect that must occur in sequence, so every read and write in the source happens, in order, relative to other volatile accesses; but GCC states that 'accesses to non-volatile objects are not ordered with respect to volatile accesses' and 'you cannot use a volatile object as a memory barrier to order a sequence of writes to non-volatile memory', so a flag set after filling a buffer may become visible before the buffer, unless a compiler barrier (asm volatile with a memory clobber) or a proper fence separates them; and volatile says nothing about atomicity, so a 32-bit update on an 8-bit core or a read-modify-write of a register can still be torn."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/gcc-manual-volatiles.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains why the hardware needs its own barriers even when the compiler is honest: the Cortex-M4 'can reorder some memory accesses to improve efficiency', has multiple bus interfaces, buffers writes and prefetches, so 'the order of instructions in the program flow does not always guarantee the order of the corresponding memory transactions'; DMB makes outstanding memory transactions complete before later ones, DSB makes them complete before any later instruction executes, ISB flushes the pipeline so later instructions see the effect, and Arm's own examples are the cases that bite firmware: clearing a peripheral's interrupt flag then returning from the handler (the write can still be in flight and the handler re-enters), changing the MPU or VTOR ('use a DSB followed by an ISB'), and starting a DMA after writing its buffer."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: this is how C reaches [[The memory map and memory-mapped registers as the API]] correctly; it is half of the discipline for data shared with [[The interrupt service routine as a callback that preempts you mid-statement]], the other half being atomicity and critical sections in [[The ISR-to-main race: atomicity, critical sections and disabling interrupts]]; and the reasoning that volatile does not make an update atomic is the same reasoning that makes a signed overflow or a data race [[Undefined behaviour with nothing underneath to catch it]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/gcc-manual-volatiles.md
    source_confidence: solid
  - id: m1
    text: "'declaring a shared variable volatile makes reads and writes to it atomic and safe to share with an interrupt handler'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/gcc-manual-volatiles.md
    source_confidence: solid
  - id: m2
    text: "'if the compiler emits the stores in source order, the hardware performs them in that order'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A function fills a buffer, then sets a volatile 'ready' flag that a DMA-start routine checks. With optimisation off everything works; with -O2 the peripheral sometimes transmits stale bytes. Explain what the compiler was entitled to do, what the core was entitled to do, and which fix addresses each."
  - lens: what_if
    text: "If the C compiler treated every global variable as if it were volatile, what would firmware gain, what would it lose, and which class of bug would still remain?"
  - lens: why_not
    text: "Why not simply disable compiler optimisation for driver files instead of reasoning about volatile and barriers?"
---

# volatile, compiler reordering and memory barriers

**In one breath.** volatile tells the compiler "this can change behind your back, do every access". It does not make anything atomic, and it does not stop the CPU reordering; that is what barriers are for.

**Why it exists.** C is defined against an abstract machine that knows nothing about optimisation. The compiler may skip any part of an expression whose value is unused and has no needed side effect. A hardware register that changes by itself, or a global written by an interrupt handler, is exactly the writer the compiler cannot see. Without volatile, a loop waiting on a flag becomes one read, and a run of stores to a register becomes one store. The program is legally optimised into one that never sees the change.

**How it works.** Marking an object volatile makes every read and write in the source happen, in order relative to other volatile accesses. That is all it promises. Ordinary memory is not ordered against volatile accesses, so a flag set after filling a buffer may become visible before the buffer, unless a compiler barrier or a proper fence sits between them. Then the hardware adds its own reordering. The core buffers writes, prefetches and has several bus interfaces, so program order does not always equal bus order. There are three barriers. DMB makes earlier memory accesses complete before later ones. DSB makes them complete before any later instruction runs. ISB flushes the pipeline so later instructions see the new state.

**Where it breaks.** volatile is not atomic: a 32-bit update on an 8-bit core, or a read-modify-write of a register, can still be torn; that half of the problem is [[The ISR-to-main race: atomicity, critical sections and disabling interrupts]]. The barrier cases that bite firmware are specific. Clear a peripheral's interrupt flag and return from the handler, and the write may still be in flight, so the handler fires again. Change the MPU or the vector table address and you need DSB then ISB before it takes effect. Write a buffer and start a DMA transfer, and the buffer must reach memory first. Getting this right is how C reaches [[The memory map and memory-mapped registers as the API]] correctly.

**Nearest thing you already know.** It is a database query planner that reorders and caches reads it can prove equivalent. The analogy stops at knowledge: the planner learns about triggers and other writers from the schema, while the C compiler has no idea hardware or interrupts exist, and even with volatile it orders only volatile accesses against each other.

## Notes

The abstract-machine and side-effect rules are quoted from the C11 draft (N1570, clauses 5.1.2.3 and 6.7.3), the limits of volatile from the GCC manual, the reordering causes and the three barriers from the Arm user guide (section 2.2.4). The interrupt-flag re-entry example is Arm's standard barrier-usage example (application note DAI0321), which could not be fetched; it is stated from the user guide's general rule.

## Sources

- [ISO C11 draft N1570: 5.1.2.3, 6.7.3](sources/embedded-firmware/iso-c11-n1570-excerpts.md)
- [GCC manual: when is a volatile object accessed](sources/embedded-firmware/gcc-manual-volatiles.md)
- [Cortex-M4 Devices Generic User Guide: software ordering of memory accesses](sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md)
