---
slug: discovery-without-a-registry
name: "Discovery without a registry: multicast, gossip, static peers and the discovery storm"
subjects: [autonomous-edge-systems]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]]", "[[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]"]
causes: []
neighbour: ["[[USB host and device roles, enumeration and descriptors]]", "[[Brokered against brokerless pub/sub: where the single point of failure sits]]", "[[Multi-hop mesh and MANET routing: proactive against reactive on links that change by the second]]"]
same_principle: []
analogy:
  - target: "[[Service discovery with Consul or Kubernetes DNS: register with the registry, look up by name, health checks remove the dead]]"
    breaks_where: "the registry is itself a service that must be reachable; on a fleet the nodes must find each other with nothing in common but the radio, so discovery becomes a broadcast or a rumour that every node both sends and relays, and its traffic grows with the number of nodes instead of being paid once at the registry"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: a brokerless bus has no address to connect to, so before any data can flow each node must learn which other nodes exist, which topics and types they offer and want, and at what addresses, and must keep learning as nodes join, leave, move and die; a central registry would do this, but it is a server that must be reachable, which is the dependency the brokerless design exists to remove, so the knowledge has to be produced by the nodes themselves over whatever link they share."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'nobody keeps a phone book, so each node shouts who it is and listens for the others'"
  - id: c2
    slot: mechanism
    text: "Explains the two phases of multicast discovery and the lease that ends them: a participant announces itself on a well-known multicast group (DDS SPDP, Zenoh scouting on 224.0.0.224:7446) several times at start because announcements are unreliable, then periodically; participants that hear each other exchange their endpoints, each writer and reader with its topic, type and QoS (DDS SEDP), so matching can be done pairwise with no third party; and each participant's existence is a lease renewed by its announcements, so a node that stops announcing is removed when its lease expires, which makes the presence of a peer a timeout-detected fact like every other liveness."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains gossip as the alternative when multicast is not available and why it scales differently: a node joins by contacting any one member, then exchanges membership with a few random peers per period and relays what it learned, so knowledge spreads epidemically in a number of rounds logarithmic in the group size while each node's traffic stays constant ('network usage is constant with regards to number of nodes'), and failure is detected by random probes with indirect probes through other nodes and a suspicion period before a node is declared dead, so one bad path does not kill a live member; Zenoh's gossip scouting and the SWIM protocol in Serf are the two forms."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/serf-gossip-swim.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the discovery storm and the two escapes: with simple discovery 'every DomainParticipant announces itself to, and waits for a response from, every other DomainParticipant', and the endpoint exchange carries every reader and writer of every participant, so metatraffic grows with the product of participants and endpoints and is spread over every link, including the thin radio ones, which at fleet scale drowns the data and at start-up produces a burst that itself causes loss and re-announcement; the escapes are a discovery server (one node redistributes discovery information, user data still flows peer to peer, at the cost of needing that node's address in advance) and static discovery, where every endpoint is known from configuration and 'completely eliminates EDP meta traffic' at the cost that nothing unlisted can ever join."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it is the first function a brokerless design must supply, [[Brokered against brokerless pub/sub: where the single point of failure sits]]; the lease that removes a silent peer is [[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]; multicast discovery assumes the radio network delivers multicast, which depends on [[Multi-hop mesh and MANET routing: proactive against reactive on links that change by the second]]; and the contrast with a host-centred discovery where one side enumerates the other is [[USB host and device roles, enumeration and descriptors]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/zenoh-docs-and-benchmark.md
    source_confidence: solid
  - id: m1
    text: "'discovery traffic is a one-off cost at start-up, so it does not matter on a thin link'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
  - id: m2
    text: "'a node that has been discovered stays known until it sends a goodbye'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A fleet of thirty robots works well in the lab on Ethernet. On the mesh radios in the field, data flows for the first minute after power-on and then becomes erratic, and the radio's utilisation graph shows a steady high floor with no application traffic to explain it. Explain what is filling the link and two ways to cut it."
  - lens: what_if
    text: "If a group of vehicles had to discover each other over a network where multicast was blocked, what would each vehicle need to be told before launch, and what could it then learn on its own?"
  - lens: why_not
    text: "Why not run a small registry on the lead vehicle, which is simpler than every node announcing to every other?"
---

# Discovery without a registry: multicast, gossip, static peers and the discovery storm

**In one breath.** On a brokerless bus there is no server to ask "who's out there?", so every node has to find its peers itself, by shouting on multicast, by passing rumours, or by reading a fixed list.

**Why it exists.** With a [[Brokered against brokerless pub/sub: where the single point of failure sits]] choice made for brokerless, there is no address to connect to. Each node must learn which peers exist, what they publish and want, and where they are, and keep learning as nodes come and go. A registry would do this, but a registry is a server that must be reachable, which is the very thing you gave up.

**How it works.** Multicast discovery first. A participant announces itself on a well-known group, often at start-up and then periodically. In DDS that is SPDP; in Zenoh it is scouting. Then it swaps endpoint lists with each peer it hears (DDS SEDP), so matching happens pair by pair. Presence is a lease: stop announcing and you expire, the same idea as [[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]. Where multicast is not available, gossip takes over. A node joins through any member, trades membership with a few random peers each period, and relays what it learns. Knowledge spreads in a logarithmic number of rounds at constant cost per node. Before declaring a node dead, gossip tries indirect probes and waits out a suspicion period.

**Where it breaks.** Simple discovery has a storm built in. Every participant announces to every other, and the endpoint exchange carries every reader and writer. So the background traffic grows with participants times endpoints, and it sits on every thin link of the [[Multi-hop mesh and MANET routing: proactive against reactive on links that change by the second]]. There are two escapes. A discovery server: one node redistributes discovery while data still flows peer to peer. Or static discovery: everything comes from configuration, and nothing unlisted can join.

**Nearest thing you already know.** Consul or Kubernetes DNS: register, look up by name, let health checks remove the dead. The analogy stops at the registry, which is itself a service. On a fleet, discovery is a broadcast or a rumour that every node sends and relays, and its traffic grows with the fleet.

## Notes

No conflicts between the DDS, Zenoh and Serf descriptions. Serf's gossip is the SWIM protocol. The enumeration idea has a cousin in [[USB host and device roles, enumeration and descriptors]], with the host playing registry.

## Sources

- [Fast DDS: simple, static and server discovery](sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md)
- [Zenoh: multicast and gossip scouting](sources/autonomous-edge-systems/zenoh-docs-and-benchmark.md)
- [Serf: the SWIM gossip protocol](sources/autonomous-edge-systems/serf-gossip-swim.md)
- [OMG DDS specification and DDS Foundation overview](sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md)
