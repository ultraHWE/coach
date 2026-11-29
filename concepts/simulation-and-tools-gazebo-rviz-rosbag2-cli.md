---
slug: simulation-and-tools-gazebo-rviz-rosbag2-cli
name: "Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection"
subjects: [ros2-and-autonomy]
kind: tool
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[ROS time against wall time: use_sim_time, the /clock topic and stamped messages]]", "[[Launch: describing a system of processes with namespaces, remapping and events]]", "[[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]]"]
causes: []
neighbour: ["[[Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence]]", "[[URDF and xacro with robot_state_publisher: links, joints and the static part of the transform tree]]", "[[QoS mismatch: incompatible profiles connect nothing and say nothing]]", "[[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]"]
same_principle: []
analogy:
  - target: "[[Request logs and fixtures, a staging environment, and an admin dashboard: record traffic, replay it against the code, stand up a fake backend, inspect live state]]"
    breaks_where: "a bag replays stamped messages under a clock the player drives, so the replay is only faithful if every consumer follows that clock; the staging environment is a physics engine with its own middleware, bridged topic by topic, that publishes the clock and must run the robot's own description and plugins; and the dashboard subscribes like any node, so it is subject to QoS matching and to the same delays and can itself change the system's load"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what the four tools are for: rosbag2 is 'the tool for recording and playback of communications', 'a rosbag is simply a file full of timestamped messages' for reproducing a drive, sharing data and testing code against recorded sensors; the ros2 CLI introspects the live graph (node, topic, service, action, param, bag, lifecycle, doctor) through a daemon that caches discovery; RViz draws stamped data (frames, scans, clouds, maps, costmaps, paths, the robot model) in a chosen fixed frame; Gazebo is a physics simulator with sensor and actuator plugins that publishes what the hardware would, so the whole stack runs unchanged against a virtual robot."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-rosbag-and-cli.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a recorder and player for everything the robot said, a command line to peek at it, a 3D viewer, and a physics engine that stands in for the robot'"
  - id: c2
    slot: mechanism
    text: "Explains recording and replay: ros2 bag record subscribes to the chosen topics (and services with introspection enabled) like any node, writes serialised CDR samples with reception stamps into MCAP or SQLite, can split, compress, snapshot a ring buffer on a trigger and override QoS to match publishers; ros2 bag play republishes them in order at a chosen rate, can pause, step, seek and loop, and with --clock publishes /clock so nodes running use_sim_time experience the recorded time; a recording made with --use-sim-time 'will not write any messages' until the first /clock, and services replay as requests to a live server rather than as responses."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-rosbag-and-cli.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains simulation and its bridge: Gazebo loads an SDF world with a physics step (1 ms in the example), a real-time factor, and plugins for the robot's sensors (lidar, depth camera, IMU with noise) and drives (a diff-drive system that consumes a Twist and publishes odometry and TF); it has its own transport, so ros_gz_bridge maps named topics between Gazebo and ROS types in a YAML config, GZ_TO_ROS for sensors and clock, ROS_TO_GZ for commands, and may be composed into one container with Gazebo for intra-process delivery; the simulator publishes /clock, so every node is launched with use_sim_time true, and the same launch file switches between simulated and real hardware."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/gazebo-ros2-integration.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says the limits: a replay is not a re-run (the nodes recompute from recorded inputs, but anything that depended on their own earlier outputs, or on services and actions, is not reproduced), turtlesim 'is sensitive to small changes in the system's timing' and so is everything else; RViz is a subscriber, so it fails QoS matching like any node (best effort for sensors) and a remote RViz pulls megabytes of clouds across the link; the CLI's daemon caches a stale graph and must be restarted when the RMW changes; Gazebo's sensor models and physics step bound its fidelity, Nav2 notes it is 'troublesome' to mix bag data with simulation because the clock jumps, and a simulation that runs slower than real time (a low real-time factor) stretches every deadline silently."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-rosbag-and-cli.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the tools: all of them are nodes on [[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]] driven from [[Launch: describing a system of processes with namespaces, remapping and events]], replay and simulation own the clock of [[ROS time against wall time: use_sim_time, the /clock topic and stamped messages]], RViz and Gazebo consume [[URDF and xacro with robot_state_publisher: links, joints and the static part of the transform tree]], the viewer is the usual victim of [[QoS mismatch: incompatible profiles connect nothing and say nothing]], the tests of [[Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence]] run against the simulator, and on the embedded side the equivalent of the CLI and the bag is [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-first-time-setup-guides.md
    source_confidence: solid
  - id: m1
    text: "'playing back a bag reproduces exactly what the robot did, including its decisions'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-rosbag-and-cli.md
    source_confidence: solid
  - id: m2
    text: "'Gazebo nodes publish straight onto ROS topics; no bridge is involved'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/gazebo-ros2-integration.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A perception bug seen in the field cannot be reproduced from the recorded bag: the node runs, but its output differs from the logged output every time. List what a bag does and does not capture, and name two legitimate reasons the replay diverges that are not bugs in the node."
  - lens: what_if
    text: "If the simulator were slowed to a real-time factor of 0.2 by a heavy world, which of the stack's timing-dependent behaviours would still look correct in the simulation and fail on the real robot, and why does the clock abstraction hide the difference?"
  - lens: why_not
    text: "Why not test the navigation stack against recorded bags alone, which are real data, instead of maintaining a physics simulation?"
---

# Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection

**In one breath.** rosbag2 records and replays topics, the `ros2` command line pokes at the live graph, RViz draws what the robot thinks, and Gazebo fakes the world. Together they are how you debug a robot without the robot.

**Why it exists.** You cannot step through a robot in a debugger while it drives. You need to record what it saw and replay it, inspect the running graph, see frames and scans in 3D, and run the whole stack against a simulated world before touching hardware.

**How it works.** rosbag2 records chosen topics, and services if introspection is on, as timestamped serialised samples in MCAP or SQLite. It splits, compresses, overrides QoS and keeps a snapshot ring buffer. `ros2 bag play` republishes at a chosen rate, pausing, stepping and seeking, and can publish `/clock` so nodes on simulated time relive the recorded moment. The `ros2` CLI lists and echoes nodes, topics, services, actions and parameters through a daemon that caches discovery. RViz draws stamped data in a fixed frame: frames, scans, clouds, maps, paths, the robot model. It subscribes like any node. Gazebo runs an SDF world with a physics step and a real-time factor. Its sensor and drive plugins publish what the hardware would. It has its own transport, so `ros_gz_bridge` maps topics across from a YAML list. It publishes the clock, so the stack runs unchanged with `use_sim_time` true; see [[ROS time against wall time: use_sim_time, the /clock topic and stamped messages]].

**Where it breaks.** A replay recomputes from recorded inputs; it does not reproduce decisions or service exchanges. RViz is subject to QoS matching like any subscriber, and a viewer pulls megabytes across a link (see [[QoS mismatch: incompatible profiles connect nothing and say nothing]]). The CLI daemon goes stale when you change the RMW. And a slow simulation stretches every deadline without telling you.

**Nearest thing you already know.** It is request logs and fixtures, a staging environment and an admin dashboard. It stops where the clock and the bridge come in: replay is faithful only if every consumer follows the player's clock, staging is a physics engine bridged topic by topic, and the dashboard is itself a node that adds load.

## Notes

RViz has no concept page in the Jazzy documentation; its behaviour is taken from the tf2 and Nav2 setup tutorials that use it. Gazebo pages are the Harmonic documentation, the version paired with Jazzy by REP 2000.

## Sources

- [ROS 2 docs: recording and playing back data, CLI; rosbag2 README](sources/ros2-and-autonomy/ros2-docs-rosbag-and-cli.md)
- [Gazebo: ROS 2 integration, bridge, SDF worlds](sources/ros2-and-autonomy/gazebo-ros2-integration.md)
- [Nav2 setup guides: simulating odometry and sensors, visualising in RViz](sources/ros2-and-autonomy/nav2-first-time-setup-guides.md)
- [ROS 2 docs: tf2 tutorials (view_frames, tf2_echo, rviz2)](sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md)
