---
slug: crdts-and-ordering-under-partition
name: "CRDTs and hybrid logical clocks: convergence without coordination"
subjects: [autonomous-edge-systems]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[CAP restated for a fleet that must act now: partition mode, act locally, compensate later]]"]
causes: []
neighbour: ["[[Time across a fleet: PTP, holdover and drift]]", "[[Keyed instances, late joiners and durability: the bus as a table of latest values]]", "[[Split brain across a partitioned fleet]]"]
same_principle: []
analogy:
  - target: "[[Multi-leader replication in a database with last-writer-wins, or a collaborative editor that merges offline edits]]"
    breaks_where: "the database can afford a coordinator for the rare operations that need one and the editor's user can see and fix a bad merge; a fleet's merge happens on a node that must act on the result at once, so only the operations that commute may be allowed while partitioned, and the rest must be forbidden by design rather than fixed afterwards"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: when a fleet is partitioned, several nodes update their copies of the same state (a shared map of tracks, a set of claimed waypoints, a counter of remaining assets) with no way to agree first, and when the links return the copies must be merged into one state that every node accepts; ad hoc merge code is the usual answer and, as Shapiro and colleagues put it, 'ad-hoc approaches have proven brittle and error-prone', so the question is which data types can be updated concurrently and still provably converge."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'choose data types whose updates can be applied in any order and still give the same answer, so that nodes which were apart end up agreeing without a referee'"
  - id: c2
    slot: mechanism
    text: "Explains the two constructions and the guarantee: a state-based CRDT keeps a payload whose values form a lattice and merges two copies by taking their least upper bound, which is commutative, associative and idempotent (an integer with max, a grow-only set with union, a counter kept as one count per node), so copies can be exchanged in any order, any number of times, and converge; an operation-based CRDT broadcasts operations that commute when concurrent, so they may arrive in any order; the guarantee is strong eventual consistency, 'replicas of any CRDT converge to a common state that is equivalent to some correct sequential execution', and 'an update executes immediately, unaffected by network latency, faults, or disconnection', which is exactly the property a node that must act while cut off needs."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains why ordering needs a clock and what kind: a register that keeps the last write needs to know which write was last, and physical clocks on different nodes disagree by their synchronisation error ('When the uncertainty intervals are overlapping, PT cannot order events'), while Lamport clocks order causally but cannot be compared to wall time and vector clocks grow with the number of nodes; a hybrid logical clock keeps a physical part close to the node's clock and a logical counter that advances on every message, so timestamps respect causality (a reply is always after the message it answers) and still read as approximately wall time in 64 bits, which lets a merged track history be ordered sensibly on nodes whose clocks drifted apart during the partition."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains what CRDTs cannot do and what that means for a fleet: 'Since, by design, a CRDT does not use consensus, the approach has strong limitations': an invariant across replicas (only one vehicle may hold this waypoint, the count may not go below zero) cannot be guaranteed by a merge, so either the operation is made commutative by changing its meaning (claims become a set of claims with a tie-break at merge), or it is forbidden while partitioned and deferred 'to periods when the network is well connected', and the metadata that makes merges safe (tombstones, per-node counters) grows until a weak synchronisation collects it; a design that uses last-writer-wins for everything has chosen to lose concurrent updates silently and should say so."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it is the mechanism that makes the availability side of [[CAP restated for a fleet that must act now: partition mode, act locally, compensate later]] safe for the data it fits; the latest-value-per-key table on the bus is a last-writer-wins register per instance, [[Keyed instances, late joiners and durability: the bus as a table of latest values]]; the physical clock that HLC leans on is [[Time across a fleet: PTP, holdover and drift]], and the failure it prevents for commuting data and cannot prevent for the rest is [[Split brain across a partitioned fleet]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: m1
    text: "'CRDTs make any shared state safe to update on both sides of a partition'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: m2
    text: "'with synchronised clocks, last-writer-wins by timestamp is a correct way to merge any two updates'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two halves of a fleet each mark a different vehicle as the holder of the same search sector during a partition; after the links return the picture shows one holder, and a vehicle that believed it held the sector was never told. Explain, in terms of the data type used for the sector assignment, what happened at merge and what a different type would have done."
  - lens: what_if
    text: "If every node stamped its updates with its own wall clock and one node's clock ran three minutes slow during a partition, what would a last-writer-wins merge do to that node's contributions, and how would a hybrid logical clock change the outcome?"
  - lens: why_not
    text: "Why not run a consensus protocol among whichever nodes can reach each other, so that the majority side keeps a single consistent state?"
---

# CRDTs and hybrid logical clocks: convergence without coordination

**In one breath.** A CRDT is a data type built so that copies updated separately always merge to the same answer, in any order. A hybrid logical clock is the timestamp you use when you do need an order and cannot trust wall clocks.

**Why it exists.** A partitioned fleet keeps updating copies of the same state on both sides. When the links come back, the copies have to merge. With ordinary data you need a person, a lock or a coordinator to settle conflicts. None is available at the edge, and you want each update to apply right away, connected or not.

**How it works.** There are two flavours. State-based types keep a value that only ever grows in one direction, and merge by taking the "least upper bound": the max, the union, a count per node. Operation-based types broadcast operations that commute. Either way, replicas that see the same updates in any order end up identical. When order matters, say a last-write-wins register, you need a clock. Physical clocks disagree by their sync error ([[Time across a fleet: PTP, holdover and drift]]). Lamport clocks cannot be compared to wall time. Vector clocks grow with the fleet. A hybrid logical clock keeps a physical part near wall time plus a logical counter that respects causality, all in 64 bits.

**Where it breaks.** A merge cannot enforce an invariant across replicas. "Exactly one holder" or "this count never goes negative" needs consensus, which is the thing a partition takes away. So those operations are either redefined to commute or forbidden while partitioned and deferred until connected. That is the line [[CAP restated for a fleet that must act now: partition mode, act locally, compensate later]] draws, and missing it is how you get [[Split brain across a partitioned fleet]]. The merge metadata also grows until some weak synchronisation collects it.

**Nearest thing you already know.** Multi-leader database replication with last-writer-wins, or a collaborative editor merging offline edits. The analogy stops at who fixes the mess: in the editor a user repairs odd merges, but a fleet's merged state is acted on at once by a machine, so non-commuting operations must be forbidden by design.

## Notes

Primary sources are the INRIA CRDT report (Shapiro et al.) and the HLC paper (Kulkarni et al.); no conflicts. Merged state lands in the same keyed tables described in [[Keyed instances, late joiners and durability: the bus as a table of latest values]].

## Sources

- [Shapiro et al. 2011 (CRDTs); Kulkarni et al. 2014 (HLC); Brewer 2012 (CAP)](sources/autonomous-edge-systems/crdt-hlc-and-cap.md)
