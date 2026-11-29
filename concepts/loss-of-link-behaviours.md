---
slug: loss-of-link-behaviours
name: "Loss-of-link behaviours: how a node knows the link is gone and what it does next"
subjects: [autonomous-edge-systems]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]]", "[[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]"]
causes: []
neighbour: ["[[The watchdog timer]]", "[[Fail-safe against fail-operational: watchdogs, geofences and the simplex architecture]]", "[[Split brain across a partitioned fleet]]"]
same_principle: []
analogy:
  - target: "[[A circuit breaker in a service mesh: after enough failed calls it opens, serves a fallback, and half-opens to probe]]"
    breaks_where: "a circuit breaker protects the caller from a slow dependency and its fallback is a cached response; a vehicle's fallback is a physical action (hold, return, continue, land) chosen by mission state and remaining budget, and the probe for recovery must not itself consume the margin the fallback depends on"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: a lost link produces no event at the node, only silence, so the node cannot know whether the operator is gone, the relay is gone or its own radio has failed, and the only observable is that expected traffic (a heartbeat, a command, an acknowledgement, a liveliness assertion) has not arrived by a deadline; the design therefore has to choose the deadline and the evidence, and then decide what the node does once the deadline passes, because doing nothing is itself a behaviour and usually the worst one."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/oasis-mqtt-5-and-mqtt-sn.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'if the robot has not heard from home for long enough, it has to assume it is on its own and follow a plan it was given for that'"
  - id: c2
    slot: mechanism
    text: "Explains the detectors the messaging layer provides and what each proves: MQTT keep-alive makes the broker close the connection when it hears nothing for one and a half keep-alive periods and then publish the client's Will message on its behalf, so other nodes learn of the loss from the broker rather than from the lost node; DDS liveliness has each writer renew a lease (automatically, per participant, or per topic by the application) and readers consider the writer dead when the lease expires; a deadline QoS flags a topic whose data has not arrived within the expected period; each is a timeout, each proves only what the kick proves (a middleware heartbeat does not prove the application is sane), and the lease length trades detection delay against false alarms on a jittery radio."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the behaviour menu and what selects from it: return to a known point (uses energy and assumes the way back is safe), hold position or loiter (uses energy, keeps options open, waits for the link), continue the mission (right when intent was clear and constraints are enforced on board), land or stop or fail safe (right when the budget is low or the situation is unknown); the choice is a function of remaining energy, mission state, whether valid intent with an unexpired end condition is held, and whether the node's own world state is still trusted, and it is decided in advance as data carried with the task rather than improvised."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Explains the two failure directions and why reconnection is its own problem: too short a deadline makes nodes abandon missions on every fade and, worse, makes different nodes disagree about whether a partition exists (Brewer's point that latency is the trigger of partition mode), while too long a deadline leaves a node acting on intent that the operator revoked minutes ago; and on reconnection the node must resynchronise (resend unacknowledged messages under a persistent session, replay what it recorded, accept new intent) without a burst that floods the thin link that just came back."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: the detector is the general principle [[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]] applied to a link, and its on-chip form is [[The watchdog timer]]; the environment that makes it routine is [[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]]; the fail-safe branch belongs to [[Fail-safe against fail-operational: watchdogs, geofences and the simplex architecture]], and the case where both sides keep acting on their own view is [[Split brain across a partitioned fleet]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/oasis-mqtt-5-and-mqtt-sn.md
    source_confidence: solid
  - id: m1
    text: "'a node can tell a lost link from a dead operator, so it can wait for the operator and only act if the operator is dead'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/oasis-mqtt-5-and-mqtt-sn.md
    source_confidence: solid
  - id: m2
    text: "'the middleware heartbeat still arriving proves the remote application is working'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two drones from the same batch lose the operator link at the same moment behind a ridge. One returns to base, the other continues its search pattern and reports when the link returns. Give two hypotheses for why their behaviour differed and the cheapest log line that would tell them apart."
  - lens: what_if
    text: "If a fleet's link-loss deadline were cut from thirty seconds to three, what would change on a day of heavy radio fading, both for individual vehicles and for the picture the operator sees?"
  - lens: why_not
    text: "Why not make every node stop and wait in place when it loses the link, which never does anything the operator did not sanction?"
---

# Loss-of-link behaviours: how a node knows the link is gone and what it does next

**In one breath.** A lost link makes no sound. A node only notices that something it expected has not arrived by a deadline, and then it has to pick, in advance, what to do: return, hold, continue or fail safe.

**Why it exists.** In [[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]] the link will drop, and the vehicle keeps moving while it does. Doing nothing is also a choice, and usually not a good one. So both the detection and the response have to be designed, not left to whatever the code does.

**How it works.** Detection is always a timeout ([[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]). An MQTT broker closes a client that has been silent for one and a half keep-alive periods and publishes its Will message to the others. A DDS reader declares a writer dead when its liveliness lease runs out. A deadline policy flags data that stopped arriving. Each only proves what its kick proves. Once the deadline passes, the node acts. The menu is return, hold, continue or fail safe. The choice depends on remaining energy, mission state, whether it still holds unexpired intent, and whether it still trusts its local world state. That choice is written down in advance, with the task.

**Where it breaks.** Set the deadline too short and the node abandons missions on every fade, and nodes disagree about whether a partition exists, the seed of [[Split brain across a partitioned fleet]]. Set it too long and a node keeps acting on intent that has been revoked. Reconnection is its own step: resend what was unacknowledged, replay what was recorded, accept new intent, and do it without flooding the link that just came back. The fallback itself belongs to [[Fail-safe against fail-operational: watchdogs, geofences and the simplex architecture]], and the on-chip version of the same idea is [[The watchdog timer]].

**Nearest thing you already know.** A circuit breaker: after enough failed calls it opens, serves a fallback, and half-opens to probe. The analogy stops at the fallback. The breaker serves a cached response; a vehicle's fallback is a physical action chosen by mission state and budget, and the probe must not burn the margin the fallback depends on.

## Notes

The detection mechanisms are from primary specifications (MQTT 5, DDS QoS). The behaviour menu is standard practice described in autonomy references at a general level, not in one primary source.

## Sources

- [OASIS MQTT 5: keep alive, Will, sessions](sources/autonomous-edge-systems/oasis-mqtt-5-and-mqtt-sn.md)
- [Fast DDS: liveliness and deadline QoS](sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md)
- [CRDTs, HLC and CAP: partition as a time bound](sources/autonomous-edge-systems/crdt-hlc-and-cap.md)
- [SAE J3016: fallback and minimal-risk condition](sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md)
