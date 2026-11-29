---
slug: decouple-by-data-not-by-calls
name: "Decouple by data, not by calls"
subjects: [autonomous-edge-systems]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The global data space: data as the interface]]"]
causes: []
neighbour: ["[[Connection-mode and connectionless-mode service]]", "[[CAN: differential bus with dominant and recessive arbitration]]", "[[Assume disconnection: local authority under global intent]]", "[[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]]"]
same_principle: []
analogy:
  - target: "[[Event-driven architecture against synchronous microservice calls: publish facts, let consumers react]]"
    breaks_where: "in a data centre the choice is about coupling and scaling and a synchronous call is always available as the escape hatch; on a fleet the call may be impossible for hours, so the principle is not a style preference but the only way the node can keep working, and the escape hatch is a task written as data with a status read back later"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the principle and what it buys: when components share facts (the state of things, with time and provenance) rather than invoke each other, each one depends only on the data model and not on any other component being present, reachable or fast, so a fleet can lose a node, a link or the cloud and every remaining component keeps working on the facts it has; a call encodes a dependency on a partner at an instant, a fact encodes none, and the DDS rationale states the consequence as flexibility, 'the less coupled the publishers and the subscribers are, the easier these extensions become'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'share what you know rather than ask others to do things; then nobody has to be there for you to carry on'"
  - id: c2
    slot: mechanism
    text: "Explains the test for whether something is a fact or a call and how to convert: a fact is idempotent and superseding (writing the same position twice or losing one of two updates leaves the same current state), while a call is an instruction whose repetition or loss changes the outcome; most calls can be rewritten as a fact about desired state (the task is to search sector B; the camera's commanded mode is infrared) plus a fact about actual state reported back (the task's status; the camera's actual mode), so that the requester writes intent and reads outcome at its own pace, and the small residue of true calls (arm, release, delete) is kept rare, identified, and made idempotent by the receiver."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains how the same principle shows up in hardware and in protocols: a CAN frame is addressed by the identifier of its content, not by a destination node, and every node that cares reads it, so a sensor's value is on the bus for anyone and no node asks another; a connectionless service carries each datagram on its own with no session to keep alive, which is what makes it usable across a link that comes and goes; and the Internet's own principle of keeping state in the ends rather than the relays is the same choice applied to reliability, so the fleet design is choosing data over calls at every layer, not only at the application."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/zenoh-docs-and-benchmark.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Gives the limits: data-coupling pushes the dependency into the data model, so schema ownership and evolution become the integration problem; facts in a cache can be stale, so every fact must carry time and expiry and every consumer must read them; a consumer cannot know that a fact was never produced (a missing sensor looks like a quiet one) without liveliness or a deadline; and the operations that really are calls (exclusive claims, irreversible actions) cannot be made into facts and must either be forbidden while partitioned or handled with explicit identifiers and acknowledgements, so the principle is applied to everything it fits and the residue is made visible rather than hidden inside a topic."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it is the principle behind [[The global data space: data as the interface]] and the reason for [[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]]; it is the data-side twin of [[Assume disconnection: local authority under global intent]], which is the control-side principle; its hardware form is [[CAN: differential bus with dominant and recessive arbitration]], and its transport form is the datagram of [[Connection-mode and connectionless-mode service]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
  - id: m1
    text: "'decoupling by data means there are no commands in the system, only state'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: m2
    text: "'a published fact is as good as a confirmed call, because the bus delivered it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A robot's software has a 'set camera mode' call that times out whenever the camera node restarts, and a planner that blocks on it. Rewrite the interaction as facts, say what each side now publishes and reads, and identify the one part of it that is still a call and why."
  - lens: what_if
    text: "If a fleet applied this principle to its arming command as well, treating 'armed' as desired state that the vehicle converges to, what new failure would be possible during a partition, and how would you contain it?"
  - lens: why_not
    text: "Why not keep calls and add retries with backoff, which is what every service in the company already does?"
---

# Decouple by data, not by calls

**In one breath.** Have components share facts, the state of things with a time and a source, instead of calling each other. Then each one depends only on the data model, not on a partner being up, reachable or fast.

**Why it exists.** A call encodes a dependency on a partner at an instant: it has to be there, now, and answer. A fact encodes none. So a fleet built on facts can lose a node, a link or the cloud and keep working on what it has. A fleet built on calls stops at the first missing partner. This is what [[The global data space: data as the interface]] buys you, and why [[Assume disconnection: local authority under global intent]] is workable at all.

**How it works.** The test is idempotence. A fact supersedes the last one, and losing one does no harm. A call is an instruction whose repetition or loss changes the outcome. Most calls can be rewritten as two facts: desired state, and actual state reported back. A task and its status. A commanded camera mode and the actual camera mode. What is left over, the true calls such as arm, release or delete, is kept rare, clearly identified, and made idempotent at the receiver. The same idea shows up below the application. A frame on [[CAN: differential bus with dominant and recessive arbitration]] is addressed by its content, not its destination. A datagram needs no session ([[Connection-mode and connectionless-mode service]]). The Internet keeps state in the ends.

**Where it breaks.** Four costs. Owning the schema becomes the integration problem. Every fact has to declare how stale it is. A fact that is never produced is invisible; liveliness checks and deadlines are what repair that. And some operations simply cannot become facts, so they must be forbidden while partitioned or handled explicitly. Plain [[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]] gives you the plumbing, not the discipline.

**Nearest thing you already know.** Event-driven architecture against synchronous microservice calls: publish facts, let consumers react. The analogy stops at the escape hatch. In a data centre a direct call is always available when you need one; on a fleet it may be impossible for hours, so the principle is the only way a node keeps working.

## Notes

The DDS rationale is primary; the desired-state and actual-state rewriting is drawn from the public Lattice task model (vendor). No conflicts.

## Sources

- [OMG DDS specification and DDS Foundation overview](sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md)
- [Anduril Lattice SDK: tasks as data with status](sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md)
- [Zenoh: pub/sub/query over key expressions](sources/autonomous-edge-systems/zenoh-docs-and-benchmark.md)
- [CRDTs, HLC and CAP](sources/autonomous-edge-systems/crdt-hlc-and-cap.md)
