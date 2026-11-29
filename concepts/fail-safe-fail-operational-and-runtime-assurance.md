---
slug: fail-safe-fail-operational-and-runtime-assurance
name: "Fail-safe against fail-operational: watchdogs, geofences and the simplex architecture"
subjects: [autonomous-edge-systems]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[Levels of autonomy: how much of the sense-decide-act loop runs on board]]", "[[Loss-of-link behaviours: how a node knows the link is gone and what it does next]]", "[[The watchdog timer]]"]
causes: []
neighbour: ["[[Intent-based tasking: state the goal and the constraints, let the system plan and act]]", "[[Perception at the edge: inference on an accelerator, with the model and its data on the device]]", "[[Fleet updates: A/B over-the-air with rollback and schema evolution on the bus]]"]
same_principle: []
analogy:
  - target: "[[A feature flag with a kill switch and a canary: ship the clever path, keep the boring path one switch away]]"
    breaks_where: "the kill switch is thrown by a human looking at dashboards minutes later; the simplex decision module must throw it within the control period, on the vehicle, from a verified predicate about the physical state, and the boring path must itself be able to fly"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the trade-off: when something fails, a fail-safe system moves to a state that is safe because it is inert (stop, land, hold, release the brake, cut the power), which is right when stopping is harmless, and a fail-operational system keeps performing its function at reduced capability, which is required when stopping is itself dangerous (an aircraft, a vehicle in traffic, a robot holding a load); the two need different architectures, since fail-safe needs a reliable way to reach the safe state and fail-operational needs redundancy that keeps working, and a fleet contains both kinds of node and both kinds of moment."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'some machines can just stop when something breaks; others must keep going with less, so they need a spare of whatever broke'"
  - id: c2
    slot: mechanism
    text: "Explains the simplex architecture as the way to field software that cannot be fully verified: a high-performance controller (a planner, a learned policy) drives the system normally and is treated as a black box; a simple, verified safety controller and a decision module watch the physical state, and if the complex controller's command would take the state outside a region from which the safety controller is proven to recover, the decision module rejects it and switches control to the safety controller; Sha's principle is 'using simplicity to control complexity', the reliability comes from 'a simple and reliable core component that ensures system's critical functions', and the Boeing 777 flight controls are the cited example; run-time assurance generalises it as monitor plus verified fallback around an unverified primary, and its known gap is that the baseline 'remains in control forever' unless a return path is designed."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains the two mechanisms that enforce limits regardless of what the planner wants: a watchdog that must be kicked by evidence the loop is alive, placed so that the thing that can fail cannot also disarm it, which escalates from the microcontroller's reset to a fleet-level health monitor that treats a node whose heartbeat stops as failed and reassigns its task; and a geofence and behavioural limits (altitude band, speed, no-go volumes, rules on approach) enforced below the planner by the safety controller, so that no task, however phrased, and no planner bug can command a position or an action outside them, which is what makes it safe to accept intent from a human on the loop rather than in it."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Gives the limits: the safety controller is only as good as the predicate that triggers it, and a predicate on a state estimate inherits that estimate's errors, so a spoofed position or a stale world model can keep the monitor quiet or trigger it falsely; the safe state of one node can be unsafe for the fleet (a vehicle that stops in a chokepoint, a relay that lands and partitions the network), so fleet-level fallbacks must be designed as well as node-level ones; and every verified fallback is simple precisely because it does less, so a fleet that spends a mission in fallback has failed in a quieter way, which is why the return path to the primary controller and the reporting of every fallback event matter as much as the switch."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it: which fallback applies depends on the level of autonomy and its operating domain, [[Levels of autonomy: how much of the sense-decide-act loop runs on board]]; the most common trigger in a fleet is a lost link, [[Loss-of-link behaviours: how a node knows the link is gone and what it does next]]; the on-chip ancestor of the monitor is [[The watchdog timer]]; the constraints that the safety controller enforces arrive with [[Intent-based tasking: state the goal and the constraints, let the system plan and act]]; the unverifiable primary is often [[Perception at the edge: inference on an accelerator, with the model and its data on the device]], and the rollback of a bad update is the same shape applied to software, [[Fleet updates: A/B over-the-air with rollback and schema evolution on the bus]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
  - id: m1
    text: "'stopping is always the safe state, so fail-safe is the conservative choice for every node'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
  - id: m2
    text: "'the safety controller must be at least as capable as the primary controller to take over from it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A delivery robot's learned navigation policy occasionally steers toward a staircase; the team wants to ship it anyway. Describe the architecture that would make that acceptable, what the verified part must be able to do on its own, and what event you would insist is reported every time it engages."
  - lens: what_if
    text: "If a drone's geofence were checked by the same planner process that plans its path, rather than below it, what new ways would the drone have of leaving the fence?"
  - lens: why_not
    text: "Why not build the whole controller to the standard of the safety controller, which removes the need for a switch at all?"
---

# Fail-safe against fail-operational: watchdogs, geofences and the simplex architecture

**In one breath.** Fail-safe means "when something breaks, stop": land, hold, go inert. Fail-operational means "keep doing the job, just worse", because stopping is itself dangerous. The simplex architecture is how you field clever software you cannot fully verify without betting the vehicle on it.

**Why it exists.** A fleet has both kinds of node and both kinds of moment. Stopping is fine when it is harmless. An aircraft, a vehicle in traffic or a robot holding a load cannot just stop. Each needs a different architecture. And the planner or perception stack that does the interesting work is too complex to prove correct, yet it is the thing you most want to run.

**How it works.** In simplex, a high-performance controller drives normally and is treated as a black box. Beside it sit a simple, verified safety controller and a decision module. They watch the physical state and take over when a command would push the vehicle out of the region the safety controller can still recover from. Sha's phrase for it is using simplicity to control complexity; run-time assurance is the general form. Two more mechanisms enforce limits whatever the planner wants. A watchdog ([[The watchdog timer]]) is kicked only by evidence the loop is alive, and it escalates to a fleet health monitor that reassigns a silent node's task. A geofence and behavioural limits are enforced below the planner. That is what makes it safe to accept goals from a human on the loop, as in [[Intent-based tasking: state the goal and the constraints, let the system plan and act]].

**Where it breaks.** The switch predicate inherits every error in the state estimate. One node's safe state can be unsafe for the fleet: a vehicle that stops in a chokepoint, a relay that lands and splits the network. A fallback does less by design. And the known gap is the return path: when do you hand control back to the clever controller? So the switch, the return and the reporting all need design, alongside [[Loss-of-link behaviours: how a node knows the link is gone and what it does next]] and the level of autonomy from [[Levels of autonomy: how much of the sense-decide-act loop runs on board]].

**Nearest thing you already know.** A feature flag with a kill switch and a canary: ship the clever path, keep the boring path one switch away. It stops at the switch. Simplex flips within one control period, on the vehicle, by a verified predicate, and the boring path must itself be able to fly.

## Notes

Marked `thin`: Sha's original simplex paper was reached through lecture slides and a later paper's abstract; the minimal-risk condition from SAE J3016 via a reference summary. Watchdog and geofence practice is general. Related: [[Perception at the edge: inference on an accelerator, with the model and its data on the device]] is a typical black-box primary.

## Sources

- [SAE J3016, OODA and the Simplex architecture](sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md)
