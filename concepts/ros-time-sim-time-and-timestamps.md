---
slug: ros-time-sim-time-and-timestamps
name: "ROS time against wall time: use_sim_time, the /clock topic and stamped messages"
subjects: [ros2-and-autonomy]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]]", "[[Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks]]"]
causes: []
neighbour: ["[[tf2: the time-buffered tree of coordinate frames and lookups at any time]]", "[[Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection]]", "[[Clocks, oscillators and the PLL]]", "[[Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent]]"]
same_principle: []
analogy:
  - target: "[[Injecting a clock into a service so tests can freeze or fast-forward time, plus NTP so that servers agree on timestamps]]"
    breaks_where: "the injected clock is system-wide and arrives as messages on a topic, so every node's idea of 'now' lags the source by the network latency times the playback speed, time may pause and jump backwards and code must survive that, and a node that forgot the switch (use_sim_time false) mixes wall-clock stamps into a graph running on simulated time and breaks every age comparison without any error"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why time is abstracted: 'many robotics algorithms inherently rely on timing as well as synchronization', every stamped message carries the time of the measurement so consumers can align data from different sensors and machines, and when 'playing back logged data' or 'running logged data against a simulated robot' the system must follow a clock that can run faster, slower, pause or step, because 'if the sensor data is out of synchronization with the rest of the system it will break many algorithms'; so three clocks are offered, system, steady and ROS time."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the robot has its own clock that can be the wall clock, or a clock the simulator or a recording drives, and everyone must use the same one'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism: ROS time 'will report the same as system time when a ROS time source is not active', but when the parameter use_sim_time is true the node subscribes to /clock, published by one source (the simulator or rosbag play), and every now(), timer and sleep follows the latest received value; 'a time value of zero should be considered an error meaning that time is uninitialized', a backwards jump invokes registered callbacks that must finish before new time is reported, and no interpolation is done between ticks because a pause would break any extrapolation."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains stamped messages and cross-machine synchronisation: a header carries a stamp and a frame_id, consumers compare stamps across topics rather than arrival times, so machines must agree on wall time (the design requires 'a synchronized system clock' across the network and recommends NTP for integrating GPS time rather than a custom source, micro-ROS lists NTP/PTP for its host sync), and a bag recorded with --use-sim-time 'will not write any messages' until the first /clock arrives, because stamps at zero followed by stamps at N would be unplayable."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-rosbag-and-cli.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says what breaks and why it is silent: a node without use_sim_time in a simulated system stamps with wall time, so its data looks hours away from everyone else's and transform lookups and message filters discard it; two machines whose clocks differ by a second make every stamped sample look stale or future to the other; lifespan QoS 'relies on the sender and receiving applications having their clocks sufficiently synchronized'; and drivers that must wait on hardware timeouts should use steady time internally and translate to ROS time at the interface, because ROS time can stop."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the mechanism: /clock is a topic of [[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]] and use_sim_time a parameter of [[Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks]]; [[tf2: the time-buffered tree of coordinate frames and lookups at any time]] indexes every transform by this time, [[Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection]] are its sources, machines in [[Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent]] must synchronise their wall clocks, and the reason they drift apart is [[Clocks, oscillators and the PLL]]: each computer's time is counted by its own oscillator."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
  - id: m1
    text: "'setting use_sim_time on the simulator is enough; the other nodes pick up simulated time automatically'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
  - id: m2
    text: "'messages are ordered by their arrival time at the subscriber, so clock differences between machines do not matter'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A perception node works on the robot but, when the team replays a recorded drive at double speed, it reports every scan as too old and processes nothing. Give two hypotheses about which clock each side is using and the cheapest check for each."
  - lens: what_if
    text: "If the simulator paused for twenty seconds while a planner was waiting on a transform with a short timeout, what does the planner experience, and what would it experience if it had used the wall clock instead?"
  - lens: why_not
    text: "Why not let every node simply read the operating system clock, as a web service does, and have the simulator run in real time so that nothing needs a second clock?"
---

# ROS time against wall time: use_sim_time, the /clock topic and stamped messages

**In one breath.** ROS 2 nodes ask a ROS clock for "now", and with `use_sim_time` on, that clock follows the `/clock` topic from a simulator or a bag. Forget the switch on one node and its stamps are hours off from everyone else's.

**Why it exists.** Robotics algorithms line data up by when it was measured, not when it arrived. So every stamped message carries a time and a frame, and machines in one graph must agree on wall time through NTP or PTP. On top of that, you want to replay a recording or run a simulation faster, slower, paused or stepped, and have the whole system follow.

**How it works.** Set the parameter `use_sim_time` to true, and a node's `now()`, timers and sleeps follow the latest value received on `/clock`. The simulator publishes it, or `ros2 bag play` does. Time zero means not yet initialised. A backwards jump fires callbacks, and they must finish before the new time is reported. Nothing interpolates between ticks, because a pause would break it. There are three clocks, each for a reason. Steady time is for hardware timeouts that must keep running when ROS time stops. System time is the wall. ROS time is for everything compared across nodes.

**Where it breaks.** The failures are silent. One node without `use_sim_time` stamps its data hours away from the rest, and every age check downstream throws it away, for instance in [[tf2: the time-buffered tree of coordinate frames and lookups at any time]]. Two machines a second apart make each other's samples look stale or from the future. QoS lifespan has the same dependence on synchronised clocks. And because `/clock` arrives as messages, every node's "now" lags the source a little and may pause or jump backwards; code must survive that.

**Nearest thing you already know.** It is an injected clock for tests, plus NTP so servers agree. It stops there: the injected clock is system-wide and arrives over a lagging topic, and it may stop or jump backwards while the system runs.

## Notes

The Clock and Time design article (2018) is the specification; the rosbag2 README gives the --use-sim-time behaviour; the lifespan clock dependency is quoted from the DDS specification text in the QoS design article.

## Sources

- [ROS 2 design: clock and time](sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md)
- [rosbag2 README: simulation time while recording](sources/ros2-and-autonomy/ros2-docs-rosbag-and-cli.md)
- [ROS 2 design: QoS lifespan and clock synchronisation](sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md)
- [micro-ROS: time sync to host (NTP/PTP)](sources/ros2-and-autonomy/micro-ros-documentation.md)
