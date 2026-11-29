---
slug: stamp-at-the-source-and-bound-the-staleness
name: "Stamp at the source and bound the staleness: a fact carries when it was true, and the consumer judges it against a shared clock"
subjects: [ros2-and-autonomy, autonomous-edge-systems]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[ROS time against wall time: use_sim_time, the /clock topic and stamped messages]]", "[[Time across a fleet: PTP, holdover and drift]]"]
causes: []
neighbour: ["[[tf2: the time-buffered tree of coordinate frames and lookups at any time]]", "[[Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract]]", "[[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]]", "[[Cursor on Target: what, when, where, with a stale time]]", "[[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]]", "[[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]]", "[[CRDTs and hybrid logical clocks: convergence without coordination]]", "[[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]"]
same_principle: []
analogy:
  - target: "[[A dated photograph with a 'best before' written on the back, rather than a snapshot handed over with no date]]"
    breaks_where: "a person reading the date on a photograph uses one calendar; two machines comparing stamps each use their own clock, so the principle only works once the clocks have been made to agree, and the error between them is itself part of how stale a fact may be"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the principle and why it exists: data from different sensors and nodes reaches a consumer at different times through different paths, so aligning it by arrival puts a fast object in two places and fuses a scan with the wrong pose, and a value held in a cache outlives the thing it describes without anything in the read path saying so; the ROS 2 design therefore requires 'that nodes running in the ROS network have a synchronized system clock such that they can accurately report timestamps for events', because 'many robotics algorithms inherently rely on timing as well as synchronization' and sensor data 'out of synchronization with the rest of the system' will 'break many algorithms'; the rule that follows is that every fact carries the time it was true and a bound on how long it may be acted on, and the consumer compares both against a clock it shares with the producer."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'write on every reading when it was taken and how long it is good for, and make sure everyone's watch says the same time'"
  - id: c2
    slot: mechanism
    text: "Explains the three parts and where each lives: the stamp is set where the measurement is made, not where it is received (a sensor_msgs header stamp, a CoT event's time, the entity's provenance source update time that Lattice uses to decide that an update happened at all); the bound is chosen from how fast the thing can change and is carried with the fact (a CoT stale time, an entity's expiry_time after which 'Lattice deletes the entity' unless republished, a DDS lifespan or deadline, a bundle lifetime, the depth of a transform buffer); and the shared clock makes the two comparable across machines (NTP or PTP on the wall clock, a single /clock source under simulated time), so that a consumer can say 'this was true at t, it is good until t plus d, and my clock says t plus e'."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "Explains the trade-offs and the ways the rule is defeated: a short bound keeps the picture honest but empties it on every fade and multiplies republishing, a long one plans on ghosts; a replay or a drained backlog delivers old facts as a fresh stream, so the consumer must read source time, which is why bag playback republishes the clock rather than restamping messages; clock skew between producer and consumer makes fresh look stale or stale look fresh and makes tracks jump, so the achievable synchronisation error is part of the bound; and asking for a fact later than the newest one held is a guess the principle refuses, which tf2 reports as 'lookup would require extrapolation into the future' rather than inventing a transform."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects the instances: the stamp and the abstracted clock are [[ROS time against wall time: use_sim_time, the /clock topic and stamped messages]] and the agreement between clocks is [[Time across a fleet: PTP, holdover and drift]], whose drift during holdover widens the bound; the stamp enters at [[Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract]] and is consumed by [[tf2: the time-buffered tree of coordinate frames and lookups at any time]], which looks a frame up at the fact's time; the fleet-level record is [[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]] and its minimal wire form [[Cursor on Target: what, when, where, with a stale time]]; the failure when the rule is broken is [[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]]; the drain of [[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]] is where arrival time most misleads; and the bound on a fact is the same move as the lease on a peer in [[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]], applied to data rather than to liveness."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md
    source_confidence: thin
  - id: m1
    text: "'ordering samples by their arrival at the subscriber is safe, because the bus delivers them in the order they were produced'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
  - id: m2
    text: "'a timestamp is for logging; live data is current by definition'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/cursor-on-target-and-tak.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "Two robots on one network share the positions of obstacles they see; one robot's clock is eleven seconds behind the other's. Describe what each robot makes of the other's reports, and which checks on the consuming side would reveal the cause."
  - lens: what_if
    text: "If every message in a navigation pipeline lost its header stamp and consumers used the moment of arrival instead, which stages would keep working and which would fail first, and why in that order?"
  - lens: why_not
    text: "Why not have every producer re-send its fact once a second and let consumers treat whatever arrived last as the current truth?"
---

# Stamp at the source and bound the staleness: a fact carries when it was true, and the consumer judges it against a shared clock

**In one breath.** Every fact should carry the time it was true, stamped where it was measured, plus how long it can be trusted. The consumer checks both against a clock everyone agrees on.

**Why it exists.** Data from different sensors and nodes reaches you at different times through different paths. Line it up by arrival and a fast object shows up in two places, or a scan gets fused with the wrong pose. A value sitting in a cache outlives the thing it describes, and nothing in the read path says so.

**How it works.** Three parts. First, the stamp is set where the measurement is made, not where it is received: a message header, a Cursor on Target event time, an entity's source update time. Second, a bound on how long the fact may be acted on travels with it, chosen from how fast the thing can change. That bound is a stale time, an expiry, a lifespan, a bundle lifetime, or a transform buffer's depth. Third, a clock shared across machines makes stamp and bound comparable at the consumer. That is why ROS 2 requires synchronised system clocks, and why simulated or replayed time goes out on one topic instead of being restamped (see [[ROS time against wall time: use_sim_time, the /clock topic and stamped messages]]).

**Where it breaks.** A backlog drained as if it were live defeats it. So does clock skew between producer and consumer. So does the urge to extrapolate past the newest fact, which [[tf2: the time-buffered tree of coordinate frames and lookups at any time]] refuses with an error instead of a guess. And the bound itself is a trade: set it tight and the picture is honest but empty; set it loose and it is full but wrong. At fleet level this is [[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]].

**Nearest thing you already know.** It is event time against processing time in a stream processor, with watermarks as the bound. It stops there: a stream processor owns one clock for the whole job, while a fleet's producers each keep their own, and the error between those clocks is part of how stale a fact may be.

## Notes

Written at the cross-subject review of 2026-10-13 because the stamped-message rule on the ROS 2 side (sensor headers, tf2 lookups at a time, the /clock topic) and the expiry rule on the fleet side (CoT stale, entity expiry, DDS lifespan, bundle lifetime) are one principle stated twice. It sits closest to the fleet failure mode `stale-world-state-acted-on-as-fresh`, which states the bound at the fleet level; this node adds the source-side stamp and the shared clock and spans both subjects. The Lattice and CoT sources are vendor and restated documentation (thin, as in the edge subject); the ROS 2 design document and the tf2 documentation are primary.

## Sources

- [ROS 2 design: clock and time, synchronisation across nodes](sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md)
- [ROS 2 documentation: tf2 and time, the extrapolation error](sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md)
- [Anduril Lattice SDK: entity expiry and provenance source update time](sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md)
- [Cursor on Target: time, start and stale attributes](sources/autonomous-edge-systems/cursor-on-target-and-tak.md)
- [PTP, clock drift and holdover](sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md)
