---
slug: multi-machine-graphs-and-micro-ros
name: "Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent"
subjects: [ros2-and-autonomy]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]]", "[[The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt]]", "[[The microcontroller as a system]]"]
causes: []
neighbour: ["[[Nvidia Jetson Orin NX as a system-on-module]]", "[[Hailo-15H and neural-network accelerators]]", "[[Choosing between an MCU, an MPU or SoM, and an accelerator]]", "[[UART: asynchronous framing on an agreed baud rate]]", "[[ROS time against wall time: use_sim_time, the /clock topic and stamped messages]]", "[[ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not]]"]
same_principle: []
analogy:
  - target: "[[IoT devices behind a gateway: constrained devices speak a light protocol to a gateway that represents them on the main message bus]]"
    breaks_where: "the gateway (the micro-ROS agent) does not translate between two worlds but creates real DDS participants on behalf of each client, so the microcontroller's publishers appear as ordinary ROS 2 nodes to every tool; the client side is compiled with static memory pools and fixed-size messages because there is no heap to speak of; and across ordinary computers there is no gateway at all, the same discovery that works on one LAN works across machines as long as multicast or configured peers reach them"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the two distribution cases: across computers, 'nodes can communicate with other nodes within the same process, in a different process, or on a different machine' with no configuration beyond the same domain ID and a network that carries discovery, so a perception computer and a base computer form one graph; and down to microcontrollers, where ROS 2 itself cannot run but control and sensing deadlines live, so micro-ROS 'brings all major core concepts such as nodes, publish/subscribe, client/service, node graph, lifecycle' onto MCUs over an RTOS (FreeRTOS, Zephyr, NuttX) with the standard rcl plus a C convenience layer rclc."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/micro-ros-documentation.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the big computers join one network automatically; the tiny chips join through a helper program that speaks for them'"
  - id: c2
    slot: mechanism
    text: "Explains the agent mechanism: micro-ROS uses DDS-XRCE, 'a client-server architecture, where low resource devices, called XRCE Clients, are connected to a server, called XRCE Agent, which acts on behalf of its clients in the DDS Global-Data-Space'; the client is a C99 library that is 'completely dynamic memory free', under 75 KB flash and about 3 KB RAM for a publisher-subscriber application, reaches the agent over serial (UART, USB), UDP, TCP or custom transports, and the agent, running on a Linux host, creates the DDS entities so that standard tools 'can be used to introspect the topology' and the MCU's topics look like any other."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/micro-ros-documentation.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains what the division of work usually is and why: the MCU runs the deterministic part (motor PID, encoder counting, IMU sampling, safety stops) under an RTOS with the rclc executor's sequential and triggered execution, publishing fixed-size messages; the host computer runs localisation, planning and the rest; and perception on images or point clouds runs on an edge accelerator (a Jetson module's GPU or a Hailo NPU) that joins the graph as another machine; the split follows deadlines and memory, not convenience, and ros2_control's hardware component on the host often talks to exactly such an MCU."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/micro-ros-documentation.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says the limits of each: across machines, discovery needs multicast or configured peers, every machine must agree on the domain ID, RMW and distribution, and clocks must be synchronised (NTP or PTP) for stamped data to be comparable; on the MCU, 'only fixed-size message types supported to avoid dynamic memory allocations', no launch system, only reliable or best-effort QoS between client and agent, no security on the client-agent link yet, and the agent is a single point whose loss silences every device behind it; the rclc executor is static, 'during runtime no additional callbacks can be added'."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/micro-ros-documentation.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the component: multi-machine graphs are [[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]] stretched over a network and bounded by [[The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt]]; the MCU end is [[The microcontroller as a system]] reached over [[UART: asynchronous framing on an agreed baud rate]] or UDP, the choice of what runs where is [[Choosing between an MCU, an MPU or SoM, and an accelerator]], perception's compute is [[Nvidia Jetson Orin NX as a system-on-module]] or [[Hailo-15H and neural-network accelerators]], timestamps across machines rest on [[ROS time against wall time: use_sim_time, the /clock topic and stamped messages]], and [[ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not]] is the host-side counterpart of the MCU's loop."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
  - id: m1
    text: "'micro-ROS runs a DDS stack on the microcontroller'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/micro-ros-documentation.md
    source_confidence: solid
  - id: m2
    text: "'two computers in one ROS 2 graph need a master or bridge process between them'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A motor-control board running micro-ROS over a serial link publishes encoder readings that appear in ros2 topic list on the host, but a second board added on a second serial port never shows up. Give two hypotheses about the agent and the transports and the cheapest check for each."
  - lens: what_if
    text: "If the host computer that runs the agent were restarted during operation, what happens on the microcontroller side, what do subscribers on other machines observe, and what does this say about where safety stops must live?"
  - lens: why_not
    text: "Why not read the microcontroller's sensors through a plain serial protocol in a host driver node, which is how it was done before micro-ROS, instead of putting a ROS client library on the chip?"
---

# Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent

**In one breath.** A ROS 2 graph spreads across computers with no extra plumbing, and micro-ROS stretches it down onto microcontrollers through an agent on a Linux host. To every tool, the chip's topics look like any other node's.

**Why it exists.** A real robot is a perception computer, a base computer, maybe an accelerator module, and a few microcontrollers. The microcontrollers sit where the deadlines are tightest, and full ROS 2 cannot run there. You still want one graph, so that the motor board's encoder topic shows up in `ros2 topic list` like everything else.

**How it works.** Between ordinary computers there is nothing to add. Nodes discover each other as long as they share a domain ID, an RMW and a distribution, the network carries discovery (multicast, or configured peers and routers where multicast does not reach), and the clocks are synchronised. On the chip, micro-ROS runs the standard `rcl` core plus a C layer, `rclc`, on an RTOS such as FreeRTOS, Zephyr or NuttX, with static memory pools. It talks DDS-XRCE: a client under 75 KB of flash and a few KB of RAM speaks over serial, USB or UDP to an agent on a Linux host. The agent creates real DDS participants on the chip's behalf. The usual split follows deadlines and memory. Motor loops, encoder counting and safety stops go on the chip. Localisation and planning go on the host. Image and point-cloud perception go on an accelerator module, which is just another machine in the graph.

**Where it breaks.** On the chip you get fixed-size messages, no launch, and only two QoS levels. The agent is a single point of failure for every device behind it. Across machines, a mismatched domain ID, RMW or distribution splits the graph, and unsynchronised clocks make stamps from different machines disagree (see [[ROS time against wall time: use_sim_time, the /clock topic and stamped messages]]).

**Nearest thing you already know.** It looks like IoT devices behind a gateway: small devices speak a light protocol to a gateway that represents them on the main bus. It stops there: the agent does not translate, it creates real participants for each client, and between ordinary computers there is no gateway at all.

## Notes

The micro-ROS site is the only primary source for the agent architecture; the hardware numbers (flash, RAM) are its own. Multi-machine behaviour is the Jazzy nodes and discovery pages plus the domain-ID page.

## Sources

- [micro-ROS: features, Micro XRCE-DDS, RTOS, client library, feature comparison](sources/ros2-and-autonomy/micro-ros-documentation.md)
- [ROS 2 docs: nodes, discovery](sources/ros2-and-autonomy/ros2-docs-basic-concepts.md)
- [ROS 2 docs: domain ID](sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md)
- [rmw_zenoh README: connecting multiple hosts](sources/ros2-and-autonomy/slam-toolbox-and-rmw-zenoh-readmes.md)
