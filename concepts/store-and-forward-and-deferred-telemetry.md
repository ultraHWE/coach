---
slug: store-and-forward-and-deferred-telemetry
name: "Store-and-forward: durable sessions, local recording and telemetry that waits for the link"
subjects: [autonomous-edge-systems]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Delivery semantics: at most once, at least once, the exactly-once fiction, ordering and backpressure]]", "[[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]]"]
causes: []
neighbour: ["[[Delay-tolerant networking: why TCP fails on tactical links and what the bundle protocol does instead]]", "[[Keyed instances, late joiners and durability: the bus as a table of latest values]]", "[[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]]"]
same_principle: []
analogy:
  - target: "[[An outbox table: write the event locally in the same transaction as the state change, and a relay drains it when the downstream is reachable]]"
    breaks_where: "an outbox drains in order into a dependable downstream; on a fleet the link returns with a tiny capacity and the backlog contains data of very different value and age, so the drain must prioritise and expire rather than replay everything in order"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: when the link is down the node keeps producing observations and the rear keeps producing intent, and if either is discarded the moment it cannot be sent, the fleet loses its record and the operator loses the ability to act on what was seen; so each side needs somewhere durable to hold what could not be sent, a rule for what to hold and for how long, and a way to resume without a flood when the link returns, which the cloud design never needed because the link was assumed."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'write it down locally when you cannot send it, and send it later, with the most important and freshest things first'"
  - id: c2
    slot: mechanism
    text: "Explains the three places the holding is done and what each is for: a persistent session at a broker holds subscriptions and unacknowledged QoS 1 and 2 messages for a client across connections (MQTT Session Expiry: with a non-zero interval the client and server 'MUST store the Session State after the Network Connection is closed', and on reconnection both resend what was unacknowledged); a durable writer or storage node holds the latest or the full history of a topic so that a consumer that was absent still gets it (DDS transient-local and persistent durability, Zenoh storages that answer queries with the latest value per key, JetStream streams with replay from a sequence or a time); and a local recording on the node holds everything the node itself may need to replay or report (a bag of raw sensor and bus traffic), which is the one that survives when no peer is reachable at all."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/oasis-mqtt-5-and-mqtt-sn.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the drain when the link returns and why it is not a replay: the link that comes back is usually thin and may go again, so the node sends by value rather than by order (current state and alerts first, then summaries, then the raw record if ever), expires what is no longer worth sending (a position from an hour ago is superseded by the current one; a bundle in DTN carries a lifetime after which nodes 'need no longer retain or forward the bundle'), and paces the backlog so it does not starve live traffic, which is the difference between an outbox that drains in order and a fleet node that negotiates with its own past."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the limits: storage on a node is finite, so holding everything forever is not an option and the policy must say what is dropped first; a persistent session at a broker helps only if the broker itself is reachable, so between two edge nodes the holding has to be at the writer or at a relay that carries the data physically (a vehicle that drives back into range is a store-carry-forward hop); and observability without a central log means the fleet's record is the union of local records that were never all online at once, so timestamps must be trustworthy across nodes for the records to be merged, and reconstruction after the fact is a query across nodes rather than a search of one log."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/zenoh-docs-and-benchmark.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it needs the acknowledgement and identifier machinery of [[Delivery semantics: at most once, at least once, the exactly-once fiction, ordering and backpressure]] to know what was not delivered, and exists because of [[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]]; its network-layer form with lifetimes and custody is [[Delay-tolerant networking: why TCP fails on tactical links and what the bundle protocol does instead]]; the latest-value form of holding is [[Keyed instances, late joiners and durability: the bus as a table of latest values]], and the danger of delivering old data as if current is [[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/nats-jetstream-and-leaf-nodes.md
    source_confidence: solid
  - id: m1
    text: "'when the link returns the node should replay its backlog in the order it was recorded so nothing is lost'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A vehicle returns from a four-hour patrol out of range. When it reconnects, the operator's display shows its position jumping along the whole patrol route over several minutes before settling, and a live alert from its last few minutes arrives last. Explain what the vehicle's drain logic did and what it should have done."
  - lens: what_if
    text: "If broker persistent sessions were the only store-and-forward mechanism in a fleet, what happens to the record of an encounter between two vehicles that were in range of each other but not of the broker?"
  - lens: why_not
    text: "Why not ship every byte the sensors produce back to a central log as soon as any link exists, so that analysis has everything?"
---

# Store-and-forward: durable sessions, local recording and telemetry that waits for the link

**In one breath.** When the link drops, data keeps being produced. Store-and-forward means holding it somewhere durable, deciding what is worth keeping, and sending it back without drowning the link when it returns.

**Why it exists.** Observations and intent do not stop when the radio does; in [[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]] that happens all the time. Each side needs three things: somewhere durable to hold what cannot be sent, a rule for what to hold and for how long, and a drain that does not flood the link when it comes back.

**How it works.** Data is held in three places. A persistent session at a broker keeps subscriptions and unacknowledged messages across connections, and resends them on reconnect; MQTT session expiry and JetStream consumers work this way. A durable writer or storage node keeps the latest value or the full history of a topic for consumers who are away: DDS durability, Zenoh storages, JetStream replay. And a local recording on the node keeps what the node itself may need. It is the only store that survives when no peer is reachable. Then the drain. It is not a replay. The returning link is thin, so the node sends by value: state and alerts first, the raw record last. It drops what has been superseded; a [[Delay-tolerant networking: why TCP fails on tactical links and what the bundle protocol does instead]] bundle carries a lifetime for exactly this. And it paces the backlog behind live traffic.

**Where it breaks.** Storage is finite. Broker sessions need the broker. And the fleet's record is the union of local records that were never all online together, so trustworthy timestamps across nodes are what make it mergeable. Drain old data as if it were live and you get [[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]]. Delivery guarantees on reconnect follow [[Delivery semantics: at most once, at least once, the exactly-once fiction, ordering and backpressure]].

**Nearest thing you already know.** An outbox table, drained by a relay when the downstream is reachable. The analogy stops at the drain. The outbox drains in order into a dependable downstream; the fleet's backlog holds data of very different value and age, and must be prioritised and expired.

## Notes

No conflicts. DDS durability here means transient-local and persistent. The local-recording practice (bag files, flight recorders) is general practice rather than from one primary source here; the ROS 2 subject carries rosbag. See also [[Keyed instances, late joiners and durability: the bus as a table of latest values]].

## Sources

- [OASIS MQTT 5: session state and expiry](sources/autonomous-edge-systems/oasis-mqtt-5-and-mqtt-sn.md)
- [RFC 4838 and RFC 9171: store-carry-forward, lifetime, custody](sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md)
- [NATS JetStream: streams and replay](sources/autonomous-edge-systems/nats-jetstream-and-leaf-nodes.md)
- [Zenoh storages](sources/autonomous-edge-systems/zenoh-docs-and-benchmark.md)
- [Fast DDS: durability](sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md)
