---
slug: ros2-computation-graph
name: "ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack"
subjects: [ros2-and-autonomy]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Layering and abstraction]]"]
causes: []
neighbour: ["[[Abstraction layers: hardware, boot, OS, application]]", "[[OSI as a reference, not an implementation]]", "[[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]]", "[[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]]", "[[Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence]]"]
same_principle: ["[[Layering and abstraction]]"]
analogy:
  - target: "[[A microservice platform: services, an SDK in each language, a message bus, a service registry and a compose file]]"
    breaks_where: "there is no registry and no bus process; every node discovers every other node itself over the LAN, the 'SDK' is a thin language binding over one shared C core so that behaviour (names, parameters, QoS) is identical across languages, and the conventions (message types, frame names, units) are the product as much as the code"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what ROS 2 is and is not: it is not an operating system but a middleware (discovery, typed publish-subscribe, request-reply, serialisation, all delegated to a DDS/RTPS implementation), a set of conventions (message definitions with fixed semantics, coordinate frames and units, package layout) and tooling (build, launch, introspection, recording, simulation); the problem it solves is that a robot is tens of programs in several languages on several computers that must exchange sensor streams and commands without each pair agreeing a protocol, and ROS 1's own broker, serialisation and transport could not meet multi-robot, embedded, real-time, lossy-network and production use, so ROS 2 rebuilt the core on an existing standard instead of extending ROS 1."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-why-dds-and-rmw.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a plumbing kit plus a set of agreed data formats, so that a camera driver written by one company and a planner written by another can talk'"
  - id: c2
    slot: mechanism
    text: "Describes the computation graph and its three interfaces by what each is for: a node is 'the unit of computation' that 'should do one logical thing', nodes connect through named topics (continuous streams), services (short request-reply) and actions (long-running goals with feedback and cancellation), connections form by 'a distributed discovery process' rather than by configuration, and because the graph is anonymous and strongly typed any node can be replaced, recorded or inspected without the others knowing."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the layered stack and why it is layered: user code calls a client library (rclcpp or rclpy), which wraps a common C core (rcl) so that 'the behavior of parameters and the logic of namespaces' are 'the same across all programming languages' and a bug is fixed once; rcl talks to the middleware only through the rmw interface, 'the minimal set of primitive middleware capabilities needed to build ROS on top', which is implemented per vendor (rmw_fastrtps_cpp, rmw_cyclonedds_cpp, rmw_zenoh_cpp); only what is language-specific, chiefly the threading model behind spin, lives in each client library."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says what the abstraction costs and where it leaks: hiding DDS means the common API exposes only the QoS and settings every vendor can honour, anything vendor-specific needs a ros_to_dds style package that visibly ties the code to one vendor, cross-vendor and cross-distribution communication 'is not guaranteed', Python nodes pay a conversion into C structs at the rcl boundary, and a change of RMW can change discovery, latency and CPU load (Nav2 measured 4.5 percent CPU on Zenoh against 18.3 percent on Cyclone DDS for the same simulation)."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-configuration-guide.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the root to the graph: the stack is an instance of [[Layering and abstraction]] and of [[Abstraction layers: hardware, boot, OS, application]], with rmw as the service access point between ROS and the transport; [[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]] and [[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]] are the two halves of the graph (data flow and execution), [[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]] is what sits under rmw, and [[Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence]] is how the conventions and tooling reach a developer."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
  - id: m1
    text: "'ROS 2 is an operating system that the robot boots into'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/design-ros2-why-dds-and-rmw.md
    source_confidence: solid
  - id: m2
    text: "'there is a central ROS master that nodes register with, as in ROS 1'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A backend team proposes to replace the robot's ROS 2 graph with their own Kafka cluster and gRPC services, since those are what they know. Walk through what they would have to rebuild themselves to get back the behaviour a camera driver, a localiser and a planner currently get for free, and which part of ROS 2 is not replaceable by any message bus at all."
  - lens: what_if
    text: "If the Python and C++ client libraries had each been written from scratch with their own implementation of names, parameters and quality-of-service, what classes of bug would appear in a mixed-language robot that the current design prevents?"
  - lens: why_not
    text: "Why not keep the ROS 1 core and bolt on the features that were missing, rather than building a new middleware layer on a standard that nobody in robotics had written for?"
---

# ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack

**In one breath.** ROS 2 is not an operating system. It is middleware for nodes to talk, a set of conventions so their data means the same thing, and the tooling to build, run and inspect them. Your robot is a graph of small processes wired by named topics.

**Why it exists.** Every robot needs the same plumbing: processes that find each other, typed messages, request-reply, recording, visualisation. And every robot needs the same agreements: an IMU's angular velocity in radians per second, frames with agreed names, SI units. Without a shared layer, every team rebuilds both, and no driver works with anyone else's planner.

**How it works.** Start at the bottom. Discovery, publish-subscribe, request-reply and serialisation are delegated to DDS and its RTPS wire protocol, behind a minimal middleware interface called rmw. On top sits one shared C core, rcl. The language libraries, rclcpp and rclpy, are thin bindings over that core, so names, parameters and QoS behave the same in C++ and Python. That is [[Layering and abstraction]] again, and it lets you swap the DDS vendor without touching your code. Your programs are nodes, each meant to do one logical thing. They connect through named topics, services and actions, and find each other by distributed discovery, not a registry. Then the tooling: colcon builds, launch starts, `ros2` introspects, rosbag2 records, Gazebo and RViz simulate and show. It all runs as ordinary processes on Linux, or as a library over an RTOS on a microcontroller.

**Where it breaks.** The common API only offers what every vendor can do. A vendor change still changes discovery behaviour, latency and CPU, as Nav2's own measurements show. And the conventions are only as good as the drivers that follow them; nothing in the compiler checks units or frames. See [[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]] and [[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]] for the two pieces you touch first.

**Nearest thing you already know.** It is a microservice platform: services, an SDK per language, a message bus, a registry, a compose file. It stops there: there is no bus process and no registry, the SDKs share one C core so behaviour is identical across languages, and the conventions are as much the product as the code.

## Notes

Proposed as the subject's root; every other concept of the subject reaches it through `requires`. The design article "Why ROS 2?" (2014, revised 2022) gives the motivation; "ROS on DDS" and "ROS 2 middleware interface" explain the stack; the Jazzy documentation gives the current wording. ROS 1 reached end of life in May 2025 and is mentioned only where a difference explains a design choice.

## Sources

- [ROS 2 design: Why ROS 2?, ROS on DDS, middleware interface](sources/ros2-and-autonomy/design-ros2-why-dds-and-rmw.md)
- [ROS 2 docs: basic concepts (nodes, topics, services, actions, client libraries)](sources/ros2-and-autonomy/ros2-docs-basic-concepts.md)
- [ROS 2 docs: internal interfaces, middleware vendors](sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md)
- [Nav2 tuning guide: RMW and composition performance table](sources/ros2-and-autonomy/nav2-configuration-guide.md)
