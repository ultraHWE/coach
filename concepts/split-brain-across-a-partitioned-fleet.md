---
slug: split-brain-across-a-partitioned-fleet
name: "Split brain across a partitioned fleet"
subjects: [autonomous-edge-systems]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[CAP restated for a fleet that must act now: partition mode, act locally, compensate later]]", "[[Loss-of-link behaviours: how a node knows the link is gone and what it does next]]"]
causes: []
neighbour: ["[[CRDTs and hybrid logical clocks: convergence without coordination]]", "[[Discovery without a registry: multicast, gossip, static peers and the discovery storm]]", "[[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]]"]
same_principle: []
analogy:
  - target: "[[Two database replicas that both believe they are primary after a network split, each accepting writes]]"
    breaks_where: "the database's damage is two divergent logs that an operator repairs; a fleet's two halves each believe they hold the whole picture and the whole authority, so the damage includes duplicated or contradictory actions in the world, and the repair has to start before the links return, in what each half was allowed to decide alone"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the failure: a partition divides the fleet into groups that can each still hear their own members, so each group's discovery, liveliness and world picture stay internally consistent, nothing on either side reports an error, and each group proceeds as if it were the fleet, with the result that a role, a resource or a decision that should exist once exists once per group (two leaders, two vehicles assigned the same sector, two conflicting tracks for one object); the failure is silent precisely because every local check passes."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the fleet splits into two groups that each think they are the whole fleet, so both make decisions that only one should have made'"
  - id: c2
    slot: mechanism
    text: "Explains why the bus makes it worse rather than detecting it: on a brokerless bus with multicast discovery, a group that loses the other half simply sees those participants' leases expire and removes them, exactly as if they had been switched off, so the data space on each side is complete and consistent by construction; a brokered bus fails differently, since the half without the broker loses everything while the half with it carries on, which at least makes the asymmetry visible; and reconvergence when the links return is a second hazard, because both halves' states arrive at once and a last-writer-wins merge picks per key with no knowledge of which half was right."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the defences and what each costs: a quorum rule (only the group that can see more than half of a known fleet size may take exclusive decisions) stops both halves acting but makes the minority half stop even when it is the one that matters; pre-assigned authority (each vehicle owns its own sector or asset before launch, carried as data with the task) lets both halves act without conflict at the price of no reassignment while partitioned; commuting data types make shared state merge without loss but cannot express exclusivity; and a lease on any exclusive role (a leader is leader only until a deadline unless renewed by a majority) bounds how long a stale leader can act, which is the same timeout idea applied to authority rather than to liveness."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains why no defence is free and the trade-off must be chosen per decision: quorum trades the minority's availability for safety, leases trade a window of double authority for not needing a quorum, pre-assignment trades flexibility for safety, and merge rules trade correctness of the merged state for automatic recovery; the design therefore classifies each exclusive decision by the cost of making it twice against the cost of making it never, and a fleet that applies one rule to all of them has chosen wrongly for some."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it is the characteristic failure of the availability side in [[CAP restated for a fleet that must act now: partition mode, act locally, compensate later]], entered through [[Loss-of-link behaviours: how a node knows the link is gone and what it does next]]; it is invisible to [[Discovery without a registry: multicast, gossip, static peers and the discovery storm]] because a departed half looks like a dead half; the merge that follows is the territory of [[CRDTs and hybrid logical clocks: convergence without coordination]], and the stale authority it leaves behind is a case of [[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: m1
    text: "'if discovery shows every peer I can see is healthy, my view of the fleet is complete'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
  - id: m2
    text: "'split brain is prevented by using a reliable, brokerless bus with no single point of failure'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "After a ridge separated a fleet for twenty minutes, two vehicles report that each was elected to coordinate the search, and a sector was searched twice while another was missed. Reconstruct what each half saw on its bus during the split and name the decision rule that would have prevented the double election."
  - lens: what_if
    text: "If a fleet required a majority of its known size before any exclusive decision, what would a group of three vehicles out of ten do when cut off, and in which situations is that the wrong outcome?"
  - lens: why_not
    text: "Why not let the half that contains the operator's station always win, since the operator is the ultimate authority anyway?"
---

# Split brain across a partitioned fleet

**In one breath.** A partition cuts the fleet into groups that can each still hear their own members, so each group quietly carries on as if it were the whole fleet. You end up with two leaders, two vehicles on one sector, two tracks for one object.

**Why it exists.** Nothing reports an error. Inside each group, discovery, liveliness and the world picture all stay consistent. On a brokerless bus the other half simply looks switched off, because its leases expire. A brokered bus at least fails lopsidedly, which you can see. So each half proceeds, sure of itself, and both make the same exclusive decision.

**How it works.** The hazard comes in two waves. First, while apart, each half takes decisions that only one side should take. Second, when the halves reconnect, the states have to merge, and a last-writer-wins merge picks per key without knowing which half was right. The defences each cost something. A quorum rule stops both halves from acting, but it also stops the minority when acting matters. Authority assigned in advance and carried as data lets both halves act without conflict, but forbids reassignment while apart. Commuting data types, from [[CRDTs and hybrid logical clocks: convergence without coordination]], merge without loss but cannot express "only one". A lease on any exclusive role bounds how long a stale leader can keep acting.

**Where it breaks.** No single defence fits everything. So you classify each exclusive decision by two costs: making it twice, against never making it. Detection timing matters too: nodes decide they are alone by timeout, as in [[Loss-of-link behaviours: how a node knows the link is gone and what it does next]], and expiry on every fact is what bounds how long split state survives ([[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]]). The framing for all of it is [[CAP restated for a fleet that must act now: partition mode, act locally, compensate later]].

**Nearest thing you already know.** Two database replicas that both believe they are primary after a network split, each accepting writes. The analogy stops at the damage. A database ends up with conflicting rows; a fleet ends up with contradictory actions in the world, so the repair has to start with what each half was allowed to decide alone.

## Notes

No source conflicts; the defences are standard distributed-systems practice applied here, with the DDS lease behaviour from the Fast DDS documentation. Discovery leases are described in [[Discovery without a registry: multicast, gossip, static peers and the discovery storm]].

## Sources

- [Brewer 2012; Shapiro et al. 2011](sources/autonomous-edge-systems/crdt-hlc-and-cap.md)
- [Fast DDS: discovery leases and liveliness](sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md)
