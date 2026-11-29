---
slug: preempt-rt-and-latency
name: "PREEMPT_RT: bounded latency on Linux, measured with cyclictest, and when the hard loop stays on an MCU"
subjects: [embedded-linux]
kind: trade_off
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Configuring the kernel: Kconfig, defconfig, built-in against loadable modules]]", "[[User space and kernel space: the MMU boundary and system calls]]", "[[Real-time means bounded, not fast: deadlines, jitter, the end-to-end latency budget and keeping best-effort work off the real-time path]]", "[[Determinism over throughput: worst-case execution time, deadlines and bounded resources]]"]
causes: []
neighbour: ["[[Mutexes, priority inversion and priority inheritance]]", "[[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]]", "[[Embedded Linux against an RTOS: when you need an MMU, a filesystem and a network stack]]", "[[Debugging on target: serial console, kernel log, gdbserver, ftrace and perf]]"]
same_principle: []
analogy:
  - target: "[[Tuning a web service for p99.99 latency instead of throughput, and load-testing the tail]]"
    breaks_where: "a web service can retry or shed a slow request and its SLO tolerates rare outliers, while a control loop that misses one deadline may already have failed; a load test only shows the worst case that happened during the run, never the worst case that can happen; and latency here also comes from below the software, from firmware interrupts, caches and power states that no kernel setting controls"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: real-time means a bound on reaction time, not speed ('We therefore want bounds on the Worst Case Reaction Time'), and a stock kernel cannot give one because kernel code is not fully preemptible; when an interrupt wakes a high-priority task while another task is inside the kernel, 'this system call has to finish before another task can be scheduled', so 'the time before which the scheduler will be called to schedule another task is unbounded'; on top of that, interrupt handlers and spinlock sections run with preemption off, so a burst of unimportant interrupts or a long locked section delays the critical task no matter what its priority is."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-preempt-rt-slides.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'normal Linux can keep your urgent task waiting while it finishes something else inside the kernel, for an amount of time nobody can promise; the real-time option makes almost everything in the kernel interruptible'"
  - id: c2
    slot: mechanism
    text: "Explains how PREEMPT_RT bounds the wait: it makes almost all kernel code preemptible by changing locking and interrupts; 'PREEMPT_RT replaces spinning locks with sleeping spin locks that do not disable preemption', 'On PREEMPT_RT, spinlock_t is implemented using rtmutex.', and rtmutex gives priority inheritance, so a low-priority lock holder is boosted instead of blocking a high-priority waiter indefinitely; 'PREEMPT_RT enforces threaded interrupt handlers', leaving only a tiny hard handler that wakes a kernel thread, and 'By default, the threaded handler executes with the SCHED_FIFO scheduling policy and a priority of 50', so a user task at a higher real-time priority outranks the interrupt work; the net effect is that it 'reduces the latency between a high-priority task becoming runnable and its actual execution on the CPU'; the application still has to use a real-time policy (SCHED_FIFO or SCHED_RR), lock its memory and avoid page faults on the hot path."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-real-time-theory.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains how latency is measured rather than assumed: cyclictest 'Schedules timer events and compares the expected and actual wakeup time' and 'Measures the kernel-induced latencies, but also hardware-induced latencies'; it runs at a real-time priority with memory locked, it is 'Best used in conjunction with various stressing workloads' such as hackbench or stress-ng and 'Should be run for long amounts of time', because the number that matters is the maximum under the worst load the product will see, not the average; the tracers (wakeup, osnoise and timerlat through rtla) then attribute a spike to an interrupt, a lock or the hardware; and real-time scheduling classes alone are 'necessary but not sufficient to get real-time behavior'."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-preempt-rt-slides.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains why a good measurement is not a guarantee and where the floor comes from: shared caches mean 'One task can dominate the available caches, forcing another task to wait'; a bus access can stall the core ('In the worst case, a read operation stalls the CPU until the device responds.'); power saving on links and cores adds wake-up delay; and firmware 'in some cases it can even preempt or intercept the kernel', for example when 'the firmware periodically pauses the kernel'; none of this is visible to the scheduler, measurement only shows what happened during the run, and debug options, tracers and frequency governors in the product image raise the worst case further; so PREEMPT_RT gives bounds in the tens of microseconds that are measured, not proven, and a loop whose miss is a safety failure or whose period is in the microseconds stays on dedicated hardware."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-real-time-hardware.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects to the graph: it is [[Real-time means bounded, not fast: deadlines, jitter, the end-to-end latency budget and keeping best-effort work off the real-time path]] applied to the Linux kernel, and [[Determinism over throughput: worst-case execution time, deadlines and bounded resources]] explains why the maximum matters and why a measured maximum is not a worst-case execution time; the priority inheritance it builds into rtmutex is [[Mutexes, priority inversion and priority inheritance]] inside the kernel; it is one Kconfig choice in [[Configuring the kernel: Kconfig, defconfig, built-in against loadable modules]], and the preemption it adds is inside the system calls of [[User space and kernel space: the MMU boundary and system calls]]; its latency tracers belong to [[Debugging on target: serial console, kernel log, gdbserver, ftrace and perf]]; and when it is not enough the hard loop stays on the RTOS side of [[Embedded Linux against an RTOS: when you need an MMU, a filesystem and a network stack]], often a Cortex-M core in the same SoC, since 'Modern SoCs typically have heterogeneous remote processor devices in asymmetric multiprocessing (AMP) configurations' that Linux loads and talks to through remoteproc and rpmsg."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-remoteproc.md
    source_confidence: solid
  - id: m1
    text: "'turning on PREEMPT_RT makes the system faster'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/bootlin-preempt-rt-slides.md
    source_confidence: solid
  - id: m2
    text: "'a low maximum from one cyclictest run proves the deadline will always be met'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/bootlin-preempt-rt-slides.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A motor-supervision thread on an embedded Linux board runs at SCHED_FIFO priority 80 with a 1 ms period. On the stock kernel it occasionally wakes 3 ms late, always while the board is writing logs to an SD card. Explain the mechanism that delays it."
  - lens: what_if
    text: "If cyclictest reports a 40 µs maximum latency on an idle board, what would you change about the test before trusting that number against a 200 µs deadline?"
  - lens: why_not
    text: "Why not run the 20 kHz current loop of a motor drive as a PREEMPT_RT thread on the application cores, now that real-time support is in the mainline kernel?"
---

# PREEMPT_RT: bounded latency on Linux, measured with cyclictest, and when the hard loop stays on an MCU

**In one breath.** PREEMPT_RT makes almost all of the Linux kernel interruptible, so a high-priority task waits a bounded time instead of an unknown one. You prove the bound to yourself with cyclictest under load, and if the loop is too fast or too critical, it stays on a microcontroller.

**Why it exists.** On a stock kernel, if your urgent task wakes while another task is inside a system call, the scheduler waits for that call to finish. Interrupt handlers and spinlock sections also run with preemption off. How long that takes is unbounded. Real-time is about the worst case, not the average.

**How it works.** PREEMPT_RT turns most spinlocks into sleeping locks with priority inheritance, so a low-priority lock holder gets boosted instead of blocking you. It moves interrupt handlers into kernel threads, by default at real-time priority 50, so a task at 80 outranks them. Your task then runs SCHED_FIFO, locks its memory and avoids page faults. cyclictest wakes on a timer, compares the planned and actual wake-up, and keeps the maximum. You run it for hours under stress-ng or hackbench.

```mermaid
flowchart LR
  E[device event] -->|IRQ| H[tiny hard handler]
  H -->|wakes| T[IRQ thread, FIFO 50]
  W[timer expiry] -->|wakes| R[your task, FIFO 80]
  R -->|outranks| T
  R -->|blocks on| L[rtmutex lock]
  L -->|boosts holder to 80| O[low-priority holder]
  O -->|releases lock| R
```

**Where it breaks.** It is not faster; throughput drops. A measurement shows what happened during the test, not what can happen. Caches, bus stalls, power states and firmware that pauses the kernel all add latency the scheduler cannot see. Debug options and tracers in the product image make the tail worse. Expect bounds in tens of microseconds, measured rather than proven. A 20 kHz control loop, or one whose miss is a safety failure, belongs on a Cortex-M core or a separate MCU.

**Nearest thing you already know.** It is like tuning a service for p99.99 latency instead of throughput, then load-testing the tail. The analogy stops at the edges: a web request can be retried, a missed control deadline cannot; a load test never proves the worst case; and here some latency comes from hardware and firmware no setting reaches.

## Notes

PREEMPT_RT is a Kconfig option in mainline since 6.12 for x86_64, arm64 and RISC-V (Bootlin; heise also lists 32-bit x86); other architectures, including 32-bit ARM, still need the out-of-tree patch. Bootlin's "Why not to use PREEMPT_RT?" slide is the basis for the throughput point. The "tens of microseconds" order of magnitude is not stated by any cached primary source, hence `thin` on c4; measure on your own board.

## Sources

- [Bootlin, Understanding Linux real-time with PREEMPT_RT](sources/embedded-linux/bootlin-preempt-rt-slides.md)
- [Linux kernel documentation: real-time theory of operation](sources/embedded-linux/kernel-real-time-theory.md)
- [Linux kernel documentation: how realtime kernels differ](sources/embedded-linux/kernel-real-time-differences.md)
- [Linux kernel documentation: considering hardware](sources/embedded-linux/kernel-real-time-hardware.md)
- [Linux kernel documentation: real-time kernel configuration](sources/embedded-linux/kernel-real-time-kernel-configuration.md)
- [cyclictest(8)](sources/embedded-linux/man-cyclictest.md)
- [heise: real-time capable Linux 6.12 released](sources/embedded-linux/heise-linux-6-12-realtime.md)
- [Linux kernel documentation: remote processor framework](sources/embedded-linux/kernel-remoteproc.md)
