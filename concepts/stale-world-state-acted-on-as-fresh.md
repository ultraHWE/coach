---
slug: stale-world-state-acted-on-as-fresh
name: "Stale world state acted on as fresh: bounded staleness and the expiry on every fact"
subjects: [autonomous-edge-systems]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]]", "[[Time across a fleet: PTP, holdover and drift]]"]
causes: []
neighbour: ["[[Cursor on Target: what, when, where, with a stale time]]", "[[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]]", "[[Split brain across a partitioned fleet]]"]
same_principle: []
analogy:
  - target: "[[Charge as a leaky store]]"
    breaks_where: "DRAM refresh restores the same value by reading it back before it decays; a track cannot be refreshed from itself, only by a new observation, so when its time runs out the right action is to delete or mark it, never to re-assert it"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the failure: on a bus where each node holds a cache of the world, a value stays in the cache after the thing it describes has changed, and nothing in the read path says so, so a planner routes around an obstacle that moved, a tracker fuses a position from a sensor that stopped reporting, an operator sees a vehicle where it was twenty minutes ago, and a node acts on intent that was revoked; the data was correct when written and is wrong now, and the cause is that time passed, which no call failed to report."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'the map still shows the thing where it was, and nothing says how old that is, so the machine trusts it'"
  - id: c2
    slot: mechanism
    text: "Explains the rule that prevents it, bounded staleness, and where it appears: every fact carries the time it was true and a time after which it must not be acted on, and a consumer compares the two against its own clock before using it; CoT puts it in the message as the stale attribute ('when the event should be considered expired'); the Lattice entity model requires an expiry_time and deletes the entity when it lapses unless republished; DDS offers a deadline (the reader expects a new sample within a period and is told when none comes) and a lifespan after which the middleware discards a sample; a DTN bundle carries a lifetime; and the bound is chosen from how fast the thing can change, so a parked vehicle and an aircraft get different expiries."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/cursor-on-target-and-tak.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains the three ways the rule is defeated in practice: a store-and-forward drain that delivers an hour of backlog as if it were live, so the consumer sees fresh-looking samples whose source time is old and must read the source time rather than the arrival time; clock skew between nodes, which makes a fresh fact look stale (and be dropped) or a stale one look fresh, and makes a track jump as two nodes' reports are placed at times they were not taken; and the silent partition, where a node's view of the far half of the fleet freezes at the moment of separation and keeps being displayed and planned on until each entity's expiry runs out, so the expiry is also the bound on how long split-brain state survives."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Gives the trade-off in the bound: a short expiry keeps the picture honest but empties it on every fade, hides slow-changing things that are still there, and increases the traffic needed to keep republishing them; a long expiry keeps the picture full and wrong; so the bound is set per kind of thing and the consumer is told the age rather than only the value, which means a correct consumer degrades its behaviour with age (widens a margin, lowers a confidence, asks for a fresh observation) rather than switching from trust to deletion at one instant."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it: the record that carries the expiry is [[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]], and the explicit field is [[Cursor on Target: what, when, where, with a stale time]]; comparing times across nodes needs [[Time across a fleet: PTP, holdover and drift]]; the backlog that arrives looking fresh comes from [[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]], and the frozen far half of the picture is the residue of [[Split brain across a partitioned fleet]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: m1
    text: "'a value read from the local cache is current, because the bus delivers every update'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
  - id: m2
    text: "'the time a message arrived is the time the fact was true'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/cursor-on-target-and-tak.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A planner on a vehicle keeps routing around a 'blocked road' that a patrol cleared an hour ago, while the operator's map correctly shows it open. Explain two ways the vehicle's copy of that fact could have stayed wrong and what field in the record would have prevented each."
  - lens: what_if
    text: "If every entity in a fleet carried the same thirty-second expiry, which kinds of thing would flicker in and out of the picture, and which would be shown wrongly for too long?"
  - lens: why_not
    text: "Why not have the publisher delete its entities explicitly when they change or disappear, which is more accurate than letting them time out?"
---

# Stale world state acted on as fresh: bounded staleness and the expiry on every fact

**In one breath.** A node's picture of the world goes out of date without any error telling it so. The fix is to stamp every fact with when it was true and when to stop acting on it, and have the consumer check both.

**Why it exists.** Each node holds a cache of the world. A value stays in that cache after the thing it describes has changed. No call fails, because nothing broke: time just passed. A vehicle that plans around a track from ten minutes ago is acting on a ghost.

**How it works.** The rule is bounded staleness. Every fact carries two times: when it was true, and when it must stop being acted on. The consumer compares both to its own clock. The formats already have the hooks. [[Cursor on Target: what, when, where, with a stale time]] has a stale attribute. The Lattice entity model requires an expiry and deletes the entity when it lapses, unless it is republished ([[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]]). DDS offers deadline and lifespan. A DTN bundle has a lifetime. You set the bound from how fast the thing can change.

**Where it breaks.** Three ways. A backlog drained as if live: always read the source time, not the arrival time ([[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]]). Clock skew, which makes fresh look stale or stale look fresh, and makes tracks jump ([[Time across a fleet: PTP, holdover and drift]]). And the silent partition: the far half of the picture freezes and gets planned on until each expiry runs out. So expiry is also what bounds how long [[Split brain across a partitioned fleet]] state survives. Then there is tuning. A short bound empties the picture on every fade and costs republishing. A long one keeps the picture full and wrong. So set the bound per kind of thing, and have consumers degrade with age rather than flip straight from trust to delete.

**Nearest thing you already know.** In hardware terms, [[Charge as a leaky store]]: a DRAM cell forgets unless refreshed. The analogy stops at the refresh. DRAM refresh restores the same value, while a track can only be refreshed by a new observation, so expiry must delete, never re-assert.

## Notes

The rule is attested by primary sources (DDS deadline and lifespan, DTN lifetime) and vendor documentation (Lattice expiry, CoT stale via a restatement); the failure analysis is the researcher's synthesis.

## Sources

- [Anduril Lattice SDK: entity expiry](sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md)
- [Cursor on Target: the stale attribute](sources/autonomous-edge-systems/cursor-on-target-and-tak.md)
- [PTP, clock drift](sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md)
- [OMG DDS specification](sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md)
- [RFC 9171: bundle lifetime](sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md)
