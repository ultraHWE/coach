---
slug: mutex-priority-inversion-and-inheritance
name: "Mutexes, priority inversion and priority inheritance"
subjects: [embedded-firmware]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Queues, semaphores, notifications and the ISR-safe API]]"]
causes: []
neighbour: ["[[The watchdog as a software contract: kick only from a health-checking loop]]", "[[Determinism over throughput: worst-case execution time, deadlines and bounded resources]]", "[[Hierarchical state machines and the active object]]", "[[The ISR-to-main race: atomicity, critical sections and disabling interrupts]]"]
same_principle: []
analogy:
  - target: "[[A web-service mutex or database row lock]]"
    breaks_where: "on a server every thread eventually runs, so a lock holder always finishes and the waiter's delay is bounded by the critical section; under fixed-priority preemptive scheduling the holder may be a low-priority task that never gets the CPU while a medium-priority task runs, so the high-priority waiter is delayed by code that has nothing to do with the lock, and the kernel must boost the holder to break the chain"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the failure and why it needs a name: a high-priority task H blocks on a mutex held by a low-priority task L; that alone bounds H's delay by L's critical section, but a medium-priority task M that becomes ready now preempts L, so L cannot finish and release, and H waits for as long as M chooses to run, inverted below a task of lower priority that holds no resource; on Mars Pathfinder in 1997 the information-bus task waited on a mutex held by the meteorological task while the communications task ran, until 'a watchdog timer would go off, notice that the data bus task had not been executed for some time, conclude that something had gone drastically wrong, and initiate a total system reset', and the fix uploaded from Earth was to turn on the mutex's priority-inheritance flag."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/mars-pathfinder-priority-inversion.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the important task is stuck behind an unimportant one that holds the lock, and a third task of middling importance keeps the unimportant one from ever finishing, so the lock is never released'"
  - id: c2
    slot: mechanism
    text: "Explains what a mutex is and how inheritance breaks the chain: a mutex is a binary semaphore with an owner, taken and given by the same task, and the kernel 'will temporarily elevate the thread's priority if a higher priority thread begins waiting on the mutex', so L runs at H's priority, M can no longer preempt it, L finishes its section and releases, and L's priority is restored on the give; Zephyr propagates the boost along a chain of owners who are themselves blocked, recalculates from the remaining held mutexes on each release, and caps the boost by a configurable ceiling; FreeRTOS implements 'a basic priority inheritance mechanism' that keeps a task at its highest inherited priority until all held mutexes are released, regardless of order; the alternative, priority ceiling, raises the holder to the highest priority of any possible user the moment it takes the lock."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-kernel-sync-interrupts-workqueues-timers.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what inheritance does not fix and the related failures: FreeRTOS states that it 'does not fix priority inversion, but merely lessens its impact by ensuring that the inversion is always time bounded', that it 'complicates system timing analysis', and that 'it is not good practice to rely on it for correct system operation'; mutexes 'must not be used from interrupt service routines' because inheritance changes task priorities and an ISR has none; deadlock arises when two tasks take two mutexes in opposite order, so the rule is a fixed lock order and a timeout on every take, since 'failure to obtain the mutex within that time will be a symptom of a design error'; a task that takes its own mutex twice deadlocks with itself unless the mutex is recursive; and the design that avoids all of this is a gatekeeper task that alone owns the resource and serves requests from a queue, 'without the risk of priority inversion or deadlock'."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is the one object in [[Queues, semaphores, notifications and the ISR-safe API]] with an owner, and the reason it has no interrupt-safe variant is [[The ISR-to-main race: atomicity, critical sections and disabling interrupts]]; Pathfinder's symptom was detected by [[The watchdog as a software contract: kick only from a health-checking loop]], which is what a task watchdog is for; the bounded-but-unanalysable delay it leaves is the enemy of [[Determinism over throughput: worst-case execution time, deadlines and bounded resources]]; and the gatekeeper that avoids it is one task of [[Hierarchical state machines and the active object]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
  - id: m1
    text: "'priority inheritance makes mutexes safe, so a design can rely on it to meet deadlines'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
  - id: m2
    text: "'a binary semaphore and a mutex are interchangeable for protecting a shared resource'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A device resets every few hours and the reset cause is the watchdog. A trace shows a high-priority control task blocked on a mutex for most of the window before the reset, while a logging task of medium priority runs continuously. Reconstruct the sequence of events, say what the control task was waiting for, and name two fixes with their costs."
  - lens: what_if
    text: "If every task in a system shared one priority, could priority inversion still occur, and what would happen to the other properties the priorities were buying?"
  - lens: why_not
    text: "Why not protect every shared resource by briefly disabling interrupts, which cannot invert priorities, instead of using a mutex?"
---

# Mutexes, priority inversion and priority inheritance

**In one breath.** A mutex is a lock with an owner. With fixed priorities, a high-priority task can end up waiting on a medium-priority task that never touches the lock, unless the kernel lends the lock holder a priority boost.

**Why it exists.** A high-priority task H blocks on a mutex held by a low-priority task L. Fine so far: H waits at most for L's critical section. Then a medium-priority task M becomes ready and preempts L. Now L cannot finish and release, and H waits as long as M likes to run. That is priority inversion. On Mars Pathfinder the bus-management task waited on a mutex held by the weather task while the communications task ran. A watchdog saw the bus task had not run, decided something was badly wrong, and reset the whole system. Again and again.

**How it works.** With priority inheritance, the kernel temporarily raises L to H's priority the moment H starts waiting. M can no longer preempt L. L finishes its section, releases the mutex, and drops back to its own priority. Zephyr passes the boost along a chain of blocked owners and caps it at a ceiling; FreeRTOS keeps the boost until every held mutex is released. The alternative, priority ceiling, raises the holder to the top priority of any possible user as soon as it takes the lock. The Pathfinder fix, uploaded from Earth, was to switch inheritance on.

**Where it breaks.** Inheritance bounds the inversion; it does not remove it. It makes timing analysis harder, and FreeRTOS says not to rely on it for correctness. Mutexes cannot be used from interrupt handlers, because a handler has no task priority to boost. Two tasks taking two mutexes in opposite order deadlock, so fix a lock order and put a timeout on every take; a timeout firing means a design error. A task taking its own mutex twice deadlocks unless the mutex is recursive. The clean way out is a gatekeeper task that alone owns the resource and serves requests from a queue, like an object in [[Hierarchical state machines and the active object]].

**Nearest thing you already know.** It is a mutex in a web service, or a database row lock. The analogy stops at the scheduler: on a server every thread eventually runs, so the holder always finishes, while under fixed priorities the holder may never get the CPU, so the kernel has to boost it.

## Notes

The Pathfinder account (1997) is the primary report of the incident; inheritance mechanics are quoted from Zephyr and FreeRTOS; the limits, the deadlock rule and the gatekeeper pattern from the FreeRTOS kernel book. A binary semaphore has no owner and so no inheritance, which is why it is not a substitute for a mutex.

## Sources

- [What really happened on Mars Rover Pathfinder](sources/embedded-firmware/mars-pathfinder-priority-inversion.md)
- [FreeRTOS Kernel Book: resource management](sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md)
- [Zephyr: mutexes, priority inheritance](sources/embedded-firmware/zephyr-kernel-sync-interrupts-workqueues-timers.md)
