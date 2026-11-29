---
slug: publish-subscribe-decoupling
name: "Publish/subscribe: decoupling producers and consumers in space, time and synchronisation"
subjects: [autonomous-edge-systems]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Layering and abstraction]]"]
causes: []
neighbour: ["[[Ports and demultiplexing]]", "[[Brokered against brokerless pub/sub: where the single point of failure sits]]", "[[Delivery semantics: at most once, at least once, the exactly-once fiction, ordering and backpressure]]"]
same_principle: []
analogy:
  - target: "[[An event bus in a web application: components emit events and others listen, without holding references to each other]]"
    breaks_where: "an in-process bus delivers synchronously and never loses an event; across a radio the listener may be absent, late or slow, so the three decouplings that feel free in-process each cost a mechanism (discovery, durability, flow control) on the wire"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem that the pattern solves: in a request/response design each producer must know who wants its data, must be reachable at the moment of the call, and must wait for the reply, so adding a consumer changes the producer, a missing consumer blocks or errors the producer, and a slow consumer slows it; a fleet where sensors, planners, operators and recorders come and go cannot be built from calls that need all three of these at once."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the sender posts to a named channel and anyone interested reads it, so the sender never needs to know who is listening'"
  - id: c2
    slot: mechanism
    text: "Explains the three decouplings as separate properties: in space, the producer addresses a topic (a name, or a key expression that matches a set of names) rather than a consumer, so neither side knows the other's address; in time, a message may be delivered to a consumer that was not present when it was published, which requires someone (broker, writer history, storage) to hold it; in synchronisation, the producer does not block on the consumer's processing, so each side runs at its own rate; MQTT states the first ('one-to-many message distribution and decoupling of applications'), the DDS rationale states why it matters ('the less coupled the publishers and the subscribers are, the easier these extensions become'), and the ZeroMQ guide states the price of the third (the publisher 'cannot see when subscribers connect or disconnect')."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/zguide-pubsub-and-clone.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains topic-based against content-based selection and the cost of each: topic-based filtering matches on a name or a hierarchical pattern (MQTT wildcards + and #, Zenoh key expressions with * and **, EdgeX topics such as edgex/events/device/#) and can be done by a relay without reading the payload; content-based filtering lets a subscriber ask for only the samples whose fields satisfy a predicate (DDS content-filtered topics), which saves the subscriber's bandwidth at the cost of the filterer parsing every sample and knowing its type, so on a thin link the filter is worth pushing to the writer side and on a fast bus it is cheaper at the reader."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/zenoh-docs-and-benchmark.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains what the pattern cannot give for free: because the producer does not know its consumers it cannot know that nobody received a message, cannot apply backpressure without a side channel, and cannot tell a late joiner what it missed, so the systems built on the pattern add mechanisms for exactly these (acknowledged delivery and receive limits, durable history or retained messages, discovery and liveliness), and a design that uses pub/sub where a reply is required (a command that must be confirmed) ends up rebuilding request/response on top with a correlation identifier, as MQTT 5 and NATS both do explicitly."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/oasis-mqtt-5-and-mqtt-sn.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: the pattern is an abstraction above the transport in the sense of [[Layering and abstraction]], hiding where the partner is; the topic is a demultiplexing key chosen by meaning rather than by endpoint, which contrasts with [[Ports and demultiplexing]]; whether a relay sits between the parties is [[Brokered against brokerless pub/sub: where the single point of failure sits]], and what delivery promises can be kept across it is [[Delivery semantics: at most once, at least once, the exactly-once fiction, ordering and backpressure]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
  - id: m1
    text: "'publishing a message guarantees that every subscriber receives it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/zguide-pubsub-and-clone.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A robot's perception service publishes detections, and a new recording service is added weeks later without touching perception. A month after that, the recorder is found to have gaps from its first hours and from one afternoon when it fell behind. Explain which of the three decouplings made the addition free and which two made the gaps possible."
  - lens: what_if
    text: "If a design replaced every topic with a direct call from each sensor to each consumer, what would change when a third consumer is added, when one consumer restarts, and when one consumer is slow?"
  - lens: why_not
    text: "Why not filter on message content everywhere, since it gives each subscriber exactly the samples it wants?"
---

# Publish/subscribe: decoupling producers and consumers in space, time and synchronisation

**In one breath.** Producers publish to a topic, consumers subscribe to it, and neither knows the other exists. It removes the three ways a call ties two parties together, and every real system then has to buy back a few things it lost.

**Why it exists.** A call couples the two sides three ways. The caller must know the callee. The callee must be there. And the caller waits. On a fleet, any of the three can fail at any moment.

**How it works.** Pub/sub cuts each tie. The producer addresses a topic, not a consumer, so it does not need to know who is listening: that is space. A message can reach a consumer that was absent when it was published, as long as something holds it: that is time. The producer does not block on the consumer: that is synchronisation. Consumers select what they want in one of two ways. By topic name or pattern, like MQTT wildcards or Zenoh key expressions, which a relay can match without reading payloads. The topic is a demultiplexing key chosen by meaning, where [[Ports and demultiplexing]] chooses by endpoint. Or by a predicate on the content, which costs the filterer a parse of every sample but saves the subscriber bandwidth. It is [[Layering and abstraction]] applied to who talks to whom.

**Where it breaks.** The pattern cannot know that nobody received a message. It cannot slow a fast producer without a side channel. It cannot tell a late joiner what it missed. So every real system adds acknowledgements and receive limits ([[Delivery semantics: at most once, at least once, the exactly-once fiction, ordering and backpressure]]), durable history or retained messages, and discovery with liveliness. Where you need a reply, request/response gets rebuilt on top with a correlation identifier. Whether a broker sits in the middle is a separate decision, covered in [[Brokered against brokerless pub/sub: where the single point of failure sits]].

**Nearest thing you already know.** An event bus in a web application: components emit events and others listen, without holding references to each other. The analogy stops at the wire. That bus is synchronous and lossless; across a radio, each of the three decouplings costs you a mechanism.

## Notes

No source conflicts. The three-way decoupling framing follows Eugster et al. (2003), the standard reference but not fetched; the properties are quoted from the MQTT, DDS and ZeroMQ sources.

## Sources

- [OMG DDS specification and DDS Foundation overview](sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md)
- [The ZeroMQ Guide: pub-sub](sources/autonomous-edge-systems/zguide-pubsub-and-clone.md)
- [Zenoh documentation: key expressions](sources/autonomous-edge-systems/zenoh-docs-and-benchmark.md)
- [OASIS MQTT 5](sources/autonomous-edge-systems/oasis-mqtt-5-and-mqtt-sn.md)
- [EdgeX MessageBus topics](sources/autonomous-edge-systems/edgex-messagebus.md)
