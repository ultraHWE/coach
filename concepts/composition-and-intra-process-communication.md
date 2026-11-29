---
slug: composition-and-intra-process-communication
name: "Composition and intra-process communication: process layout as a deploy-time choice"
subjects: [ros2-and-autonomy]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]]", "[[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]]"]
causes: []
neighbour: ["[[Launch: describing a system of processes with namespaces, remapping and events]]", "[[Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection]]", "[[DMA: direct memory access]]"]
same_principle: []
analogy:
  - target: "[[Monolith versus microservices decided per deployment: the same modules can be linked into one process or run as separate services behind the same interfaces]]"
    breaks_where: "the interface really is identical in both layouts (a component is a Node subclass in a shared library with no main), so the decision is made in the launch file, not in code; but zero-copy only happens when the publisher gives up ownership (unique_ptr) and there is one in-process subscriber, a one-to-many fan-out still copies, and the first messages published before the subscription exists are lost because publish-subscribe is best effort with no latching"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the trade-off: separate processes buy 'process/fault isolation as well as easier debugging of individual nodes', while one process buys 'lower overhead and optionally more efficient communication', and ROS 1 forced the choice at programming time (node versus nodelet, two APIs); ROS 2 makes every node a component, a Node subclass in a shared library registered through rclcpp_components, so that 'the process layout' is 'a deploy-time decision' made by loading components into a container or running the generated standalone executable."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'write each piece once; decide later whether the pieces share a process'"
  - id: c2
    slot: mechanism
    text: "Explains why crossing a process boundary is expensive and how intra-process avoids it: between processes a message is converted, serialised, split into UDP datagrams or placed in shared memory and deserialised again, and the design note found serialisation at least an order of magnitude costlier than the field copy; with intra-process communication enabled and all subscribers in the same process, publish() pushes the message into a buffer per subscription and wakes the executor without touching the middleware, and publishing a unique_ptr to a single subscriber moves ownership so that the received address equals the published one (the demo prints both)."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Says when it pays and when it does not: the design's benchmarks show the gain concentrated in pipelines with large messages (an image pipeline fell from 1800 to 350 microseconds end to end, a 20-node graph with 250 KB topics from 1050 to 160 microseconds) while small-message graphs barely changed, fan-out to N owning subscribers still costs N-1 copies, transient-local publishers must also publish through the middleware for late joiners, and Nav2's own measurements found enabling intra-process raised CPU on Fast DDS and Zenoh while lowering it on Cyclone DDS, so the setting is measured, not assumed."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-configuration-guide.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the costs of sharing a process: one crash takes every component down (Nav2 notes respawn 'only works in non-composed bringup'), a component must not block in its constructor because it 'is not in control of the thread', a generic container runs all components on one single-threaded executor so one component's slow callback stalls the others unless the multi-threaded or isolated container is chosen, and remapping and parameters must be addressed per component by name."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the trade-off: it rests on [[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]] (the container's executor serves all its components) and on [[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]] (the same publish API serves both paths); [[Launch: describing a system of processes with namespaces, remapping and events]] is where the layout is declared; rosbag2's player and the Gazebo bridge are offered as components for this reason, see [[Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection]]; moving ownership of a buffer instead of copying it is the same economy as [[DMA: direct memory access]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-rosbag-and-cli.md
    source_confidence: solid
  - id: m1
    text: "'putting two nodes in one process makes every message between them zero-copy'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: m2
    text: "'composition is the ROS 2 name for ROS 1 nodelets and requires a different API from a normal node'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A camera driver, a rectifier and two viewers are loaded into one container with intra-process enabled; the engineer expects no copies and is puzzled that one viewer prints a different buffer address from the other. Explain what the publisher had to do at the fan-out and why only one viewer got the original."
  - lens: what_if
    text: "If the perception pipeline that was composed into one process for speed now has to survive a crash in one of its stages, which part of the gain is lost by splitting it again and which part can be kept?"
  - lens: why_not
    text: "Why not always run every node in its own process, as a service-per-container deployment would, and let the operating system's loopback and shared memory handle the rest?"
---

# Composition and intra-process communication: process layout as a deploy-time choice

**In one breath.** In ROS 2 you write each node once as a component, then decide in the launch file whether it runs in its own process or shares one with others. Sharing a process can skip serialisation entirely.

**Why it exists.** Separate processes give you fault isolation and easy debugging. One process gives you low overhead. ROS 1 made you pick when you wrote the code: a node or a nodelet, two different APIs. ROS 2 makes every node a component, a `Node` subclass in a shared library, registered with a macro, with no `main`. Run it standalone or load it into a container; the code does not change.

**How it works.** Crossing a process boundary means converting, serialising, sending over UDP or shared memory, and deserialising on the other side. The design work found serialisation at least an order of magnitude costlier than copying the fields. Turn on intra-process communication, and a publisher whose subscribers all live in its process skips the middleware. It drops the message into a buffer per subscription and wakes the executor. Publish a `unique_ptr` to a single subscriber and the message is moved, not copied: the demo prints the same address on both sides.

**Where it breaks.** The gain is big for big messages; an image pipeline went from 1800 to 350 microseconds end to end. Small messages barely change. Fan-out to several subscribers still copies. Nav2's measurements found intra-process raised CPU on some middlewares and lowered it on others, so measure it. Sharing a process has costs too: one crash takes every component down, and a blocking constructor holds up the whole container. A generic container runs everything on one single-threaded executor, so one slow callback stalls its neighbours (see [[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]]).

**Nearest thing you already know.** It is monolith versus microservices, decided per deployment instead of per codebase. It stops there: the interface really is identical both ways, but zero-copy only happens when the publisher gives up ownership and there is one in-process subscriber, and messages published before a subscription exists are simply lost.

## Notes

The design article's benchmarks (Dashing, 2020) predate Jazzy and are quoted for their shape, not their numbers; Nav2's December 2025 table is the current measurement (CPU up with intra-process on Fast DDS and Zenoh, down on Cyclone DDS).

## Sources

- [ROS 2 docs: composition, intra-process demo](sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md)
- [ROS 2 design: intra-process communications, zero copy, ROS on DDS (serialisation cost)](sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md)
- [Nav2 tuning guide: performance with composition and IPC](sources/ros2-and-autonomy/nav2-configuration-guide.md)
- [rosbag2 README: composable player and recorder](sources/ros2-and-autonomy/ros2-docs-rosbag-and-cli.md)
