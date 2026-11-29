---
slug: run-to-completion-and-never-block-the-dispatcher
name: "Run to completion and never block the dispatcher: capture the event, hand the wait on, return"
subjects: [ros2-and-autonomy, embedded-firmware]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]]", "[[The superloop: polling and cooperative scheduling]]"]
causes: []
neighbour: ["[[The interrupt service routine as a callback that preempts you mid-statement]]", "[[Hierarchical state machines and the active object]]", "[[The state machine as the structure of event-driven firmware]]", "[[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]]", "[[Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers]]", "[[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]]", "[[Queues, semaphores, notifications and the ISR-safe API]]", "[[Head-of-line blocking]]"]
same_principle: []
analogy:
  - target: "[[A receptionist who takes each caller's message and promises a call-back, rather than holding the line while the answer is found]]"
    breaks_where: "the receptionist can put a caller on hold without harming the others; a single-threaded dispatcher cannot hold one job without stalling every other job, and if the thing it waits for is a message only the same dispatcher can deliver, the hold never ends"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the principle and why it exists: a superloop, an RTOS event loop, a ROS 2 executor and an interrupt vector are all one thread of control serving many jobs in turn, so any job that waits inside itself (spins on a flag, sleeps, calls a service and blocks for the reply) holds the whole dispatcher and turns its own wait into every other job's latency; and when the event it waits for is one the same dispatcher would have to deliver (the reply to a synchronous service call made inside a callback on the executor that delivers replies), the wait is a deadlock with no error, no log line and nothing in the stack trace, which is why the ROS 2 documentation says it 'is very easy to mistakenly cause deadlock when calling services synchronously'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the loop that hands out work must never stop to wait, or nobody else gets served'"
  - id: c2
    slot: mechanism
    text: "Explains the move that satisfies it in every form: the job captures what happened, hands the rest on, and returns, so the wait becomes a later event rather than a stall; the interrupt handler must 'record the cause of the interrupt, and clear the interrupt' and let 'any other processing necessitated by the interrupt' be 'performed in a task', which FreeRTOS calls deferred interrupt processing; a state machine or active object handles 'one event at a time' and posts to other objects 'without blocking on each other'; a behaviour-tree node returns RUNNING and is ticked again; a ROS 2 callback issues the request asynchronously and finishes in a done-callback, a timer or a later spin; in each case the long operation is started by one event and completed by another, and the dispatcher is free in between."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains what run-to-completion buys beyond responsiveness: because each event is processed to the end before the next is taken, no two events of one object ever interleave, so the object's data needs no lock from its own handlers and it is never observed half-way between states; Samek's framework rule is that state machines need 'a run-to-completion (RTC) execution context for each state machine, queuing of events, and event-based timing services', and the ROS 2 mutually exclusive callback group is the same guarantee for a node's callbacks; the price is that a long computation inside one event delays the object's next event by the whole computation, so work that cannot finish quickly must be chopped into steps driven by further events or moved to a thread of its own."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/samek-state-machines-and-active-objects.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains where the principle stops helping and what it costs: a dispatcher that never blocks is still bounded by its longest single step, so with no priorities the response to any event is the sum of every job's worst step (the superloop period) and in a round-robin executor 'higher priority callbacks may be blocked by lower priority callbacks'; deferring work to a task or a second thread restores priority but reintroduces shared data and the locks and queues that guard it; a multi-threaded executor or a reentrant callback group gives parallelism and takes back the free atomicity; and a wait moved out of the dispatcher is still a wait, so the deferred task's deadline, queue depth and priority have to be budgeted, or the work runs late or not at all under load."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the instances: the dispatcher is [[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]] on a Linux robot and [[The superloop: polling and cooperative scheduling]] or the active object of [[Hierarchical state machines and the active object]] on a microcontroller; the hardest instance is [[The interrupt service routine as a callback that preempts you mid-statement]], which may not wait on anything a task holds; the canonical violation is [[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]]; the tick of [[Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers]] applies it to planning, where a node 'will return SUCCESS if the action server believes the action has been completed correctly, RUNNING when still running'; the carrier for the deferred work is [[Queues, semaphores, notifications and the ISR-safe API]]; and the queue-level symptom of breaking it is [[Head-of-line blocking]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: m1
    text: "'blocking inside a callback is fine as long as the thing it waits for is fast'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: m2
    text: "'an interrupt handler may wait for a task to release a lock, because the task will run as soon as the handler returns'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A node's timer callback makes a service call and waits for the reply; the node freezes with no error, yet the same call works when made from main() before the node starts spinning. Explain what is happening in the first case and why the second case escapes it."
  - lens: what_if
    text: "If the single-threaded executor were replaced by one that preempts a long callback the moment a more urgent message arrives, which of the problems this principle addresses would disappear, and which new ones would the preemption bring?"
  - lens: why_not
    text: "Why not let a firmware interrupt handler finish the whole job on the spot, since it already has the CPU and the data in hand?"
---

# Run to completion and never block the dispatcher: capture the event, hand the wait on, return

**In one breath.** When one thread serves many jobs, no job may wait inside itself. Capture what happened, hand the waiting to someone else, and return.

**Why it exists.** A superloop, an RTOS event loop, a ROS 2 executor and an interrupt vector all have the same shape: one thread of control serving many jobs in turn. A job that waits inside itself holds the whole dispatcher, so its wait becomes every other job's latency. Worse, if it waits for an event the same dispatcher would have to deliver, the wait never ends.

**How it works.** The rule is the same in every form. An interrupt handler records the cause, clears the source and defers the work to a task. An active object processes one event at a time and posts to its peers without waiting. A behaviour-tree node returns RUNNING and gets ticked again. A ROS 2 callback issues an asynchronous request and finishes the job in a done-callback, which is how you avoid [[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]]. There is a bonus. Because each event runs to completion, two events of one object never interleave. So the object's own data needs no lock from its own handlers, and a state machine is never seen between states.

**Where it breaks.** A dispatcher with no priorities is only as responsive as its longest step. Deferring work to another thread restores priority, but brings back shared data, and the queues and locks that guard it. And a wait you moved out of the dispatcher still has to be budgeted somewhere. In ROS 2 terms, see [[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]]; in firmware, [[The superloop: polling and cooperative scheduling]].

**Nearest thing you already know.** It is the event-loop rule from Node.js or the browser: handlers must not block. It stops working in two places. An interrupt handler is not a callback on a loop but a preemption between two instructions, so it may not wait on anything a task holds. And on a robot, the job being held up may be a motor command with a deadline, so a blocked loop is a physical event, not a slow page.

## Notes

Written at the cross-subject review of 2026-10-13 because eight concepts in two subjects restate this rule without naming it: the executor, the service deadlock trap, the lifecycle "nothing lengthy in activate", the component that must not block in its constructor and the behaviour-tree tick on the ROS 2 side; the superloop, the state machine, the active object, the deferred-interrupt pattern and the ISR contract on the firmware side. Sources agree; no conflict.

## Sources

- [ROS 2 documentation: executors, callback groups, composition, sync and async service calls](sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md)
- [FreeRTOS Kernel Book: interrupt management and deferred interrupt processing](sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md)
- [Samek: state machines and active objects, the run-to-completion execution model](sources/embedded-firmware/samek-state-machines-and-active-objects.md)
- [Nav2 navigation concepts and behaviour trees](sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md)
- [BehaviorTree.CPP introduction: tick, SUCCESS, FAILURE, RUNNING](sources/ros2-and-autonomy/behaviortree-cpp-introduction.md)
