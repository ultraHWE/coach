---
subject: ros2-and-autonomy
date: 2026-10-13
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: approved, note: "per-item decisions in 2026-10-13-ros2-and-autonomy.md"}
---

---
subject: ros2-and-autonomy
date: 2026-10-13
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: deferred, note: "per-item decisions in graph-reviews/2026-10-13-ros2-and-autonomy.md"}
---

# Proposal: ros2-and-autonomy (ROS 2 and robot autonomy, for a software engineer coming from backend and frontend work)

Researcher proposal, 2026-10-13. 30 concepts, 224 proposed links (185 from the new concepts' frontmatter, 39 reverse links from existing concepts; 91 cross-topic), 23 cached sources under `sources/ros2-and-autonomy/`. Everything is `confirmed: false`; nothing is used for gating or scheduling until the user approves. No existing file under `concepts/` was modified; links from existing concepts to new ones live only in `inbox/links-ros2-and-autonomy.yaml`. Nothing was written to `links.yaml`, `schedule.json` or `attempts/`.

The subject is taught at ROS 2 Jazzy (LTS, May 2024 to May 2029) with Kilted (May 2025) where it differs; ROS 1 appears only as the history that explains why DDS, lifecycle nodes and per-node parameters exist. Every concept body names the nearest backend or frontend idea and the point where the mapping breaks, as an `analogy` entry with `breaks_where`; the analogy targets are not concepts, so they are not in the links file.

## Sources

| file | title | kind |
| --- | --- | --- |
| sources/ros2-and-autonomy/behaviortree-cpp-introduction.md | BehaviorTree.CPP: Introduction to BTs (tick, SUCCESS/FAILURE/RUNNING, node types, Sequence, Fallback, decorators) and the library README | primary (project README/docs) |
| sources/ros2-and-autonomy/dds-foundation-and-fastdds-discovery.md | DDS Foundation: What is DDS? (data centricity, global data space, QoS, dynamic discovery, security); OMG DDS 1.4 and DDSI-RTPS 2.5 specification pages (abstracts and dates); eProsima Fast DDS documentation: discovery phases and mechanisms, SIMPLE discovery (SPDP/SEDP, initial announcements, initial peers), lease duration, large data rates (fragmentation, socket buffers, flow control) | primary (OMG portal and Fast DDS vendor docs) |
| sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md | ROS 2 design articles: Actions, QoS policies, QoS deadline/liveliness/lifespan, Topic and service name mapping to DDS, Parameter API design, Intra-process communications, Zero copy via loaned messages, ROS 2 DDS-Security integration | primary |
| sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md | ROS 2 design articles: Clock and Time, Managed nodes (node lifecycle), Introduction to Real-time Systems, Proposal for implementation of real-time systems; ROS 2 documentation: Understanding real-time programming (pendulum demo) | primary |
| sources/ros2-and-autonomy/design-ros2-why-dds-and-rmw.md | ROS 2 design articles: Why ROS 2?, ROS on DDS, ROS 2 middleware interface (rmw), Node to Participant mapping, Changes between ROS 1 and ROS 2 | primary |
| sources/ros2-and-autonomy/gazebo-ros2-integration.md | Gazebo documentation (Harmonic): ROS 2 integration overview (launch, ros_gz bridge, composition), use ROS 2 to interact with Gazebo (bridge syntax, YAML config, QoS overrides, simulation interfaces), SDF worlds (physics step, real time factor); ROS 2 docs: setting up a robot simulation (Gazebo) | primary |
| sources/ros2-and-autonomy/micro-ros-documentation.md | micro-ROS documentation: features and architecture, Micro XRCE-DDS middleware (client-agent), why an RTOS, client library (rcl + rclc), ROS 2 feature comparison, comparison to related approaches, execution management (rclc executor, excerpt) | primary |
| sources/ros2-and-autonomy/nav2-configuration-guide.md | Nav2 configuration guide: costmap 2D, inflation layer, obstacle layer, AMCL, behavior server, map server, BT navigator, planner server, controller server, lifecycle manager, NavFn, Smac planners, DWB; the tuning guide | primary |
| sources/ros2-and-autonomy/nav2-first-time-setup-guides.md | Nav2 first-time robot setup guides: transformations, URDF, odometry, smoothing odometry with robot_localization, sensors, mapping and localization, footprint | primary |
| sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md | Nav2 documentation: overview, navigation concepts (ROS 2 actions and lifecycle, behavior trees, navigation servers, state estimation, environmental representation), Nav2 behavior trees, Nav2-specific BT nodes, detailed walkthrough of the default navigate-to-pose tree | primary |
| sources/ros2-and-autonomy/reps-103-105-144-2000.md | ROS Enhancement Proposals: REP 103 (units and coordinate conventions), REP 105 (coordinate frames for mobile platforms), REP 144 (package naming), REP 2000 (releases and target platforms, excerpt) | primary |
| sources/ros2-and-autonomy/robot-localization-documentation.md | robot_localization documentation: overview, state estimation nodes (ekf and ukf, frames, sensor configuration, covariance), preparing sensor data | primary |
| sources/ros2-and-autonomy/ros2-control-documentation.md | ros2_control documentation: getting started (architecture: controller manager, resource manager, controllers, hardware components, URDF description), controller manager (determinism, real-time settings, errors, spawner), hardware interface types; ros2_control_demos README | primary |
| sources/ros2-and-autonomy/ros2-docs-basic-concepts.md | ROS 2 documentation (Jazzy): basic concepts - nodes, topics, services, actions, parameters, interfaces, discovery, launch, client libraries, command-line tools | primary |
| sources/ros2-and-autonomy/ros2-docs-build-system-workspaces-and-releases.md | ROS 2 documentation (Jazzy): the build system (ament, colcon, package.xml), creating a workspace (underlay and overlay), creating a package, using colcon, cross-compilation, distributions and their cadence, feature status | primary |
| sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md | ROS 2 documentation (Jazzy): the ROS_DOMAIN_ID and port arithmetic, different middleware vendors (RMW), internal interfaces (rcl, rmw, rosidl), security concept, security tutorial (SROS2 keystore and enclaves), DDS tuning (fragments, socket buffers) | primary |
| sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md | ROS 2 documentation (Jazzy): executors and callback groups, composition and component containers, intra-process communication demo, synchronous versus asynchronous service clients | primary |
| sources/ros2-and-autonomy/ros2-docs-launch-lifecycle-and-testing.md | ROS 2 documentation (Jazzy): launch (concept, creating launch files, integrating into packages), node arguments and remapping, managed (lifecycle) nodes example, testing and launch_testing integration tests; launch architecture and launch_testing README | primary |
| sources/ros2-and-autonomy/ros2-docs-quality-of-service.md | ROS 2 documentation (Jazzy): Quality of Service settings (policies, profiles, request-offered compatibility, QoS events) and the QoS demo | primary |
| sources/ros2-and-autonomy/ros2-docs-rosbag-and-cli.md | ROS 2 documentation (Jazzy): recording and playing back data (ros2 bag, topics and services); rosbag2 README (recording, playback, simulation time, QoS overrides, composition, storage plugins) | primary |
| sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md | ROS 2 documentation (Jazzy): tf2 concept, tf2 tutorials (introduction, time, time travel, debugging), URDF with robot_state_publisher, xacro, movable joints; tf2 and robot_state_publisher package READMEs | primary |
| sources/ros2-and-autonomy/slam-toolbox-and-rmw-zenoh-readmes.md | SLAM Toolbox README (pose-graph SLAM, lifelong mapping, localization mode, API) and rmw_zenoh README (Zenoh router, discovery without multicast, shared memory, known issues) | primary (project README/docs) |
| sources/ros2-and-autonomy/wikipedia-localisation-estimation-and-control.md | Wikipedia bundle: Monte Carlo localization, Occupancy grid mapping, Dead reckoning, Simultaneous localization and mapping, Odometry, Extended Kalman filter, Behavior tree (robotics and control), PID controller, Data Distribution Service | secondary |

All docs.ros.org pages were fetched as the Jazzy branch of `ros2/ros2_documentation` on GitHub (the website itself serves a bot wall to non-browser clients); Nav2 pages from the `rolling` branch of `ros-navigation/docs.nav2.org`; design.ros2.org, micro-ROS, Gazebo, ros2_control, robot_localization, SLAM Toolbox, rmw_zenoh and BehaviorTree.CPP from their own repositories or sites. Each cached file lists every page it bundles with its URL, and each `## section` names its source page.

## Concepts

| slug | name | kind | layer | is-a | part-of | requires | source confidence | criteria (must_not) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ros2-computation-graph | ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack | definition | black_box | - | - | layering-and-abstraction | solid | 5 (2) |
| packages-colcon-testing-and-distributions | Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence | tool | black_box | - | - | ros2-computation-graph, launch-files-namespaces-and-remapping, ros-domain-id-and-discovery-storms | solid | 5 (2) |
| nodes-callbacks-and-executors | Nodes, callbacks, callback groups and executors: why one slow callback stalls a node | mechanism | black_box | - | - | ros2-computation-graph | solid | 5 (2) |
| composition-and-intra-process-communication | Composition and intra-process communication: process layout as a deploy-time choice | trade_off | black_box | - | - | nodes-callbacks-and-executors, topics-and-typed-messages | solid | 5 (2) |
| topics-and-typed-messages | Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL | mechanism | black_box | - | - | ros2-computation-graph | solid | 5 (2) |
| dds-rtps-and-the-rmw-layer | DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors | protocol | black_box | - | - | topics-and-typed-messages, udp-datagram-service | solid | 5 (2) |
| ros-domain-id-and-discovery-storms | The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt | failure_mode | black_box | - | - | dds-rtps-and-the-rmw-layer, ports-and-demultiplexing | solid | 5 (2) |
| qos-policies-and-request-offered-compatibility | Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match | mechanism | black_box | - | - | topics-and-typed-messages, dds-rtps-and-the-rmw-layer | solid | 5 (2) |
| qos-mismatch-silent-no-messages | QoS mismatch: incompatible profiles connect nothing and say nothing | failure_mode | black_box | - | - | qos-policies-and-request-offered-compatibility | solid | 5 (2) |
| services-as-rpc-and-the-deadlock-trap | Services: request-reply as RPC, and why a blocking call inside a callback deadlocks | mechanism | black_box | - | - | nodes-callbacks-and-executors, topics-and-typed-messages | solid | 5 (2) |
| actions-goal-feedback-result-cancel | Actions: long-running goals with feedback, result, cancellation and preemption | mechanism | black_box | - | - | services-as-rpc-and-the-deadlock-trap | solid | 5 (2) |
| parameters-declared-yaml-and-callbacks | Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks | mechanism | black_box | - | - | services-as-rpc-and-the-deadlock-trap, ros2-computation-graph | solid | 5 (2) |
| launch-files-namespaces-and-remapping | Launch: describing a system of processes with namespaces, remapping and events | tool | black_box | - | - | parameters-declared-yaml-and-callbacks, ros2-computation-graph | solid | 5 (2) |
| lifecycle-nodes-and-bringup-order | Managed lifecycle nodes: the state machine, the bond, and why bringup order matters | mechanism | black_box | - | - | launch-files-namespaces-and-remapping, nodes-callbacks-and-executors | solid | 5 (2) |
| ros-time-sim-time-and-timestamps | ROS time against wall time: use_sim_time, the /clock topic and stamped messages | mechanism | black_box | - | - | topics-and-typed-messages, parameters-declared-yaml-and-callbacks | solid | 5 (2) |
| tf2-transform-tree-and-time-travel | tf2: the time-buffered tree of coordinate frames and lookups at any time | data_structure | black_box | - | - | topics-and-typed-messages, ros-time-sim-time-and-timestamps | solid | 5 (2) |
| rep-105-frames-map-odom-base-link | REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees on | definition | black_box | - | - | tf2-transform-tree-and-time-travel | solid | 5 (2) |
| urdf-robot-description-and-robot-state-publisher | URDF and xacro with robot_state_publisher: links, joints and the static part of the transform tree | component | black_box | - | - | tf2-transform-tree-and-time-travel, parameters-declared-yaml-and-callbacks | solid | 5 (2) |
| autonomy-pipeline-sense-to-act | The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces | design_pattern | black_box | - | - | ros2-computation-graph, topics-and-typed-messages | solid | 5 (2) |
| sensors-drivers-and-sensor-msgs | Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract | component | black_box | - | autonomy-pipeline-sense-to-act | topics-and-typed-messages, qos-policies-and-request-offered-compatibility, rep-105-frames-map-odom-base-link | solid | 5 (2) |
| odometry-and-sensor-fusion-ekf | Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters | mechanism | black_box | - | autonomy-pipeline-sense-to-act | sensors-drivers-and-sensor-msgs, rep-105-frames-map-odom-base-link | solid | 5 (2) |
| slam-and-amcl-localisation-on-a-map | SLAM and AMCL as black boxes: build the occupancy grid, then localise on it | mechanism | black_box | - | autonomy-pipeline-sense-to-act | odometry-and-sensor-fusion-ekf, rep-105-frames-map-odom-base-link | solid | 5 (2) |
| costmaps-and-inflation | Costmaps: layered occupancy grids with inflation as the planner's world model | data_structure | black_box | - | autonomy-pipeline-sense-to-act | slam-and-amcl-localisation-on-a-map, sensors-drivers-and-sensor-msgs | solid | 5 (2) |
| nav2-behaviour-tree-planner-controller-recovery | Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers | design_pattern | black_box | - | autonomy-pipeline-sense-to-act | costmaps-and-inflation, actions-goal-feedback-result-cancel, lifecycle-nodes-and-bringup-order | solid | 5 (2) |
| ros2-control-and-the-control-loop | ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not | component | black_box | - | autonomy-pipeline-sense-to-act | urdf-robot-description-and-robot-state-publisher, lifecycle-nodes-and-bringup-order, real-time-against-best-effort-and-the-latency-budget | solid | 5 (2) |
| real-time-against-best-effort-and-the-latency-budget | Real-time means bounded, not fast: deadlines, jitter, the end-to-end latency budget and keeping best-effort work off the real-time path | principle | black_box | - | - | nodes-callbacks-and-executors, dds-rtps-and-the-rmw-layer | solid | 5 (2) |
| multi-machine-graphs-and-micro-ros | Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent | component | black_box | - | - | dds-rtps-and-the-rmw-layer, ros-domain-id-and-discovery-storms, microcontroller-as-a-system | solid | 5 (2) |
| sros2-and-dds-security | SROS2: DDS security plugins and enclaves, and why an open domain on a shared network is a risk | mechanism | black_box | - | - | dds-rtps-and-the-rmw-layer, ros-domain-id-and-discovery-storms | solid | 5 (2) |
| simulation-and-tools-gazebo-rviz-rosbag2-cli | Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection | tool | black_box | - | - | ros-time-sim-time-and-timestamps, launch-files-namespaces-and-remapping, topics-and-typed-messages | solid | 5 (2) |
| executor-starvation-and-message-loss-under-load | Executor starvation and message loss under load: slow callbacks, full queues, UDP fragments and socket buffers | failure_mode | black_box | - | - | nodes-callbacks-and-executors, qos-policies-and-request-offered-compatibility, dds-rtps-and-the-rmw-layer | solid | 5 (2) |

Every concept has five positive criteria across the four slots (one problem, two mechanism, one limits, one connection; the second mechanism entry carries the transfer-bearing half of the mechanism), two `must_not` entries phrased as the wrong belief, three sample prompts (`scenario`, `what_if`, `why_not`) checked against `coach/question-quality-gate.md`, and an `audience_variant` on the problem criterion where a newcomer's wording is legitimately different from an engineer's. All thirty are `layer: black_box`, `state: unseen`, `criteria_version: 1`.

### How the subject hangs together

The root is `ros2-computation-graph`: ROS 2 is a middleware (DDS behind an `rmw` layer), a set of conventions (REP 103 and 105 frames and units, `sensor_msgs`, lifecycle, QoS profiles) and tooling. Three groups hang from it.

1. **The communication model** (`nodes-callbacks-and-executors`, `topics-and-typed-messages`, `services-as-rpc-and-the-deadlock-trap`, `actions-goal-feedback-result-cancel`, `parameters-declared-yaml-and-callbacks`, `composition-and-intra-process-communication`) over **the transport** (`dds-rtps-and-the-rmw-layer`, `ros-domain-id-and-discovery-storms`, `qos-policies-and-request-offered-compatibility`, `sros2-and-dds-security`, `multi-machine-graphs-and-micro-ros`). Two failure modes sit on it: `qos-mismatch-silent-no-messages` and `executor-starvation-and-message-loss-under-load`.
2. **System assembly and time** (`launch-files-namespaces-and-remapping`, `lifecycle-nodes-and-bringup-order`, `ros-time-sim-time-and-timestamps`, `tf2-transform-tree-and-time-travel`, `rep-105-frames-map-odom-base-link`, `urdf-robot-description-and-robot-state-publisher`, `packages-colcon-testing-and-distributions`, `simulation-and-tools-gazebo-rviz-rosbag2-cli`).
3. **The autonomy pipeline** (`autonomy-pipeline-sense-to-act` as the `part_of` parent of `sensors-drivers-and-sensor-msgs`, `odometry-and-sensor-fusion-ekf`, `slam-and-amcl-localisation-on-a-map`, `costmaps-and-inflation`, `nav2-behaviour-tree-planner-controller-recovery`, `ros2-control-and-the-control-loop`), with `real-time-against-best-effort-and-the-latency-budget` as the principle that separates the control loop from everything else.

The `requires` edges always point from the higher-level concept to the lower one (pipeline stages require their inputs; transport concepts require topics; the root requires only the existing `layering-and-abstraction`), which is what keeps the graph acyclic; see the check below.

## Links

| id | from | to | type | justification |
| --- | --- | --- | --- | --- |
| ra1 | actions-goal-feedback-result-cancel | services-as-rpc-and-the-deadlock-trap | requires | an action is built from three services and two topics; its request-reply halves are services |
| ra2 | actions-goal-feedback-result-cancel | nav2-behaviour-tree-planner-controller-recovery | neighbour | Nav2's servers are action servers; NavigateToPose is the canonical long-running goal |
| ra3 | actions-goal-feedback-result-cancel | lifecycle-nodes-and-bringup-order | neighbour | an inactive lifecycle node rejects goals; action availability depends on bringup state |
| ra4 | autonomy-pipeline-sense-to-act | ros2-computation-graph | requires | the pipeline is the computation graph seen by stage; nodes and topics are its vocabulary |
| ra5 | autonomy-pipeline-sense-to-act | topics-and-typed-messages | requires | every stage boundary is a typed topic carrying sensor_msgs, nav_msgs or geometry_msgs |
| ra6 | autonomy-pipeline-sense-to-act | real-time-against-best-effort-and-the-latency-budget | neighbour | the sensor-to-actuator path through the pipeline is the latency budget's subject |
| ra7 | autonomy-pipeline-sense-to-act | nav2-behaviour-tree-planner-controller-recovery | neighbour | Nav2 is the plan-and-control stages of the pipeline as one packaged stack |
| ra8 | autonomy-pipeline-sense-to-act | hardware-abstraction-layers | neighbour | the pipeline's stages map onto hardware-boot-OS-application layering with drivers at the bottom |
| ra9 | autonomy-pipeline-sense-to-act | layering-and-abstraction | same_principle | each stage consumes one abstraction and produces the next; layering applied to data flow (principle: layering-and-abstraction) |
| ra10 | composition-and-intra-process-communication | nodes-callbacks-and-executors | requires | composing nodes in one process means sharing one executor; thread and group rules apply |
| ra11 | composition-and-intra-process-communication | topics-and-typed-messages | requires | intra-process delivery is a topic optimisation; the publish-subscribe contract is unchanged |
| ra12 | composition-and-intra-process-communication | launch-files-namespaces-and-remapping | neighbour | containers and ComposableNode are launch constructs; process layout is decided there |
| ra13 | composition-and-intra-process-communication | simulation-and-tools-gazebo-rviz-rosbag2-cli | neighbour | the bag player and the Gazebo bridge are offered as composable nodes for the same reason |
| ra14 | composition-and-intra-process-communication | dma | neighbour | both remove a copy from a data path; unique_ptr handover is the software analogue of a DMA transfer |
| ra15 | costmaps-and-inflation | slam-and-amcl-localisation-on-a-map | requires | the static layer is the SLAM map and the global costmap lives in the map frame AMCL maintains |
| ra16 | costmaps-and-inflation | sensors-drivers-and-sensor-msgs | requires | obstacle and voxel layers are fed by LaserScan and PointCloud2 topics |
| ra17 | costmaps-and-inflation | autonomy-pipeline-sense-to-act | part_of | the costmap is the map stage's output consumed by the plan stage |
| ra18 | costmaps-and-inflation | nav2-behaviour-tree-planner-controller-recovery | neighbour | planner and controller servers each own a costmap; inflation decides their paths |
| ra19 | costmaps-and-inflation | urdf-robot-description-and-robot-state-publisher | neighbour | the robot footprint or radius used for inflation comes from the robot's geometry |
| ra20 | dds-rtps-and-the-rmw-layer | topics-and-typed-messages | requires | DDS is the transport under topics; a ROS topic is a DDS topic with a mangled name |
| ra21 | dds-rtps-and-the-rmw-layer | udp-datagram-service | requires | RTPS runs over UDP datagrams; discovery is multicast and data is unicast UDP |
| ra22 | dds-rtps-and-the-rmw-layer | ros-domain-id-and-discovery-storms | neighbour | domain IDs and participants are DDS entities; discovery cost is a DDS property |
| ra23 | dds-rtps-and-the-rmw-layer | qos-policies-and-request-offered-compatibility | neighbour | QoS policies are DDS policies surfaced through rmw |
| ra24 | dds-rtps-and-the-rmw-layer | tcp-vs-udp-choice | neighbour | DDS chose UDP and rebuilt reliability in RTPS; the same trade-off one layer up |
| ra25 | dds-rtps-and-the-rmw-layer | transport-layer | neighbour | RTPS is a transport-like layer (sequencing, heartbeats, acks) above UDP |
| ra26 | dds-rtps-and-the-rmw-layer | retransmission-timeout | neighbour | RTPS reliable writers use heartbeat and acknack timers; a retransmission scheme like TCP's |
| ra27 | dds-rtps-and-the-rmw-layer | layering-and-abstraction | same_principle | rmw is a layer boundary that lets vendors be swapped without touching user code (principle: layering-and-abstraction) |
| ra28 | executor-starvation-and-message-loss-under-load | nodes-callbacks-and-executors | requires | the starvation half is executor scheduling: round-robin over a stale ready set |
| ra29 | executor-starvation-and-message-loss-under-load | qos-policies-and-request-offered-compatibility | requires | history depth and reliability decide whether loss shows as drops or as stalls |
| ra30 | executor-starvation-and-message-loss-under-load | dds-rtps-and-the-rmw-layer | requires | fragmentation, socket buffers and writer history are DDS and RTPS mechanisms |
| ra31 | executor-starvation-and-message-loss-under-load | head-of-line-blocking | neighbour | a slow callback holding the executor blocks unrelated topics; head-of-line blocking in the executor |
| ra32 | executor-starvation-and-message-loss-under-load | mss-and-path-mtu | neighbour | 64 kB RTPS fragments over 1500-byte MTU; one lost fragment loses the sample |
| ra33 | executor-starvation-and-message-loss-under-load | sliding-window-flow-control | neighbour | the bounded history is a receiver window with no back-pressure to the sender |
| ra34 | executor-starvation-and-message-loss-under-load | loss-as-congestion-signal | neighbour | reliable retransmission under loss consumes the bandwidth that caused the loss; TCP's lesson repeated |
| ra35 | executor-starvation-and-message-loss-under-load | composition-and-intra-process-communication | neighbour | intra-process delivery is the remedy that removes the network from the path |
| ra36 | launch-files-namespaces-and-remapping | parameters-declared-yaml-and-callbacks | requires | launch is where parameter YAML files are handed to nodes |
| ra37 | launch-files-namespaces-and-remapping | ros2-computation-graph | requires | launch builds the graph: processes, names, namespaces |
| ra38 | launch-files-namespaces-and-remapping | lifecycle-nodes-and-bringup-order | neighbour | lifecycle transitions are driven from launch events or a manager started by launch |
| ra39 | launch-files-namespaces-and-remapping | composition-and-intra-process-communication | neighbour | launch decides which nodes share a container |
| ra40 | launch-files-namespaces-and-remapping | packages-colcon-testing-and-distributions | neighbour | launch files live in packages and launch_testing wraps them |
| ra41 | lifecycle-nodes-and-bringup-order | launch-files-namespaces-and-remapping | requires | bringup order is a launch concern; the lifecycle manager is launched like any node |
| ra42 | lifecycle-nodes-and-bringup-order | nodes-callbacks-and-executors | requires | a lifecycle node is a node whose callbacks are gated by state |
| ra43 | lifecycle-nodes-and-bringup-order | nav2-behaviour-tree-planner-controller-recovery | neighbour | Nav2's servers are lifecycle nodes under a lifecycle manager with bonds |
| ra44 | lifecycle-nodes-and-bringup-order | ros2-control-and-the-control-loop | neighbour | controllers and hardware components follow the same lifecycle state machine |
| ra45 | lifecycle-nodes-and-bringup-order | watchdog-timer | neighbour | the bond heartbeat is a software watchdog: silence past the timeout triggers a response |
| ra46 | lifecycle-nodes-and-bringup-order | reset-and-boot-chain | neighbour | configure then activate is an ordered boot chain for software components |
| ra47 | lifecycle-nodes-and-bringup-order | timeout-as-the-failure-detector | same_principle | the bond proves liveness by heartbeats arriving on time; absence is the failure signal (principle: timeout-as-the-failure-detector) |
| ra48 | multi-machine-graphs-and-micro-ros | dds-rtps-and-the-rmw-layer | requires | multi-host graphs are DDS discovery over a network; micro-ROS is DDS-XRCE into DDS |
| ra49 | multi-machine-graphs-and-micro-ros | ros-domain-id-and-discovery-storms | requires | all hosts must share a domain ID and the discovery cost scales with hosts |
| ra50 | multi-machine-graphs-and-micro-ros | microcontroller-as-a-system | requires | micro-ROS targets the MCU; its memory, RTOS and peripherals set the limits |
| ra51 | multi-machine-graphs-and-micro-ros | jetson-orin-nx-module | neighbour | a Jetson is the typical perception host joining the graph as another machine |
| ra52 | multi-machine-graphs-and-micro-ros | hailo-15h-and-npu-accelerators | neighbour | an NPU host is another machine in the graph running the perception stage |
| ra53 | multi-machine-graphs-and-micro-ros | choosing-mcu-mpu-accelerator | neighbour | what runs on MCU, host or accelerator is this choice applied to a ROS graph |
| ra54 | multi-machine-graphs-and-micro-ros | uart | neighbour | the micro-ROS client-agent link is commonly a UART serial transport |
| ra55 | multi-machine-graphs-and-micro-ros | ros-time-sim-time-and-timestamps | neighbour | stamped data across hosts needs synchronised clocks; the agent stamps for the MCU |
| ra56 | multi-machine-graphs-and-micro-ros | ros2-control-and-the-control-loop | neighbour | the host-side hardware component often talks to exactly the MCU micro-ROS runs on |
| ra57 | nav2-behaviour-tree-planner-controller-recovery | costmaps-and-inflation | requires | planner and controller servers consume the global and local costmaps |
| ra58 | nav2-behaviour-tree-planner-controller-recovery | actions-goal-feedback-result-cancel | requires | every Nav2 server and the BT navigator itself are action servers |
| ra59 | nav2-behaviour-tree-planner-controller-recovery | lifecycle-nodes-and-bringup-order | requires | Nav2 is brought up by a lifecycle manager with bonds in a fixed order |
| ra60 | nav2-behaviour-tree-planner-controller-recovery | autonomy-pipeline-sense-to-act | part_of | Nav2 is the plan and control stages of the pipeline |
| ra61 | nav2-behaviour-tree-planner-controller-recovery | ros2-control-and-the-control-loop | neighbour | Nav2's cmd_vel is consumed by a ros2_control diff-drive controller |
| ra62 | nav2-behaviour-tree-planner-controller-recovery | real-time-against-best-effort-and-the-latency-budget | neighbour | the controller server at 20 Hz is soft real-time; the BT at 1 Hz is best effort |
| ra63 | nodes-callbacks-and-executors | ros2-computation-graph | requires | a node is the unit of the computation graph |
| ra64 | nodes-callbacks-and-executors | executor-starvation-and-message-loss-under-load | causes | a slow callback in a single-threaded executor directly causes the starvation failure |
| ra65 | nodes-callbacks-and-executors | services-as-rpc-and-the-deadlock-trap | neighbour | the service deadlock is an executor property: the response callback needs the thread the caller holds |
| ra66 | nodes-callbacks-and-executors | composition-and-intra-process-communication | neighbour | composition puts several nodes on one executor |
| ra67 | nodes-callbacks-and-executors | interrupts-and-nvic | neighbour | callbacks dispatched by an executor resemble interrupts dispatched by priority; the executor lacks preemption |
| ra68 | odometry-and-sensor-fusion-ekf | sensors-drivers-and-sensor-msgs | requires | the EKF fuses Imu, Odometry and pose topics; their covariances are its inputs |
| ra69 | odometry-and-sensor-fusion-ekf | rep-105-frames-map-odom-base-link | requires | the EKF publishes odom to base_link; its world_frame rule is REP 105 |
| ra70 | odometry-and-sensor-fusion-ekf | autonomy-pipeline-sense-to-act | part_of | odometry is the localise stage's continuous estimate |
| ra71 | odometry-and-sensor-fusion-ekf | slam-and-amcl-localisation-on-a-map | neighbour | SLAM and AMCL consume odometry as the motion model and correct its drift |
| ra72 | odometry-and-sensor-fusion-ekf | fuel-gauging | neighbour | both integrate a rate (velocity, current) and correct drift with an absolute measurement |
| ra73 | odometry-and-sensor-fusion-ekf | ros2-control-and-the-control-loop | neighbour | wheel odometry is computed by the diff-drive controller from encoders |
| ra74 | packages-colcon-testing-and-distributions | ros2-computation-graph | requires | packages are how nodes and interfaces are built and shipped |
| ra75 | packages-colcon-testing-and-distributions | launch-files-namespaces-and-remapping | requires | launch_testing runs a launch description as a test fixture |
| ra76 | packages-colcon-testing-and-distributions | ros-domain-id-and-discovery-storms | requires | tests isolate themselves by domain ID so parallel runs do not cross-talk |
| ra77 | packages-colcon-testing-and-distributions | simulation-and-tools-gazebo-rviz-rosbag2-cli | neighbour | integration tests run against the simulator or recorded bags |
| ra78 | packages-colcon-testing-and-distributions | multi-machine-graphs-and-micro-ros | neighbour | every host must run the same distribution; micro-ROS builds with its own toolchain |
| ra79 | parameters-declared-yaml-and-callbacks | services-as-rpc-and-the-deadlock-trap | requires | parameters are read and set through per-node services |
| ra80 | parameters-declared-yaml-and-callbacks | ros2-computation-graph | requires | parameters are per node; there is no global parameter server |
| ra81 | parameters-declared-yaml-and-callbacks | launch-files-namespaces-and-remapping | neighbour | launch passes YAML parameter files and overrides to nodes |
| ra82 | parameters-declared-yaml-and-callbacks | ros-time-sim-time-and-timestamps | neighbour | use_sim_time is a parameter every node declares |
| ra83 | parameters-declared-yaml-and-callbacks | lifecycle-nodes-and-bringup-order | neighbour | configure is where parameters are read; many cannot change while active |
| ra84 | qos-mismatch-silent-no-messages | qos-policies-and-request-offered-compatibility | requires | the mismatch is the compatibility table's incompatible cell |
| ra85 | qos-mismatch-silent-no-messages | simulation-and-tools-gazebo-rviz-rosbag2-cli | neighbour | RViz and bag record are the usual victims; bag has QoS overrides for this reason |
| ra86 | qos-mismatch-silent-no-messages | sensors-drivers-and-sensor-msgs | neighbour | sensor drivers publish best effort; a reliable subscriber hears nothing |
| ra87 | qos-mismatch-silent-no-messages | head-of-line-blocking | neighbour | a silent connection and a stalled connection present the same symptom and are diagnosed together |
| ra88 | qos-policies-and-request-offered-compatibility | topics-and-typed-messages | requires | QoS is a property of a topic endpoint |
| ra89 | qos-policies-and-request-offered-compatibility | dds-rtps-and-the-rmw-layer | requires | the policies and the matching rule are DDS definitions |
| ra90 | qos-policies-and-request-offered-compatibility | qos-mismatch-silent-no-messages | causes | an incompatible request-offered pair produces the silent failure |
| ra91 | qos-policies-and-request-offered-compatibility | retransmission-timeout | neighbour | reliable QoS is retransmission by heartbeat and acknack; best effort is no retransmission |
| ra92 | qos-policies-and-request-offered-compatibility | tcp-vs-udp-choice | neighbour | reliable versus best effort per topic is the TCP-or-UDP decision made per stream |
| ra93 | qos-policies-and-request-offered-compatibility | timeout-as-the-failure-detector | neighbour | deadline and liveliness are timeouts that fire events when positive evidence stops |
| ra94 | qos-policies-and-request-offered-compatibility | sliding-window-flow-control | neighbour | history depth is a bounded buffer; reliable writers block when it fills |
| ra95 | qos-policies-and-request-offered-compatibility | negotiate-before-committing | same_principle | endpoints match offered against requested at discovery and only then connect (principle: negotiate-before-committing) |
| ra96 | qos-policies-and-request-offered-compatibility | end-to-end-vs-hop-by-hop | same_principle | reliability is provided end to end between writer and reader, not by the network (principle: end-to-end-vs-hop-by-hop) |
| ra97 | real-time-against-best-effort-and-the-latency-budget | nodes-callbacks-and-executors | requires | the standard executor's scheduling is the first thing the real-time path must replace |
| ra98 | real-time-against-best-effort-and-the-latency-budget | dds-rtps-and-the-rmw-layer | requires | transport and middleware queueing are terms in the budget; RMW choice affects determinism |
| ra99 | real-time-against-best-effort-and-the-latency-budget | ros2-control-and-the-control-loop | neighbour | the control loop is the principle's hard-real-time realisation |
| ra100 | real-time-against-best-effort-and-the-latency-budget | interrupts-and-nvic | neighbour | priority preemption in hardware is what SCHED_FIFO imitates in software |
| ra101 | real-time-against-best-effort-and-the-latency-budget | watchdog-timer | neighbour | a watchdog enforces the deadline when the software cannot |
| ra102 | real-time-against-best-effort-and-the-latency-budget | power-performance-trade-off | neighbour | frequency scaling and sleep states are jitter sources on the real-time path |
| ra103 | real-time-against-best-effort-and-the-latency-budget | composition-and-intra-process-communication | neighbour | intra-process delivery removes serialisation from the latency budget |
| ra104 | real-time-against-best-effort-and-the-latency-budget | budget-and-margin-principle | same_principle | the latency budget subtracts every known delay from the deadline and designs to what remains (principle: budget-and-margin-principle) |
| ra105 | real-time-against-best-effort-and-the-latency-budget | propagation-delay-against-the-unit-time | same_principle | the ratio of path delay to loop period decides whether the design is feasible (principle: propagation-delay-against-the-unit-time) |
| ra106 | rep-105-frames-map-odom-base-link | tf2-transform-tree-and-time-travel | requires | the frames are a tf2 tree; REP 105 says who publishes which edge |
| ra107 | rep-105-frames-map-odom-base-link | odometry-and-sensor-fusion-ekf | neighbour | the EKF is the usual odom to base_link authority |
| ra108 | rep-105-frames-map-odom-base-link | slam-and-amcl-localisation-on-a-map | neighbour | SLAM and AMCL are the map to odom authority |
| ra109 | rep-105-frames-map-odom-base-link | costmaps-and-inflation | neighbour | global costmap in map, local costmap in odom, because of the drift-versus-jump property |
| ra110 | ros-domain-id-and-discovery-storms | dds-rtps-and-the-rmw-layer | requires | the domain, participants and discovery are DDS mechanisms |
| ra111 | ros-domain-id-and-discovery-storms | ports-and-demultiplexing | requires | a domain ID is arithmetic on UDP port numbers |
| ra112 | ros-domain-id-and-discovery-storms | sros2-and-dds-security | neighbour | a domain ID is not a credential; SROS2 is what is |
| ra113 | ros-domain-id-and-discovery-storms | multi-machine-graphs-and-micro-ros | neighbour | discovery traffic is what multi-host graphs multiply |
| ra114 | ros-domain-id-and-discovery-storms | packages-colcon-testing-and-distributions | neighbour | tests pick isolated domain IDs to avoid cross-talk |
| ra115 | ros-time-sim-time-and-timestamps | topics-and-typed-messages | requires | /clock is a topic and stamps live in message headers |
| ra116 | ros-time-sim-time-and-timestamps | parameters-declared-yaml-and-callbacks | requires | use_sim_time is a parameter |
| ra117 | ros-time-sim-time-and-timestamps | tf2-transform-tree-and-time-travel | neighbour | tf2 lookups are by ROS time; mixed clocks break them |
| ra118 | ros-time-sim-time-and-timestamps | simulation-and-tools-gazebo-rviz-rosbag2-cli | neighbour | Gazebo and bag play are the /clock publishers |
| ra119 | ros-time-sim-time-and-timestamps | mcu-clocks-and-pll | neighbour | the hardware clock source under the system clock; drift and synchronisation start there |
| ra120 | ros-time-sim-time-and-timestamps | multi-machine-graphs-and-micro-ros | neighbour | stamps across hosts need synchronised wall clocks |
| ra121 | ros2-computation-graph | layering-and-abstraction | requires | the rclcpp over rcl over rmw over DDS stack is explicit layering |
| ra122 | ros2-computation-graph | hardware-abstraction-layers | neighbour | ROS 2 sits in the application layer over the OS; its own stack repeats the pattern |
| ra123 | ros2-computation-graph | osi-as-reference-not-implementation | neighbour | the computation graph is a reference model; what runs is DDS participants and processes |
| ra124 | ros2-computation-graph | topics-and-typed-messages | neighbour | topics are the graph's edges |
| ra125 | ros2-computation-graph | nodes-callbacks-and-executors | neighbour | nodes are the graph's vertices |
| ra126 | ros2-computation-graph | packages-colcon-testing-and-distributions | neighbour | packages and distributions are how the graph's parts are built and versioned |
| ra127 | ros2-computation-graph | layering-and-abstraction | same_principle | the rclcpp over rcl over rmw over DDS stack is explicit layering (principle: layering-and-abstraction) |
| ra128 | ros2-control-and-the-control-loop | urdf-robot-description-and-robot-state-publisher | requires | the ros2_control tags in the URDF declare joints and interfaces |
| ra129 | ros2-control-and-the-control-loop | lifecycle-nodes-and-bringup-order | requires | controllers and hardware components are lifecycle-managed |
| ra130 | ros2-control-and-the-control-loop | real-time-against-best-effort-and-the-latency-budget | requires | the loop needs SCHED_FIFO, locked memory and a real-time kernel; the principle applied |
| ra131 | ros2-control-and-the-control-loop | autonomy-pipeline-sense-to-act | part_of | ros2_control is the act stage |
| ra132 | ros2-control-and-the-control-loop | nav2-behaviour-tree-planner-controller-recovery | neighbour | the diff-drive controller consumes Nav2's cmd_vel |
| ra133 | ros2-control-and-the-control-loop | odometry-and-sensor-fusion-ekf | neighbour | the diff-drive controller publishes the wheel odometry the EKF fuses |
| ra134 | ros2-control-and-the-control-loop | timers-and-pwm | neighbour | below the hardware interface the motor is driven by PWM from a timer |
| ra135 | ros2-control-and-the-control-loop | can-bus | neighbour | CAN is the common bus between the hardware component and motor drivers |
| ra136 | ros2-control-and-the-control-loop | multi-machine-graphs-and-micro-ros | neighbour | the hardware component often talks to an MCU running the inner loop |
| ra137 | ros2-control-and-the-control-loop | feedback-control-stability | same_principle | a controller with loop delay and gain obeys the same stability condition as a power supply loop (principle: feedback-control-stability) |
| ra138 | sensors-drivers-and-sensor-msgs | topics-and-typed-messages | requires | sensor data is published on typed topics with headers |
| ra139 | sensors-drivers-and-sensor-msgs | qos-policies-and-request-offered-compatibility | requires | the SensorData profile is best effort; subscribers must match |
| ra140 | sensors-drivers-and-sensor-msgs | rep-105-frames-map-odom-base-link | requires | every sample's frame_id names a tf frame under REP 105 conventions |
| ra141 | sensors-drivers-and-sensor-msgs | autonomy-pipeline-sense-to-act | part_of | sensors are the sense stage |
| ra142 | sensors-drivers-and-sensor-msgs | odometry-and-sensor-fusion-ekf | neighbour | IMU and encoder data feed the EKF |
| ra143 | sensors-drivers-and-sensor-msgs | costmaps-and-inflation | neighbour | scans and clouds feed the obstacle layers |
| ra144 | sensors-drivers-and-sensor-msgs | adc-basics | neighbour | analogue sensors reach a driver through an ADC; the sensor_msgs value starts there |
| ra145 | sensors-drivers-and-sensor-msgs | i2c-bus | neighbour | IMUs and small sensors are usually read over I2C before becoming messages |
| ra146 | sensors-drivers-and-sensor-msgs | spi-bus | neighbour | high-rate sensors are read over SPI before becoming messages |
| ra147 | sensors-drivers-and-sensor-msgs | hailo-15h-and-npu-accelerators | neighbour | camera streams are consumed by an NPU for perception |
| ra148 | sensors-drivers-and-sensor-msgs | jetson-orin-nx-module | neighbour | a Jetson is the usual host for camera and lidar drivers and perception |
| ra149 | services-as-rpc-and-the-deadlock-trap | nodes-callbacks-and-executors | requires | the deadlock is an executor-thread property |
| ra150 | services-as-rpc-and-the-deadlock-trap | topics-and-typed-messages | requires | services reuse the IDL with request and response halves |
| ra151 | services-as-rpc-and-the-deadlock-trap | actions-goal-feedback-result-cancel | neighbour | actions are the long-running form of a service |
| ra152 | services-as-rpc-and-the-deadlock-trap | parameters-declared-yaml-and-callbacks | neighbour | parameter access is a set of services |
| ra153 | services-as-rpc-and-the-deadlock-trap | connection-mode-vs-connectionless | neighbour | a service is a request-reply exchange without a connection; the correlation is by sequence number |
| ra154 | simulation-and-tools-gazebo-rviz-rosbag2-cli | ros-time-sim-time-and-timestamps | requires | simulation and replay own the clock |
| ra155 | simulation-and-tools-gazebo-rviz-rosbag2-cli | launch-files-namespaces-and-remapping | requires | simulation, bridge and viewer are launched together with use_sim_time set |
| ra156 | simulation-and-tools-gazebo-rviz-rosbag2-cli | topics-and-typed-messages | requires | all four tools are topic subscribers or publishers |
| ra157 | simulation-and-tools-gazebo-rviz-rosbag2-cli | packages-colcon-testing-and-distributions | neighbour | integration tests run against simulation; Gazebo is version-paired per distribution |
| ra158 | simulation-and-tools-gazebo-rviz-rosbag2-cli | urdf-robot-description-and-robot-state-publisher | neighbour | RViz and Gazebo render and spawn the URDF |
| ra159 | simulation-and-tools-gazebo-rviz-rosbag2-cli | qos-mismatch-silent-no-messages | neighbour | RViz and bag record are the usual victims of QoS mismatch |
| ra160 | simulation-and-tools-gazebo-rviz-rosbag2-cli | debug-and-bring-up | neighbour | the CLI and the bag are to a robot what the debugger and the serial console are to firmware |
| ra161 | slam-and-amcl-localisation-on-a-map | odometry-and-sensor-fusion-ekf | requires | both consume odometry as the motion model and publish the correction over it |
| ra162 | slam-and-amcl-localisation-on-a-map | rep-105-frames-map-odom-base-link | requires | map to odom is the edge SLAM and AMCL own |
| ra163 | slam-and-amcl-localisation-on-a-map | autonomy-pipeline-sense-to-act | part_of | SLAM is the map stage and AMCL the localise stage |
| ra164 | slam-and-amcl-localisation-on-a-map | costmaps-and-inflation | neighbour | the occupancy grid is the costmap's static layer |
| ra165 | slam-and-amcl-localisation-on-a-map | simulation-and-tools-gazebo-rviz-rosbag2-cli | neighbour | maps are built from bags and checked in RViz |
| ra166 | sros2-and-dds-security | dds-rtps-and-the-rmw-layer | requires | the plugins are DDS-Security plugins inside the vendor library |
| ra167 | sros2-and-dds-security | ros-domain-id-and-discovery-storms | requires | security exists because the domain ID is not a credential |
| ra168 | sros2-and-dds-security | launch-files-namespaces-and-remapping | neighbour | enclaves are assigned per process at launch |
| ra169 | sros2-and-dds-security | multi-machine-graphs-and-micro-ros | neighbour | the micro-ROS client link is the unsecured edge of a secured graph |
| ra170 | tf2-transform-tree-and-time-travel | topics-and-typed-messages | requires | /tf and /tf_static are topics of TransformStamped |
| ra171 | tf2-transform-tree-and-time-travel | ros-time-sim-time-and-timestamps | requires | every lookup is at a ROS time; the buffer is indexed by it |
| ra172 | tf2-transform-tree-and-time-travel | rep-105-frames-map-odom-base-link | neighbour | REP 105 names the tree's standard frames |
| ra173 | tf2-transform-tree-and-time-travel | urdf-robot-description-and-robot-state-publisher | neighbour | robot_state_publisher fills the static and joint edges of the tree |
| ra174 | tf2-transform-tree-and-time-travel | sensors-drivers-and-sensor-msgs | neighbour | sensor frame_ids are leaves of the tree |
| ra175 | topics-and-typed-messages | ros2-computation-graph | requires | topics are the computation graph's edges |
| ra176 | topics-and-typed-messages | qos-policies-and-request-offered-compatibility | neighbour | QoS is set per topic endpoint |
| ra177 | topics-and-typed-messages | services-as-rpc-and-the-deadlock-trap | neighbour | the other communication pattern over the same IDL |
| ra178 | topics-and-typed-messages | sensors-drivers-and-sensor-msgs | neighbour | sensor_msgs is the main typed contract on topics |
| ra179 | topics-and-typed-messages | protocol-data-unit | neighbour | a serialised message is the PDU of the topic layer; the IDL defines its structure |
| ra180 | topics-and-typed-messages | layering-and-abstraction | same_principle | a topic hides who produces and consumes; the interface is the type, not the peer (principle: layering-and-abstraction) |
| ra181 | urdf-robot-description-and-robot-state-publisher | tf2-transform-tree-and-time-travel | requires | the URDF becomes the static and joint edges of the tf tree |
| ra182 | urdf-robot-description-and-robot-state-publisher | parameters-declared-yaml-and-callbacks | requires | the description is passed as the robot_description parameter |
| ra183 | urdf-robot-description-and-robot-state-publisher | ros2-control-and-the-control-loop | neighbour | the URDF carries the ros2_control tags |
| ra184 | urdf-robot-description-and-robot-state-publisher | simulation-and-tools-gazebo-rviz-rosbag2-cli | neighbour | Gazebo spawns and RViz renders the description |
| ra185 | urdf-robot-description-and-robot-state-publisher | costmaps-and-inflation | neighbour | the footprint used for inflation derives from the robot's geometry |
| ra186 | udp-datagram-service | dds-rtps-and-the-rmw-layer | neighbour | RTPS over UDP is the main consumer of the datagram service in a robot |
| ra187 | transport-layer | dds-rtps-and-the-rmw-layer | neighbour | RTPS rebuilds transport functions above UDP; a second example of the layer's job |
| ra188 | tcp-vs-udp-choice | qos-policies-and-request-offered-compatibility | neighbour | DDS reliability QoS is the same choice made per topic rather than per socket |
| ra189 | retransmission-timeout | qos-policies-and-request-offered-compatibility | neighbour | reliable QoS is retransmission driven by heartbeat and acknack timers |
| ra190 | ports-and-demultiplexing | ros-domain-id-and-discovery-storms | neighbour | the ROS domain ID is port arithmetic; participant limits are port-range limits |
| ra191 | protocol-data-unit | topics-and-typed-messages | neighbour | a ROS message is a PDU defined by an IDL |
| ra192 | connection-mode-vs-connectionless | services-as-rpc-and-the-deadlock-trap | neighbour | a ROS service is connectionless request-reply correlated by sequence number |
| ra193 | head-of-line-blocking | executor-starvation-and-message-loss-under-load | neighbour | the executor's round-robin stall is head-of-line blocking in application scheduling |
| ra194 | mss-and-path-mtu | executor-starvation-and-message-loss-under-load | neighbour | RTPS fragmentation of large samples over the MTU is where point clouds are lost |
| ra195 | sliding-window-flow-control | executor-starvation-and-message-loss-under-load | neighbour | DDS history depth is a bounded window without sender back-pressure |
| ra196 | loss-as-congestion-signal | executor-starvation-and-message-loss-under-load | neighbour | reliable DDS under loss retransmits into the congestion; the TCP lesson restated |
| ra197 | negotiate-before-committing | qos-policies-and-request-offered-compatibility | same_principle | QoS matching at discovery is capability negotiation before any data flows (principle: negotiate-before-committing) |
| ra198 | end-to-end-vs-hop-by-hop | qos-policies-and-request-offered-compatibility | same_principle | DDS reliability is end to end between writer and reader over an unreliable network (principle: end-to-end-vs-hop-by-hop) |
| ra199 | timeout-as-the-failure-detector | lifecycle-nodes-and-bringup-order | same_principle | the Nav2 bond declares a server dead when heartbeats stop arriving on time (principle: timeout-as-the-failure-detector) |
| ra200 | timeout-as-the-failure-detector | qos-policies-and-request-offered-compatibility | neighbour | deadline and liveliness QoS are timeouts raised as events |
| ra201 | layering-and-abstraction | ros2-computation-graph | same_principle | the ROS 2 client-library stack is the principle applied to middleware (principle: layering-and-abstraction) |
| ra202 | hardware-abstraction-layers | ros2-computation-graph | neighbour | ROS 2 is the application layer in that stack and repeats its layering internally |
| ra203 | osi-as-reference-not-implementation | ros2-computation-graph | neighbour | the computation graph is a reference model distinct from the DDS entities that implement it |
| ra204 | feedback-control-stability | ros2-control-and-the-control-loop | same_principle | a ros2_control PID loop with delay obeys the same phase-margin condition (principle: feedback-control-stability) |
| ra205 | budget-and-margin-principle | real-time-against-best-effort-and-the-latency-budget | same_principle | the end-to-end latency budget is a budget-and-margin calculation in time (principle: budget-and-margin-principle) |
| ra206 | propagation-delay-against-the-unit-time | real-time-against-best-effort-and-the-latency-budget | same_principle | path delay against loop period is the same ratio that decides a bus or a link (principle: propagation-delay-against-the-unit-time) |
| ra207 | microcontroller-as-a-system | multi-machine-graphs-and-micro-ros | neighbour | micro-ROS is the ROS 2 face of the microcontroller |
| ra208 | choosing-mcu-mpu-accelerator | multi-machine-graphs-and-micro-ros | neighbour | a ROS graph spread over MCU, host and accelerator is this choice realised |
| ra209 | jetson-orin-nx-module | multi-machine-graphs-and-micro-ros | neighbour | a Jetson joins the graph as the perception host |
| ra210 | hailo-15h-and-npu-accelerators | sensors-drivers-and-sensor-msgs | neighbour | camera topics are the NPU's input stream |
| ra211 | uart | multi-machine-graphs-and-micro-ros | neighbour | the micro-ROS serial transport is a UART link |
| ra212 | fuel-gauging | odometry-and-sensor-fusion-ekf | neighbour | coulomb counting plus voltage correction is dead reckoning plus an absolute fix |
| ra213 | mcu-clocks-and-pll | ros-time-sim-time-and-timestamps | neighbour | the hardware clock under the system clock; where drift originates |
| ra214 | interrupts-and-nvic | real-time-against-best-effort-and-the-latency-budget | neighbour | hardware priority preemption is what real-time scheduling imitates in software |
| ra215 | watchdog-timer | lifecycle-nodes-and-bringup-order | neighbour | the bond heartbeat is a software watchdog over a node |
| ra216 | reset-and-boot-chain | lifecycle-nodes-and-bringup-order | neighbour | configure then activate is the boot chain for software components |
| ra217 | power-performance-trade-off | real-time-against-best-effort-and-the-latency-budget | neighbour | frequency scaling and sleep states are jitter sources on a real-time path |
| ra218 | adc-basics | sensors-drivers-and-sensor-msgs | neighbour | analogue sensor values become sensor_msgs after an ADC |
| ra219 | i2c-bus | sensors-drivers-and-sensor-msgs | neighbour | IMUs are read over I2C before a driver publishes Imu |
| ra220 | spi-bus | sensors-drivers-and-sensor-msgs | neighbour | high-rate sensors are read over SPI before a driver publishes |
| ra221 | can-bus | ros2-control-and-the-control-loop | neighbour | CAN is the common bus from the hardware component to motor drivers |
| ra222 | timers-and-pwm | ros2-control-and-the-control-loop | neighbour | the motor command written by the loop ends as a PWM duty cycle |
| ra223 | dma | composition-and-intra-process-communication | neighbour | both remove a copy from the data path |
| ra224 | debug-and-bring-up | simulation-and-tools-gazebo-rviz-rosbag2-cli | neighbour | the ros2 CLI and bags are the robot-level counterpart of the debugger and serial console |

`ra1` to `ra185` are the frontmatter links of the thirty new concepts, converted to slugs; `ra186` to `ra224` are reverse links from existing concepts to new ones (`neighbour` or `same_principle` only, as the researcher rules require). `same_principle` entries carry `principle:` with the slug of the existing principle concept.

## Cross-topic links

91 links join `ros2-and-autonomy` to existing subjects. Grouped by the existing side:

- `adc-basics` (embedded-compute-platforms): ra144 neighbour to `adc-basics`; ra218 neighbour from `adc-basics`
- `choosing-mcu-mpu-accelerator` (embedded-compute-platforms): ra53 neighbour to `choosing-mcu-mpu-accelerator`; ra208 neighbour from `choosing-mcu-mpu-accelerator`
- `debug-and-bring-up` (embedded-compute-platforms): ra160 neighbour to `debug-and-bring-up`; ra224 neighbour from `debug-and-bring-up`
- `dma` (embedded-compute-platforms): ra14 neighbour to `dma`; ra223 neighbour from `dma`
- `hailo-15h-and-npu-accelerators` (embedded-compute-platforms): ra52 neighbour to `hailo-15h-and-npu-accelerators`; ra147 neighbour to `hailo-15h-and-npu-accelerators`; ra210 neighbour from `hailo-15h-and-npu-accelerators`
- `hardware-abstraction-layers` (embedded-compute-platforms): ra8 neighbour to `hardware-abstraction-layers`; ra122 neighbour to `hardware-abstraction-layers`; ra202 neighbour from `hardware-abstraction-layers`
- `interrupts-and-nvic` (embedded-compute-platforms): ra67 neighbour to `interrupts-and-nvic`; ra100 neighbour to `interrupts-and-nvic`; ra214 neighbour from `interrupts-and-nvic`
- `jetson-orin-nx-module` (embedded-compute-platforms): ra51 neighbour to `jetson-orin-nx-module`; ra148 neighbour to `jetson-orin-nx-module`; ra209 neighbour from `jetson-orin-nx-module`
- `mcu-clocks-and-pll` (embedded-compute-platforms): ra119 neighbour to `mcu-clocks-and-pll`; ra213 neighbour from `mcu-clocks-and-pll`
- `microcontroller-as-a-system` (embedded-compute-platforms): ra50 requires to `microcontroller-as-a-system`; ra207 neighbour from `microcontroller-as-a-system`
- `power-performance-trade-off` (embedded-compute-platforms): ra102 neighbour to `power-performance-trade-off`; ra217 neighbour from `power-performance-trade-off`
- `reset-and-boot-chain` (embedded-compute-platforms): ra46 neighbour to `reset-and-boot-chain`; ra216 neighbour from `reset-and-boot-chain`
- `timeout-as-the-failure-detector` (embedded-compute-platforms, internet-transport, embedded-interfaces): ra47 same_principle to `timeout-as-the-failure-detector`; ra93 neighbour to `timeout-as-the-failure-detector`; ra199 same_principle from `timeout-as-the-failure-detector`; ra200 neighbour from `timeout-as-the-failure-detector`
- `timers-and-pwm` (embedded-compute-platforms): ra134 neighbour to `timers-and-pwm`; ra222 neighbour from `timers-and-pwm`
- `watchdog-timer` (embedded-compute-platforms): ra45 neighbour to `watchdog-timer`; ra101 neighbour to `watchdog-timer`; ra215 neighbour from `watchdog-timer`
- `can-bus` (embedded-interfaces): ra135 neighbour to `can-bus`; ra221 neighbour from `can-bus`
- `i2c-bus` (embedded-interfaces): ra145 neighbour to `i2c-bus`; ra219 neighbour from `i2c-bus`
- `propagation-delay-against-the-unit-time` (embedded-interfaces, high-speed-digital-design, internet-transport): ra105 same_principle to `propagation-delay-against-the-unit-time`; ra206 same_principle from `propagation-delay-against-the-unit-time`
- `spi-bus` (embedded-interfaces): ra146 neighbour to `spi-bus`; ra220 neighbour from `spi-bus`
- `uart` (embedded-interfaces): ra54 neighbour to `uart`; ra211 neighbour from `uart`
- `head-of-line-blocking` (internet-transport): ra31 neighbour to `head-of-line-blocking`; ra87 neighbour to `head-of-line-blocking`; ra193 neighbour from `head-of-line-blocking`
- `loss-as-congestion-signal` (internet-transport): ra34 neighbour to `loss-as-congestion-signal`; ra196 neighbour from `loss-as-congestion-signal`
- `mss-and-path-mtu` (internet-transport): ra32 neighbour to `mss-and-path-mtu`; ra194 neighbour from `mss-and-path-mtu`
- `negotiate-before-committing` (internet-transport, embedded-interfaces, high-speed-digital-design, memory-technologies): ra95 same_principle to `negotiate-before-committing`; ra197 same_principle from `negotiate-before-committing`
- `ports-and-demultiplexing` (internet-transport): ra111 requires to `ports-and-demultiplexing`; ra190 neighbour from `ports-and-demultiplexing`
- `retransmission-timeout` (internet-transport): ra26 neighbour to `retransmission-timeout`; ra91 neighbour to `retransmission-timeout`; ra189 neighbour from `retransmission-timeout`
- `sliding-window-flow-control` (internet-transport): ra33 neighbour to `sliding-window-flow-control`; ra94 neighbour to `sliding-window-flow-control`; ra195 neighbour from `sliding-window-flow-control`
- `tcp-vs-udp-choice` (internet-transport): ra24 neighbour to `tcp-vs-udp-choice`; ra92 neighbour to `tcp-vs-udp-choice`; ra188 neighbour from `tcp-vs-udp-choice`
- `udp-datagram-service` (internet-transport): ra21 requires to `udp-datagram-service`; ra186 neighbour from `udp-datagram-service`
- `connection-mode-vs-connectionless` (osi-model): ra153 neighbour to `connection-mode-vs-connectionless`; ra192 neighbour from `connection-mode-vs-connectionless`
- `end-to-end-vs-hop-by-hop` (osi-model): ra96 same_principle to `end-to-end-vs-hop-by-hop`; ra198 same_principle from `end-to-end-vs-hop-by-hop`
- `layering-and-abstraction` (osi-model): ra9 same_principle to `layering-and-abstraction`; ra27 same_principle to `layering-and-abstraction`; ra121 requires to `layering-and-abstraction`; ra127 same_principle to `layering-and-abstraction`; ra180 same_principle to `layering-and-abstraction`; ra201 same_principle from `layering-and-abstraction`
- `osi-as-reference-not-implementation` (osi-model): ra123 neighbour to `osi-as-reference-not-implementation`; ra203 neighbour from `osi-as-reference-not-implementation`
- `protocol-data-unit` (osi-model): ra179 neighbour to `protocol-data-unit`; ra191 neighbour from `protocol-data-unit`
- `transport-layer` (osi-model): ra25 neighbour to `transport-layer`; ra187 neighbour from `transport-layer`
- `feedback-control-stability` (power-electronics-and-protection): ra137 same_principle to `feedback-control-stability`; ra204 same_principle from `feedback-control-stability`
- `fuel-gauging` (power-electronics-and-protection): ra72 neighbour to `fuel-gauging`; ra212 neighbour from `fuel-gauging`
- `budget-and-margin-principle` (rf-engineering, high-speed-digital-design, pcb-layout, power-electronics-and-protection): ra104 same_principle to `budget-and-margin-principle`; ra205 same_principle from `budget-and-margin-principle`

The `same_principle` links (17, counting both directions) tie the subject to seven existing principles: `layering-and-abstraction` (the client-library stack, topics as interfaces, the pipeline's stages), `negotiate-before-committing` and `end-to-end-vs-hop-by-hop` (QoS matching and end-to-end reliability), `timeout-as-the-failure-detector` (the Nav2 bond; also deadline and liveliness QoS as a neighbour), `feedback-control-stability` (ros2_control loops), `budget-and-margin-principle` and `propagation-delay-against-the-unit-time` (the latency budget). The internet-transport concepts (`udp-datagram-service`, `retransmission-timeout`, `head-of-line-blocking`, `mss-and-path-mtu`, `sliding-window-flow-control`, `loss-as-congestion-signal`, `tcp-vs-udp-choice`, `ports-and-demultiplexing`) are the user's strongest prior for DDS and QoS and are linked as neighbours in both directions. The embedded-systems concepts (`microcontroller-as-a-system`, `uart`, `i2c-bus`, `spi-bus`, `can-bus`, `adc-basics`, `timers-and-pwm`, `interrupts-and-nvic`, `watchdog-timer`, `dma`, `mcu-clocks-and-pll`, `reset-and-boot-chain`, `debug-and-bring-up`, `jetson-orin-nx-module`, `hailo-15h-and-npu-accelerators`, `choosing-mcu-mpu-accelerator`, `power-performance-trade-off`, `fuel-gauging`) anchor the sensor, control, micro-ROS and real-time concepts to hardware the user already has.

## Suggested merges

None are required; every new concept has a distinct scope from every existing one. Three are worth a decision because the overlap is real:

1. **`odometry-and-sensor-fusion-ekf` and `fuel-gauging`.** Both are "integrate a rate, correct the drift with an absolute measurement, trust each by its covariance". Proposed as a `neighbour` pair (`ra72`, reverse `ra212`). If the user wants a principle, a new `estimator-fuses-dead-reckoning-with-absolute-fixes` principle with `same_principle` from both would be the cleaner shape; not proposed because the researcher rules say not to invent principles without two confirmed instances.
2. **`lifecycle-nodes-and-bringup-order` and `watchdog-timer` / `timeout-as-the-failure-detector`.** The bond is exactly the timeout principle, proposed as `same_principle` (`ra47`, reverse `ra199`). No merge: the lifecycle state machine is the larger part of the concept.
3. **`real-time-against-best-effort-and-the-latency-budget` and `budget-and-margin-principle`.** The latency budget is an instance of the budget principle, proposed as `same_principle` (`ra104`, reverse `ra205`). Kept separate because the real-time concept's main content (determinism, what to remove from the path) is not in the budget principle.

Within the subject, two pairs could be merged if thirty is too many: `qos-mismatch-silent-no-messages` into the limits of `qos-policies-and-request-offered-compatibility` (kept apart because the failure mode deserves its own prompts and `must_not`), and `rep-105-frames-map-odom-base-link` into `tf2-transform-tree-and-time-travel` (kept apart because REP 105 is convention and tf2 is mechanism, and the drift-versus-jump property is the single most useful fact for a newcomer).

## Suggested learning order for a software engineer

1. `ros2-computation-graph`, then `topics-and-typed-messages` and `nodes-callbacks-and-executors` (the vocabulary, and the one executor fact that explains most later bugs).
2. `services-as-rpc-and-the-deadlock-trap`, `actions-goal-feedback-result-cancel`, `parameters-declared-yaml-and-callbacks` (the other three patterns, each against its backend analogue).
3. `dds-rtps-and-the-rmw-layer`, `ros-domain-id-and-discovery-storms`, `qos-policies-and-request-offered-compatibility`, `qos-mismatch-silent-no-messages` (what is under the topics and why "nothing arrives" is the first failure everyone meets; builds directly on the internet-transport concepts).
4. `launch-files-namespaces-and-remapping`, `lifecycle-nodes-and-bringup-order`, `packages-colcon-testing-and-distributions`, `composition-and-intra-process-communication` (assembling and shipping a system).
5. `ros-time-sim-time-and-timestamps`, `tf2-transform-tree-and-time-travel`, `rep-105-frames-map-odom-base-link`, `urdf-robot-description-and-robot-state-publisher` (time and space; the second cluster of newcomer bugs).
6. `autonomy-pipeline-sense-to-act`, `sensors-drivers-and-sensor-msgs`, `odometry-and-sensor-fusion-ekf`, `slam-and-amcl-localisation-on-a-map`, `costmaps-and-inflation`, `nav2-behaviour-tree-planner-controller-recovery` (the pipeline, each stage as a black box with its inputs, outputs and failure signatures).
7. `real-time-against-best-effort-and-the-latency-budget`, `ros2-control-and-the-control-loop`, `multi-machine-graphs-and-micro-ros`, `executor-starvation-and-message-loss-under-load` (the hard end: determinism, control, distribution, load).
8. `sros2-and-dds-security` and `simulation-and-tools-gazebo-rviz-rosbag2-cli` can be taken any time after step 3 and step 5 respectively; the tools concept is useful early as a practical companion.

## What could not be sourced well

- **The OMG DDS, RTPS, DDS-XRCE and DDS-Security specifications themselves** are PDFs behind the OMG portal and were not fetched; the DDS Foundation's "What is DDS" pages and the Fast DDS documentation stand in for them. Criteria that quote RTPS behaviour (fragments, heartbeats, SPDP/SEDP, lease durations) cite Fast DDS and are marked `solid` because the vendor documentation is normative for the default RMW, but a reader should know the numbers are Fast DDS defaults, not spec constants.
- **docs.ros.org** served a bot wall; every page was taken from the GitHub source of the same documentation (Jazzy branch), which is the same text. The cached files record the GitHub raw URLs.
- **REP 147** (fetched) turned out to be "A Standard interface for Aerial Vehicles", not the goal interface, and was not used; the actions concept cites the design article instead.
- **RViz** has no concept page in the Jazzy documentation; its behaviour in the tools concept is taken from the tf2 and Nav2 tutorials that use it (`thin` would be fair for that one criterion; the concept is marked `solid` because the rosbag2 and Gazebo halves are well documented).
- **Containers and deployment** (Docker images per distribution, host networking for DDS) are covered by one paragraph of the Jazzy documentation; the packaging concept's limits criterion rests on that and on the domain-ID page.
- **Probabilistic Robotics** (Thrun, Burgard, Fox), the standard reference for EKF, particle filters and SLAM, is not openly fetchable; the SLAM, AMCL and EKF concepts are taught at black-box depth from the Nav2, SLAM Toolbox and robot_localization documentation plus Wikipedia, which is appropriate for `layer: black_box` but should be revisited if the user opens the mechanism layer.
- **Nav2's RMW CPU table** (Zenoh 4.5 percent, Cyclone 18.3 percent, Fast DDS 6.8 percent) is quoted from the Nav2 documentation; it is one benchmark on one robot and is used only as an illustration in the DDS concept.
- No source conflicts were found that required a `conflicting` mark. The DDS concept presents Fast DDS as the Jazzy default and rmw_zenoh as an alternative that replaces DDS with a routed Zenoh transport; the two sources describe different things rather than disagreeing, so no concept is marked conflicting.

## Validation

Run after writing: `coachkit.cli validate` ("all records valid") and `coachkit.cli graph check` (no cycle in the confirmed `requires` graph; the thirty new concepts are reported as unconfirmed, as expected). The proposed `requires` edges (61) were checked by script against the 315 confirmed `requires` edges: no cycle in the union.
