---
slug: keyed-instances-late-joiners-and-durability
name: "Keyed instances, late joiners and durability: the bus as a table of latest values"
subjects: [autonomous-edge-systems]
kind: data_structure
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The global data space: data as the interface]]"]
causes: []
neighbour: ["[[Arbitration as distributed priority]]", "[[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]]", "[[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]]"]
same_principle: []
analogy:
  - target: "[[A compacted Kafka topic or a key-value store with change notifications: one current row per key, and a tombstone to delete]]"
    breaks_where: "compaction happens in one broker's log; on a brokerless bus every writer keeps its own history per instance and a late joiner is served by the writers that happen to be reachable, so the snapshot it receives is the union of what its neighbours remember, not one authoritative table"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: a topic such as vehicle position carries the state of many things, and a subscriber that receives a stream of samples has to work out which samples belong to which thing, which is the current one, and when a thing has gone away; without a key the subscriber rebuilds that bookkeeping itself for every topic, and a node that joins mid-mission sees only what is published after it arrived, so it does not know the state of anything that is quiet."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'each thing on the bus has an id, the bus remembers the latest value for each id, and a newcomer is handed that table'"
  - id: c2
    slot: mechanism
    text: "Explains keyed instances and their lifecycle: fields of the type are declared as the key, 'different data values with the same key value represent successive data samples for the same instance', so a topic behaves as a table with 'one row per key' and the key 'is analogous to the primary key of the database'; the writer registers an instance, writes samples for it, and either unregisters it (this writer has no more to say, others may) or disposes it (the thing no longer exists), and readers see the instance pass through alive, not-alive-no-writers and not-alive-disposed, with a sample whose valid_data is false carrying the state change rather than data; history is kept per instance (keep-last depth 1 means the current row), which is what makes a fleet of a thousand tracks fit in one topic."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains how a late joiner is served and the three places the memory can be: in DDS the writer's durability says whether it keeps past samples for new readers (volatile means 'a joining DataReader receives samples generated after the moment it matches', transient-local means the writer replays its history, transient and persistent mean a service keeps it beyond the writer's life), and compatibility requires the writer to offer at least what the reader asks; in MQTT a retained message makes the broker hand the last value per topic to each new subscriber; in the ZeroMQ Clone pattern the client subscribes first, then asks a server for a snapshot, and discards queued updates older than the snapshot's sequence number so that it misses nothing and applies nothing twice; the same three steps (subscribe, snapshot, apply newer updates) underlie all of them."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/zguide-pubsub-and-clone.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Gives the limits and the ownership question: a snapshot is only as complete as the writers reachable at that moment, so on a partitioned fleet a late joiner may receive a table missing the instances whose writers are on the other side, with no error to say so; durability costs memory on every writer in proportion to history depth times instances; and when two writers publish the same instance the bus needs a rule, which DDS provides as shared (all updates visible) or exclusive ownership (the writer with the highest strength wins, ties by lower GUID), a distributed priority decided by a number carried with the writer rather than by a coordinator."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it is the unit of state inside [[The global data space: data as the interface]]; exclusive ownership by strength is the same idea as [[Arbitration as distributed priority]], a priority encoded in the message rather than a central arbiter; the fleet's entity and track records are keyed instances with provenance and expiry, [[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]]; and durability is the latest-value form of [[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
  - id: m1
    text: "'a late joiner always receives the complete current state of a topic'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
  - id: m2
    text: "'unregistering an instance and disposing it mean the same thing'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "An operator's console restarts mid-mission and comes back showing half the fleet. The missing vehicles are all on the far side of a ridge, and they reappear one by one over the next minutes without anyone doing anything. Explain what the console was handed at restart, by whom, and why the picture filled in the way it did."
  - lens: what_if
    text: "If every writer on a bus were set to volatile durability, what would a node joining mid-mission know about a sensor that reports only on change?"
  - lens: why_not
    text: "Why not have one topic per tracked object, which avoids keys entirely and lets each object have its own settings?"
---

# Keyed instances, late joiners and durability: the bus as a table of latest values

**In one breath.** Mark some fields of a topic as the key, and the topic stops being a stream and becomes a table: one row per thing, always holding its latest value. That is also how a node that joins late catches up.

**Why it exists.** One topic usually carries the state of many things: every vehicle's position, every track. A consumer wants "where is vehicle 7 now", not the full history of every message. And a node that joins halfway through a mission needs the current picture without waiting for every thing to report again.

**How it works.** You declare fields of the type as the key. Samples with the same key are successive values of one instance, so the topic acts like a table with the key as primary key. A writer registers an instance and writes it. When done, it either unregisters ("nothing more from me") or disposes ("this thing is gone"). Readers see each instance as alive, not alive with no writers, or not alive and disposed, and history is kept per instance. Late joiners are served the same way everywhere: subscribe, get a snapshot, apply only updates newer than it. DDS keeps the snapshot in the writer's durability setting, from volatile up to persistent, with the writer offering at least what the reader asks. MQTT keeps one retained message per topic at the broker. The ZeroMQ Clone pattern asks for a snapshot explicitly and uses sequence numbers.

**Where it breaks.** The snapshot is only as complete as the writers reachable at that moment. Durability costs memory per instance per writer. And two writers on one instance need an ownership rule. DDS settles it by a strength value carried with each writer, not by a coordinator, much like [[Arbitration as distributed priority]]. This is the backbone of [[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]] and of the "send the latest" side of [[The global data space: data as the interface]].

**Nearest thing you already know.** A compacted Kafka topic, or a key-value store with change notifications and tombstones for deletes. The analogy stops at the log: compaction happens in one log, while on a brokerless bus a late joiner's snapshot is the union of what reachable neighbours happen to remember.

## Notes

No conflicts. DDS durability levels: volatile, transient-local, transient, persistent. QoS detail beyond what the architecture needs is left to the ROS 2 subject. Holding data for absent consumers over longer outages is [[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]].

## Sources

- [Fast DDS: topics, keys and instances; durability; ownership](sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md)
- [OMG DDS specification: instance states, durability compatibility](sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md)
- [The ZeroMQ Guide: the Clone pattern](sources/autonomous-edge-systems/zguide-pubsub-and-clone.md)
- [OASIS MQTT 5: retained messages](sources/autonomous-edge-systems/oasis-mqtt-5-and-mqtt-sn.md)
