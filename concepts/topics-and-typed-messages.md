---
slug: topics-and-typed-messages
name: "Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL"
subjects: [ros2-and-autonomy]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack]]"]
causes: []
neighbour: ["[[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]]", "[[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]]", "[[Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract]]", "[[Protocol data unit, service data unit and control information]]"]
same_principle: ["[[Layering and abstraction]]"]
analogy:
  - target: "[[A message broker topic (Kafka, MQTT): producers publish to a named channel, any number of consumers subscribe, the schema is registered]]"
    breaks_where: "there is no broker and no log: a message exists only in the publisher's and subscribers' history caches, so a late subscriber sees nothing unless durability is transient local, there are no consumer groups or offsets, and the schema is not a registry entry but generated code whose field semantics (units, frames) are a convention the compiler cannot check"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem and the shape of the answer: continuous streams (sensor readings, robot state) must reach several consumers that the producer does not know about, so ROS 2 is 'a strongly-typed, anonymous publish/subscribe system' in which 'zero or more publishers and zero or more subscribers' meet by topic name alone, every subscriber gets every sample, and because the subscriber 'doesn't generally know or care which publisher originally sent it', publishers and subscribers 'can be swapped out at will' and a recorder or a viewer can be added 'without interrupting the flow of data'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a named channel: anyone can write to it, anyone can listen, and nobody has to know who else is there'"
  - id: c2
    slot: mechanism
    text: "Explains the interface definition and why it is strongly typed in two senses: .msg, .srv and .action files are a small IDL (typed fields, bounded and unbounded arrays, defaults, constants; a service is two messages separated by ---, an action three) from which generators emit C++ and Python types plus per-vendor type support that serialises to CDR, so field types are enforced by the compiler and the middleware match (a publisher and subscriber of different types on one topic do not connect); the second sense is semantic and unenforced: 'the IMU message contains a 3-dimensional vector for the measured angular velocity, and each of the dimensions is specified to be in radians/second', which is why reusing standard messages beats inventing them."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains names and namespaces: a topic name is relative to the node's namespace unless it starts with /, ~/ expands to the node's private namespace, names are remapped at launch so the same driver can publish /front/scan on one robot and /tb4/scan on another, and a leading underscore in a token hides the name from tools; under the hood ROS prefixes DDS topic names (rt/ for topics, rq/ and rr/ for service request and reply), which is why a plain DDS application cannot read a ROS topic without disabling the convention."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Gives the rates and sizes that matter and what they cost: a 640 by 480 depth camera at 5 Hz, a 360-beam lidar at 5 Hz and an IMU at 100 Hz are the setup guide's example sensors, a raw 4K image is about 24 MB, point clouds are MB-scale, and the design of a message matters because arrays of nested messages serialise slowly (the tuning guide's fix is arrays of primitives or a packed byte array 'as done e.g. in PointCloud2'); samples larger than the 64 kB fragment size are split into UDP fragments and 'the loss of a fragment means the loss of the entire message', so big topics are where QoS, intra-process and shared memory are chosen deliberately."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the mechanism: it is the data-flow half of [[ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack]], its delivery guarantees are set per endpoint by [[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]], [[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]] and actions are built from the same typed messages, [[Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract]] is its main producer; decoupling producers from consumers through typed interfaces is [[Layering and abstraction]] applied horizontally, and a message with its header is a [[Protocol data unit, service data unit and control information]] in OSI terms."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-first-time-setup-guides.md
    source_confidence: solid
  - id: m1
    text: "'a subscriber that starts late can read the messages published before it joined, as from a log'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-quality-of-service.md
    source_confidence: solid
  - id: m2
    text: "'as long as the field names match, two nodes with different message definitions can talk on the same topic'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A team migrates a custom message that held an array of 500 small structs, each with a timestamp, from ROS 1 and finds the publisher stalling and ros2 topic hz under-reporting the rate. Explain what the serialiser is doing with that layout and how the standard point-cloud message avoids it."
  - lens: what_if
    text: "If two robots on the same network both run a driver publishing on the relative name scan, what decides whether their planners read each other's lidar, and what two mechanisms keep them apart?"
  - lens: why_not
    text: "Why not let publishers and subscribers agree on a JSON schema at runtime, as HTTP APIs do, instead of generating code from message files at build time?"
---

# Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL

**In one breath.** A topic is a named, typed channel: publishers write to it, subscribers read from it, and nobody knows who else is there. Most of the data on a robot moves this way.

**Why it exists.** You want to add a recorder, a viewer or a replacement driver without touching anything else. If publishers had to know their subscribers, every new tool would mean a code change. With anonymous publish-subscribe, every subscriber gets every sample, and the graph grows by just subscribing.

**How it works.** The channel is strongly typed in two senses. First, the `.msg`, `.srv` and `.action` files are a small interface definition language. C++ and Python types and per-vendor serialisation are generated from them, so a type mismatch simply never connects. Second, the standard messages carry fixed meaning: an IMU's angular velocity is in radians per second. No compiler checks that, which is why reusing `sensor_msgs` and `geometry_msgs` is a rule, not a style choice. Names are hierarchical and relative to the node's namespace, remapped at launch, and mapped to DDS topics with an `rt/` prefix.

**Where it breaks.** Size matters. Images and point clouds are megabytes. Samples over 64 kB are split into UDP fragments, and losing one fragment loses the whole sample. Arrays of nested messages serialise slowly. There is no log: a subscriber that joins late sees nothing, unless the publisher offers transient-local durability. And the publisher and subscriber must agree on [[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]], or they never connect. When you need a reply, use [[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]] instead.

**Nearest thing you already know.** It is a broker topic in Kafka or MQTT, with a schema registry. It stops there: there is no broker and no log, so no offsets, no consumer groups and no replay for late joiners, and the schema is generated code whose units and frames are a convention the compiler cannot check.

## Notes

The "two senses of strongly typed" wording is the documentation's own and is kept because interviewers ask for exactly that distinction.

## Sources

- [ROS 2 docs: topics, interfaces (msg/srv/action)](sources/ros2-and-autonomy/ros2-docs-basic-concepts.md)
- [ROS 2 design: topic and service name mapping to DDS](sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md)
- [ROS 2 docs: DDS tuning (serialisation of custom arrays)](sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md)
- [Fast DDS: large data rates (64 kB fragments)](sources/ros2-and-autonomy/dds-foundation-and-fastdds-discovery.md)
- [Nav2 setup guides: sensor messages and example rates](sources/ros2-and-autonomy/nav2-first-time-setup-guides.md)
