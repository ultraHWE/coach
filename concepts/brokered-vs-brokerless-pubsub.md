---
slug: brokered-vs-brokerless-pubsub
name: "Brokered against brokerless pub/sub: where the single point of failure sits"
subjects: [autonomous-edge-systems]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]]", "[[End systems and relay systems]]"]
causes: []
neighbour: ["[[End-to-end versus hop-by-hop functions]]", "[[Discovery without a registry: multicast, gossip, static peers and the discovery storm]]", "[[The global data space: data as the interface]]"]
same_principle: []
analogy:
  - target: "[[Kafka or RabbitMQ in a data centre against a gossip-based service mesh: the cluster is reachable, so a broker is cheap insurance]]"
    breaks_where: "in the data centre the broker cluster sits on the same reliable fabric as everyone else, so its availability is the fabric's; on a mesh of radios the broker is behind some of the same links that fail, so it is reachable by exactly the nodes that least need help"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the trade-off: a broker (MQTT server, Kafka cluster, NATS server) is a relay that every message passes through, which gives one place to hold state for absent subscribers, enforce access, buffer for slow consumers and let ten thousand clients connect without knowing each other, at the price that nothing moves when the broker is unreachable; a brokerless bus (DDS, Zenoh in peer mode, ZeroMQ) has publishers deliver directly to subscribers, so two nodes that can hear each other can always exchange data, at the price that every node must discover, buffer and secure for itself."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/zenoh-docs-and-benchmark.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'with a broker everyone talks through a post office; without one they talk directly, so losing the post office does not stop them'"
  - id: c2
    slot: mechanism
    text: "Explains why the broker is a single point of failure at the edge specifically: in a data centre the broker cluster is on the same fabric as its clients and replicated, so its availability is the fabric's; on a fleet the broker is on one node or in the cloud, behind the same radio links that fail, so a partition that cuts two vehicles off from the broker also cuts them off from each other even though they can hear one another, which Zenoh's documentation calls the broker paradox ('local devices still route through a remote cloud broker'); the ZeroMQ guide puts the same point as wanting 'no central control, no single point of failure', and the Kafka design makes the dependence explicit, since all reads and writes go to the partition leader broker."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/zenoh-docs-and-benchmark.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains what the broker was doing that the brokerless design must do elsewhere: discovery (clients found the broker's address once; peers must now find each other by multicast, gossip or static lists), time decoupling (the broker held messages for absent subscribers; now the writer keeps history or a storage node does), flow control (the broker buffered for slow consumers; now the writer's history and the reader's queue bound it), authorisation (one gatekeeper; now every participant authenticates every other), and fan-out (one copy to the broker, the broker copies out; now the publisher sends a copy per subscriber unless the link supports multicast), which is why DDS has discovery, durability, liveliness and security built into the participant rather than as optional server features."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Gives the counter-case and the hybrids: brokers win where clients are many, constrained or behind firewalls (MQTT-SN sensors talk to a gateway; a NATS leaf node makes one outbound connection and 'The hub deals with the leaf, not with the hundred machines on the plant network'), where ordering across producers must be total (the ZeroMQ Clone pattern keeps one server precisely so the order of updates cannot depend on who receives them), and where fan-out to thousands would otherwise cost a copy per subscriber; the practical fleet design is therefore hybrid, peer-to-peer within a radio neighbourhood and routed or brokered between neighbourhoods and to the rear, which is exactly the region-and-gateway layout Zenoh describes ('peer-to-peer, brokered, or any hybrid, decided at runtime')."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/nats-jetstream-and-leaf-nodes.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: a broker is a relay system in the sense of [[End systems and relay systems]], and keeping the state that matters in the ends rather than the relay is [[End-to-end versus hop-by-hop functions]]; the function the brokerless side must add first is [[Discovery without a registry: multicast, gossip, static peers and the discovery storm]], and the model that lets peers share state without a relay holding it is [[The global data space: data as the interface]]; the pattern itself is [[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/zguide-pubsub-and-clone.md
    source_confidence: solid
  - id: m1
    text: "'a brokerless bus has no single point of failure, so nothing needs to be replicated or recovered'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/zguide-pubsub-and-clone.md
    source_confidence: solid
  - id: m2
    text: "'running the broker in the cloud is fine as long as the vehicles can reach the cloud most of the time'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/zenoh-docs-and-benchmark.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Four ground robots in a warehouse share an MQTT broker on a server in the office. During a network switch failure two robots on the far side keep seeing each other on Wi-Fi but stop exchanging positions, while the office dashboard shows them frozen. Explain what each party could and could not do, and what a different bus design would have changed."
  - lens: what_if
    text: "If a fleet moved from a brokered bus to a peer-to-peer one, list what each node would now have to do that the broker used to do, and which of those costs grows with the number of nodes."
  - lens: why_not
    text: "Why not put a broker on every vehicle and bridge them, keeping the simple client model everywhere?"
---

# Brokered against brokerless pub/sub: where the single point of failure sits

**In one breath.** A broker is a relay every message goes through. In a data centre that is cheap insurance; on a fleet it sits behind the same radio links that fail, so the real question is where your single point of failure lives.

**Why it exists.** A broker does a lot of useful work in one place. It holds messages for subscribers who are away, buffers for slow ones, enforces access, and lets thousands of clients connect without knowing each other. The catch: nothing moves when it is unreachable. In a data centre the broker shares the clients' network and is replicated, so that rarely bites. On a fleet the broker lives on one node or in the cloud. Now a partition cuts two vehicles off from the broker, and so from each other, even though they can still hear one another. Zenoh calls this the broker paradox.

**How it works.** A brokerless bus (DDS, Zenoh peers, ZeroMQ) lets any two nodes that can hear each other exchange data directly. The broker's jobs do not disappear; every participant takes them on. Each node does its own discovery (see [[Discovery without a registry: multicast, gossip, static peers and the discovery storm]]), keeps history on the writer side for late joiners, handles flow control and mutual authentication, and does its own fan-out. That is what lets [[The global data space: data as the interface]] survive a cut link.

**Where it breaks.** Brokers still win in three places. Constrained clients behind a gateway, as with MQTT-SN or NATS leaf nodes. Total ordering across several producers, which is why the ZeroMQ Clone pattern has a server. And very large fan-out. So real fleets end up hybrid: peer to peer inside a radio neighbourhood, routed between neighbourhoods and back to the rear. It is the same placement question as [[End systems and relay systems]], asked of the messaging layer that sits on [[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]].

**Nearest thing you already know.** Kafka or RabbitMQ in a data centre against a gossip-based mesh. The analogy stops at reachability: in the data centre the broker is as available as the network itself, while at the edge the broker is reachable by exactly the nodes that least need help.

## Notes

No conflicts. The Zenoh benchmark numbers are from the Zenoh project's own blog and are cited only for the architectural statements, not the figures. Compare [[End-to-end versus hop-by-hop functions]] for the same placement argument one layer down.

## Sources

- [Zenoh documentation and benchmark](sources/autonomous-edge-systems/zenoh-docs-and-benchmark.md)
- [OMG DDS specification and DDS Foundation overview](sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md)
- [NATS JetStream and leaf nodes](sources/autonomous-edge-systems/nats-jetstream-and-leaf-nodes.md)
- [The ZeroMQ Guide: pub-sub and the Clone pattern](sources/autonomous-edge-systems/zguide-pubsub-and-clone.md)
- [Kafka design](sources/autonomous-edge-systems/kafka-design-and-kreps-2011.md)
- [OASIS MQTT 5 and MQTT-SN](sources/autonomous-edge-systems/oasis-mqtt-5-and-mqtt-sn.md)
