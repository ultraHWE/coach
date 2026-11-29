---
slug: cap-for-a-fleet-that-must-act-now
name: "CAP restated for a fleet that must act now: partition mode, act locally, compensate later"
subjects: [autonomous-edge-systems]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]]"]
causes: []
neighbour: ["[[Assume disconnection: local authority under global intent]]", "[[Loss-of-link behaviours: how a node knows the link is gone and what it does next]]", "[[Split brain across a partitioned fleet]]"]
same_principle: []
analogy:
  - target: "[[An ATM that allows limited withdrawals while cut off from the bank and reconciles later, Brewer's own example]]"
    breaks_where: "the bank's compensation is a fee or an overdraft, a reversible entry in a ledger; a fleet's actions during partition can be physical and irreversible, so the operations allowed in partition mode must be bounded by what cannot be undone, not by what can be charged back"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the trade-off as it applies: during a partition a node can either refuse to act until it can agree with the others (consistency, at the cost of availability) or act on what it has (availability, at the cost of a state that may diverge), and a vehicle that is moving, a sensor that is tracking and a planner with a deadline cannot choose the first, so a fleet is forced to the availability side for everything with a reaction time, and the design question becomes what is allowed in partition mode and how the divergence is repaired, not whether to allow it."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'when cut off, the machine must keep acting on what it knows; so decide in advance what it may do alone and how to tidy up afterwards'"
  - id: c2
    slot: mechanism
    text: "Explains Brewer's three-step framing and why it fits: 'detect partitions, enter an explicit partition mode that can limit some operations', then recover; detection is a time bound ('Failing to achieve consistency within the time bound implies a partition'), so it is the same deadline the node uses to decide it has lost the link; partition mode is a declared, narrower set of behaviours (continue the task within its constraints, do not claim shared resources, log every decision with its basis); and recovery is the merge of state plus compensation for what was done on partial information, decided per invariant in advance (some can be violated and fixed, 'externalized actions' should be delayed)."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the two ways the fleet differs from the database case: first, the partition is not rare but routine, so partition mode is the normal mode and the connected state is the special one, which inverts where the engineering effort goes; second, compensation has limits because some actions cannot be undone, so the honest design sorts operations into those that commute (safe anytime), those that can be compensated (allowed with a log) and those that are irreversible and need agreement (forbidden while partitioned unless the node holds prior authority for exactly that action), and it makes the sorting explicit rather than discovering it in the field."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the disagreement problem that the time bound creates: because partition is detected by a timeout, two nodes with different timeouts or different link quality can disagree about whether a partition exists, one acting in partition mode while the other believes it is connected and waits, so the fleet's deadlines and partition behaviours must be chosen together and the state a node acts on must say whether it was obtained while connected or while partitioned, which is why the mode itself is published as data on the bus."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: the environment that makes partition routine is [[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]]; the principle it justifies is [[Assume disconnection: local authority under global intent]]; the moment of entering partition mode is [[Loss-of-link behaviours: how a node knows the link is gone and what it does next]]; the data types that make the availability side safe are [[CRDTs and hybrid logical clocks: convergence without coordination]], and the failure when the sorting of operations is wrong is [[Split brain across a partitioned fleet]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: m1
    text: "'CAP means a fleet must choose once between being consistent and being available'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: m2
    text: "'anything done during a partition can be compensated for once the links are back'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Three operations are proposed for a vehicle to perform while cut off: update its own position on the shared map, claim an unassigned search sector, and discharge a one-shot countermeasure. Sort them, say what each needs from the recovery step, and explain which sorting mistake would be worst."
  - lens: what_if
    text: "If a fleet raised its partition-detection timeout from five seconds to five minutes to avoid false partitions, what would change in the behaviour of a vehicle whose link really was cut, and in the state it hands back at recovery?"
  - lens: why_not
    text: "Why not make every node stop acting on shared state the moment it cannot confirm its view with the others, which is the only way to guarantee consistency?"
---

# CAP restated for a fleet that must act now: partition mode, act locally, compensate later

**In one breath.** When the fleet splits, a node can either wait until it can agree with the others or act on what it has. A moving vehicle cannot wait, so the fleet picks availability, and the design work is deciding what is allowed while split and how you clean up afterwards.

**Why it exists.** A moving vehicle, a tracking sensor and a planner with a deadline cannot refuse to act. So anything with a reaction time sits on the availability side of CAP whether you like it or not. If you never decided that up front, you get whatever behaviour the code happens to have when the link drops.

**How it works.** Brewer's framing has three steps. First, detect the partition, which is a time bound: the same deadline that tells you the link is lost. Second, enter an explicit partition mode that limits which operations are allowed. Third, recover: merge state and compensate for whatever was done on partial information, decided per invariant in advance. The fleet changes this in two ways. Partitions are routine, so partition mode is the normal mode, not the exception. And some actions cannot be undone. So you sort operations in advance into three bins: those that commute, those you can compensate later from a log, and those that are irreversible and need agreement or authority granted beforehand.

**Where it breaks.** Detection is a timeout, so nodes can disagree about whether a partition even exists. One node thinks it is alone; its neighbour thinks everything is fine. The fix is to publish the mode as data and to tag the state a node acts on with whether it was obtained while connected. Get the sorting wrong and you land in [[Split brain across a partitioned fleet]]. The principle behind all this is [[Assume disconnection: local authority under global intent]], forced by [[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]], and the detection step is the same deadline as in [[Loss-of-link behaviours: how a node knows the link is gone and what it does next]].

**Nearest thing you already know.** Brewer's own example: an ATM that allows limited withdrawals while cut off from the bank and reconciles later. It stops at the repair. The bank's compensation is a ledger entry; a fleet's partition-mode actions must be bounded by what cannot be undone.

## Notes

The primary source is Brewer's "CAP twelve years later"; the fleet-specific sorting of operations is the researcher's application of it, stated as such.

## Sources

- [Brewer 2012, CAP twelve years later; Shapiro et al. 2011](sources/autonomous-edge-systems/crdt-hlc-and-cap.md)
