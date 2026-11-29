---
slug: superloop-versus-rtos
name: "Superloop or RTOS: when the kernel pays for itself"
subjects: [embedded-firmware]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The superloop: polling and cooperative scheduling]]", "[[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]]"]
causes: []
neighbour: ["[[Choosing between an MCU, an MPU or SoM, and an accelerator]]", "[[Hierarchical state machines and the active object]]", "[[Mutexes, priority inversion and priority inheritance]]", "[[Low power in software: scheduler-driven sleep, wake sources and the duty-cycle arithmetic]]"]
same_principle: []
analogy:
  - target: "[[Choosing between a single-process service and a worker pool with a scheduler]]"
    breaks_where: "on a server the pool costs process memory you can buy more of and the scheduler is already there; on a microcontroller the kernel costs kilobytes of a fixed RAM budget, a stack per task that you must size, and a new class of bugs (priority inversion, deadlock, ISR-safety), so the question is not scale but whether the deadlines genuinely differ"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the decision and the one question that decides it: a superloop serves every job at the period of the whole loop, so it is enough exactly when every job's deadline is longer than the loop's worst pass, and an RTOS pays for itself when that stops being true, that is when some work must preempt other work mid-execution to meet its deadline, or when so many jobs must wait on so many events that chopping each into non-blocking steps is costing more defects than a kernel would; the kernel's benefit is stated plainly by its authors, blocking in place of polling, since a task 'spends most of its time in the Blocked state' and is 'automatically moved back to the Ready state when the event occurs', so the code reads as sequential logic again."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'use one loop until two things really need different response times, or until the loop has become a tangle of flags; then a kernel lets each job wait in its own thread'"
  - id: c2
    slot: mechanism
    text: "Explains what each buys and costs in concrete terms: the loop costs nothing, is fully deterministic because there is one path, and needs no synchronisation beyond ISR flags, but every job must be written as non-blocking steps and the slowest step bounds everyone's latency; the kernel costs code (a few kilobytes), RAM for a stack per task plus control blocks and the idle task, a periodic tick interrupt unless tickless, and context-switch time at every reschedule point, and in exchange gives preemption by priority, blocking waits with timeouts, and the ability to isolate a slow job at low priority so that it delays nothing above it; Zephyr's middle ground is instructive, cooperative threads with negative priorities that run until they block, 'for device drivers and other performance-critical work', beside preemptible ones."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-kernel-threads-and-scheduling.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the hidden costs that tip the decision back: the kernel brings new failure modes that the loop could not have, priority inversion, deadlock, an interrupt at the wrong priority calling the kernel, a task stack sized wrong, and FreeRTOS's own troubleshooting chapter lists interrupt priorities and stack overflow as its top two support causes; a kernel is not a licence to block everywhere, because a task that busy-waits still starves everything below it; and the event-driven alternative, active objects with run-to-completion handlers on a cooperative or preemptive scheduler, gets most of the benefit of threads while keeping most of the loop's simplicity, so the choice is not binary and a system often uses a kernel for isolation and timing while structuring each task as a state machine."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it weighs [[The superloop: polling and cooperative scheduling]] against [[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]]; the kernel's new failure modes are [[Mutexes, priority inversion and priority inheritance]] and the ISR-priority rule; the third option is [[Hierarchical state machines and the active object]]; a kernel's idle task is also where [[Low power in software: scheduler-driven sleep, wake sources and the duty-cycle arithmetic]] hooks in; and the choice sits one level below the platform choice in [[Choosing between an MCU, an MPU or SoM, and an accelerator]], where the answer 'you need Linux' makes this question moot."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/samek-state-machines-and-active-objects.md
    source_confidence: solid
  - id: m1
    text: "'an RTOS makes firmware real-time; a superloop cannot meet deadlines'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md
    source_confidence: solid
  - id: m2
    text: "'once an RTOS is in, tasks can block whenever convenient without affecting the others'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/zephyr-kernel-threads-and-scheduling.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A team is adding Bluetooth to a working single-loop sensor node. The radio stack must answer within a few milliseconds and the existing loop takes up to 30 ms per pass during a measurement. Lay out the choices they have, what each costs in RAM and in new risks, and which you would take first."
  - lens: what_if
    text: "If RAM on the chosen part were doubled at no cost, which arguments in the superloop-versus-kernel decision would change and which would not?"
  - lens: why_not
    text: "Why not keep a superloop and simply move every time-critical job into its own interrupt handler, avoiding a kernel altogether?"
---

# Superloop or RTOS: when the kernel pays for itself

**In one breath.** Stay with a loop while every deadline is longer than the loop's slowest pass. Bring in a kernel when some job has to cut in front of another to make its deadline.

**Why it exists.** A superloop serves every job once per pass, so it is enough exactly while every deadline is longer than the worst pass. It stops being enough when some work must preempt other work, or when chopping every job into non-blocking steps causes more bugs than a scheduler would. A kernel's gift is blocking instead of polling: a task sleeps until its event arrives, and the code reads as straight-line logic again.

**How it works.** The loop costs nothing, has one path, and needs no synchronisation beyond interrupt flags. But every job must be written as non-blocking steps, and the slowest step sets everyone's latency. A kernel costs a few kilobytes of code, RAM for a stack per task plus control blocks and an idle task, a tick interrupt unless it runs tickless, and a context switch at every reschedule. In return you get preemption by priority, blocking waits with timeouts, and the ability to park a slow job at low priority where it delays nothing above it. Zephyr shows a middle ground: cooperative threads that run until they block, for drivers and performance-critical work, next to preemptible ones.

**Where it breaks.** The kernel brings bugs the loop could not have: priority inversion and deadlock, see [[Mutexes, priority inversion and priority inheritance]], an interrupt at the wrong priority calling the kernel, a task stack sized wrong. Interrupt priorities and stack overflow are FreeRTOS's top two support issues. A kernel is not a licence to block anywhere; a task that busy-waits still starves everything below it. And the choice is not binary: [[Hierarchical state machines and the active object]] keeps most of the loop's simplicity with most of the benefit of threads.

**Nearest thing you already know.** It is choosing a single-process service over a worker pool. The analogy stops at cost: on a server the pool spends memory you can buy and the scheduler is already there, while on a microcontroller the kernel spends a fixed budget and adds new bugs, so the question is not scale but whether deadlines really differ.

## Notes

Each side's mechanics and costs are solid (FreeRTOS and Zephyr documentation, Samek on active objects); the decision rule itself is the researcher's synthesis, since no source states it in one place. The choice sits one level below the platform choice: if the answer there is "you need Linux", this question disappears.

## Sources

- [FreeRTOS Kernel Book: task management](sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md)
- [Zephyr: threads, cooperative and preemptive](sources/embedded-firmware/zephyr-kernel-threads-and-scheduling.md)
- [FreeRTOS Kernel Book: troubleshooting](sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md)
- [Samek: active objects](sources/embedded-firmware/samek-state-machines-and-active-objects.md)
