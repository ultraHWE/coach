---
slug: real-time-against-best-effort-and-the-latency-budget
name: "Real-time means bounded, not fast: deadlines, jitter, the end-to-end latency budget and keeping best-effort work off the real-time path"
subjects: [ros2-and-autonomy]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]]", "[[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]]"]
causes: []
neighbour: ["[[ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not]]", "[[Interrupts and the NVIC]]", "[[The watchdog timer]]", "[[Power versus performance]]", "[[Composition and intra-process communication: process layout as a deploy-time choice]]"]
same_principle: ["[[The budget and the margin: subtract every known loss from what is available, and design to what remains]]", "[[Propagation delay against the unit time: the ratio of the medium's delay to the bit, the edge or the round trip decides the design]]"]
analogy:
  - target: "[[A latency SLO on a web service: p99 under 200 ms, measured and alerted]]"
    breaks_where: "a p99 is a statistic about the typical request and tolerates the tail; a real-time deadline is a bound on the worst case, 'a real-time system is not defined by low latency, but by a deterministic schedule', missing it is a failure not a slow response, and the engineering is subtractive, remove every source of unbounded wait from the path (page faults, allocation, locks, blocking I/O, a non-preemptible kernel), rather than additive"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the principle: 'real-time software guarantees correct computation at the correct time'; hard real-time treats a missed deadline as failure, soft degrades, firm discards late results, and 'a real-time system is not defined by low latency, but by a deterministic schedule', so the requirement is a measurable maximum latency per deadline, with jitter the variation around it (the pendulum demo sets a 1 kHz loop with 5 percent allowable latency and a run with 2.7 ms worst case 'was unacceptable because it actually exceeded our update loop'), and both the operating system and the user code must be deterministic, 'neither deterministic user code on a non-real-time operating system or nondeterministic code on a real-time operating system will result in real-time performance'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'not fast on average but never late; the worst case is what counts, and anything that can wait an unknown time is banned from the loop'"
  - id: c2
    slot: mechanism
    text: "Explains what is removed from the real-time path and why: page faults ('the CPU pauses all computation and loads the missing page from disk'), so memory is locked with mlockall and the stack pre-faulted; dynamic allocation, because malloc and free fault and fragment, so messages are preallocated or bounded (bounded arrays in the IDL exist 'to calculate the maximum size of a message in memory') and real-time allocators such as TLSF are used; blocking synchronisation, because of priority inversion, so atomics, priority inheritance or lock-free structures; disk and console I/O; fork; and threads are created at start with FIFO or deadline scheduling on an RT_PREEMPT or similar kernel, which is why a lifecycle's configure phase exists as the non-real-time place to do all of this."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the ROS 2 settings on the path and the end-to-end budget: the executor must not be the standard one on the critical callbacks (priority inversion and round-robin are documented), so callback groups go on a dedicated high-priority executor, a wait-set loop or the rclc executor; DDS reliability, history and deadline QoS are chosen so a stale sample is dropped rather than retransmitted and a missed deadline is an event; the budget from sensor to actuator is the sum of sensor latency, serialisation and transport, queueing in middleware and executor, the algorithm's own time and the control loop's period, and each term must be measured (cyclictest for scheduling jitter, rttest for loop latency, getrusage for page faults) and given a margin."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the separation and what it decides about languages and placement: a system has a real-time part and a best-effort part, 'the non-real-time threads must have a lower priority than real-time threads' and the real-time threads 'should never be blocked on the non-real-time threads', with partitioning onto separate cores or kernels the safest and most expensive option; this is why Python nodes are fine for orchestration, dashboards and task logic (an interpreter with a garbage collector and a global lock cannot bound its pauses) and not for control, why control runs in C++ under ros2_control or on a microcontroller with an RTOS, and why 'preliminary support for real-time code' in the feature table is Linux-only and excludes the default RMW."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-build-system-workspaces-and-releases.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the principle: it constrains [[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]] and [[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]] on the critical path, it is realised by [[ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not]] and by the rclc executor on microcontrollers, [[Composition and intra-process communication: process layout as a deploy-time choice]] removes serialisation from the budget, and in hardware the same ideas appear as [[Interrupts and the NVIC]] (preemption by priority), [[The watchdog timer]] (the deadline's enforcer) and [[Power versus performance]] (a throttled core is a jitter source); the budget itself is [[The budget and the margin: subtract every known loss from what is available, and design to what remains]], and the ratio of the path's delay to the loop period is [[Propagation delay against the unit time: the ratio of the medium's delay to the bit, the edge or the round trip decides the design]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
  - id: m1
    text: "'a control loop with a low average latency is real-time'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
  - id: m2
    text: "'rewriting the Python control node in C++ makes it real-time'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 1 kHz balance controller runs with a mean latency of 15 microseconds, but once every few minutes a single iteration lands 2 ms late and the robot wobbles. The team proposes a faster CPU. Explain why the mean is irrelevant, name three sources that could produce a rare 2 ms stall on an ordinary Linux machine, and say which fix addresses each."
  - lens: what_if
    text: "If the obstacle-stop path (lidar to wheels) were given a 100 ms end-to-end budget, how would you split it across sensing, transport, perception, the controller loop and the actuator, and which term would you measure first because it is least bounded?"
  - lens: why_not
    text: "Why not write the whole robot, control loop included, in Python on a stock Linux kernel and rely on modern hardware being fast enough?"
---

# Real-time means bounded, not fast: deadlines, jitter, the end-to-end latency budget and keeping best-effort work off the real-time path

**In one breath.** Real-time means the worst case has a bound, not that the average is low. On a robot, the control path must meet its deadline every time, and everything else is best effort and must never get in its way.

**Why it exists.** A control loop that is usually fast and occasionally late is a broken control loop. The pendulum demo shows it: a 1 kHz loop with a fine mean and a 2.7 ms worst case, which is unacceptable. Hard real-time treats a missed deadline as failure; soft real-time degrades; firm real-time discards the late result.

**How it works.** You make it real-time by subtraction. Remove everything that can wait an unknown time from the path. Page faults: lock memory and pre-fault the stack. Dynamic allocation: preallocate, bound message sizes, use a real-time allocator. Blocking locks, because of priority inversion. Disk and console I/O, and fork. Create threads at start with real-time scheduling on a preemptible kernel; both the kernel and your code must be deterministic. In ROS 2, the critical callbacks leave the standard executor for a dedicated high-priority one, a wait-set loop or the rclc executor. QoS drops stale samples instead of retransmitting. And you treat sensor-to-actuator latency as a budget. Sensor, transport, queueing, algorithm and loop period each get measured and each get margin.

**Where it breaks.** The standard executors are not built for this; see [[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]]. One allocation, one lock or one console write in the loop can break the bound. That is why Python is right for orchestration and wrong for control, and why control lives in C++ under [[ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not]] or on a microcontroller with an RTOS. The budget logic is the same as in [[The budget and the margin: subtract every known loss from what is available, and design to what remains]].

**Nearest thing you already know.** It is like a latency SLO: p99 under 200 ms, measured and alerted. It stops there: a p99 tolerates the tail, a deadline does not, and missing it is a failure, not a slow response.

## Notes

The real-time design articles (2016) predate much of the current executor and allocator work but state the requirements that still hold; the controller manager page and the executor page give the current practice.

## Sources

- [ROS 2 design: introduction to real-time systems, real-time proposal; real-time demo](sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md)
- [ROS 2 docs: executors (real-time limitations)](sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md)
- [ROS 2 docs: feature status (real-time support)](sources/ros2-and-autonomy/ros2-docs-build-system-workspaces-and-releases.md)
- [ros2_control: controller manager determinism](sources/ros2-and-autonomy/ros2-control-documentation.md)
