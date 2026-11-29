---
slug: entities-tracks-and-the-common-operating-picture
name: "Entities and tracks: the common operating picture as keyed, expiring facts with provenance"
subjects: [autonomous-edge-systems]
kind: data_structure
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[Keyed instances, late joiners and durability: the bus as a table of latest values]]"]
causes: []
neighbour: ["[[Cursor on Target: what, when, where, with a stale time]]", "[[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]]", "[[The data-centric mission platform pattern: entities, tasks and a mesh, with Lattice as the public example]]"]
same_principle: []
analogy:
  - target: "[[A customer record in a CRM assembled from many systems, with a last-updated timestamp and a source field per attribute]]"
    breaks_where: "the CRM record is about a thing that holds still and is identified by an agreed key; a track is about a thing that moves, is identified only by continuity of observation, may be the same thing as another track or a different one, and ceases to exist when nobody has seen it for long enough"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: many sensors on many nodes each report what they see, in their own coordinates, at their own rates, with their own errors, and an operator or a planner needs one picture in which each real thing appears once with its best-known position, identity and status; building that picture means deciding what a thing is (an entity), which reports belong to it (association), what its current state is (fusion), how much to trust it (confidence and provenance), and when to stop believing it exists (expiry), and all of this must work on each node with only the reports that reached it."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'the map shows one dot per real thing, built from everything any sensor reported about it, with a note of who saw it and when'"
  - id: c2
    slot: mechanism
    text: "Explains the record as a keyed, composed fact: an entity has a unique identifier, is described by the presence of components rather than a type hierarchy ('The presence or absence of components, rather than a strict type hierarchy, determines what an entity is', in the public Lattice model: location, disposition and domain, aliases, shapes), carries provenance (which integration produced it, from what data, when the source last updated it) and an expiry time after which it is deleted unless republished; an asset is an entity under someone's control, a track is an entity observed by a sensor, and the picture on any node is the set of entities that node currently holds, which 'might be incomplete at various points in time'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains fusion as a black box with stated inputs and outputs: each report carries a position with an error (CoT carries circular and linear error at 95 % confidence, and how the fix was obtained), a time, and a source; the fuser associates reports to tracks by proximity in space and time given those errors, combines them into an estimate whose uncertainty shrinks with agreeing reports, and keeps the sources so that a consumer can weigh the track; two tracks may later be found to be one thing (merge) or one track two things (split), and both must be published as lifecycle events, not silently."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/cursor-on-target-and-tak.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Explains conflicting reports and why provenance is the only honest answer: two nodes may hold different states for the same entity because they saw different reports or saw them in different orders, and a merged picture must either choose (by freshest source time, by ownership of the entity by the node that controls the asset, by sensor quality) or show both; choosing by wall-clock time assumes the nodes' clocks agree, choosing by ownership assumes the owner is reachable, and hiding the disagreement makes the operator trust a dot that two sensors dispute, so the record keeps the provenance and the consumer, not the bus, decides what a conflict means for its task."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it: an entity is a keyed instance with lifecycle, [[Keyed instances, late joiners and durability: the bus as a table of latest values]]; the minimal exchange format for a track across vendors is [[Cursor on Target: what, when, where, with a stale time]]; the reason every entity carries an expiry is [[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]], and the platform built around entities and tasks is [[The data-centric mission platform pattern: entities, tasks and a mesh, with Lattice as the public example]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: m1
    text: "'the common operating picture is one authoritative database that every node displays'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: m2
    text: "'a track is the same kind of record as an asset, just reported by a sensor instead of entered by hand'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "An operator sees two dots fifty metres apart for what a camera feed shows is one vehicle, and a third dot from an hour ago for a boat that has clearly moved. Explain, in terms of the records behind the dots, what produced each symptom and what each record was missing."
  - lens: what_if
    text: "If entities had no expiry and were deleted only by an explicit message, what would the picture look like after a node that reported ten tracks was destroyed?"
  - lens: why_not
    text: "Why not let the bus resolve conflicting reports with a single rule such as newest wins, which gives every node the same picture?"
---

# Entities and tracks: the common operating picture as keyed, expiring facts with provenance

**In one breath.** The common operating picture is a table of entities: one row per real thing, built from parts, stamped with where it came from, and deleted when nobody refreshes it.

**Why it exists.** Many sensors on many nodes report what they see, each in its own frame, at its own rate, with its own error. The fleet needs one picture in which each real thing shows up once. Without a shared record, you get the same vehicle three times, or one blob that is actually two.

**How it works.** The record is an entity. It has a unique identifier. It is a composition of components rather than a type hierarchy: position, disposition and domain, aliases, shapes. It carries provenance: which integration produced it, from what data, and when the source last updated it. And it has an expiry, after which it is deleted unless republished. An asset is an entity under someone's control; a track is one a sensor has observed. Fusion, treated as a black box, takes reports with position, error, time and source. It associates them to tracks, combines them into an estimate whose uncertainty shrinks, and publishes merges and splits as lifecycle events. Underneath, it is a keyed topic, as in [[Keyed instances, late joiners and durability: the bus as a table of latest values]].

**Where it breaks.** Nodes can hold different states for the same entity. A merged picture can choose by source time, which needs clocks that agree. It can choose by ownership, which needs the owner reachable. Or it can show both. The record keeps provenance so the consumer decides what a conflict means for its own task. Expiry is what stops [[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]].

**Nearest thing you already know.** A CRM customer record assembled from many systems, with a last-updated timestamp and a source per attribute. The analogy stops at identity: a track is identified only by continuity of observation, can merge or split, and stops existing when nobody has seen it for long enough.

## Notes

The concrete entity model is Anduril's public SDK documentation (vendor), the basis of [[The data-centric mission platform pattern: entities, tasks and a mesh, with Lattice as the public example]]; the CoT fields ([[Cursor on Target: what, when, where, with a stale time]]) are from an open-source restatement of the MITRE schema. Fusion internals are not opened. Hence `thin`.

## Sources

- [Anduril Lattice SDK public documentation: Entities](sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md)
- [Cursor on Target and TAK](sources/autonomous-edge-systems/cursor-on-target-and-tak.md)
- [Fast DDS: keyed instances](sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md)
