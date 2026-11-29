---
slug: hierarchical-state-machines-and-active-objects
name: "Hierarchical state machines and the active object"
subjects: [embedded-firmware]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The state machine as the structure of event-driven firmware]]", "[[Queues, semaphores, notifications and the ISR-safe API]]"]
causes: []
neighbour: ["[[Determinism over throughput: worst-case execution time, deadlines and bounded resources]]", "[[Mutexes, priority inversion and priority inheritance]]", "[[Superloop or RTOS: when the kernel pays for itself]]", "[[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]]"]
same_principle: []
analogy:
  - target: "[[An actor in Erlang or Akka: private state, a mailbox, one message at a time]]"
    breaks_where: "an actor runtime allocates mailboxes and actors dynamically and may run them across cores; a firmware active object has a statically sized queue, a fixed stack and priority, and its run-to-completion step is the unit the timing analysis has to bound, so a long handler is a deadline problem rather than a throughput one"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the two problems and why one pattern answers both: a flat state machine repeats itself, because every state must spell out the events it handles in common with the others, and a system of several machines on an RTOS reintroduces shared data and blocking, which Samek calls 'the root cause of the whole slew of problems' since a blocked thread 'is not doing any other work and is not responsive to other events'; hierarchical states remove the repetition by letting a substate 'define only the differences in behavior from the superstates', and the active object removes the sharing by giving each state machine its own thread and its own event queue so that it 'can be only accessed from the active object's own thread'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/samek-state-machines-and-active-objects.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'nested states so the common cases are written once, and each machine gets its own mailbox and thread so nothing is shared and nothing blocks'"
  - id: c2
    slot: mechanism
    text: "Explains how each works: in a hierarchical machine 'if a system is in the nested state s11 (the substate), it also (implicitly) is in the surrounding state s1 (the superstate)', an event not handled by the substate 'is automatically handled at the higher level context of the superstate' rather than discarded, and entry and exit actions run outermost-first on entry and in reverse on exit 'very much as constructors and destructors do for classes', giving guaranteed initialisation and cleanup on every transition; an active object is a state machine plus a queue plus a thread, 'event-driven, strictly encapsulated software objects running in their own threads of control that communicate with one another asynchronously by exchanging events', where a producer 'merely posts an event to the event queue of the recipient active object but does not wait', and the recipient processes events run-to-completion in its own context, so the thread's whole body is 'wait for event, dispatch, repeat'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/samek-state-machines-and-active-objects.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what it demands and where it strains: 'state machines require an infrastructure (framework) that at a minimum provides a run-to-completion execution context for each state machine, queuing of events, and event-based timing services', so without a framework (QP, or a queue-plus-task built by hand on FreeRTOS or Zephyr) the discipline is only a convention; the shared-nothing rule means a resource used by several objects needs a broker object and an extra hop of latency, which is the gatekeeper task in FreeRTOS's terms; the queue must be sized for the burst, since an ISR posting to a full queue cannot wait; and under a preemptive kernel a run-to-completion step can still be preempted, so the responsiveness of each object is bounded by its longest step and the priority of the objects above it, which is exactly the quantity the timing analysis must bound."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/samek-state-machines-and-active-objects.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it extends [[The state machine as the structure of event-driven firmware]] with nesting and a mailbox built from [[Queues, semaphores, notifications and the ISR-safe API]]; each object is a task of [[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]] (or a cooperative slot in a superloop), which is why it is the third option in [[Superloop or RTOS: when the kernel pays for itself]]; its shared-nothing rule is the structural answer to [[Mutexes, priority inversion and priority inheritance]]; and its run-to-completion step is the unit of [[Determinism over throughput: worst-case execution time, deadlines and bounded resources]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
  - id: m1
    text: "'an active object is just a thread; the point of threads is to block where it is convenient'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/samek-state-machines-and-active-objects.md
    source_confidence: solid
  - id: m2
    text: "'in a hierarchical state machine an event the substate does not list is dropped, as in a flat machine'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/samek-state-machines-and-active-objects.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two tasks in a device both drive the same display through a mutex, and a third task reports occasional stalls of the first while the second draws a large bitmap. Describe how you would restructure the three into active objects, what becomes of the mutex, and what new latency appears in exchange."
  - lens: what_if
    text: "If an active object's handler for one event called a blocking read on a sensor that takes 50 ms, what happens to the other events in its queue, to objects of lower priority, and to the run-to-completion guarantee?"
  - lens: why_not
    text: "Why not protect shared state between state machines with a mutex, which is what the kernel provides, instead of routing everything through queues?"
---

# Hierarchical state machines and the active object

**In one breath.** Nest your states so common behaviour is written once, and give each state machine its own queue and thread so nobody shares data. That second part is the active object.

**Why it exists.** A flat state machine repeats itself: every state has to spell out the events it handles the same way as its neighbours. And once you run several machines on an RTOS, shared data and blocking come back. A blocked thread is doing nothing else and answers no other event, which is the root of a whole family of bugs.

**How it works.** In a hierarchical machine, a substate is also inside its superstate. If the substate does not handle an event, the superstate gets it, instead of it being dropped. Entry actions run outermost first and exit actions run in reverse, like constructors and destructors, so set-up and clean-up happen on every transition. An active object is a state machine plus an event queue plus a thread. Its data is touched only from its own thread. Producers post an event and never wait. The object takes one event at a time and runs it to completion; its thread body is just "wait for event, dispatch, repeat". The mailbox is built from [[Queues, semaphores, notifications and the ISR-safe API]].

**Where it breaks.** Without a framework, or a queue-plus-task built by hand, the discipline is only a convention. Shared-nothing means a resource used by several objects needs a broker object, which costs an extra hop; FreeRTOS calls it a gatekeeper task. The queue must be sized for the worst burst, because an interrupt posting to a full queue cannot wait. And under a preemptive kernel a run-to-completion step can still be preempted. Each object's responsiveness is bounded by its longest step plus the priorities above it, which is exactly what [[Determinism over throughput: worst-case execution time, deadlines and bounded resources]] has to bound.

**Nearest thing you already know.** It is an actor in Erlang or Akka: private state, a mailbox, one message at a time. The analogy stops at the budget. An actor runtime allocates mailboxes on the fly and spreads actors across cores; a firmware object has a fixed queue, a fixed stack and a fixed priority, and a long handler is a missed deadline, not a throughput dip.

## Notes

Nesting semantics, entry and exit ordering, the active-object definition, the no-blocking argument and the framework requirement are quoted from Samek's crash course and key-concept pages; the gatekeeper correspondence from the FreeRTOS kernel book.

## Sources

- [Samek: crash course in UML state machines; active object; FSM](sources/embedded-firmware/samek-state-machines-and-active-objects.md)
- [FreeRTOS Kernel Book: gatekeeper tasks](sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md)
