---
slug: interrupts-and-nvic
name: "Interrupts and the NVIC"
subjects: [embedded-compute-platforms]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The microcontroller as a system]]"]
requires: ["[[The microcontroller as a system]]"]
causes: []
neighbour: ["[[DMA: direct memory access]]", "[[Timers and PWM]]", "[[Power domains and sleep modes]]", "[[Ports and demultiplexing]]", "[[Arbitration as distributed priority]]"]
same_principle: []
analogy:
  - target: "[[A doorbell instead of checking the door]]"
    breaks_where: "a doorbell needs nothing saved and restored, whereas the core must push its working registers before it can answer and pop them after, and two bells at once are settled by a fixed priority, not by who rang first"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why interrupts exist and what the design optimises: a controller must respond to many asynchronous events (a timer expiry, a received byte, a pin edge, a finished conversion) within a bounded delay while doing other work, and polling every source wastes the core and makes the response time equal to the whole loop, so the hardware suspends the core on the event, runs a handler and resumes, and the figure of merit is deterministic, low latency rather than peak throughput."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'instead of the program constantly checking everything, the hardware taps it on the shoulder when something happens, and it goes back to what it was doing afterwards'"
  - id: c2
    slot: mechanism
    text: "Explains acceptance step by step: the current instruction completes, the core pushes its return state onto the stack (Cortex-M pushes eight registers: R0 to R3, R12, LR, PC and xPSR; MSP430 pushes PC and SR), fetches the handler address from the vector table (an array of addresses at address 0 on Cortex-M, relocatable through VTOR) indexed by the interrupt number, and jumps; the NVIC compares the request's priority with the current level, so a higher-priority request pre-empts a running handler and lower ones wait, and the automatic stacking is what lets handlers be plain C functions; latency with zero wait states is 12 cycles on Cortex-M3/M4, 15 to 16 on Cortex-M0+/M0, 6 on MSP430."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what makes latency non-deterministic in practice: it is only fixed if memory is, so flash wait states above 100 MHz stretch it and a slower core with zero-wait memory can answer first; the handler's own length matters more than entry (8- and 16-bit cores enter fast but take several times the cycles to finish); critical sections that mask interrupts (PRIMASK, BASEPRI, MSP430's GIE) add to the worst case; limited priority bits (most devices implement 8 to 16 levels) and shared vectors (all MSP430 port-1 pins raise one vector) force software to demultiplex; and because interrupts are the wake-up mechanism, an interrupt storm defeats sleep."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: the vector table is where [[Reset and the boot chain]] begins (reset is an exception with the initial stack pointer beside it); [[Timers and PWM]], [[ADC basics]] and [[DMA: direct memory access]] all signal through it, and DMA exists largely to reduce how often; [[Power domains and sleep modes]] are left through it (WFI, sleep-on-exit); on an SoC the GIC under the kernel plays the same role; and [[Ports and demultiplexing]] is its transport-layer cousin, a small integer selecting which of many consumers receives an arriving event."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: m1
    text: "the handler runs the moment the event occurs, with no delay"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: m2
    text: "interrupts are disabled while any handler runs, so a handler cannot itself be interrupted"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A motor-control loop misses its 20 kHz deadline only when the device also logs over a serial port at high rate, and the serial handler is short. Give two mechanisms in the interrupt system that could explain it, and the check that separates them."
  - lens: what_if
    text: "If the core saved no registers automatically on exception entry, what would every handler have to do first, and what would that cost in latency and in how handlers are written?"
  - lens: why_not
    text: "Why not poll the peripherals in a tight loop, which is simpler and avoids the stacking cost, on a controller that has nothing else to do?"
---

# Interrupts and the NVIC

**In one breath.** An interrupt is the hardware tapping the core on the shoulder when something happens, so the program stops checking everything and still reacts in a bounded time. The NVIC is the part of a Cortex-M that decides which tap wins.

**Why it exists.** A controller has to answer many events that arrive whenever they like: a timer expiring, a byte arriving, a pin edge, a finished conversion. If it polls every source in a loop, it wastes the core and its reaction time becomes the length of the whole loop. What you want is a short, predictable delay between the event and the response, not raw throughput.

**How it works.** The event raises a request. The core finishes its current instruction, then pushes its return state onto the stack; on Cortex-M that is eight registers, done by hardware, which is why a handler can be a plain C function. It looks up the handler's address in the vector table by interrupt number and jumps. The NVIC compares the request's priority with whatever is running: a more urgent request pre-empts a running handler, a less urgent one waits. With fast memory, entry takes about a dozen cycles. When the handler returns, the core pops its state and carries on. [[Timers and PWM]], [[ADC basics]] and [[DMA: direct memory access]] all signal this way, and reset itself is an entry in that table, where [[Reset and the boot chain]] begins.

**Where it breaks.** The dozen cycles only hold if memory is fast. Flash wait states at high clock rates stretch them, and code that masks interrupts for a critical section adds to the worst case. The handler's own length usually matters more than entry. Most chips implement only a handful of priority levels, and several pins can share one vector, so software has to sort out who fired; that is [[Ports and demultiplexing]] in miniature. And interrupts are how [[Power domains and sleep modes]] end, so an interrupt storm means the core never sleeps.

**Nearest thing you already know.** It is a doorbell instead of checking the door every minute. The analogy stops at the cost of answering: the core must save and restore its registers first, and two bells at once are settled by fixed priority, not by who rang first.

## Notes

Cortex-M figures from the ARM whitepaper; MSP430 figures from the TI guide. Tail-chaining and late-arrival optimisations are not covered at the black-box layer. On an SoC the GIC under the kernel plays the NVIC's role.

## Sources

- [Cortex-M for Beginners (ARM, 2016)](sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md)
- [MSP430x2xx Family User's Guide (TI SLAU144K)](sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md)
