---
slug: executor-starvation-and-message-loss-under-load
name: "Executor starvation and message loss under load: slow callbacks, full queues, UDP fragments and socket buffers"
subjects: [ros2-and-autonomy]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]]", "[[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]]", "[[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]]"]
causes: []
neighbour: ["[[Head-of-line blocking]]", "[[Maximum segment size and path MTU]]", "[[Sliding window and flow control]]", "[[Loss as the congestion signal: fast retransmit and recovery]]", "[[Composition and intra-process communication: process layout as a deploy-time choice]]"]
same_principle: []
analogy:
  - target: "[[A service whose worker pool is saturated: requests queue, time out and are dropped at the load balancer]]"
    breaks_where: "there is no load balancer and the queue is the middleware's bounded history per subscription, so the dropped samples are usually the oldest, not the newest, and no caller sees an error; and the loss can happen below the application entirely, in the kernel's UDP socket buffer or in IP fragment reassembly, where one lost fragment of a 2 MB point cloud discards the whole sample and the only visible symptom is a lower rate on ros2 topic hz"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the failure family: when callbacks are slower than arrivals, 'messages and events will be queued on the lower layers of the stack' and served round-robin from a snapshot (the ready set) that is refreshed only when the executor is idle, so a backlogged topic 'might have to wait for multiple processing of readySets', timers and low-priority callbacks block high-priority ones (priority inversion), and under the keep-last history the oldest samples are overwritten in the middleware without any notice; the first symptoms are growing latency on a topic and a subscriber that sees fewer messages than the publisher sent."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/micro-ros-documentation.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'when the loop cannot keep up, the backlog does not grow, it is quietly thrown away, oldest first'"
  - id: c2
    slot: mechanism
    text: "Explains the loss below the application: samples larger than the 64 kB fragment size are 'automatically fragmented into several transport packets' and 'the loss of a fragment means the loss of the entire message', so best-effort large topics lose whole samples at a rate that grows with their size; on Linux a datagram missing one IP fragment leaves the rest in the kernel's reassembly buffer (256 KB by default) for up to 30 s, so over lossy Wi-Fi 'the connection will seemingly hang for long periods of time'; and 'network packages can be dropped because the transmitted amount of data fills the socket buffer before it can be processed', which is why the tuning guides raise rmem_max to megabytes for Cyclone DDS and Connext before large messages arrive reliably."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/dds-foundation-and-fastdds-discovery.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains how reliable QoS turns loss into stalls: a reliable writer keeps samples until acknowledged, so when the reader is slow or the link lossy 'the history of the DataWriter can be filled up, blocking the publication of new messages', retransmissions consume the bandwidth that caused the loss, and a publisher 'stalling due to excessive time spent in publish()' is the sender-side symptom; the remedies are best effort for streams, bounded history, a flow controller or rate limit on big publishers, intra-process or shared memory on one host, and smaller or primitive-array messages, since custom arrays of nested types 'cause high serialization/deserialization overhead and CPU load'."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says how to tell the layers apart and what each fix costs: compare the publisher's and subscriber's rates with ros2 topic hz on both hosts (a gap on the same host points at the executor or the history depth, a gap across hosts at the network path), check whether the callback's duration exceeds the period, look for retransmission traffic and kernel drop counters; moving work to another callback group or executor costs threads and determinism, raising history depth costs memory and latency, raising kernel buffers is global to the machine, and best effort means the consumer must tolerate gaps, which a control loop can and a map builder cannot."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the failure mode: it is caused by [[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]], shaped by [[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]] and carried out in [[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]]; the round-robin stall is [[Head-of-line blocking]] in the executor, fragment loss is the robotics face of [[Maximum segment size and path MTU]], the bounded history is the absence of [[Sliding window and flow control]], reliable retransmission under loss repeats the lesson of [[Loss as the congestion signal: fast retransmit and recovery]], and [[Composition and intra-process communication: process layout as a deploy-time choice]] removes the network from the path altogether."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: m1
    text: "'if the subscriber is too slow, the publisher will be slowed down to match it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: m2
    text: "'switching a point-cloud topic to reliable QoS stops the frame drops over Wi-Fi'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A point-cloud topic published at 10 Hz on the robot is received at 10 Hz by a node on the same computer and at 3 Hz by an identical node on the operator's laptop over Wi-Fi, with no errors anywhere. Give two hypotheses for where the other seven samples per second go and the cheapest check for each."
  - lens: what_if
    text: "If the history depth on a 100 Hz IMU subscription were raised from 10 to 1000 to stop samples being overwritten while a 60 ms callback runs, what improves, what gets worse, and what does the consumer now receive after a two-second stall?"
  - lens: why_not
    text: "Why not have the publisher block until every subscriber has taken the previous sample, which would guarantee nothing is ever lost?"
---

# Executor starvation and message loss under load: slow callbacks, full queues, UDP fragments and socket buffers

**In one breath.** When a ROS 2 system is overloaded, messages just go missing: fewer arrive than were sent, and nobody gets an error. The loss can happen in your executor, in the middleware or in the kernel, and from outside all three look the same.

**Why it exists.** Every layer has a bounded buffer and a policy for when it fills. The executor has callbacks that can be slower than arrivals. The middleware sends big samples as many UDP fragments. The kernel has a fixed socket buffer. Under load, each of them drops something quietly.

**How it works.** Start in the executor. If callbacks run slower than messages arrive, samples pile up in the middleware's bounded history, and keep-last overwrites the oldest. The executor serves ready callbacks round-robin from a snapshot it refreshes only when idle. So a backlogged topic waits several rounds, and a low-priority callback can block a high-priority one. Next, the middleware. Samples over 64 kB are fragmented, and one lost fragment discards the whole sample, so best-effort images and point clouds lose frames in proportion to their size. Reliable mode does not escape this; it turns loss into stalls. The writer holds unacknowledged samples until its history fills, then `publish()` blocks, and the retransmissions eat the bandwidth that caused the loss. Finally, the kernel. A datagram missing a fragment sits in the reassembly buffer for up to 30 s, blocking others. A full UDP socket buffer drops packets outright, which is why tuning guides raise `rmem_max` before large messages flow.

**Where it breaks.** You tell the layers apart only by measuring: rates on both ends and both hosts, callback durations against their periods, and kernel drop counters. And every fix has a price. More threads cost determinism. Deeper history costs memory and latency. Bigger socket buffers are machine-wide. Best effort means the consumer must tolerate gaps. Start from [[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]] for the executor side and [[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]] for the wire.

**Nearest thing you already know.** It is a web service with a saturated worker pool: requests queue, time out and get dropped. It stops there: there is no load balancer returning errors, the drop is usually the oldest sample in a bounded buffer, and it may happen in the kernel below your code, showing up only as a lower rate on `ros2 topic hz`.

## Notes

The executor semantics come from the micro-ROS analysis of rclcpp (which cites Casini et al.) and the Jazzy executor page; the fragment and buffer numbers from Fast DDS and the Jazzy DDS tuning guide.

## Sources

- [micro-ROS: analysis of the rclcpp executor's scheduling semantics](sources/ros2-and-autonomy/micro-ros-documentation.md)
- [ROS 2 docs: executors (scheduling semantics)](sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md)
- [Fast DDS: large data rates (fragments, socket buffers, flow control, reliable history)](sources/ros2-and-autonomy/dds-foundation-and-fastdds-discovery.md)
- [ROS 2 docs: DDS tuning (IP fragments, rmem_max, serialisation overhead)](sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md)
