---
subject: ros2-and-autonomy
date: '2026-10-13'
trigger: add-subject
decisions:
- kind: concept
  what: ros2-computation-graph
  decision: approved
  note: 'ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack
    (definition, solid)'
- kind: concept
  what: packages-colcon-testing-and-distributions
  decision: approved
  note: Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence (tool, solid)
- kind: concept
  what: nodes-callbacks-and-executors
  decision: approved
  note: 'Nodes, callbacks, callback groups and executors: why one slow callback stalls a node (mechanism, solid)'
- kind: concept
  what: composition-and-intra-process-communication
  decision: approved
  note: 'Composition and intra-process communication: process layout as a deploy-time choice (trade_off, solid)'
- kind: concept
  what: topics-and-typed-messages
  decision: approved
  note: 'Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL (mechanism, solid)'
- kind: concept
  what: dds-rtps-and-the-rmw-layer
  decision: approved
  note: 'DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors (protocol, solid)'
- kind: concept
  what: ros-domain-id-and-discovery-storms
  decision: approved
  note: 'The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt (failure_mode, solid)'
- kind: concept
  what: qos-policies-and-request-offered-compatibility
  decision: approved
  note: 'Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match
    (mechanism, solid)'
- kind: concept
  what: qos-mismatch-silent-no-messages
  decision: approved
  note: 'QoS mismatch: incompatible profiles connect nothing and say nothing (failure_mode, solid)'
- kind: concept
  what: services-as-rpc-and-the-deadlock-trap
  decision: approved
  note: 'Services: request-reply as RPC, and why a blocking call inside a callback deadlocks (mechanism, solid)'
- kind: concept
  what: actions-goal-feedback-result-cancel
  decision: approved
  note: 'Actions: long-running goals with feedback, result, cancellation and preemption (mechanism, solid)'
- kind: concept
  what: parameters-declared-yaml-and-callbacks
  decision: approved
  note: 'Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks (mechanism, solid)'
- kind: concept
  what: launch-files-namespaces-and-remapping
  decision: approved
  note: 'Launch: describing a system of processes with namespaces, remapping and events (tool, solid)'
- kind: concept
  what: lifecycle-nodes-and-bringup-order
  decision: approved
  note: 'Managed lifecycle nodes: the state machine, the bond, and why bringup order matters (mechanism, solid)'
- kind: concept
  what: ros-time-sim-time-and-timestamps
  decision: approved
  note: 'ROS time against wall time: use_sim_time, the /clock topic and stamped messages (mechanism, solid)'
- kind: concept
  what: tf2-transform-tree-and-time-travel
  decision: approved
  note: 'tf2: the time-buffered tree of coordinate frames and lookups at any time (data_structure, solid)'
- kind: concept
  what: rep-105-frames-map-odom-base-link
  decision: approved
  note: 'REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees
    on (definition, solid)'
- kind: concept
  what: urdf-robot-description-and-robot-state-publisher
  decision: approved
  note: 'URDF and xacro with robot_state_publisher: links, joints and the static part of the transform tree (component, solid)'
- kind: concept
  what: autonomy-pipeline-sense-to-act
  decision: approved
  note: 'The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces
    (design_pattern, solid)'
- kind: concept
  what: sensors-drivers-and-sensor-msgs
  decision: approved
  note: 'Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract (component,
    solid)'
- kind: concept
  what: odometry-and-sensor-fusion-ekf
  decision: approved
  note: 'Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters (mechanism,
    solid)'
- kind: concept
  what: slam-and-amcl-localisation-on-a-map
  decision: approved
  note: 'SLAM and AMCL as black boxes: build the occupancy grid, then localise on it (mechanism, solid)'
- kind: concept
  what: costmaps-and-inflation
  decision: approved
  note: 'Costmaps: layered occupancy grids with inflation as the planner''s world model (data_structure, solid)'
- kind: concept
  what: nav2-behaviour-tree-planner-controller-recovery
  decision: approved
  note: 'Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers (design_pattern,
    solid)'
- kind: concept
  what: ros2-control-and-the-control-loop
  decision: approved
  note: 'ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does
    not (component, solid)'
- kind: concept
  what: real-time-against-best-effort-and-the-latency-budget
  decision: approved
  note: 'Real-time means bounded, not fast: deadlines, jitter, the end-to-end latency budget and keeping best-effort work
    off the real-time path (principle, solid)'
- kind: concept
  what: multi-machine-graphs-and-micro-ros
  decision: approved
  note: 'Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent (component, solid)'
- kind: concept
  what: sros2-and-dds-security
  decision: approved
  note: 'SROS2: DDS security plugins and enclaves, and why an open domain on a shared network is a risk (mechanism, solid)'
- kind: concept
  what: simulation-and-tools-gazebo-rviz-rosbag2-cli
  decision: approved
  note: 'Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection (tool, solid)'
- kind: concept
  what: executor-starvation-and-message-loss-under-load
  decision: approved
  note: 'Executor starvation and message loss under load: slow callbacks, full queues, UDP fragments and socket buffers (failure_mode,
    solid)'
- kind: link
  what: ra1
  decision: approved
  note: 'actions-goal-feedback-result-cancel -> services-as-rpc-and-the-deadlock-trap (requires): an action is built from
    three services and two topics; its request-reply halves are services'
- kind: link
  what: ra2
  decision: approved
  note: 'actions-goal-feedback-result-cancel -> nav2-behaviour-tree-planner-controller-recovery (neighbour): Nav2''s servers
    are action servers; NavigateToPose is the canonical long-running goal'
- kind: link
  what: ra3
  decision: approved
  note: 'actions-goal-feedback-result-cancel -> lifecycle-nodes-and-bringup-order (neighbour): an inactive lifecycle node
    rejects goals; action availability depends on bringup state'
- kind: link
  what: ra4
  decision: approved
  note: 'autonomy-pipeline-sense-to-act -> ros2-computation-graph (requires): the pipeline is the computation graph seen by
    stage; nodes and topics are its vocabulary'
- kind: link
  what: ra5
  decision: approved
  note: 'autonomy-pipeline-sense-to-act -> topics-and-typed-messages (requires): every stage boundary is a typed topic carrying
    sensor_msgs, nav_msgs or geometry_msgs'
- kind: link
  what: ra6
  decision: approved
  note: 'autonomy-pipeline-sense-to-act -> real-time-against-best-effort-and-the-latency-budget (neighbour): the sensor-to-actuator
    path through the pipeline is the latency budget''s subject'
- kind: link
  what: ra7
  decision: approved
  note: 'autonomy-pipeline-sense-to-act -> nav2-behaviour-tree-planner-controller-recovery (neighbour): Nav2 is the plan-and-control
    stages of the pipeline as one packaged stack'
- kind: link
  what: ra8
  decision: approved
  note: 'autonomy-pipeline-sense-to-act -> hardware-abstraction-layers (neighbour): the pipeline''s stages map onto hardware-boot-OS-application
    layering with drivers at the bottom'
- kind: link
  what: ra9
  decision: approved
  note: 'autonomy-pipeline-sense-to-act -> layering-and-abstraction (same_principle): each stage consumes one abstraction
    and produces the next; layering applied to data flow'
- kind: link
  what: ra10
  decision: approved
  note: 'composition-and-intra-process-communication -> nodes-callbacks-and-executors (requires): composing nodes in one process
    means sharing one executor; thread and group rules apply'
- kind: link
  what: ra11
  decision: approved
  note: 'composition-and-intra-process-communication -> topics-and-typed-messages (requires): intra-process delivery is a
    topic optimisation; the publish-subscribe contract is unchanged'
- kind: link
  what: ra12
  decision: approved
  note: 'composition-and-intra-process-communication -> launch-files-namespaces-and-remapping (neighbour): containers and
    ComposableNode are launch constructs; process layout is decided there'
- kind: link
  what: ra13
  decision: approved
  note: 'composition-and-intra-process-communication -> simulation-and-tools-gazebo-rviz-rosbag2-cli (neighbour): the bag
    player and the Gazebo bridge are offered as composable nodes for the same reason'
- kind: link
  what: ra14
  decision: approved
  note: 'composition-and-intra-process-communication -> dma (neighbour): both remove a copy from a data path; unique_ptr handover
    is the software analogue of a DMA transfer'
- kind: link
  what: ra15
  decision: approved
  note: 'costmaps-and-inflation -> slam-and-amcl-localisation-on-a-map (requires): the static layer is the SLAM map and the
    global costmap lives in the map frame AMCL maintains'
- kind: link
  what: ra16
  decision: approved
  note: 'costmaps-and-inflation -> sensors-drivers-and-sensor-msgs (requires): obstacle and voxel layers are fed by LaserScan
    and PointCloud2 topics'
- kind: link
  what: ra17
  decision: approved
  note: 'costmaps-and-inflation -> autonomy-pipeline-sense-to-act (part_of): the costmap is the map stage''s output consumed
    by the plan stage'
- kind: link
  what: ra18
  decision: approved
  note: 'costmaps-and-inflation -> nav2-behaviour-tree-planner-controller-recovery (neighbour): planner and controller servers
    each own a costmap; inflation decides their paths'
- kind: link
  what: ra19
  decision: approved
  note: 'costmaps-and-inflation -> urdf-robot-description-and-robot-state-publisher (neighbour): the robot footprint or radius
    used for inflation comes from the robot''s geometry'
- kind: link
  what: ra20
  decision: approved
  note: 'dds-rtps-and-the-rmw-layer -> topics-and-typed-messages (requires): DDS is the transport under topics; a ROS topic
    is a DDS topic with a mangled name'
- kind: link
  what: ra21
  decision: approved
  note: 'dds-rtps-and-the-rmw-layer -> udp-datagram-service (requires): RTPS runs over UDP datagrams; discovery is multicast
    and data is unicast UDP'
- kind: link
  what: ra22
  decision: approved
  note: 'dds-rtps-and-the-rmw-layer -> ros-domain-id-and-discovery-storms (neighbour): domain IDs and participants are DDS
    entities; discovery cost is a DDS property'
- kind: link
  what: ra23
  decision: approved
  note: 'dds-rtps-and-the-rmw-layer -> qos-policies-and-request-offered-compatibility (neighbour): QoS policies are DDS policies
    surfaced through rmw'
- kind: link
  what: ra24
  decision: approved
  note: 'dds-rtps-and-the-rmw-layer -> tcp-vs-udp-choice (neighbour): DDS chose UDP and rebuilt reliability in RTPS; the same
    trade-off one layer up'
- kind: link
  what: ra25
  decision: approved
  note: 'dds-rtps-and-the-rmw-layer -> transport-layer (neighbour): RTPS is a transport-like layer (sequencing, heartbeats,
    acks) above UDP'
- kind: link
  what: ra26
  decision: approved
  note: 'dds-rtps-and-the-rmw-layer -> retransmission-timeout (neighbour): RTPS reliable writers use heartbeat and acknack
    timers; a retransmission scheme like TCP''s'
- kind: link
  what: ra27
  decision: approved
  note: 'dds-rtps-and-the-rmw-layer -> layering-and-abstraction (same_principle): rmw is a layer boundary that lets vendors
    be swapped without touching user code'
- kind: link
  what: ra28
  decision: approved
  note: 'executor-starvation-and-message-loss-under-load -> nodes-callbacks-and-executors (requires): the starvation half
    is executor scheduling: round-robin over a stale ready set'
- kind: link
  what: ra29
  decision: approved
  note: 'executor-starvation-and-message-loss-under-load -> qos-policies-and-request-offered-compatibility (requires): history
    depth and reliability decide whether loss shows as drops or as stalls'
- kind: link
  what: ra30
  decision: approved
  note: 'executor-starvation-and-message-loss-under-load -> dds-rtps-and-the-rmw-layer (requires): fragmentation, socket buffers
    and writer history are DDS and RTPS mechanisms'
- kind: link
  what: ra31
  decision: approved
  note: 'executor-starvation-and-message-loss-under-load -> head-of-line-blocking (neighbour): a slow callback holding the
    executor blocks unrelated topics; head-of-line blocking in the executor'
- kind: link
  what: ra32
  decision: approved
  note: 'executor-starvation-and-message-loss-under-load -> mss-and-path-mtu (neighbour): 64 kB RTPS fragments over 1500-byte
    MTU; one lost fragment loses the sample'
- kind: link
  what: ra33
  decision: approved
  note: 'executor-starvation-and-message-loss-under-load -> sliding-window-flow-control (neighbour): the bounded history is
    a receiver window with no back-pressure to the sender'
- kind: link
  what: ra34
  decision: approved
  note: 'executor-starvation-and-message-loss-under-load -> loss-as-congestion-signal (neighbour): reliable retransmission
    under loss consumes the bandwidth that caused the loss; TCP''s lesson repeated'
- kind: link
  what: ra35
  decision: approved
  note: 'executor-starvation-and-message-loss-under-load -> composition-and-intra-process-communication (neighbour): intra-process
    delivery is the remedy that removes the network from the path'
- kind: link
  what: ra36
  decision: approved
  note: 'launch-files-namespaces-and-remapping -> parameters-declared-yaml-and-callbacks (requires): launch is where parameter
    YAML files are handed to nodes'
- kind: link
  what: ra37
  decision: approved
  note: 'launch-files-namespaces-and-remapping -> ros2-computation-graph (requires): launch builds the graph: processes, names,
    namespaces'
- kind: link
  what: ra38
  decision: approved
  note: 'launch-files-namespaces-and-remapping -> lifecycle-nodes-and-bringup-order (neighbour): lifecycle transitions are
    driven from launch events or a manager started by launch'
- kind: link
  what: ra39
  decision: approved
  note: 'launch-files-namespaces-and-remapping -> composition-and-intra-process-communication (neighbour): launch decides
    which nodes share a container'
- kind: link
  what: ra40
  decision: approved
  note: 'launch-files-namespaces-and-remapping -> packages-colcon-testing-and-distributions (neighbour): launch files live
    in packages and launch_testing wraps them'
- kind: link
  what: ra41
  decision: approved
  note: 'lifecycle-nodes-and-bringup-order -> launch-files-namespaces-and-remapping (requires): bringup order is a launch
    concern; the lifecycle manager is launched like any node'
- kind: link
  what: ra42
  decision: approved
  note: 'lifecycle-nodes-and-bringup-order -> nodes-callbacks-and-executors (requires): a lifecycle node is a node whose callbacks
    are gated by state'
- kind: link
  what: ra43
  decision: approved
  note: 'lifecycle-nodes-and-bringup-order -> nav2-behaviour-tree-planner-controller-recovery (neighbour): Nav2''s servers
    are lifecycle nodes under a lifecycle manager with bonds'
- kind: link
  what: ra44
  decision: approved
  note: 'lifecycle-nodes-and-bringup-order -> ros2-control-and-the-control-loop (neighbour): controllers and hardware components
    follow the same lifecycle state machine'
- kind: link
  what: ra45
  decision: approved
  note: 'lifecycle-nodes-and-bringup-order -> watchdog-timer (neighbour): the bond heartbeat is a software watchdog: silence
    past the timeout triggers a response'
- kind: link
  what: ra46
  decision: approved
  note: 'lifecycle-nodes-and-bringup-order -> reset-and-boot-chain (neighbour): configure then activate is an ordered boot
    chain for software components'
- kind: link
  what: ra47
  decision: approved
  note: 'lifecycle-nodes-and-bringup-order -> timeout-as-the-failure-detector (same_principle): the bond proves liveness by
    heartbeats arriving on time; absence is the failure signal'
- kind: link
  what: ra48
  decision: approved
  note: 'multi-machine-graphs-and-micro-ros -> dds-rtps-and-the-rmw-layer (requires): multi-host graphs are DDS discovery
    over a network; micro-ROS is DDS-XRCE into DDS'
- kind: link
  what: ra49
  decision: approved
  note: 'multi-machine-graphs-and-micro-ros -> ros-domain-id-and-discovery-storms (requires): all hosts must share a domain
    ID and the discovery cost scales with hosts'
- kind: link
  what: ra50
  decision: approved
  note: 'multi-machine-graphs-and-micro-ros -> microcontroller-as-a-system (requires): micro-ROS targets the MCU; its memory,
    RTOS and peripherals set the limits'
- kind: link
  what: ra51
  decision: approved
  note: 'multi-machine-graphs-and-micro-ros -> jetson-orin-nx-module (neighbour): a Jetson is the typical perception host
    joining the graph as another machine'
- kind: link
  what: ra52
  decision: approved
  note: 'multi-machine-graphs-and-micro-ros -> hailo-15h-and-npu-accelerators (neighbour): an NPU host is another machine
    in the graph running the perception stage'
- kind: link
  what: ra53
  decision: approved
  note: 'multi-machine-graphs-and-micro-ros -> choosing-mcu-mpu-accelerator (neighbour): what runs on MCU, host or accelerator
    is this choice applied to a ROS graph'
- kind: link
  what: ra54
  decision: approved
  note: 'multi-machine-graphs-and-micro-ros -> uart (neighbour): the micro-ROS client-agent link is commonly a UART serial
    transport'
- kind: link
  what: ra55
  decision: approved
  note: 'multi-machine-graphs-and-micro-ros -> ros-time-sim-time-and-timestamps (neighbour): stamped data across hosts needs
    synchronised clocks; the agent stamps for the MCU'
- kind: link
  what: ra56
  decision: approved
  note: 'multi-machine-graphs-and-micro-ros -> ros2-control-and-the-control-loop (neighbour): the host-side hardware component
    often talks to exactly the MCU micro-ROS runs on'
- kind: link
  what: ra57
  decision: approved
  note: 'nav2-behaviour-tree-planner-controller-recovery -> costmaps-and-inflation (requires): planner and controller servers
    consume the global and local costmaps'
- kind: link
  what: ra58
  decision: approved
  note: 'nav2-behaviour-tree-planner-controller-recovery -> actions-goal-feedback-result-cancel (requires): every Nav2 server
    and the BT navigator itself are action servers'
- kind: link
  what: ra59
  decision: approved
  note: 'nav2-behaviour-tree-planner-controller-recovery -> lifecycle-nodes-and-bringup-order (requires): Nav2 is brought
    up by a lifecycle manager with bonds in a fixed order'
- kind: link
  what: ra60
  decision: approved
  note: 'nav2-behaviour-tree-planner-controller-recovery -> autonomy-pipeline-sense-to-act (part_of): Nav2 is the plan and
    control stages of the pipeline'
- kind: link
  what: ra61
  decision: approved
  note: 'nav2-behaviour-tree-planner-controller-recovery -> ros2-control-and-the-control-loop (neighbour): Nav2''s cmd_vel
    is consumed by a ros2_control diff-drive controller'
- kind: link
  what: ra62
  decision: approved
  note: 'nav2-behaviour-tree-planner-controller-recovery -> real-time-against-best-effort-and-the-latency-budget (neighbour):
    the controller server at 20 Hz is soft real-time; the BT at 1 Hz is best effort'
- kind: link
  what: ra63
  decision: approved
  note: 'nodes-callbacks-and-executors -> ros2-computation-graph (requires): a node is the unit of the computation graph'
- kind: link
  what: ra64
  decision: approved
  note: 'nodes-callbacks-and-executors -> executor-starvation-and-message-loss-under-load (causes): a slow callback in a single-threaded
    executor directly causes the starvation failure'
- kind: link
  what: ra65
  decision: approved
  note: 'nodes-callbacks-and-executors -> services-as-rpc-and-the-deadlock-trap (neighbour): the service deadlock is an executor
    property: the response callback needs the thread the caller holds'
- kind: link
  what: ra66
  decision: approved
  note: 'nodes-callbacks-and-executors -> composition-and-intra-process-communication (neighbour): composition puts several
    nodes on one executor'
- kind: link
  what: ra67
  decision: approved
  note: 'nodes-callbacks-and-executors -> interrupts-and-nvic (neighbour): callbacks dispatched by an executor resemble interrupts
    dispatched by priority; the executor lacks preemption'
- kind: link
  what: ra68
  decision: approved
  note: 'odometry-and-sensor-fusion-ekf -> sensors-drivers-and-sensor-msgs (requires): the EKF fuses Imu, Odometry and pose
    topics; their covariances are its inputs'
- kind: link
  what: ra69
  decision: approved
  note: 'odometry-and-sensor-fusion-ekf -> rep-105-frames-map-odom-base-link (requires): the EKF publishes odom to base_link;
    its world_frame rule is REP 105'
- kind: link
  what: ra70
  decision: approved
  note: 'odometry-and-sensor-fusion-ekf -> autonomy-pipeline-sense-to-act (part_of): odometry is the localise stage''s continuous
    estimate'
- kind: link
  what: ra71
  decision: approved
  note: 'odometry-and-sensor-fusion-ekf -> slam-and-amcl-localisation-on-a-map (neighbour): SLAM and AMCL consume odometry
    as the motion model and correct its drift'
- kind: link
  what: ra72
  decision: approved
  note: 'odometry-and-sensor-fusion-ekf -> fuel-gauging (neighbour): both integrate a rate (velocity, current) and correct
    drift with an absolute measurement'
- kind: link
  what: ra73
  decision: approved
  note: 'odometry-and-sensor-fusion-ekf -> ros2-control-and-the-control-loop (neighbour): wheel odometry is computed by the
    diff-drive controller from encoders'
- kind: link
  what: ra74
  decision: approved
  note: 'packages-colcon-testing-and-distributions -> ros2-computation-graph (requires): packages are how nodes and interfaces
    are built and shipped'
- kind: link
  what: ra75
  decision: approved
  note: 'packages-colcon-testing-and-distributions -> launch-files-namespaces-and-remapping (requires): launch_testing runs
    a launch description as a test fixture'
- kind: link
  what: ra76
  decision: approved
  note: 'packages-colcon-testing-and-distributions -> ros-domain-id-and-discovery-storms (requires): tests isolate themselves
    by domain ID so parallel runs do not cross-talk'
- kind: link
  what: ra77
  decision: approved
  note: 'packages-colcon-testing-and-distributions -> simulation-and-tools-gazebo-rviz-rosbag2-cli (neighbour): integration
    tests run against the simulator or recorded bags'
- kind: link
  what: ra78
  decision: approved
  note: 'packages-colcon-testing-and-distributions -> multi-machine-graphs-and-micro-ros (neighbour): every host must run
    the same distribution; micro-ROS builds with its own toolchain'
- kind: link
  what: ra79
  decision: approved
  note: 'parameters-declared-yaml-and-callbacks -> services-as-rpc-and-the-deadlock-trap (requires): parameters are read and
    set through per-node services'
- kind: link
  what: ra80
  decision: approved
  note: 'parameters-declared-yaml-and-callbacks -> ros2-computation-graph (requires): parameters are per node; there is no
    global parameter server'
- kind: link
  what: ra81
  decision: approved
  note: 'parameters-declared-yaml-and-callbacks -> launch-files-namespaces-and-remapping (neighbour): launch passes YAML parameter
    files and overrides to nodes'
- kind: link
  what: ra82
  decision: approved
  note: 'parameters-declared-yaml-and-callbacks -> ros-time-sim-time-and-timestamps (neighbour): use_sim_time is a parameter
    every node declares'
- kind: link
  what: ra83
  decision: approved
  note: 'parameters-declared-yaml-and-callbacks -> lifecycle-nodes-and-bringup-order (neighbour): configure is where parameters
    are read; many cannot change while active'
- kind: link
  what: ra84
  decision: approved
  note: 'qos-mismatch-silent-no-messages -> qos-policies-and-request-offered-compatibility (requires): the mismatch is the
    compatibility table''s incompatible cell'
- kind: link
  what: ra85
  decision: approved
  note: 'qos-mismatch-silent-no-messages -> simulation-and-tools-gazebo-rviz-rosbag2-cli (neighbour): RViz and bag record
    are the usual victims; bag has QoS overrides for this reason'
- kind: link
  what: ra86
  decision: approved
  note: 'qos-mismatch-silent-no-messages -> sensors-drivers-and-sensor-msgs (neighbour): sensor drivers publish best effort;
    a reliable subscriber hears nothing'
- kind: link
  what: ra87
  decision: approved
  note: 'qos-mismatch-silent-no-messages -> head-of-line-blocking (neighbour): a silent connection and a stalled connection
    present the same symptom and are diagnosed together'
- kind: link
  what: ra88
  decision: approved
  note: 'qos-policies-and-request-offered-compatibility -> topics-and-typed-messages (requires): QoS is a property of a topic
    endpoint'
- kind: link
  what: ra89
  decision: approved
  note: 'qos-policies-and-request-offered-compatibility -> dds-rtps-and-the-rmw-layer (requires): the policies and the matching
    rule are DDS definitions'
- kind: link
  what: ra90
  decision: approved
  note: 'qos-policies-and-request-offered-compatibility -> qos-mismatch-silent-no-messages (causes): an incompatible request-offered
    pair produces the silent failure'
- kind: link
  what: ra91
  decision: approved
  note: 'qos-policies-and-request-offered-compatibility -> retransmission-timeout (neighbour): reliable QoS is retransmission
    by heartbeat and acknack; best effort is no retransmission'
- kind: link
  what: ra92
  decision: approved
  note: 'qos-policies-and-request-offered-compatibility -> tcp-vs-udp-choice (neighbour): reliable versus best effort per
    topic is the TCP-or-UDP decision made per stream'
- kind: link
  what: ra93
  decision: approved
  note: 'qos-policies-and-request-offered-compatibility -> timeout-as-the-failure-detector (neighbour): deadline and liveliness
    are timeouts that fire events when positive evidence stops'
- kind: link
  what: ra94
  decision: approved
  note: 'qos-policies-and-request-offered-compatibility -> sliding-window-flow-control (neighbour): history depth is a bounded
    buffer; reliable writers block when it fills'
- kind: link
  what: ra95
  decision: approved
  note: 'qos-policies-and-request-offered-compatibility -> negotiate-before-committing (same_principle): endpoints match offered
    against requested at discovery and only then connect'
- kind: link
  what: ra96
  decision: approved
  note: 'qos-policies-and-request-offered-compatibility -> end-to-end-vs-hop-by-hop (same_principle): reliability is provided
    end to end between writer and reader, not by the network'
- kind: link
  what: ra97
  decision: approved
  note: 'real-time-against-best-effort-and-the-latency-budget -> nodes-callbacks-and-executors (requires): the standard executor''s
    scheduling is the first thing the real-time path must replace'
- kind: link
  what: ra98
  decision: approved
  note: 'real-time-against-best-effort-and-the-latency-budget -> dds-rtps-and-the-rmw-layer (requires): transport and middleware
    queueing are terms in the budget; RMW choice affects determinism'
- kind: link
  what: ra99
  decision: approved
  note: 'real-time-against-best-effort-and-the-latency-budget -> ros2-control-and-the-control-loop (neighbour): the control
    loop is the principle''s hard-real-time realisation'
- kind: link
  what: ra100
  decision: approved
  note: 'real-time-against-best-effort-and-the-latency-budget -> interrupts-and-nvic (neighbour): priority preemption in hardware
    is what SCHED_FIFO imitates in software'
- kind: link
  what: ra101
  decision: approved
  note: 'real-time-against-best-effort-and-the-latency-budget -> watchdog-timer (neighbour): a watchdog enforces the deadline
    when the software cannot'
- kind: link
  what: ra102
  decision: approved
  note: 'real-time-against-best-effort-and-the-latency-budget -> power-performance-trade-off (neighbour): frequency scaling
    and sleep states are jitter sources on the real-time path'
- kind: link
  what: ra103
  decision: approved
  note: 'real-time-against-best-effort-and-the-latency-budget -> composition-and-intra-process-communication (neighbour):
    intra-process delivery removes serialisation from the latency budget'
- kind: link
  what: ra104
  decision: approved
  note: 'real-time-against-best-effort-and-the-latency-budget -> budget-and-margin-principle (same_principle): the latency
    budget subtracts every known delay from the deadline and designs to what remains'
- kind: link
  what: ra105
  decision: approved
  note: 'real-time-against-best-effort-and-the-latency-budget -> propagation-delay-against-the-unit-time (same_principle):
    the ratio of path delay to loop period decides whether the design is feasible'
- kind: link
  what: ra106
  decision: approved
  note: 'rep-105-frames-map-odom-base-link -> tf2-transform-tree-and-time-travel (requires): the frames are a tf2 tree; REP
    105 says who publishes which edge'
- kind: link
  what: ra107
  decision: approved
  note: 'rep-105-frames-map-odom-base-link -> odometry-and-sensor-fusion-ekf (neighbour): the EKF is the usual odom to base_link
    authority'
- kind: link
  what: ra108
  decision: approved
  note: 'rep-105-frames-map-odom-base-link -> slam-and-amcl-localisation-on-a-map (neighbour): SLAM and AMCL are the map to
    odom authority'
- kind: link
  what: ra109
  decision: approved
  note: 'rep-105-frames-map-odom-base-link -> costmaps-and-inflation (neighbour): global costmap in map, local costmap in
    odom, because of the drift-versus-jump property'
- kind: link
  what: ra110
  decision: approved
  note: 'ros-domain-id-and-discovery-storms -> dds-rtps-and-the-rmw-layer (requires): the domain, participants and discovery
    are DDS mechanisms'
- kind: link
  what: ra111
  decision: approved
  note: 'ros-domain-id-and-discovery-storms -> ports-and-demultiplexing (requires): a domain ID is arithmetic on UDP port
    numbers'
- kind: link
  what: ra112
  decision: approved
  note: 'ros-domain-id-and-discovery-storms -> sros2-and-dds-security (neighbour): a domain ID is not a credential; SROS2
    is what is'
- kind: link
  what: ra113
  decision: approved
  note: 'ros-domain-id-and-discovery-storms -> multi-machine-graphs-and-micro-ros (neighbour): discovery traffic is what multi-host
    graphs multiply'
- kind: link
  what: ra114
  decision: approved
  note: 'ros-domain-id-and-discovery-storms -> packages-colcon-testing-and-distributions (neighbour): tests pick isolated
    domain IDs to avoid cross-talk'
- kind: link
  what: ra115
  decision: approved
  note: 'ros-time-sim-time-and-timestamps -> topics-and-typed-messages (requires): /clock is a topic and stamps live in message
    headers'
- kind: link
  what: ra116
  decision: approved
  note: 'ros-time-sim-time-and-timestamps -> parameters-declared-yaml-and-callbacks (requires): use_sim_time is a parameter'
- kind: link
  what: ra117
  decision: approved
  note: 'ros-time-sim-time-and-timestamps -> tf2-transform-tree-and-time-travel (neighbour): tf2 lookups are by ROS time;
    mixed clocks break them'
- kind: link
  what: ra118
  decision: approved
  note: 'ros-time-sim-time-and-timestamps -> simulation-and-tools-gazebo-rviz-rosbag2-cli (neighbour): Gazebo and bag play
    are the /clock publishers'
- kind: link
  what: ra119
  decision: approved
  note: 'ros-time-sim-time-and-timestamps -> mcu-clocks-and-pll (neighbour): the hardware clock source under the system clock;
    drift and synchronisation start there'
- kind: link
  what: ra120
  decision: approved
  note: 'ros-time-sim-time-and-timestamps -> multi-machine-graphs-and-micro-ros (neighbour): stamps across hosts need synchronised
    wall clocks'
- kind: link
  what: ra121
  decision: approved
  note: 'ros2-computation-graph -> layering-and-abstraction (requires): the rclcpp over rcl over rmw over DDS stack is explicit
    layering'
- kind: link
  what: ra122
  decision: approved
  note: 'ros2-computation-graph -> hardware-abstraction-layers (neighbour): ROS 2 sits in the application layer over the OS;
    its own stack repeats the pattern'
- kind: link
  what: ra123
  decision: approved
  note: 'ros2-computation-graph -> osi-as-reference-not-implementation (neighbour): the computation graph is a reference model;
    what runs is DDS participants and processes'
- kind: link
  what: ra124
  decision: approved
  note: 'ros2-computation-graph -> topics-and-typed-messages (neighbour): topics are the graph''s edges'
- kind: link
  what: ra125
  decision: approved
  note: 'ros2-computation-graph -> nodes-callbacks-and-executors (neighbour): nodes are the graph''s vertices'
- kind: link
  what: ra126
  decision: approved
  note: 'ros2-computation-graph -> packages-colcon-testing-and-distributions (neighbour): packages and distributions are how
    the graph''s parts are built and versioned'
- kind: link
  what: ra127
  decision: approved
  note: 'ros2-computation-graph -> layering-and-abstraction (same_principle): the rclcpp over rcl over rmw over DDS stack
    is explicit layering'
- kind: link
  what: ra128
  decision: approved
  note: 'ros2-control-and-the-control-loop -> urdf-robot-description-and-robot-state-publisher (requires): the ros2_control
    tags in the URDF declare joints and interfaces'
- kind: link
  what: ra129
  decision: approved
  note: 'ros2-control-and-the-control-loop -> lifecycle-nodes-and-bringup-order (requires): controllers and hardware components
    are lifecycle-managed'
- kind: link
  what: ra130
  decision: approved
  note: 'ros2-control-and-the-control-loop -> real-time-against-best-effort-and-the-latency-budget (requires): the loop needs
    SCHED_FIFO, locked memory and a real-time kernel; the principle applied'
- kind: link
  what: ra131
  decision: approved
  note: 'ros2-control-and-the-control-loop -> autonomy-pipeline-sense-to-act (part_of): ros2_control is the act stage'
- kind: link
  what: ra132
  decision: approved
  note: 'ros2-control-and-the-control-loop -> nav2-behaviour-tree-planner-controller-recovery (neighbour): the diff-drive
    controller consumes Nav2''s cmd_vel'
- kind: link
  what: ra133
  decision: approved
  note: 'ros2-control-and-the-control-loop -> odometry-and-sensor-fusion-ekf (neighbour): the diff-drive controller publishes
    the wheel odometry the EKF fuses'
- kind: link
  what: ra134
  decision: approved
  note: 'ros2-control-and-the-control-loop -> timers-and-pwm (neighbour): below the hardware interface the motor is driven
    by PWM from a timer'
- kind: link
  what: ra135
  decision: approved
  note: 'ros2-control-and-the-control-loop -> can-bus (neighbour): CAN is the common bus between the hardware component and
    motor drivers'
- kind: link
  what: ra136
  decision: approved
  note: 'ros2-control-and-the-control-loop -> multi-machine-graphs-and-micro-ros (neighbour): the hardware component often
    talks to an MCU running the inner loop'
- kind: link
  what: ra137
  decision: approved
  note: 'ros2-control-and-the-control-loop -> feedback-control-stability (same_principle): a controller with loop delay and
    gain obeys the same stability condition as a power supply loop'
- kind: link
  what: ra138
  decision: approved
  note: 'sensors-drivers-and-sensor-msgs -> topics-and-typed-messages (requires): sensor data is published on typed topics
    with headers'
- kind: link
  what: ra139
  decision: approved
  note: 'sensors-drivers-and-sensor-msgs -> qos-policies-and-request-offered-compatibility (requires): the SensorData profile
    is best effort; subscribers must match'
- kind: link
  what: ra140
  decision: approved
  note: 'sensors-drivers-and-sensor-msgs -> rep-105-frames-map-odom-base-link (requires): every sample''s frame_id names a
    tf frame under REP 105 conventions'
- kind: link
  what: ra141
  decision: approved
  note: 'sensors-drivers-and-sensor-msgs -> autonomy-pipeline-sense-to-act (part_of): sensors are the sense stage'
- kind: link
  what: ra142
  decision: approved
  note: 'sensors-drivers-and-sensor-msgs -> odometry-and-sensor-fusion-ekf (neighbour): IMU and encoder data feed the EKF'
- kind: link
  what: ra143
  decision: approved
  note: 'sensors-drivers-and-sensor-msgs -> costmaps-and-inflation (neighbour): scans and clouds feed the obstacle layers'
- kind: link
  what: ra144
  decision: approved
  note: 'sensors-drivers-and-sensor-msgs -> adc-basics (neighbour): analogue sensors reach a driver through an ADC; the sensor_msgs
    value starts there'
- kind: link
  what: ra145
  decision: approved
  note: 'sensors-drivers-and-sensor-msgs -> i2c-bus (neighbour): IMUs and small sensors are usually read over I2C before becoming
    messages'
- kind: link
  what: ra146
  decision: approved
  note: 'sensors-drivers-and-sensor-msgs -> spi-bus (neighbour): high-rate sensors are read over SPI before becoming messages'
- kind: link
  what: ra147
  decision: approved
  note: 'sensors-drivers-and-sensor-msgs -> hailo-15h-and-npu-accelerators (neighbour): camera streams are consumed by an
    NPU for perception'
- kind: link
  what: ra148
  decision: approved
  note: 'sensors-drivers-and-sensor-msgs -> jetson-orin-nx-module (neighbour): a Jetson is the usual host for camera and lidar
    drivers and perception'
- kind: link
  what: ra149
  decision: approved
  note: 'services-as-rpc-and-the-deadlock-trap -> nodes-callbacks-and-executors (requires): the deadlock is an executor-thread
    property'
- kind: link
  what: ra150
  decision: approved
  note: 'services-as-rpc-and-the-deadlock-trap -> topics-and-typed-messages (requires): services reuse the IDL with request
    and response halves'
- kind: link
  what: ra151
  decision: approved
  note: 'services-as-rpc-and-the-deadlock-trap -> actions-goal-feedback-result-cancel (neighbour): actions are the long-running
    form of a service'
- kind: link
  what: ra152
  decision: approved
  note: 'services-as-rpc-and-the-deadlock-trap -> parameters-declared-yaml-and-callbacks (neighbour): parameter access is
    a set of services'
- kind: link
  what: ra153
  decision: approved
  note: 'services-as-rpc-and-the-deadlock-trap -> connection-mode-vs-connectionless (neighbour): a service is a request-reply
    exchange without a connection; the correlation is by sequence number'
- kind: link
  what: ra154
  decision: approved
  note: 'simulation-and-tools-gazebo-rviz-rosbag2-cli -> ros-time-sim-time-and-timestamps (requires): simulation and replay
    own the clock'
- kind: link
  what: ra155
  decision: approved
  note: 'simulation-and-tools-gazebo-rviz-rosbag2-cli -> launch-files-namespaces-and-remapping (requires): simulation, bridge
    and viewer are launched together with use_sim_time set'
- kind: link
  what: ra156
  decision: approved
  note: 'simulation-and-tools-gazebo-rviz-rosbag2-cli -> topics-and-typed-messages (requires): all four tools are topic subscribers
    or publishers'
- kind: link
  what: ra157
  decision: approved
  note: 'simulation-and-tools-gazebo-rviz-rosbag2-cli -> packages-colcon-testing-and-distributions (neighbour): integration
    tests run against simulation; Gazebo is version-paired per distribution'
- kind: link
  what: ra158
  decision: approved
  note: 'simulation-and-tools-gazebo-rviz-rosbag2-cli -> urdf-robot-description-and-robot-state-publisher (neighbour): RViz
    and Gazebo render and spawn the URDF'
- kind: link
  what: ra159
  decision: approved
  note: 'simulation-and-tools-gazebo-rviz-rosbag2-cli -> qos-mismatch-silent-no-messages (neighbour): RViz and bag record
    are the usual victims of QoS mismatch'
- kind: link
  what: ra160
  decision: approved
  note: 'simulation-and-tools-gazebo-rviz-rosbag2-cli -> debug-and-bring-up (neighbour): the CLI and the bag are to a robot
    what the debugger and the serial console are to firmware'
- kind: link
  what: ra161
  decision: approved
  note: 'slam-and-amcl-localisation-on-a-map -> odometry-and-sensor-fusion-ekf (requires): both consume odometry as the motion
    model and publish the correction over it'
- kind: link
  what: ra162
  decision: approved
  note: 'slam-and-amcl-localisation-on-a-map -> rep-105-frames-map-odom-base-link (requires): map to odom is the edge SLAM
    and AMCL own'
- kind: link
  what: ra163
  decision: approved
  note: 'slam-and-amcl-localisation-on-a-map -> autonomy-pipeline-sense-to-act (part_of): SLAM is the map stage and AMCL the
    localise stage'
- kind: link
  what: ra164
  decision: approved
  note: 'slam-and-amcl-localisation-on-a-map -> costmaps-and-inflation (neighbour): the occupancy grid is the costmap''s static
    layer'
- kind: link
  what: ra165
  decision: approved
  note: 'slam-and-amcl-localisation-on-a-map -> simulation-and-tools-gazebo-rviz-rosbag2-cli (neighbour): maps are built from
    bags and checked in RViz'
- kind: link
  what: ra166
  decision: approved
  note: 'sros2-and-dds-security -> dds-rtps-and-the-rmw-layer (requires): the plugins are DDS-Security plugins inside the
    vendor library'
- kind: link
  what: ra167
  decision: approved
  note: 'sros2-and-dds-security -> ros-domain-id-and-discovery-storms (requires): security exists because the domain ID is
    not a credential'
- kind: link
  what: ra168
  decision: approved
  note: 'sros2-and-dds-security -> launch-files-namespaces-and-remapping (neighbour): enclaves are assigned per process at
    launch'
- kind: link
  what: ra169
  decision: approved
  note: 'sros2-and-dds-security -> multi-machine-graphs-and-micro-ros (neighbour): the micro-ROS client link is the unsecured
    edge of a secured graph'
- kind: link
  what: ra170
  decision: approved
  note: 'tf2-transform-tree-and-time-travel -> topics-and-typed-messages (requires): /tf and /tf_static are topics of TransformStamped'
- kind: link
  what: ra171
  decision: approved
  note: 'tf2-transform-tree-and-time-travel -> ros-time-sim-time-and-timestamps (requires): every lookup is at a ROS time;
    the buffer is indexed by it'
- kind: link
  what: ra172
  decision: approved
  note: 'tf2-transform-tree-and-time-travel -> rep-105-frames-map-odom-base-link (neighbour): REP 105 names the tree''s standard
    frames'
- kind: link
  what: ra173
  decision: approved
  note: 'tf2-transform-tree-and-time-travel -> urdf-robot-description-and-robot-state-publisher (neighbour): robot_state_publisher
    fills the static and joint edges of the tree'
- kind: link
  what: ra174
  decision: approved
  note: 'tf2-transform-tree-and-time-travel -> sensors-drivers-and-sensor-msgs (neighbour): sensor frame_ids are leaves of
    the tree'
- kind: link
  what: ra175
  decision: approved
  note: 'topics-and-typed-messages -> ros2-computation-graph (requires): topics are the computation graph''s edges'
- kind: link
  what: ra176
  decision: approved
  note: 'topics-and-typed-messages -> qos-policies-and-request-offered-compatibility (neighbour): QoS is set per topic endpoint'
- kind: link
  what: ra177
  decision: approved
  note: 'topics-and-typed-messages -> services-as-rpc-and-the-deadlock-trap (neighbour): the other communication pattern over
    the same IDL'
- kind: link
  what: ra178
  decision: approved
  note: 'topics-and-typed-messages -> sensors-drivers-and-sensor-msgs (neighbour): sensor_msgs is the main typed contract
    on topics'
- kind: link
  what: ra179
  decision: approved
  note: 'topics-and-typed-messages -> protocol-data-unit (neighbour): a serialised message is the PDU of the topic layer;
    the IDL defines its structure'
- kind: link
  what: ra180
  decision: approved
  note: 'topics-and-typed-messages -> layering-and-abstraction (same_principle): a topic hides who produces and consumes;
    the interface is the type, not the peer'
- kind: link
  what: ra181
  decision: approved
  note: 'urdf-robot-description-and-robot-state-publisher -> tf2-transform-tree-and-time-travel (requires): the URDF becomes
    the static and joint edges of the tf tree'
- kind: link
  what: ra182
  decision: approved
  note: 'urdf-robot-description-and-robot-state-publisher -> parameters-declared-yaml-and-callbacks (requires): the description
    is passed as the robot_description parameter'
- kind: link
  what: ra183
  decision: approved
  note: 'urdf-robot-description-and-robot-state-publisher -> ros2-control-and-the-control-loop (neighbour): the URDF carries
    the ros2_control tags'
- kind: link
  what: ra184
  decision: approved
  note: 'urdf-robot-description-and-robot-state-publisher -> simulation-and-tools-gazebo-rviz-rosbag2-cli (neighbour): Gazebo
    spawns and RViz renders the description'
- kind: link
  what: ra185
  decision: approved
  note: 'urdf-robot-description-and-robot-state-publisher -> costmaps-and-inflation (neighbour): the footprint used for inflation
    derives from the robot''s geometry'
- kind: link
  what: ra186
  decision: approved
  note: 'udp-datagram-service -> dds-rtps-and-the-rmw-layer (neighbour): RTPS over UDP is the main consumer of the datagram
    service in a robot'
- kind: link
  what: ra187
  decision: approved
  note: 'transport-layer -> dds-rtps-and-the-rmw-layer (neighbour): RTPS rebuilds transport functions above UDP; a second
    example of the layer''s job'
- kind: link
  what: ra188
  decision: approved
  note: 'tcp-vs-udp-choice -> qos-policies-and-request-offered-compatibility (neighbour): DDS reliability QoS is the same
    choice made per topic rather than per socket'
- kind: link
  what: ra189
  decision: approved
  note: 'retransmission-timeout -> qos-policies-and-request-offered-compatibility (neighbour): reliable QoS is retransmission
    driven by heartbeat and acknack timers'
- kind: link
  what: ra190
  decision: approved
  note: 'ports-and-demultiplexing -> ros-domain-id-and-discovery-storms (neighbour): the ROS domain ID is port arithmetic;
    participant limits are port-range limits'
- kind: link
  what: ra191
  decision: approved
  note: 'protocol-data-unit -> topics-and-typed-messages (neighbour): a ROS message is a PDU defined by an IDL'
- kind: link
  what: ra192
  decision: approved
  note: 'connection-mode-vs-connectionless -> services-as-rpc-and-the-deadlock-trap (neighbour): a ROS service is connectionless
    request-reply correlated by sequence number'
- kind: link
  what: ra193
  decision: approved
  note: 'head-of-line-blocking -> executor-starvation-and-message-loss-under-load (neighbour): the executor''s round-robin
    stall is head-of-line blocking in application scheduling'
- kind: link
  what: ra194
  decision: approved
  note: 'mss-and-path-mtu -> executor-starvation-and-message-loss-under-load (neighbour): RTPS fragmentation of large samples
    over the MTU is where point clouds are lost'
- kind: link
  what: ra195
  decision: approved
  note: 'sliding-window-flow-control -> executor-starvation-and-message-loss-under-load (neighbour): DDS history depth is
    a bounded window without sender back-pressure'
- kind: link
  what: ra196
  decision: approved
  note: 'loss-as-congestion-signal -> executor-starvation-and-message-loss-under-load (neighbour): reliable DDS under loss
    retransmits into the congestion; the TCP lesson restated'
- kind: link
  what: ra197
  decision: approved
  note: 'negotiate-before-committing -> qos-policies-and-request-offered-compatibility (same_principle): QoS matching at discovery
    is capability negotiation before any data flows'
- kind: link
  what: ra198
  decision: approved
  note: 'end-to-end-vs-hop-by-hop -> qos-policies-and-request-offered-compatibility (same_principle): DDS reliability is end
    to end between writer and reader over an unreliable network'
- kind: link
  what: ra199
  decision: approved
  note: 'timeout-as-the-failure-detector -> lifecycle-nodes-and-bringup-order (same_principle): the Nav2 bond declares a server
    dead when heartbeats stop arriving on time'
- kind: link
  what: ra200
  decision: approved
  note: 'timeout-as-the-failure-detector -> qos-policies-and-request-offered-compatibility (neighbour): deadline and liveliness
    QoS are timeouts raised as events'
- kind: link
  what: ra201
  decision: approved
  note: 'layering-and-abstraction -> ros2-computation-graph (same_principle): the ROS 2 client-library stack is the principle
    applied to middleware'
- kind: link
  what: ra202
  decision: approved
  note: 'hardware-abstraction-layers -> ros2-computation-graph (neighbour): ROS 2 is the application layer in that stack and
    repeats its layering internally'
- kind: link
  what: ra203
  decision: approved
  note: 'osi-as-reference-not-implementation -> ros2-computation-graph (neighbour): the computation graph is a reference model
    distinct from the DDS entities that implement it'
- kind: link
  what: ra204
  decision: approved
  note: 'feedback-control-stability -> ros2-control-and-the-control-loop (same_principle): a ros2_control PID loop with delay
    obeys the same phase-margin condition'
- kind: link
  what: ra205
  decision: approved
  note: 'budget-and-margin-principle -> real-time-against-best-effort-and-the-latency-budget (same_principle): the end-to-end
    latency budget is a budget-and-margin calculation in time'
- kind: link
  what: ra206
  decision: approved
  note: 'propagation-delay-against-the-unit-time -> real-time-against-best-effort-and-the-latency-budget (same_principle):
    path delay against loop period is the same ratio that decides a bus or a link'
- kind: link
  what: ra207
  decision: approved
  note: 'microcontroller-as-a-system -> multi-machine-graphs-and-micro-ros (neighbour): micro-ROS is the ROS 2 face of the
    microcontroller'
- kind: link
  what: ra208
  decision: approved
  note: 'choosing-mcu-mpu-accelerator -> multi-machine-graphs-and-micro-ros (neighbour): a ROS graph spread over MCU, host
    and accelerator is this choice realised'
- kind: link
  what: ra209
  decision: approved
  note: 'jetson-orin-nx-module -> multi-machine-graphs-and-micro-ros (neighbour): a Jetson joins the graph as the perception
    host'
- kind: link
  what: ra210
  decision: approved
  note: 'hailo-15h-and-npu-accelerators -> sensors-drivers-and-sensor-msgs (neighbour): camera topics are the NPU''s input
    stream'
- kind: link
  what: ra211
  decision: approved
  note: 'uart -> multi-machine-graphs-and-micro-ros (neighbour): the micro-ROS serial transport is a UART link'
- kind: link
  what: ra212
  decision: approved
  note: 'fuel-gauging -> odometry-and-sensor-fusion-ekf (neighbour): coulomb counting plus voltage correction is dead reckoning
    plus an absolute fix'
- kind: link
  what: ra213
  decision: approved
  note: 'mcu-clocks-and-pll -> ros-time-sim-time-and-timestamps (neighbour): the hardware clock under the system clock; where
    drift originates'
- kind: link
  what: ra214
  decision: approved
  note: 'interrupts-and-nvic -> real-time-against-best-effort-and-the-latency-budget (neighbour): hardware priority preemption
    is what real-time scheduling imitates in software'
- kind: link
  what: ra215
  decision: approved
  note: 'watchdog-timer -> lifecycle-nodes-and-bringup-order (neighbour): the bond heartbeat is a software watchdog over a
    node'
- kind: link
  what: ra216
  decision: approved
  note: 'reset-and-boot-chain -> lifecycle-nodes-and-bringup-order (neighbour): configure then activate is the boot chain
    for software components'
- kind: link
  what: ra217
  decision: approved
  note: 'power-performance-trade-off -> real-time-against-best-effort-and-the-latency-budget (neighbour): frequency scaling
    and sleep states are jitter sources on a real-time path'
- kind: link
  what: ra218
  decision: approved
  note: 'adc-basics -> sensors-drivers-and-sensor-msgs (neighbour): analogue sensor values become sensor_msgs after an ADC'
- kind: link
  what: ra219
  decision: approved
  note: 'i2c-bus -> sensors-drivers-and-sensor-msgs (neighbour): IMUs are read over I2C before a driver publishes Imu'
- kind: link
  what: ra220
  decision: approved
  note: 'spi-bus -> sensors-drivers-and-sensor-msgs (neighbour): high-rate sensors are read over SPI before a driver publishes'
- kind: link
  what: ra221
  decision: approved
  note: 'can-bus -> ros2-control-and-the-control-loop (neighbour): CAN is the common bus from the hardware component to motor
    drivers'
- kind: link
  what: ra222
  decision: approved
  note: 'timers-and-pwm -> ros2-control-and-the-control-loop (neighbour): the motor command written by the loop ends as a
    PWM duty cycle'
- kind: link
  what: ra223
  decision: approved
  note: 'dma -> composition-and-intra-process-communication (neighbour): both remove a copy from the data path'
- kind: link
  what: ra224
  decision: approved
  note: 'debug-and-bring-up -> simulation-and-tools-gazebo-rviz-rosbag2-cli (neighbour): the ros2 CLI and bags are the robot-level
    counterpart of the debugger and serial console'
- kind: merge
  what: odometry-and-sensor-fusion-ekf + fuel-gauging
  decision: rejected
  note: same estimator shape; proposed as neighbours, a shared principle concept is the alternative kept as the researcher
    recommended; blanket approval 2026-10-13
- kind: merge
  what: qos-mismatch-silent-no-messages into qos-policies-and-request-offered-compatibility
  decision: rejected
  note: optional if thirty concepts is too many; researcher recommends keeping the failure mode separate kept as the researcher
    recommended; blanket approval 2026-10-13
- kind: merge
  what: rep-105-frames-map-odom-base-link into tf2-transform-tree-and-time-travel
  decision: rejected
  note: optional; researcher recommends keeping convention and mechanism apart kept as the researcher recommended; blanket
    approval 2026-10-13
added:
- actions-goal-feedback-result-cancel
- autonomy-pipeline-sense-to-act
- composition-and-intra-process-communication
- costmaps-and-inflation
- dds-rtps-and-the-rmw-layer
- executor-starvation-and-message-loss-under-load
- launch-files-namespaces-and-remapping
- lifecycle-nodes-and-bringup-order
- multi-machine-graphs-and-micro-ros
- nav2-behaviour-tree-planner-controller-recovery
- nodes-callbacks-and-executors
- odometry-and-sensor-fusion-ekf
- packages-colcon-testing-and-distributions
- parameters-declared-yaml-and-callbacks
- qos-mismatch-silent-no-messages
- qos-policies-and-request-offered-compatibility
- real-time-against-best-effort-and-the-latency-budget
- rep-105-frames-map-odom-base-link
- ros-domain-id-and-discovery-storms
- ros-time-sim-time-and-timestamps
- ros2-computation-graph
- ros2-control-and-the-control-loop
- sensors-drivers-and-sensor-msgs
- services-as-rpc-and-the-deadlock-trap
- simulation-and-tools-gazebo-rviz-rosbag2-cli
- slam-and-amcl-localisation-on-a-map
- sros2-and-dds-security
- tf2-transform-tree-and-time-travel
- topics-and-typed-messages
- urdf-robot-description-and-robot-state-publisher
merged: []
relinked:
- l1457
- l1458
- l1459
- l1460
- l1461
- l1462
- l1463
- l1464
- l1465
- l1466
- l1467
- l1468
- l1469
- l1470
- l1471
- l1472
- l1473
- l1474
- l1475
- l1476
- l1477
- l1478
- l1479
- l1480
- l1481
- l1482
- l1483
- l1484
- l1485
- l1486
- l1487
- l1488
- l1489
- l1490
- l1491
- l1492
- l1493
- l1494
- l1495
- l1496
- l1497
- l1498
- l1499
- l1500
- l1501
- l1502
- l1503
- l1504
- l1505
- l1506
- l1507
- l1508
- l1509
- l1510
- l1511
- l1512
- l1513
- l1514
- l1515
- l1516
- l1517
- l1518
- l1519
- l1520
- l1521
- l1522
- l1523
- l1524
- l1525
- l1526
- l1527
- l1528
- l1529
- l1530
- l1531
- l1532
- l1533
- l1534
- l1535
- l1536
- l1537
- l1538
- l1539
- l1540
- l1541
- l1542
- l1543
- l1544
- l1545
- l1546
- l1547
- l1548
- l1549
- l1550
- l1551
- l1552
- l1553
- l1554
- l1555
- l1556
- l1557
- l1558
- l1559
- l1560
- l1561
- l1562
- l1563
- l1564
- l1565
- l1566
- l1567
- l1568
- l1569
- l1570
- l1571
- l1572
- l1573
- l1574
- l1575
- l1576
- l1577
- l1578
- l1579
- l1580
- l1581
- l1582
- l1583
- l1584
- l1585
- l1586
- l1587
- l1588
- l1589
- l1590
- l1591
- l1592
- l1593
- l1594
- l1595
- l1596
- l1597
- l1598
- l1599
- l1600
- l1601
- l1602
- l1603
- l1604
- l1605
- l1606
- l1607
- l1608
- l1609
- l1610
- l1611
- l1612
- l1613
- l1614
- l1615
- l1616
- l1617
- l1618
- l1619
- l1620
- l1621
- l1622
- l1623
- l1624
- l1625
- l1626
- l1627
- l1628
- l1629
- l1630
- l1631
- l1632
- l1633
- l1634
- l1635
- l1636
- l1637
- l1638
- l1639
- l1640
- l1641
- l1642
- l1643
- l1644
- l1645
- l1646
- l1647
- l1648
- l1649
- l1650
- l1651
- l1652
- l1653
- l1654
- l1655
- l1656
- l1657
- l1658
- l1659
- l1660
- l1661
- l1662
- l1663
- l1664
- l1665
- l1666
- l1667
- l1668
- l1669
- l1670
- l1671
- l1672
- l1673
- l1674
- l1675
- l1676
- l1677
- l1678
- l1679
- l1680
moved: []
cross_topic_links:
- l1464
- l1465
- l1470
- l1477
- l1480
- l1481
- l1482
- l1483
- l1487
- l1488
- l1489
- l1490
- l1501
- l1502
- l1503
- l1506
- l1507
- l1508
- l1509
- l1510
- l1523
- l1528
- l1543
- l1547
- l1548
- l1549
- l1550
- l1551
- l1552
- l1556
- l1557
- l1558
- l1560
- l1561
- l1567
- l1575
- l1577
- l1578
- l1579
- l1583
- l1590
- l1591
- l1593
- l1600
- l1601
- l1602
- l1603
- l1604
- l1609
- l1616
- l1635
- l1636
- l1642
- l1643
- l1644
- l1645
- l1646
- l1647
- l1648
- l1649
- l1650
- l1651
- l1652
- l1653
- l1654
- l1655
- l1656
- l1657
- l1658
- l1659
- l1660
- l1661
- l1662
- l1663
- l1664
- l1665
- l1666
- l1667
- l1668
- l1669
- l1670
- l1671
- l1672
- l1673
- l1674
- l1675
- l1676
- l1677
- l1678
- l1679
- l1680
---

# Graph review: ros2-and-autonomy (2026-10-13, add-subject)

Researcher proposal awaiting the user's decisions. The full proposal with the sources table, the concept table, the link table with justifications, the cross-topic section, suggested merges, the learning order and the sourcing gaps is `inbox/proposal-ros2-and-autonomy.md`; the links themselves are in `inbox/links-ros2-and-autonomy.yaml`.

- 30 concepts proposed under `concepts/`, all `confirmed: false`, `layer: black_box`.
- 224 links proposed (185 from the new concepts' frontmatter, 39 reverse links from existing concepts), 91 of them cross-topic, 17 `same_principle`.
- 3 merge questions, none required.
- `requires` graph: no cycle in the union of confirmed and proposed edges (checked by script); every new concept has at least one `requires` or `part_of` resolving to a file.

Every decision above is `deferred` until the user approves, rejects or changes it in chat or in the app; `added`, `merged`, `relinked`, `moved` and `cross_topic_links` stay empty until then.

## Decisions ({DATE})

Applied under the user's blanket approval: every concept and every non-analogy link confirmed; merges and moves kept as the researcher recommended; analogy links kept as text in the concept files.
