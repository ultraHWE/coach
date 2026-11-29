---
slug: dma
name: "DMA: direct memory access"
subjects: [embedded-compute-platforms]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The microcontroller as a system]]"]
requires: ["[[Interrupts and the NVIC]]", "[[Memory hierarchy and the density-speed trade-off]]"]
causes: []
neighbour: ["[[ADC basics]]", "[[Power domains and sleep modes]]", "[[SPI: the four-wire synchronous bus]]", "[[UART: asynchronous framing on an agreed baud rate]]"]
same_principle: []
analogy:
  - target: "[[Hiring a courier instead of carrying parcels yourself]]"
    breaks_where: "you and the courier may both rewrite the same shelf: with a cache in between, the copy you are looking at and the copy the courier delivered can differ, which no courier analogy prepares you for"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why DMA exists: moving data between a peripheral and memory with CPU instructions costs an interrupt or a poll per word, so a converter at hundreds of kilosamples per second or a serial stream at megabits would consume the whole core and the core could never sleep while copying; a DMA controller is a small address generator on the bus that does the copy itself, so the CPU sets it up once and is told once when the block is done (TI: it raises peripheral throughput and lets the CPU stay in a low-power mode instead of waking to move data)."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a helper that copies data in and out of memory on its own, so the main processor only has to be told when the whole batch is finished'"
  - id: c2
    slot: mechanism
    text: "Explains how a transfer runs: a channel holds a source address, a destination address, a count and increment rules; a trigger (a peripheral's data-ready request or a software start) moves one unit; the controller arbitrates for the bus as another master, moves a byte or word per request (two clock cycles per transfer on MSP430, blocks up to 65535 units, single, block or burst-block modes with channel priorities), and raises an interrupt when the count reaches zero; repeated or circular block modes keep a stream flowing while the CPU processes the previous half of the buffer."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the two classic traps: the controller and the CPU share the bus, so heavy DMA stalls the core when both want the same memory (burst-block modes interleave them); and on cores with caches (Cortex-M7, Cortex-A) the CPU's cached copy and the memory the DMA wrote diverge, so the cache must be cleaned before an outgoing transfer and invalidated before reading an incoming one unless the hardware snoops, buffers must be aligned to cache lines so that DMA and CPU data never share a line, and memory the controller cannot reach (tightly coupled memory, or addresses beyond its mask) must be avoided."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/wikipedia-direct-memory-access.md
    source_confidence: thin
  - id: c4
    slot: connection
    text: "Connects to the graph: it needs [[Interrupts and the NVIC]] for its completion signal and replaces the per-word interrupts they would otherwise raise; it drains [[ADC basics]] (the MSP430 data transfer controller stores samples with no CPU) and feeds [[SPI: the four-wire synchronous bus]] and [[UART: asynchronous framing on an agreed baud rate]]; it is what lets [[Power domains and sleep modes]] keep the core asleep while a buffer fills; and it is the agent that sees physical memory directly, which is why caches in the [[Memory hierarchy and the density-speed trade-off]] and the MMU complicate it on larger parts."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: m1
    text: "DMA makes the transfer faster because the controller is a faster copier than the CPU"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/wikipedia-direct-memory-access.md
    source_confidence: thin
  - id: m2
    text: "once a DMA transfer completes, the CPU's cache automatically holds the new data"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/wikipedia-direct-memory-access.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "An ADC-to-memory stream through DMA shows occasional stale samples on a Cortex-M7 board but never on the Cortex-M4 version running identical firmware. What differs between the two, and what is the fix?"
  - lens: what_if
    text: "If the DMA controller could not take the bus away from the CPU, what would happen to a high-rate peripheral stream while the CPU runs a tight loop out of the same SRAM?"
  - lens: why_not
    text: "Why not raise an interrupt per sample and copy in the handler, which is simpler and avoids coherency problems, for a converter running at a million samples per second?"
---

# DMA: direct memory access

**In one breath.** DMA is a small copy engine on the bus that moves data between peripherals and memory so the CPU does not have to. You set it up once and get told once when the batch is done.

**Why it exists.** Without it, every word from a peripheral costs the CPU an interrupt or a poll. A converter at hundreds of kilosamples per second or a serial link at megabits would eat the whole core. Worse, the core could never sleep, because it would keep waking to move one more byte.

**How it works.** You program a channel with a source address, a destination address, a count and rules for stepping the addresses. Then a trigger arrives, usually a peripheral saying "data ready", or a software start. The controller asks for the bus like any other master and moves one unit. When the count hits zero it raises a single interrupt through [[Interrupts and the NVIC]]. Repeated or circular modes keep a stream flowing: the controller fills one half of a buffer while the CPU works on the other. That is how [[ADC basics]] samples land in memory with no CPU involved, how [[SPI: the four-wire synchronous bus]] and [[UART: asynchronous framing on an agreed baud rate]] stream without per-byte handlers, and how [[Power domains and sleep modes]] keep the core asleep while a buffer fills.

**Where it breaks.** Two traps. First, the DMA and the CPU share the bus, so heavy DMA stalls the core when both want the same memory. Second, on parts with caches the DMA writes physical memory while the CPU may still be reading its stale cached copy. So you clean the cache before an outgoing transfer, invalidate it before reading an incoming one, and keep DMA buffers on their own cache lines. This is where the [[Memory hierarchy and the density-speed trade-off]] bites. Also, DMA is not about speed per word: the controller is often slower than a tight CPU copy. The win is a free CPU.

**Nearest thing you already know.** It is hiring a courier instead of carrying the parcels yourself. The analogy breaks at the shelf: with a cache in between, the copy you are looking at and the copy the courier delivered can differ, and nothing tells you until you invalidate.

## Notes

The transfer mechanism is from the MSP430 guide (primary); the cache-coherency material is from Wikipedia only, because the Linux DMA-API guide and ST's DMA wiki were not cached as sources, so c3 and both misconceptions are marked thin.

## Sources

- [MSP430x2xx Family User's Guide (TI SLAU144K)](sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md)
- [Wikipedia: Direct memory access](sources/embedded-compute-platforms/wikipedia-direct-memory-access.md)
