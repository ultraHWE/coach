---
slug: dds-rtps-and-the-rmw-layer
name: "DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors"
subjects: [ros2-and-autonomy]
kind: protocol
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]]", "[[UDP: the datagram service]]"]
causes: []
neighbour: ["[[The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt]]", "[[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]]", "[[Choosing between TCP and UDP]]", "[[Transport layer]]", "[[Retransmission and the retransmission timeout]]"]
same_principle: ["[[Layering and abstraction]]"]
analogy:
  - target: "[[Service discovery plus a message bus (Consul or mDNS plus a broker): find peers, then exchange messages]]"
    breaks_where: "there is no registry and no broker to be unavailable; every participant announces itself by multicast on a well-known port and keeps a lease alive, matching happens per endpoint on topic name, type and QoS, and data goes peer to peer over UDP (or shared memory on one host) with reliability, ordering and fragmentation reimplemented by the middleware rather than borrowed from TCP"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why ROS 2 adopted a standard middleware rather than its own: the design wanted multi-robot graphs, embedded participants, real-time, lossy networks and production use, and 'an end-to-end middleware, like DDS' brought a written specification, several interoperable vendors, distributed discovery with 'no central point of failure', and tunable reliability; the price, accepted knowingly, is that 'ROS must work within that existing design' and that DDS 'has to reinvent the reliability wheel (basically TCP plus or minus some features)' because it runs over UDP by default."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-why-dds-and-rmw.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'instead of writing its own networking, ROS 2 sits on an industry standard that already knew how to find peers and deliver data reliably'"
  - id: c2
    slot: mechanism
    text: "Explains discovery step by step: each process creates one DDS participant (one per context since Foxy, not one per node, because participants are heavyweight and Connext caps them at 120 per domain), participants announce themselves periodically to a multicast address computed from the domain ID (the participant discovery phase, SPDP), remote participants reply with their unicast addresses, then endpoint discovery (SEDP) exchanges each side's writers and readers with topic, type and QoS so that matching pairs connect; a participant whose announcements stop is dropped after the lease duration (Fast DDS defaults: 20 s lease, 3 s announcement period), and nodes-to-participant bookkeeping rides on a hidden ros_discovery_info topic."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/dds-foundation-and-fastdds-discovery.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the data path: RTPS is the wire protocol that makes vendors interoperable, user data goes writer to reader over UDP unicast or multicast, reliable mode adds heartbeats, acknowledgements and retransmission on top of UDP, samples larger than a datagram are fragmented by the middleware, and on one host most vendors short-circuit to shared memory because 'sending many UDP datagrams does not benefit from the same speed up as one large TCP send'; ROS messages are converted to the vendor's type and serialised with CDR by generated type support, which is why a message package carries code for every RMW it was built against."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-why-dds-and-rmw.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the swappable vendor layer and its limits: rmw_fastrtps_cpp (default, Apache 2), rmw_cyclonedds_cpp and rmw_connextdds are selected at runtime by RMW_IMPLEMENTATION without rebuilding, and rmw_zenoh_cpp replaces DDS entirely with Zenoh, where discovery goes through a router's gossip instead of multicast; but 'communication between different RMW implementations is not guaranteed', the daemon and CLI must be restarted when the RMW changes, Zenoh adds a router that must be running, and anything beyond the common QoS set (flow controllers, transport choice, TCP mode) is vendor XML outside the ROS API."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/slam-toolbox-and-rmw-zenoh-readmes.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the protocol: it carries [[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]] over [[UDP: the datagram service]], rebuilding inside the middleware the sequencing and [[Retransmission and the retransmission timeout]] that [[Transport layer]] protocols do, which is the trade examined in [[Choosing between TCP and UDP]]; [[The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt]] is its scaling limit, [[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]] is its contract per endpoint, and hiding it behind rmw is [[Layering and abstraction]]: the user code never names the vendor."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md
    source_confidence: solid
  - id: m1
    text: "'ROS 2 nodes find each other through a discovery server that must be running on the network'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
  - id: m2
    text: "'reliable QoS means the middleware switches that topic to TCP'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-quality-of-service.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two laptops on the same Wi-Fi run talker and listener and nothing arrives; a wired desktop beside them sees both. The engineer suspects a firewall. Walk through the two discovery phases and say at which step a network that blocks multicast breaks the exchange, and what the fallback is."
  - lens: what_if
    text: "If a vendor's RMW were swapped from Fast DDS to Zenoh under a fleet that had always relied on nodes finding each other automatically on a LAN, what new piece of infrastructure appears and what happens when it is absent?"
  - lens: why_not
    text: "Why not build the robot's transport on TCP connections between nodes, as the original ROS did, and avoid reimplementing reliability inside the middleware?"
---

# DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors

**In one breath.** Under ROS 2 sits DDS, a publish-subscribe middleware with no broker: processes find each other by multicast and then talk peer to peer over UDP. Which DDS you run is a runtime switch, the RMW vendor.

**Why it exists.** ROS needed discovery, transport and tunable reliability, and building that from scratch is years of work. DDS already had a written specification, several interoperable vendors, and distributed discovery with no central point of failure. The price is that ROS lives inside DDS's design. And because DDS runs over [[UDP: the datagram service]], it reimplements reliability itself instead of borrowing TCP's.

**How it works.** Discovery happens in two phases. First, each process creates one participant, which announces itself by multicast on a port derived from the domain ID and keeps a lease alive. Replies carry unicast addresses. One participant per process, not per node, because participants are heavyweight. Second, endpoint discovery: the two sides swap their writers and readers with topic name, type and QoS, and matching pairs connect. After that, data flows peer to peer over RTPS on UDP, or over shared memory on one host. Reliable mode adds heartbeats, acknowledgements and retransmission, and large samples are split into fragments. The vendor sits behind the rmw interface, so you pick it at runtime: Fast DDS by default, Cyclone DDS, Connext, or rmw_zenoh, which drops DDS for Zenoh and gossips discovery through a router.

**Where it breaks.** Different vendors are not guaranteed to talk to each other, so a mixed fleet is a gamble. Over lossy Wi-Fi, large samples suffer: drop one IP fragment and the receiver's buffers fill. Discovery also grows noisy on big networks (see [[The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt]]). And reliability is per endpoint and depends on [[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]], not on a connection you can see.

**Nearest thing you already know.** It is service discovery plus a message bus, like Consul plus a broker. It stops there: no registry and no broker exist to fail, everyone announces themselves, and reliability is rebuilt per endpoint over UDP rather than coming from a TCP connection.

## Notes

The "ROS on DDS" design article was written before the decision and is read for the reasoning, not the current defaults; vendor status and the Zenoh router behaviour come from the Jazzy documentation and the rmw_zenoh README (rolling branch). One participant per context dates from Foxy.

## Sources

- [ROS 2 design: ROS on DDS, middleware interface, node-to-participant mapping](sources/ros2-and-autonomy/design-ros2-why-dds-and-rmw.md)
- [DDS Foundation and Fast DDS: discovery phases, SPDP/SEDP, lease duration](sources/ros2-and-autonomy/dds-foundation-and-fastdds-discovery.md)
- [ROS 2 docs: middleware vendors, internal interfaces, domain ID](sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md)
- [rmw_zenoh README: router, discovery, shared memory](sources/ros2-and-autonomy/slam-toolbox-and-rmw-zenoh-readmes.md)
- [ROS 2 docs: discovery, QoS](sources/ros2-and-autonomy/ros2-docs-basic-concepts.md)
