---
slug: ros-domain-id-and-discovery-storms
name: "The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt"
subjects: [ros2-and-autonomy]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]]", "[[Ports and demultiplexing]]"]
causes: []
neighbour: ["[[SROS2: DDS security plugins and enclaves, and why an open domain on a shared network is a risk]]", "[[Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent]]", "[[Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence]]"]
same_principle: []
analogy:
  - target: "[[A VLAN or Kubernetes namespace: a number that partitions one physical network into logical ones that cannot see each other]]"
    breaks_where: "the partition is nothing but an arithmetic on UDP port numbers (7400 + 250 x domain), so it isolates only cooperating participants and not an attacker, it collides with the operating system's ephemeral ports above a certain ID, and the cost that actually hurts, every participant announcing to and tracking every other, is not isolated by the number but multiplied by the participants inside it"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the failure and its cause: discovery is all-to-all, every participant announces itself periodically by multicast and 'keeps track of other DDS entities', so on a lab network where several robots, laptops and CI machines share a subnet, every ROS 2 process on all of them discovers every other, meta-traffic and matching work grow with the square of the participant count, and unrelated graphs see each other's topics; the first defence is the domain ID, 'the primary mechanism for having different logical networks share a physical network', defaulting to 0 for everyone, which is why two unrelated robots with default settings collide."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'everyone shouts hello to everyone on the network, so a crowded network spends its time saying hello; the domain ID puts each team in its own room'"
  - id: c2
    slot: mechanism
    text: "Explains the port arithmetic and its two limits: the domain ID selects UDP ports, discovery multicast at 7400 + 250 x ID, user multicast one above, and each participant takes two unicast ports at 7410 + 250 x ID + 2 x participant index; because ports are 16-bit the highest usable ID is 232, Linux's ephemeral range 32768-60999 makes only 0-101 and 215-232 safe, and 'each DDS participant takes up two ports' so more than about 120 processes on one host spill into the next domain's ports (on domain 101 only 54 processes fit before the ephemeral range)."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the remedies and what each gives up: ROS_LOCALHOST_ONLY or a loopback-only transport stops traffic leaving the host; initial peers replace multicast with a unicast list of addresses for networks that drop multicast (Wi-Fi, cloud); Fast DDS's Discovery Server makes one participant 'a hub for meta traffic discovery' so that clients announce to it rather than to all, at the price of a single configured point the others must reach; rmw_zenoh goes further with a router and gossip, multicast off by default; and the ros2 daemon exists precisely because 'it can take time for ROS nodes to discover all other participants', caching the graph for the CLI."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/dds-foundation-and-fastdds-discovery.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains why participants are expensive and what the Foxy change bought: 'each Participant participates in discovery', 'keeps track of other DDS entities' and 'may create multiple threads', so the original one-participant-per-node mapping made a 30-node robot a 30-participant storm; mapping one participant per context (per process in practice) cut discovery load and port use, at the cost of a side channel (ros_discovery_info) to tell tools which node owns which reader or writer, and of security enclaves being per process rather than per node."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-why-dds-and-rmw.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the failure mode: it is the scaling limit of [[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]] and a direct consequence of [[Ports and demultiplexing]] being a 16-bit space shared with the operating system; it is why [[Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence]] runs each launch test under its own ID, why [[Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent]] needs initial peers or a router across subnets, and it is the open door that [[SROS2: DDS security plugins and enclaves, and why an open domain on a shared network is a risk]] closes, since a domain ID is a label, not a credential."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/slam-toolbox-and-rmw-zenoh-readmes.md
    source_confidence: solid
  - id: m1
    text: "'a different ROS_DOMAIN_ID hides my robot's topics from other people on the network'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md
    source_confidence: solid
  - id: m2
    text: "'any domain ID up to 255 is fine because the field is a byte'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "On a conference Wi-Fi with forty laptops running demos, a robot's nodes take ten seconds to start exchanging data and the CPU of the small on-board computer sits at 40 percent while idle. Give two hypotheses rooted in how nodes find each other and the cheapest check that separates them."
  - lens: what_if
    text: "If a fleet of robots were moved from a flat lab subnet to a routed warehouse network where multicast is not forwarded between access points, what would stop working first, and which two configurations restore it with different costs?"
  - lens: why_not
    text: "Why not give every node its own participant, which would make the mapping to the middleware one-to-one and the security per node, as ROS 2 did before Foxy?"
---

# The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt

**In one breath.** Every ROS 2 process announces itself to every other one, so on a busy network discovery traffic explodes and strangers' robots show up in your topic list. The domain ID is the first fence, and it is just a port number.

**Why it exists.** Discovery is all-to-all. Every participant announces itself by multicast and tracks every other, so the chatter and the matching work grow with the square of the participant count. Put two teams' robots on one subnet and each sees the other's topics. You need a way to split the network, and then ways to cut the chatter itself.

**How it works.** The domain ID is pure port arithmetic: discovery multicast sits at 7400 + 250 × ID, with two unicast ports per participant above that. That gives it hard limits. IDs above 232 run out of 16-bit port space. On Linux, the ephemeral port range makes only 0 to 101 and 215 to 232 safe. More than about 120 processes on one host spill into the next domain's ports. Participants are expensive, with threads, bookkeeping and announcements, which is why ROS 2 moved from one participant per node to one per process. When the number alone is not enough, you have four tools. Localhost-only transport keeps traffic on the host. Initial peers replace multicast with a unicast list. Fast DDS's Discovery Server turns one participant into a hub. And rmw_zenoh gossips discovery through a router with multicast off.

**Where it breaks.** The domain ID isolates only cooperating participants. Anyone who sets the same number joins your graph; that is a security problem, covered in [[SROS2: DDS security plugins and enclaves, and why an open domain on a shared network is a risk]]. And the cost that hurts, everyone announcing to everyone, is not reduced by the number at all; it is multiplied by the participants inside the domain. The mechanics underneath are in [[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]].

**Nearest thing you already know.** It is a VLAN or a Kubernetes namespace: a number that splits one network into logical ones. It stops there: the split is a label on UDP port numbers, not a credential, it collides with the OS's ephemeral ports at high IDs, and it does nothing about the all-to-all chatter inside it.

## Notes

Numbers (ports, safe ranges, 120 processes, 54 on domain 101) are from the Jazzy domain-ID page; the lease and announcement defaults from Fast DDS. The design article on node-to-participant mapping describes the change to one participant per process, made in Foxy (2020).

## Sources

- [ROS 2 docs: the ROS_DOMAIN_ID, middleware vendors, CLI daemon](sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md)
- [Fast DDS: discovery mechanisms, initial peers, Discovery Server](sources/ros2-and-autonomy/dds-foundation-and-fastdds-discovery.md)
- [ROS 2 design: node to participant mapping](sources/ros2-and-autonomy/design-ros2-why-dds-and-rmw.md)
- [rmw_zenoh README: router and gossip discovery](sources/ros2-and-autonomy/slam-toolbox-and-rmw-zenoh-readmes.md)
