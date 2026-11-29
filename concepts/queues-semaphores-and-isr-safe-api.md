---
slug: queues-semaphores-and-isr-safe-api
name: "Queues, semaphores, notifications and the ISR-safe API"
subjects: [embedded-firmware]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]]", "[[The ISR-to-main race: atomicity, critical sections and disabling interrupts]]"]
causes: []
neighbour: ["[[Mutexes, priority inversion and priority inheritance]]", "[[Hierarchical state machines and the active object]]", "[[Interrupts and the NVIC]]", "[[Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven]]"]
same_principle: []
analogy:
  - target: "[[A message queue between services, such as a bounded channel or a job queue]]"
    breaks_where: "a service queue holds references to heap objects and the broker is a separate process; an RTOS queue copies fixed-size items by value into storage sized at creation, its blocking side is a scheduler state, and it has a second API for interrupt context because an interrupt can never block and must tell the scheduler whether it has just made a higher-priority task ready"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what the kernel objects are for: tasks that share data need protection, but tasks that pass data need none, so the kernel provides objects that move events and data between contexts with the waiting built in, a queue for data, a semaphore for counting events or signalling, a direct notification for the common one-to-one case, an event group for waiting on any or all of several flags; and because an interrupt cannot be put in the Blocked state ('if an API function is called from an ISR, then it is not being called from a task, so there is no calling task that can be placed into the Blocked state'), every object has a second, interrupt-safe entry point, the FromISR variants in FreeRTOS and the isr-ok functions in Zephyr."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'instead of sharing a variable, the interrupt drops a message in a mailbox and the task sleeps until something is in it; the interrupt uses a special non-blocking version of the call'"
  - id: c2
    slot: mechanism
    text: "Explains how the objects work and why they are shaped as they are: a FreeRTOS queue 'can hold a finite number of fixed size data items' and copies them 'byte for byte into the queue', which lets a stack variable be sent, decouples sender and receiver and crosses memory-protection boundaries; a reader blocks with a timeout until data arrives and 'the task that is unblocked is always the highest priority task that is waiting'; a semaphore is a count given by a task or ISR and taken by a task; a task notification is a 32-bit value and a pending bit in the task itself, 'significantly faster' and smaller than a queue because no object is created; and the deferred-interrupt pattern is an ISR that gives a semaphore or sends to a queue with the FromISR call, passes back a 'higher priority task woken' flag, and requests a context switch on exit so the handling task runs the instant the ISR returns."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-queues-timers-events-notifications.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the rules that bite and why they exist: an ISR that calls the kernel must have a priority at or below the kernel's configured ceiling, because the kernel protects its own data by masking only up to that priority, and an interrupt above it 'will result in ineffective critical sections, which in turn will result in intermittent failures', a trap made worse on Cortex-M where an unconfigured priority is the highest and lower numbers mean higher priority; a queue copies, so large payloads should be passed by pointer with the ownership rule made explicit; a full queue makes the sender block or drop, and an ISR cannot block, so it drops, which is a design decision not an accident; notifications cannot go from a task to an ISR nor to more than one task; and a centralised deferral through the timer daemon task trades 'less flexibility' and 'less determinism' for not needing a task per interrupt."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: these objects exist because of [[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]] and replace the hand-written flags of [[The ISR-to-main race: atomicity, critical sections and disabling interrupts]]; the priority ceiling they impose is a software rule over the hardware priorities of [[Interrupts and the NVIC]]; the exclusive-access object that is not here, because it has different rules, is [[Mutexes, priority inversion and priority inheritance]]; a driver's completion callback becomes a give or a send in [[Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven]]; and a queue feeding one task that handles each item to completion is exactly [[Hierarchical state machines and the active object]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-kernel-sync-interrupts-workqueues-timers.md
    source_confidence: solid
  - id: m1
    text: "'an interrupt handler can call any kernel function as long as it does not block for long'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
  - id: m2
    text: "'an RTOS queue stores pointers to the sender's data, so the sender must keep the buffer alive until it is read'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-queues-timers-events-notifications.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A system works on the bench, but in the field the kernel occasionally asserts in its queue code a few seconds after a particular sensor interrupt starts firing. The sensor's handler was added last and left at the default interrupt priority. Explain what is happening inside the kernel and why the bench never showed it."
  - lens: what_if
    text: "If a queue were changed from copying items to storing references, which of its listed advantages would disappear and what new rule would every sender have to follow?"
  - lens: why_not
    text: "Why not give the kernel one version of each function that detects whether it was called from an interrupt and behaves accordingly, instead of a separate interrupt-safe set?"
---

# Queues, semaphores, notifications and the ISR-safe API

**In one breath.** Don't share data between tasks; pass it. The kernel gives you queues, semaphores and notifications with the waiting built in, plus a separate set of calls for interrupt handlers, because a handler can never wait.

**Why it exists.** Tasks that share data have to protect it; tasks that pass data only need a carrier. So the kernel offers a queue for data, a semaphore for signalling, a direct notification for one-to-one, and an event group for waiting on several flags. A handler is not a task, so there is nothing to put to sleep if it blocks. Hence every object has a second, interrupt-safe entry point.

**How it works.** A queue holds a fixed number of fixed-size items and copies each one in byte for byte. That lets you send a stack variable and keeps sender and receiver independent. A reader blocks, with a timeout, until data arrives; the highest-priority waiter wakes first. A semaphore is a count that a task or handler gives and a task takes. A notification is a value stored in the task itself, much faster and smaller than a queue because no object is created. Together they make the deferred-interrupt pattern. The handler captures the event and gives a semaphore or sends to a queue with the interrupt-safe call. That call reports whether a higher-priority task just became ready, and if so the handler asks for a switch on exit. The task then runs the instant the handler returns.

**Where it breaks.** A handler that calls the kernel must sit at or below the kernel's priority ceiling, because the kernel only masks up to there. Above it, the kernel's critical sections fail intermittently. On Cortex-M an unconfigured interrupt sits at the highest priority, so this trap is easy to hit. A queue copies, so pass large payloads by pointer and agree who owns them. A full queue makes a task block or drop; a handler cannot block, so it drops, and that is a design decision. Notifications cannot go to a handler or to several tasks. Exclusive access is a different object: [[Mutexes, priority inversion and priority inheritance]].

**Nearest thing you already know.** It is a bounded channel or job queue between services. The analogy stops at values and context: the RTOS queue copies into fixed storage instead of holding heap references, its waiting is a scheduler state, and it has an interrupt API because one of its clients can never wait.

## Notes

Queue semantics, the interrupt-safe rationale, the task-woken mechanism and the priority-ceiling rule are quoted from the FreeRTOS kernel book; Zephyr's isr-ok functions and workqueue offload from Zephyr. Centralised deferral through the timer daemon task trades flexibility and determinism for not needing a task per interrupt.

## Sources

- [FreeRTOS Kernel Book: interrupt management, FromISR](sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md)
- [FreeRTOS Kernel Book: queues, event groups, task notifications](sources/embedded-firmware/freertos-kernel-book-queues-timers-events-notifications.md)
- [FreeRTOS Kernel Book: troubleshooting, interrupt priorities](sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md)
- [Zephyr: semaphores, workqueues, interrupts](sources/embedded-firmware/zephyr-kernel-sync-interrupts-workqueues-timers.md)
