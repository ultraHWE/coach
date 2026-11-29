---
slug: superloop
name: "The superloop: polling and cooperative scheduling"
subjects: [embedded-firmware]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Firmware: a program with no operating system underneath]]"]
causes: []
neighbour: ["[[The state machine as the structure of event-driven firmware]]", "[[The interrupt service routine as a callback that preempts you mid-statement]]", "[[Superloop or RTOS: when the kernel pays for itself]]", "[[Head-of-line blocking]]", "[[The watchdog as a software contract: kick only from a health-checking loop]]"]
same_principle: []
analogy:
  - target: "[[A single-threaded event loop such as a browser's or Node's]]"
    breaks_where: "the event loop has a queue that the runtime fills and a notion of a callback finishing; the superloop has no queue, so it discovers events only by polling in each pass, and a job that blocks does not stall a queue, it stalls the polling itself, so even detecting the next event stops"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what the superloop is and why it is the natural first structure: a program with no scheduler needs some way to attend to several things, so it runs an infinite loop that checks each input or flag in turn and does a small piece of work for whichever needs it, with interrupts optionally setting the flags; it costs nothing in RAM or code beyond the loop itself, every pass is fully visible in one function, and it is the structure most vendor examples and small devices use, which is why Zephyr documents that a single thread calling k_cpu_idle in a loop is a legitimate design."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-kernel-threads-and-scheduling.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'while (1) { check the button; check the serial port; update the display; } and that is the whole scheduler'"
  - id: c2
    slot: mechanism
    text: "Explains how it schedules and what that implies: each job runs to completion and returns, so the loop is cooperative scheduling with the loop period as the only timing guarantee; the response time to any event is bounded by the sum of the longest step of every job in the loop, because the event is only noticed on the next pass; work that must happen on time is split into an interrupt handler that captures the event and sets a flag, and a loop body that processes it when its turn comes; and a job that must wait (for a bus transfer, a timeout, a sensor) must be written as a state machine that returns and checks again next pass rather than as a blocking wait."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where it breaks and why adding features makes it worse: one slow job (a flash erase of tens of milliseconds, a blocking bus transaction, a long computation) delays every other job's turn, so the whole system's latency is set by its worst member and there is no priority to say that the motor control matters more than the display; this is the same phenomenon as head-of-line blocking in a queue, with the loop as the single queue; the fix inside the pattern is to chop every job into short non-blocking steps, which rots into flags and nested if/else as the number of jobs grows; and the moment two jobs have genuinely different deadlines that a single loop period cannot serve, the pattern has reached its limit and the alternatives are more interrupt-driven work or a preemptive kernel."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-kernel-threads-and-scheduling.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is the simplest program structure for [[Firmware: a program with no operating system underneath]]; it depends on [[The interrupt service routine as a callback that preempts you mid-statement]] to capture events it would otherwise poll too late; its jobs are kept non-blocking by [[The state machine as the structure of event-driven firmware]]; its one-slow-job failure is the embedded form of [[Head-of-line blocking]]; its replacement is weighed in [[Superloop or RTOS: when the kernel pays for itself]]; and because the loop is the only thing that proves the whole program is alive, it is the right place for the kick in [[The watchdog as a software contract: kick only from a health-checking loop]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/ganssle-watchdogs.md
    source_confidence: solid
  - id: m1
    text: "'a superloop with interrupts is real-time because the interrupts handle the urgent work'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
  - id: m2
    text: "'a delay loop inside one job of a superloop only slows that job down'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/zephyr-kernel-threads-and-scheduling.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A thermostat built as a single loop reads a sensor, drives a display and talks to a radio. After the radio code gained a retry that waits up to 200 ms, users report that button presses are sometimes missed. Explain what happened to the loop's timing and name two restructurings, one that stays within the pattern and one that leaves it."
  - lens: what_if
    text: "If every job in a superloop were guaranteed to return within 1 ms, what could you now promise about the system's response to any event, and what still could not be promised?"
  - lens: why_not
    text: "Why not start every firmware project with an RTOS, given that the superloop will have to be replaced once the product grows?"
---

# The superloop: polling and cooperative scheduling

**In one breath.** One endless loop in main that checks each thing in turn and does a little work for whichever needs it. No scheduler, no kernel, and on small devices often all you need.

**Why it exists.** With no scheduler underneath, you still have to look after several things at once. The simplest answer is a loop that checks each input or flag and does a short piece of work where needed. Interrupt handlers can capture events and set flags for the loop to find. It costs nothing beyond the loop, every pass is visible in one function, and it is what most vendor examples and small devices use. Even Zephyr treats a single thread idling in a loop as a legitimate design.

**How it works.** Each job runs to completion and returns, so the loop is cooperative scheduling. The only timing guarantee is the loop period. An event is noticed on the next pass, so worst-case response time is the sum of every job's longest step. Urgent work is split in two: [[The interrupt service routine as a callback that preempts you mid-statement]] captures the event and sets a flag, and the loop body handles it when its turn comes. A job that has to wait for a bus transfer, a timeout or a sensor is written as [[The state machine as the structure of event-driven firmware]], which returns and checks again next pass, instead of a blocking wait.

**Where it breaks.** One slow job, a flash erase of tens of milliseconds, a blocking bus transaction, a long calculation, delays everyone else's turn. The system's latency is set by its worst member, and there is no priority to say the motor matters more than the display. A delay loop in one job slows every job. It is [[Head-of-line blocking]], with the loop as the single queue. The fix inside the pattern is chopping every job into short non-blocking steps, which rots into flags and nested ifs as jobs pile up. Interrupts alone do not make it real-time. Once two jobs have deadlines one loop period cannot serve, you have outgrown it; see [[Superloop or RTOS: when the kernel pays for itself]].

**Nearest thing you already know.** It is a single-threaded event loop like Node's. The analogy stops at the queue: Node's runtime fills one, so a blocked callback stalls handling but events still arrive, while the superloop only finds events by polling, so a blocked job stops even the detecting.

## Notes

Solid for the cooperative semantics (Zephyr's cooperative threads and CPU idling loop, FreeRTOS's event-processing discussion) and the watchdog placement (Ganssle): the loop is the only thing that proves the whole program is alive, so it is where the kick belongs. The superloop is a practice rather than a documented API, so the description is the researcher's synthesis of those sources.

## Sources

- [Zephyr: scheduling, cooperative time slicing, CPU idling](sources/embedded-firmware/zephyr-kernel-threads-and-scheduling.md)
- [FreeRTOS Kernel Book: interrupt management, events](sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md)
- [Ganssle: great watchdog timers](sources/embedded-firmware/ganssle-watchdogs.md)
