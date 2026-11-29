---
slug: nodes-callbacks-and-executors
name: "Nodes, callbacks, callback groups and executors: why one slow callback stalls a node"
subjects: [ros2-and-autonomy]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack]]"]
causes: ["[[Executor starvation and message loss under load: slow callbacks, full queues, UDP fragments and socket buffers]]"]
neighbour: ["[[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]]", "[[Composition and intra-process communication: process layout as a deploy-time choice]]", "[[Interrupts and the NVIC]]"]
same_principle: []
analogy:
  - target: "[[A single-threaded event loop (Node.js, asyncio): handlers run to completion one at a time, so a blocking handler freezes everything]]"
    breaks_where: "the executor keeps no queue of its own; messages wait inside the middleware under the topic's QoS history, so a slow callback does not grow an unbounded backlog but silently drops or overwrites samples, the ready set is served round-robin rather than first-in first-out, and a multi-threaded executor can run callbacks in parallel subject to callback groups, which an event loop cannot"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: a node is a passive object (subscriptions, timers, service and action servers, each with a callback) and something must decide which callback runs on which thread and when; the executor is that scheduler, 'uses one or more threads of the underlying operating system to invoke the callbacks', and spin() is the loop that waits on a wait set, one flag per queue, for messages and expired timers; without an executor spinning, no callback of the node ever runs, which is the first thing to check when a subscriber 'receives nothing'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the executor is the loop that hands each arriving message to the function you registered for it'"
  - id: c2
    slot: mechanism
    text: "Explains why a slow callback stalls the node and what happens to the data: the single-threaded executor runs one callback to completion before taking the next, and because 'an incoming message is not stored in a queue on the Client Library layer but kept in the middleware until it is taken', a callback that blocks for a second leaves every other topic's samples sitting in DDS queues bounded by their history depth, where keep-last-10 overwrites the oldest; when callbacks are slower than arrivals the executor processes the ready set round-robin, not FIFO, and timers lose their old priority, so latency and ordering become hard to reason about."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the parallelism controls: a multi-threaded executor uses a pool of threads, callbacks in a mutually exclusive group never run concurrently with each other, callbacks in a reentrant group may, and callbacks in different groups may always run in parallel, so the default (everything in one mutually exclusive group) means a multi-threaded executor still serialises a node's own callbacks unless groups are assigned; callback groups can also be split across executors on threads of different OS priority so that a control loop's timer and subscription are served before a node's parameter services."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says where the standard executors stop being adequate: the documentation lists 'complex and mixed scheduling semantics', possible priority inversion (a low-priority callback blocking a high-priority one), no explicit control of execution order and no per-topic trigger, plus 'considerable' CPU and memory overhead; so for determinism one drops to an rclcpp WaitSet with a hand-written processing sequence or to the rclc executor from micro-ROS, which offers user-defined sequential order, trigger conditions (run when all inputs have arrived) and logical-execution-time semantics."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/micro-ros-documentation.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the mechanism: it is the execution half of [[ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack]] and is implemented per language, not in rcl; it is why [[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]] can deadlock, why [[Composition and intra-process communication: process layout as a deploy-time choice]] matters (a container's executor serves every component it hosts), and it causes [[Executor starvation and message loss under load: slow callbacks, full queues, UDP fragments and socket buffers]]; the priority-inversion problem is the same one an interrupt controller solves in hardware, see [[Interrupts and the NVIC]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: m1
    text: "'a multi-threaded executor runs a node's callbacks in parallel by default'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: m2
    text: "'messages that arrive while a callback is busy queue up in the node and are all processed later in order'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A node subscribes to a 30 Hz camera topic and a 100 Hz IMU topic with the default settings; the image callback takes 60 ms. Describe what the IMU subscriber actually sees over one second and where the missing samples went."
  - lens: what_if
    text: "If the same node is moved from a single-threaded to a multi-threaded executor with four threads and nothing else changes, what changes in its behaviour, and what one more change is needed before the two callbacks can overlap?"
  - lens: why_not
    text: "Why not have the client library keep its own unbounded queue per subscription, as a web server's request queue does, so that nothing is ever dropped while a callback is busy?"
---

# Nodes, callbacks, callback groups and executors: why one slow callback stalls a node

**In one breath.** A node does nothing on its own; it is a bag of callbacks, and the executor decides when they run. With the default `spin()`, one slow callback freezes the whole node.

**Why it exists.** A node has subscriptions, timers, service servers and action servers, and each one needs its callback run when something arrives. Something has to wait on all of them and hand out threads. That is the executor, and how it schedules decides whether your 100 Hz timer keeps its rate while a heavy callback runs.

**How it works.** The executor waits on a wait set, one ready flag per entity. When flags go up, it invokes the callbacks on operating-system threads. `spin()` is a single-threaded executor: callbacks run to completion one at a time. So a callback that blocks for a second starves every other entity of the node for that second. The ROS 2 part is what happens to the data meanwhile. The client library keeps no queue of its own. Messages wait in the middleware under the topic's QoS history, so keep-last-10 silently overwrites the oldest instead of growing a backlog. And once callbacks are slower than arrivals, the ready set is served round-robin, not first in, first out. A multi-threaded executor adds a thread pool. But callbacks in the default mutually exclusive callback group still never overlap. Parallelism comes from putting entities in reentrant groups or in separate groups, and groups can go on executors with different OS priorities.

**Where it breaks.** People add a multi-threaded executor and nothing changes, because they left everything in the default group. A blocking wait inside a callback is the classic deadlock in [[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]]. Under sustained load this turns into [[Executor starvation and message loss under load: slow callbacks, full queues, UDP fragments and socket buffers]]. If you need deterministic order or per-topic triggers, the standard executors are not enough; the docs point to a hand-written wait-set loop or the rclc executor.

**Nearest thing you already know.** It is a single-threaded event loop like Node.js or asyncio: handlers run to completion, so a blocking one freezes everything. It stops there: the queue lives in the middleware and drops samples instead of growing, the order is round-robin, and callback groups give you controlled parallelism an event loop does not have.

## Notes

The executor page's statements about scheduling semantics rest on Casini et al. (ECRTS 2019); the timer-priority rule it describes was removed in Eloquent and is quoted as history only.

## Sources

- [ROS 2 docs: executors, callback groups, scheduling semantics, outlook](sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md)
- [micro-ROS: execution management and the rclc executor](sources/ros2-and-autonomy/micro-ros-documentation.md)
