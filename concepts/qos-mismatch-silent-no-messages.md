---
slug: qos-mismatch-silent-no-messages
name: "QoS mismatch: incompatible profiles connect nothing and say nothing"
subjects: [ros2-and-autonomy, autonomous-edge-systems]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]]"]
causes: []
neighbour: ["[[Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection]]", "[[Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract]]", "[[Head-of-line blocking]]"]
same_principle: []
analogy:
  - target: "[[An HTTP client whose Accept header the server cannot satisfy]]"
    breaks_where: "HTTP answers 406 and the client logs it; a QoS mismatch produces no connection, no error, no log line and no exception, the topic shows a publisher and a subscriber in the tools, and the only evidence is an absence of messages plus an incompatible-QoS event that nobody receives unless a callback was registered for it"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the failure precisely: 'in ROS 1, any publisher and subscriber with the same message type on the same topic would be connected', but in ROS 2 a subscription requesting a stricter policy than the publisher offers (reliable against best effort, transient local against volatile, a deadline or lease shorter than offered) is never matched, and 'when connections are not made, no messages will be passed'; nothing fails loudly, which is why it is the first hypothesis when a node sees a publisher on ros2 topic info but receives nothing."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-quality-of-service.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'if the listener asks for more than the talker promises, they are never introduced, and nobody tells you'"
  - id: c2
    slot: mechanism
    text: "Explains the common ways it arises: a sensor driver publishes with the sensor-data profile (best effort) and a consumer subscribes with the default (reliable); a map or robot_description is published transient local and a viewer or rosbag subscribes volatile, or the reverse, so the late joiner gets nothing; a recording played back by rosbag2 re-offers the recorded profile unless overridden; RViz's displays default to reliable, which is why the setup guide tells the reader to 'set the Reliability Policy in RViz to Best Effort' before a lidar scan appears; and per-vendor defaults differ when 'system default' is chosen."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-first-time-setup-guides.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains how it is detected and why detection is opt-in: the middleware raises QoS events, 'offered incompatible QoS' on the publisher and 'requested incompatible QoS' on the subscription, and matched events on connect and disconnect, but each is delivered only to a callback the developer registered; from the outside, ros2 topic info -v shows each endpoint's QoS so the two sides can be compared by hand, and a rosbag or RViz subscriber can be given a QoS override file or an explicit profile to match the publisher rather than the publisher being changed."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-rosbag-and-cli.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says what the rule is for and what it prevents being hidden: because the offered profile is the publisher's promise, letting a reliable subscriber connect to a best-effort publisher would silently give it less than it asked for, so refusing the match is the honest behaviour; the price is that the mismatch must be caught by people or events rather than by a failed call, and the design's own remark that the incompatibility is 'something new to be aware of when using ROS 2' is a warning that interviewers test."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-quality-of-service.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the failure: it is the negative space of [[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]], it is met most often at the seam between [[Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract]] (best effort) and consumers with default settings, and through the tools of [[Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection]], whose displays and recordings carry their own profiles; it differs from [[Head-of-line blocking]] in that nothing is queued behind anything, the channel simply does not exist."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-quality-of-service.md
    source_confidence: solid
  - id: m1
    text: "'a subscriber with reliable QoS can read a best-effort publisher, it just might lose some messages'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-quality-of-service.md
    source_confidence: solid
  - id: m2
    text: "'if the QoS profiles were incompatible the node would throw an exception at subscribe time'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-quality-of-service.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "ros2 topic info shows one publisher and one subscriber on /scan, ros2 topic echo prints scans, the subscribing node's callback never runs and its log is empty. Give two hypotheses, the cheapest check for each, and say which one the echo result already rules out."
  - lens: what_if
    text: "If the middleware were changed to connect any pair with the same type and let the stricter side simply get what the looser side offers, what guarantee would be silently broken and who would be harmed?"
  - lens: why_not
    text: "Why not make the subscriber side always win by having the publisher upgrade its offer to whatever the strictest subscriber requests?"
---

# QoS mismatch: incompatible profiles connect nothing and say nothing

**In one breath.** If a subscriber asks for stricter QoS than the publisher offers, ROS 2 never connects them, and nothing tells you. Both show up in the tools, and no messages flow.

**Why it exists.** In ROS 1, a publisher and a subscriber of the same type on the same topic always connected. ROS 2 added [[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]], and with it a rule. Letting a reliable subscriber hook up to a best-effort publisher would quietly give it less than it asked for. So the pair is refused instead.

**How it works.** The subscription requests a minimum and the publisher offers a maximum. If any requested policy is stricter than the offer, the pair is never matched. Reliable against best effort fails. Transient local against volatile fails. A deadline or lease shorter than offered fails. Nothing breaks loudly: `ros2 topic list` and `ros2 topic info` show both endpoints, no exception is raised, and the only signal is an incompatible-QoS event. That event reaches your code only if you registered a callback for it.

**Where it breaks.** It bites at the seams. A sensor driver on the best-effort sensor-data profile meets a consumer on the reliable default. A transient-local map meets a volatile viewer or recorder. RViz displays default to reliable, so a best-effort lidar shows nothing until you switch the display to best effort. A bag replays the profile it recorded. The check is `ros2 topic info -v` on both sides, then a QoS override on the consumer. Tools like rosbag2 and RViz let you override; see [[Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection]].

**Nearest thing you already know.** It is an HTTP client sending an Accept header the server cannot satisfy. It stops at the error: HTTP answers 406 and the client logs it, while ROS 2 gives you no connection, no error and no log line, only silence.

## Notes

Nothing conflicting between sources. The RViz best-effort step is quoted from the Nav2 sensor setup guide because it is the most common first encounter with the failure.

## Sources

- [ROS 2 docs: QoS compatibility tables and QoS events](sources/ros2-and-autonomy/ros2-docs-quality-of-service.md)
- [Nav2 setup guides: setting RViz reliability to best effort for a lidar](sources/ros2-and-autonomy/nav2-first-time-setup-guides.md)
- [rosbag2 README: overriding QoS profiles for recording and playback](sources/ros2-and-autonomy/ros2-docs-rosbag-and-cli.md)
