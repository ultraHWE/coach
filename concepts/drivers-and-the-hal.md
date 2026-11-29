---
slug: drivers-and-the-hal
name: "Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven"
subjects: [embedded-firmware]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The memory map and memory-mapped registers as the API]]", "[[The interrupt service routine as a callback that preempts you mid-statement]]", "[[DMA: direct memory access]]", "[[Abstraction layers: hardware, boot, OS, application]]"]
causes: []
neighbour: ["[[UART: asynchronous framing on an agreed baud rate]]", "[[SPI: the four-wire synchronous bus]]", "[[I2C: the open-drain two-wire bus]]", "[[Queues, semaphores, notifications and the ISR-safe API]]", "[[The state machine as the structure of event-driven firmware]]", "[[Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI]]"]
same_principle: ["[[Abstraction layers: hardware, boot, OS, application]]"]
analogy:
  - target: "[[A client library for an external service, with sync and async variants]]"
    breaks_where: "the client library's async variant is a convenience over the same socket; a driver's three modes are different hardware paths with different costs, polling burns the core, interrupts cost an entry per byte, DMA moves data with no core involvement but can corrupt a buffer that is still cached or still in use, and the choice is made per peripheral by data rate and timing rather than by taste"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what a driver is for and why it is harder than a wrapper: application code wants 'send these bytes' and 'give me the next sample', but the hardware offers a handful of registers whose bits must be written in a particular order, polled for readiness, and whose data register holds one byte or word at a time, so a driver is the software that turns a sequence of register operations and asynchronous completion events into an operation with a beginning and an end; the vendor's hardware abstraction layer (HAL) does part of this for each peripheral family, and the RTOS's driver model (Zephyr's device tree bindings and device structs) adds a uniform interface over several vendors, but every layer is still functions over the same memory-mapped stores."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-kernel-sync-interrupts-workqueues-timers.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the driver is the code that knows which registers to poke and in what order so the rest of the program can just say send'"
  - id: c2
    slot: mechanism
    text: "Explains the three ways a driver can wait for hardware and what each costs: a blocking (polled) driver writes a byte, spins on the status bit, and repeats, which is simplest and lowest-latency for a single short transfer but holds the core for the whole operation; an interrupt-driven driver writes one byte, returns, and lets the transmit-empty interrupt load the next from a buffer, so the core is free between bytes at the cost of one exception entry and exit per byte and a driver that is now a state machine (idle, transferring, done, error) advanced by the ISR; a DMA-driven driver hands the controller a buffer and a length, and the hardware moves every byte with no core involvement, raising one interrupt at the end, which is the only way to sustain high rates (audio, a display, Ethernet) and the only mode in which the driver must reason about cache coherency and buffer ownership while the transfer is in flight."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/st-community-dma-cache-coherence.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the boundary decisions and the DMA trap: at the driver's upper edge the completion is delivered either by a callback that runs in the ISR (fast, but the caller's code now runs in interrupt context and must obey its rules) or by a kernel object the caller blocks on (clean, but one context switch later), and the HAL's blocking-with-timeout convenience calls are a third, acceptable only where holding the core is fine; on a part with a data cache (Cortex-M7) a DMA receive buffer must be invalidated before and after the transfer and a transmit buffer cleaned before it, with the buffer aligned to and padded to whole cache lines, 'because doing cache invalidation on arbitrary buffer can corrupt an adjacent memory before and after the particular buffer', or the buffer is placed in a non-cacheable MPU region; and a vendor HAL is a black box whose blocking calls, internal state and interrupt assumptions must be read before it is trusted in a real-time path."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/st-community-dma-cache-coherence.md
    source_confidence: thin
  - id: c4
    slot: connection
    text: "Connects to the graph: a driver is the first layer over [[The memory map and memory-mapped registers as the API]], advanced by [[The interrupt service routine as a callback that preempts you mid-statement]] or by [[DMA: direct memory access]]; it is one instance of [[The state machine as the structure of event-driven firmware]]; it hands completion to the application through [[Queues, semaphores, notifications and the ISR-safe API]]; the buses it drives are [[UART: asynchronous framing on an agreed baud rate]], [[SPI: the four-wire synchronous bus]] and [[I2C: the open-drain two-wire bus]]; its layering is the firmware instance of [[Abstraction layers: hardware, boot, OS, application]]; and the register boundary it sits on is exactly where a fake is inserted in [[Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-unit-testing-profiling-debug-interfaces.md
    source_confidence: solid
  - id: m1
    text: "'a DMA transfer is always better than an interrupt-driven one because the core does no work'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/st-community-dma-cache-coherence.md
    source_confidence: solid
  - id: m2
    text: "'the vendor HAL hides the hardware well enough that its calls can be used in a real-time path without reading how they wait'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/zephyr-kernel-sync-interrupts-workqueues-timers.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A Cortex-M7 board receives sensor frames over SPI by DMA. Frames are correct when the firmware is built with the cache disabled, and intermittently contain bytes from the previous frame with the cache enabled; the receive buffer is a 67-byte array next to other variables. Explain what is happening and the two ways to fix it."
  - lens: what_if
    text: "If a UART driver were switched from interrupt-per-byte to DMA for a 9600-baud console, what would be gained, what would be lost, and why might the change not be worth making?"
  - lens: why_not
    text: "Why not have every driver block until its operation completes, which is the simplest interface and the easiest to reason about?"
---

# Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven

**In one breath.** A driver turns "poke these registers in this order and wait for that bit" into "send these bytes". How it waits for the hardware, spinning, interrupts or DMA, is the decision that matters.

**Why it exists.** Application code wants "send this buffer" or "give me the next sample". The hardware offers a few registers whose bits must be written in order, polled for readiness, and fed one byte or word at a time. Something has to turn that into an operation with a start and an end. The vendor HAL (hardware abstraction layer) does part of it per peripheral, and an RTOS driver model adds one interface across vendors. Underneath, it is all functions over the registers of [[The memory map and memory-mapped registers as the API]].

**How it works.** There are three ways to wait. A blocking driver writes a byte, spins on the status bit, and repeats. It is simplest and fastest for one short transfer, but holds the core the whole time. An interrupt-driven driver writes one byte and returns; the "ready" interrupt loads the next from a buffer. The core is free between bytes, at the cost of one interrupt per byte, and the driver is now a state machine (idle, transferring, done, error) advanced by its handler. A DMA driver hands the controller a buffer and a length. The hardware moves every byte and raises one interrupt at the end. It is the only way to sustain audio, display or Ethernet rates.

**Where it breaks.** DMA is the only mode where the driver must track cache coherency and who owns the buffer mid-transfer. On a core with a data cache, a receive buffer is invalidated before and after, a transmit buffer is cleaned before, and buffers fill whole cache lines, or invalidating one corrupts its neighbours. The alternative is a non-cacheable region. At the top edge, completion arrives either as a callback inside the interrupt, fast but bound by interrupt rules, or as a kernel object the caller blocks on, clean but one context switch later. And a vendor HAL is a black box: read how its calls wait before you trust one on a real-time path.

**Nearest thing you already know.** It is a client library with sync and async variants. The analogy stops at the hardware: the async client is a convenience over the same socket, while the three driver modes are different hardware paths with different costs, chosen per peripheral by data rate and timing.

## Notes

Solid for the interrupt and DMA mechanics (Zephyr and the DMA concept's sources) and the cache rules. The cache rules are cited from an ST community summary because ST's own application note could not be fetched, so c3 and m2 are marked thin.

## Sources

- [ST community: maintaining CPU data cache coherence for DMA buffers](sources/embedded-firmware/st-community-dma-cache-coherence.md)
- [Zephyr: interrupts, workqueues, offloading ISR work](sources/embedded-firmware/zephyr-kernel-sync-interrupts-workqueues-timers.md)
- [Interrupt: unit testing with fakes at the driver boundary](sources/embedded-firmware/interrupt-unit-testing-profiling-debug-interfaces.md)
