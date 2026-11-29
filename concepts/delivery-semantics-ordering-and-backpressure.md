---
slug: delivery-semantics-ordering-and-backpressure
name: "Delivery semantics: at most once, at least once, the exactly-once fiction, ordering and backpressure"
subjects: [autonomous-edge-systems]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]]", "[[Sequence numbers and cumulative acknowledgements]]", "[[Sliding window and flow control]]"]
causes: []
neighbour: ["[[Head-of-line blocking]]", "[[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]]", "[[QoS mismatch: incompatible profiles connect nothing and say nothing]]"]
same_principle: []
analogy:
  - target: "[[Kafka's idempotent producer and transactional consumer: dedupe by sequence number, commit the offset with the output]]"
    breaks_where: "Kafka's exactly-once holds inside one broker cluster that sees every write; on a fleet the sender, the receiver and the effect are on different nodes with a lossy link between, so the same guarantee needs idempotent receivers and an identifier on every message rather than a transaction coordinator"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: a message crosses a link that can lose it, and the sender learns of loss only by the absence of an acknowledgement, so after a timeout the sender must choose between not resending (and the message may never arrive) and resending (and it may arrive twice); the three named levels are the three answers, and the choice is per topic, because a position report that will be superseded in a second should be sent at most once while a command to release something must be at least once with a receiver that ignores the duplicate."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/oasis-mqtt-5-and-mqtt-sn.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'either you accept that some messages get lost, or you resend until confirmed and accept duplicates; nobody gets both for free'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanics at each level and what state they cost: at most once sends and forgets ('The message arrives at the receiver either once or not at all', MQTT QoS 0; DDS best effort; core NATS); at least once gives each message an identifier, keeps it until an acknowledgement and resends with a duplicate flag after a timeout (MQTT QoS 1 and its PUBACK; DDS reliable with retransmission; JetStream redelivery when 'a message isn't acknowledged in time'); exactly once adds a second round so the receiver can remember the identifier until the sender confirms it will not resend (MQTT QoS 2 with PUBREC, PUBREL, PUBCOMP), which costs state on both sides for every in-flight message and is why every system that offers it bounds how many may be in flight."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/oasis-mqtt-5-and-mqtt-sn.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains why exactly once is a fiction at the boundary and what replaces it: a protocol can deliver a message exactly once to the receiving process, but the effect the message was meant to cause (a motor turns, a row is written, a weapon is armed) can still happen twice if the process acts and then crashes before recording that it acted, so Kafka's exactly-once holds only where the output and the consumer's offset are committed in one transaction inside the same cluster and its own documentation warns that claims rarely cover failures outside the system; the fleet answer is at least once plus idempotent effects (a command carries an identifier and the receiver records which identifiers it has applied), which keeps the guarantee where the protocol cannot reach."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/kafka-design-and-kreps-2011.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains ordering and backpressure as the other two promises and their costs: ordering within one publisher is cheap (a sequence number) but reliable in-order delivery means a sample 'cannot be made available to the DataReader if there are previous samples that have not been received yet', so one lost packet on a radio stalls every later sample behind its retransmission, which is head-of-line blocking and why a fresh position report is often better delivered best-effort and keep-last; backpressure needs a path from consumer to producer that pub/sub removed, so it is rebuilt as receive limits (MQTT Receive Maximum, DDS history depth and max_blocking_time, ZeroMQ high-water marks), and the design decides who loses when the consumer is slow: the publisher blocks, the publisher drops old samples, or the consumer's queue overflows."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: the identifier-and-acknowledgement machinery is [[Sequence numbers and cumulative acknowledgements]] and the receive limit is [[Sliding window and flow control]], both lifted from the transport into the message layer; the stall behind a lost sample is [[Head-of-line blocking]]; holding messages for an absent receiver is [[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]], and the case where the two sides asked for different levels and silently never match is [[QoS mismatch: incompatible profiles connect nothing and say nothing]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/oasis-mqtt-5-and-mqtt-sn.md
    source_confidence: solid
  - id: m1
    text: "'selecting exactly-once in the messaging layer means the action the message triggers happens exactly once'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/kafka-design-and-kreps-2011.md
    source_confidence: solid
  - id: m2
    text: "'reliable delivery is always the safer choice, so every topic on a vehicle should be reliable'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A rover receives the same 'deploy sample arm' command twice, thirty seconds apart, and deploys twice. The command topic was configured for exactly-once delivery. Give two hypotheses for how the duplicate got through and the cheapest check for each."
  - lens: what_if
    text: "If every topic on a drone were switched from best-effort keep-last to reliable keep-all, what would an operator see on the map during a minute of heavy packet loss, and why?"
  - lens: why_not
    text: "Why not let a slow subscriber simply buffer without limit, since memory is cheap and dropping data looks like losing information?"
---

# Delivery semantics: at most once, at least once, the exactly-once fiction, ordering and backpressure

**In one breath.** Every messaging system offers at most once, at least once, or claims exactly once. On a lossy fleet link the honest answer is at least once, with receivers that do not mind duplicates.

**Why it exists.** A link can lose a message, and the sender only learns that from a missing acknowledgement. When the timeout fires, it has to choose: resend or not. Every delivery guarantee is just a policy for that moment.

**How it works.** Don't resend, and you get at most once: MQTT QoS 0, DDS best effort, core NATS. Resend with an identifier and a duplicate flag, and you get at least once: MQTT QoS 1, DDS reliable, JetStream redelivery. Exactly once adds a second round trip, so the receiver can hold the identifier until the sender promises never to resend it; that is MQTT QoS 2. It costs state on both sides for every message in flight. And even then the effect can happen twice: the receiving process acts, crashes before recording it, and acts again. Kafka's exactly once holds only where the output and the offset commit in one transaction inside the cluster. So the fleet answer is at least once with idempotent effects, built on [[Sequence numbers and cumulative acknowledgements]].

**Where it breaks.** Two more promises carry their own bills. In-order reliable delivery stalls every later sample behind one lost packet, the [[Head-of-line blocking]] problem. For fresh state you are often better off sending best effort and keeping only the latest. And backpressure, which [[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]] removed, has to be rebuilt as receive limits, like a [[Sliding window and flow control]]. Someone then has to decide who loses when the consumer is slow. Pick incompatible settings on the two ends and you may get [[QoS mismatch: incompatible profiles connect nothing and say nothing]].

**Nearest thing you already know.** Kafka's idempotent producer and transactional consumer: dedupe by sequence number, commit the offset with the output. It stops at the cluster wall. That guarantee lives inside one cluster that sees every write; across a lossy link you need an identifier on every message and an idempotent receiver.

## Notes

No conflicts across MQTT 5, DDS, NATS and Kafka; they describe the same three levels with different names.

## Sources

- [OASIS MQTT 5: QoS 0, 1, 2, retry, Receive Maximum](sources/autonomous-edge-systems/oasis-mqtt-5-and-mqtt-sn.md)
- [Kafka design: message delivery semantics](sources/autonomous-edge-systems/kafka-design-and-kreps-2011.md)
- [Fast DDS: reliability, history, max_blocking_time](sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md)
- [NATS JetStream: acknowledgement and redelivery](sources/autonomous-edge-systems/nats-jetstream-and-leaf-nodes.md)
- [The ZeroMQ Guide: high-water marks](sources/autonomous-edge-systems/zguide-pubsub-and-clone.md)
