---
slug: rtos-tasks-and-priority-scheduling
name: "RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling"
subjects: [embedded-firmware]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The superloop: polling and cooperative scheduling]]", "[[The interrupt service routine as a callback that preempts you mid-statement]]", "[[Stack sizing and stack overflow as silent corruption]]"]
causes: []
neighbour: ["[[The tick, time bases and software timers]]", "[[Queues, semaphores, notifications and the ISR-safe API]]", "[[Mutexes, priority inversion and priority inheritance]]", "[[Superloop or RTOS: when the kernel pays for itself]]", "[[No heap, or a bounded one: static allocation against fragmentation]]"]
same_principle: []
analogy:
  - target: "[[A thread in a server process scheduled by the operating system]]"
    breaks_where: "the OS scheduler aims at fairness and throughput, grows the stack on demand and will eventually run every runnable thread; an RTOS scheduler always runs the highest-priority ready task and nothing else, never ages priorities, and a low-priority task can be starved forever by design, with a stack whose size was chosen at creation and is never grown"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what an RTOS adds and why a superloop cannot provide it: when jobs have genuinely different deadlines, one needs to say that the motor loop must run within a millisecond even while the display code is in the middle of something, and that requires the ability to suspend one job mid-execution and resume another, which is what a preemptive scheduler gives; the kernel's whole promise is stated by FreeRTOS in one sentence, 'the FreeRTOS scheduler always ensures the highest priority task that can run is the task selected to enter the Running state', and by Zephyr as 'the kernel's scheduler selects the highest priority ready thread to be the current thread'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'threads, but each has a fixed stack you sized and a priority number, and the kernel always runs the most important one that is ready, with no fairness at all'"
  - id: c2
    slot: mechanism
    text: "Explains what a task is and how a switch happens: a task is a C function that never returns, created with its own fixed-size stack and a priority, and sits in one of a few states, Running, Ready, Blocked (waiting for a time or an event) or Suspended; the scheduler runs at reschedule points, when the running task blocks, when an interrupt or another task makes a higher-priority task ready, at a yield, and at the periodic tick; on Cortex-M the switch is itself an exception, PendSV at the lowest priority, which saves the remaining registers of the current task on its stack, moves the process stack pointer to the next task's stack and returns into it, so the hardware's exception frame does half the work (Interrupt: 'the PendSV and SysTick interrupts integrated into every Cortex-M device were explicitly designed to make task management simple'); equal priorities are shared round-robin by time slice, and the idle task at priority zero exists so there is always something to run."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-cortex-m-exceptions-and-context-switching.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the costs and the rules that follow: every task costs a stack sized by guesswork plus a control block, so RAM, not CPU, usually limits the task count; a context switch costs the register save and restore plus the scheduler's decision, which is why FreeRTOS advises keeping the number of priorities small ('more values require more RAM and will result in a longer worst-case execution time'); 'the FreeRTOS scheduler is the only entity that can switch a task in and out of the Running state', so a task that never blocks starves everything below it, since the kernel 'does not make heuristic decisions to re-prioritize threads' and Zephyr explicitly does 'not protect against denial of service attacks through thread CPU starvation'; and the kernel runs in the same address space with the same privileges as the tasks, so a task's bug is still the whole system's bug unless an MPU is used."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-kernel-threads-and-scheduling.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is the step beyond [[The superloop: polling and cooperative scheduling]] weighed in [[Superloop or RTOS: when the kernel pays for itself]]; the switch is an exception from [[The interrupt service routine as a callback that preempts you mid-statement]] and each task carries its own [[Stack sizing and stack overflow as silent corruption]] budget drawn from [[No heap, or a bounded one: static allocation against fragmentation]]; the time it keeps is [[The tick, time bases and software timers]]; tasks talk through [[Queues, semaphores, notifications and the ISR-safe API]] and share through [[Mutexes, priority inversion and priority inheritance]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md
    source_confidence: solid
  - id: m1
    text: "'an RTOS shares the CPU fairly among tasks, so a low-priority task will always get some time'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/zephyr-kernel-threads-and-scheduling.md
    source_confidence: solid
  - id: m2
    text: "'a task's stack grows automatically when it needs more, like a thread's stack on Linux'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A logging task at priority 1 and a sensor task at priority 3 share a device with a communications task at priority 2 that polls a radio in a tight loop without ever blocking. The sensor readings are fine but the log never appears. Explain what the scheduler is doing and what has to change in the communications task."
  - lens: what_if
    text: "If an RTOS were changed to age priorities so that a starved task eventually ran, what would a control loop designer gain and what guarantee would they lose?"
  - lens: why_not
    text: "Why not implement the context switch as an ordinary function call that swaps stack pointers, instead of routing it through an exception?"
---

# RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling

**In one breath.** An RTOS lets you stop one job mid-statement and run a more important one. Its whole promise: the highest-priority task that is ready is always the one running.

**Why it exists.** In [[The superloop: polling and cooperative scheduling]], every job waits its turn. That stops working when jobs have truly different deadlines. You need to say the motor loop must run within a millisecond, even while the display code is halfway through something. That means suspending one job in the middle and resuming another, which is what a preemptive scheduler does.

**How it works.** A task is a C function that never returns, created with its own fixed-size stack and a priority. At any moment it is running, ready, blocked waiting for a time or an event, or suspended. The scheduler steps in when the running task blocks, when an interrupt or another task readies something more important, at a yield, and at the periodic tick. On Cortex-M the switch is itself an exception at the lowest priority. It saves the rest of the current task's registers on that task's stack, points the stack pointer at the next task's stack, and returns into it. The hardware's own exception frame does half the work. Tasks of equal priority share time in turns, and an idle task at priority zero means there is always something to run.

**Where it breaks.** There is no fairness. A task that never blocks starves everything below it, forever, and the kernel will not reshuffle priorities to help. Every task costs a stack sized by guesswork, see [[Stack sizing and stack overflow as silent corruption]], so RAM, not CPU, usually limits how many tasks you can have. Each switch costs a register save, a restore and a decision, which is one reason to keep the number of priority levels small. And the kernel runs in the same address space with the same privileges as your tasks, so one task's bug is the whole system's bug unless an MPU steps in.

**Nearest thing you already know.** It is a thread scheduled by the operating system. The analogy stops at fairness and growth: the OS aims for throughput, grows stacks on demand and eventually runs every runnable thread, while the RTOS runs only the most important ready task, forever if it never yields, on a stack fixed at creation.

## Notes

Task states, priorities, the idle task, time slicing and the scheduling guarantee are quoted from the FreeRTOS kernel book; reschedule points, no re-prioritisation and starvation from Zephyr; the PendSV switch mechanism from the Interrupt context-switching post.

## Sources

- [FreeRTOS Kernel Book: task management](sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md)
- [Zephyr: threads and scheduling](sources/embedded-firmware/zephyr-kernel-threads-and-scheduling.md)
- [Interrupt: Cortex-M RTOS context switching](sources/embedded-firmware/interrupt-cortex-m-exceptions-and-context-switching.md)
