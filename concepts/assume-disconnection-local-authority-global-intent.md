---
slug: assume-disconnection-local-authority-global-intent
name: "Assume disconnection: local authority under global intent"
subjects: [autonomous-edge-systems]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]]"]
causes: []
neighbour: ["[[Intent-based tasking: state the goal and the constraints, let the system plan and act]]", "[[Loss-of-link behaviours: how a node knows the link is gone and what it does next]]", "[[CAP restated for a fleet that must act now: partition mode, act locally, compensate later]]"]
same_principle: ["[[End-to-end versus hop-by-hop functions]]"]
analogy:
  - target: "[[A branch office that keeps trading when the head-office link is down, within limits set in advance]]"
    breaks_where: "the branch reconciles money at the end of the day and a mistake can be reversed with a credit; a vehicle's action may be irreversible, so the limits set in advance must bound what can be done while cut off, not just what can be recorded"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the principle and why it is needed: if a node may be cut off at any moment, then every decision the node must be able to take has to be takeable with only what is on the node, so authority to act is placed locally, while the purpose that the action serves (the mission, its constraints and priorities) is set globally and carried to the node in advance; a design that keeps authority central and streams permission over the link has made the link a single point of failure for the whole fleet."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-mesh-public-statements.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'give each machine the goal and the rules up front, so it can keep going sensibly when it cannot phone home'"
  - id: c2
    slot: mechanism
    text: "Explains how the two halves fit: intent flows down as data (a task with constraints, a mission plan, rules of behaviour, priorities for what to send on a thin link) while the link is up, and is held locally; observations and status flow up when they can; in between, the node acts on its local world state within the constraints it was given, and the system is designed so that nothing a node does alone can exceed those constraints, which is what makes it safe to grant the authority at all."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "Explains the recurring cost: local authority means divergent decisions and divergent state across a partitioned fleet, so the design must say what is reconciled and how when links return (which reports win, what is compensated, what is simply logged), and it means that intent can go stale, so a node acting correctly on old intent may act wrongly for the current situation, which is why intent carries an expiry or an end condition and why the fallback for 'no intent and no link' is a conservative behaviour rather than continuing indefinitely."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Names the shared principle: the Internet architecture puts the state needed for reliability in the end hosts so that a failed router loses nothing the ends cannot recover, [[End-to-end versus hop-by-hop functions]]; the fleet puts the state and authority needed to act in the node so that a failed link loses nothing the node cannot continue; both place a function at the point that must survive the failure of everything between, and both pay in duplicated state and slower global repair."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: the environment that forces it is [[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]]; its operational form is [[Intent-based tasking: state the goal and the constraints, let the system plan and act]]; what the node does at the moment it decides it is alone is [[Loss-of-link behaviours: how a node knows the link is gone and what it does next]], and the consistency price is stated by [[CAP restated for a fleet that must act now: partition mode, act locally, compensate later]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/ddil-explainers.md
    source_confidence: thin
  - id: m1
    text: "'local authority means the node may do anything it judges best once the link is lost'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A fleet designer proposes that every vehicle request permission from the operations centre before entering a new zone, and adds a generous timeout so brief outages do not block it. Describe what happens to the fleet over a two-hour denial, and what the designer would have to move to the vehicles to avoid it."
  - lens: what_if
    text: "If intent carried no expiry and no end condition, what would a node that lost its link an hour ago be doing now, and why is that worse than a conservative fallback?"
  - lens: why_not
    text: "Why not keep authority central and simply make the vehicles stop whenever they cannot reach the centre, which is the safest-looking rule?"
---

# Assume disconnection: local authority under global intent

**In one breath.** Design every node as if the link will drop in the next second. The node gets the authority to act on its own; the mission, its constraints and its priorities are set centrally and handed to it in advance.

**Why it exists.** Picture every vehicle asking the operations centre before doing anything new. Then the link is jammed for two hours and the whole fleet waits for permission that cannot arrive. Central authority makes the link a single point of failure. In [[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]] that failure is routine, so any decision a node must be able to take has to be takeable with only what is on the node.

**How it works.** While the link is up, intent flows down as data: a task with constraints, a mission plan, rules of behaviour, priorities for what to send on a thin link. The node keeps it. Observations and status flow up whenever they can. In between, the node acts on its own picture of the world, inside the limits it was given. The system is built so nothing a node does alone can exceed those limits. That bound is what makes it safe to hand over the authority at all. [[Intent-based tasking: state the goal and the constraints, let the system plan and act]] is the everyday form of this.

**Where it breaks.** Local authority means the two halves of a partition decide and hold different things, so the design must say what is reconciled when links return: which reports win, what is compensated, what is just logged. That is the price [[CAP restated for a fleet that must act now: partition mode, act locally, compensate later]] spells out. Intent also goes stale. A node acting correctly on old intent can act wrongly for the current situation, so intent carries an expiry or an end condition. With no intent and no link, the node falls back to something conservative; see [[Loss-of-link behaviours: how a node knows the link is gone and what it does next]]. It never means "do whatever seems best".

**Nearest thing you already know.** A branch office that keeps trading when the head-office link is down, within limits agreed beforehand. It stops at undo: the branch reverses mistakes with a credit, but a vehicle's action may be irreversible, so the limits must bound what it does, not just what it records.

## Notes

This is the fleet's version of [[End-to-end versus hop-by-hop functions]]: put the function at the point that must survive the failure of everything in between, and pay in duplicated state and slower global repair. Stated as a principle by vendors (Anduril's "local-first" SDK principle, public statements about not needing data to return to a central node) and by DTN and CAP literature on partition; no neutral primary source states it in this form, hence `thin`.

## Sources

- [Anduril Lattice Mesh public statements](sources/autonomous-edge-systems/anduril-lattice-mesh-public-statements.md)
- [Anduril Lattice SDK public documentation: principles](sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md)
- [CRDTs, HLC and CAP](sources/autonomous-edge-systems/crdt-hlc-and-cap.md)
- [RFC 4838 and RFC 9171](sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md)
- [DDIL explainers](sources/autonomous-edge-systems/ddil-explainers.md)
