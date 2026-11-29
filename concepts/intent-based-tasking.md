---
slug: intent-based-tasking
name: "Intent-based tasking: state the goal and the constraints, let the system plan and act"
subjects: [autonomous-edge-systems]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[Levels of autonomy: how much of the sense-decide-act loop runs on board]]"]
causes: []
neighbour: ["[[Assume disconnection: local authority under global intent]]", "[[The data-centric mission platform pattern: entities, tasks and a mesh, with Lattice as the public example]]"]
same_principle: []
analogy:
  - target: "[[A declarative deployment manifest against an imperative shell script: you state the desired state and a controller converges to it]]"
    breaks_where: "a Kubernetes controller can retry forever against a cluster that holds still; a tasked vehicle acts in a world that changes while it plans, with a budget of fuel and time, so the task must carry constraints and an end condition, and the agent must be allowed to report that the goal is no longer achievable"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: instruction-by-instruction control (go to this waypoint, now this heading, now point the camera) needs a link that is up for every instruction and a human who can keep up with the machine's tempo, so on a denied or intermittent link it stalls, and the bandwidth of the operator becomes the bandwidth of the fleet; stating the intent (search this area for this kind of object, under these constraints, until this condition) moves the planning onto the node, so a dropped link interrupts status reports rather than the mission."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'tell the robot what you want done and let it work out the steps, instead of steering it by hand'"
  - id: c2
    slot: mechanism
    text: "Explains the shape of a task as data rather than a call: a task record carries a specification (the objective and its parameters), a version, who created it, and a separately updated status that the executing agent reports (sent, in progress with an estimate, done or failed), and the agent declares in advance which task types it can accept; in the public Lattice Tasks API the task is 'a data structure for modeling deliberate, sequential actions' routed to a 'taskable agent', which 'can accept and perform tasks', with status 'as reported by the agent', so the operator writes intent into shared state and reads progress out of it rather than holding a session open."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains why constraints travel with the goal: a planner on board will find some way to satisfy the objective, so the limits that a human would have applied instruction by instruction (geofence, altitude band, rules on what may be approached, time and energy budget, abort condition) must be part of the task itself, and the agent must be able to answer that the goal is not achievable within them, which is why a task has terminal states for both success and failure rather than only completion."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Gives the trade-off: intent tasking buys tolerance of link loss and operator scaling at the price of predictability, since two nodes given the same intent may act differently and the operator sees results rather than steps; so the pattern is paired with behavioural limits enforced on board, with status that reports what was decided and why, and with the ability to fall back to direct control when the link allows, which is also why the levels of interoperability in STANAG 4586 keep direct vehicle control as a separate, higher level rather than replacing it."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/open-standards-mosa-sosa-face-jaus-stanag4586.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it: the pattern presupposes a level of autonomy at which the node plans, [[Levels of autonomy: how much of the sense-decide-act loop runs on board]]; it is the operational face of [[Assume disconnection: local authority under global intent]], and in a mission platform the task is one of the two record types beside the entity, [[The data-centric mission platform pattern: entities, tasks and a mesh, with Lattice as the public example]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: m1
    text: "'a task is a remote procedure call to the vehicle that returns when the vehicle has finished'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "An operator issues 'search grid B for vehicles' to a drone, then the link drops for ten minutes. When it returns the drone reports it finished the grid and is holding. Walk through what the task record looked like at each moment and what the operator could and could not have known in between."
  - lens: what_if
    text: "If a task carried only the objective and no constraints, what would an on-board planner be free to do that the operator would not have accepted, and how would you discover it after the fact?"
  - lens: why_not
    text: "Why not keep direct waypoint-by-waypoint control, which is simpler to test and gives the operator full authority, and just make the link more reliable?"
---

# Intent-based tasking: state the goal and the constraints, let the system plan and act

**In one breath.** Tell the machine what you want done and within what limits, not how to do it. The node plans, acts and reports back, so it does not need the link for every step.

**Why it exists.** Step-by-step control needs the link for every instruction. It also ties the whole fleet's tempo to one operator's attention. As machines climb the [[Levels of autonomy: how much of the sense-decide-act loop runs on board]], the operator's job shifts from flying to stating goals.

**How it works.** The operator states an objective, its constraints and an end condition. The node plans and acts, and reports status. In the public Lattice Tasks API, a task is a data structure: a specification (objective and parameters), a version and a creator. It is routed to a taskable agent that has declared which task types it accepts. The agent updates a separate status: sent, in progress with an estimate, done or failed. Once a status is terminal it cannot change. Because an on-board planner will find some way to meet the objective, the limits a human would have applied by hand have to travel in the task: geofence, altitude band, approach rules, budget, abort condition. And the agent must be able to say "this goal is not achievable within those limits".

**Where it breaks.** You give up predictability. Two nodes handed the same intent may act differently. So the pattern comes paired with limits enforced on board, status that explains what was decided, and a fallback to direct control when the link allows. It is the operational form of [[Assume disconnection: local authority under global intent]], and tasks are one of the two record types in [[The data-centric mission platform pattern: entities, tasks and a mesh, with Lattice as the public example]].

**Nearest thing you already know.** A declarative deployment manifest against an imperative script: you state the desired state and a controller converges to it. The analogy stops at the world. A cluster holds still while the controller retries; a vehicle acts in a world that changes while it plans, on a budget of fuel and time, so the task carries constraints and the agent may fail honestly.

## Notes

The only public, concrete tasking API found is Anduril's; its documentation describes the data model, not how tasks are propagated between nodes, and does not use the phrase intent-based. STANAG 4586 interoperability levels are from a vendor summary. Hence `thin`.

## Sources

- [Anduril Lattice SDK public documentation: Tasks API](sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md)
- [Open standards: STANAG 4586 levels of interoperability](sources/autonomous-edge-systems/open-standards-mosa-sosa-face-jaus-stanag4586.md)
