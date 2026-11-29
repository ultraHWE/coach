---
slug: ddil-environment-and-the-edge-cloud-split
name: "DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge"
subjects: [autonomous-edge-systems]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: conflicting
is_a: []
part_of: []
requires: ["[[The link budget: path loss, EIRP and fade margin]]"]
causes: []
neighbour: ["[[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]", "[[Multi-hop mesh and MANET routing: proactive against reactive on links that change by the second]]", "[[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]]"]
same_principle: []
analogy:
  - target: "[[A mobile app designed offline-first, with a local database and a sync queue]]"
    breaks_where: "the phone's user waits for the sync and the data is the product; a vehicle must keep acting on its local copy of the world while the link is gone, and the data is only an input to decisions that cannot be deferred"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the condition and why it is the design assumption rather than an edge case: a fleet in the field sees communications that are denied (jammed, destroyed, blocked by terrain), degraded (high loss and latency), intermittent (links drop and return as nodes move, relays move or power runs low) and limited (bandwidth too small for everything, so traffic must be prioritised), and because these states are the normal condition of a contested or remote area rather than an outage, a design that works only when the cloud is reachable has not been designed for the environment at all."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/ddil-explainers.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'assume the network is bad or gone most of the time, and build so that the machine still does its job'"
  - id: c2
    slot: mechanism
    text: "Explains the physics behind the four words: a radio link closes only while the received power exceeds the receiver's sensitivity by its fade margin, and that margin is eaten by distance, terrain, weather and deliberate interference, so link quality is a continuous variable that crosses the usable threshold in both directions as the vehicle moves; denied, degraded and intermittent are the same margin at different values and rates of change, and limited is what remains of the capacity after the margin has been spent on a slower, more robust modulation."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/ddil-explainers.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains the split that follows: anything the node needs in order to act within its reaction time must be on the node (the state of the world it acts on, the planner, perception, safety limits, the keys it authenticates with, the time and position estimate), and anything that can wait for a link may be elsewhere (fleet-wide fusion, model training, long-term storage, analytics, operator tools), with the rule that the cloud enriches the edge when reachable but is never in the path of a decision that has a deadline, which is the opposite of the cloud-native default where the client is thin and the server holds the truth."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-mesh-public-statements.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Gives the costs of the split: putting state and decisions on every node means duplicated storage and compute, divergent views of the world that must be reconciled when links return, updates and keys that must be managed without a reliable channel, and prioritisation decisions (what to send first on a thin link) that have to be made by the node rather than by a central scheduler; so the edge is not a smaller cloud but a different design, and the honest answer to how much goes to the edge is 'whatever the mission cannot afford to wait for', which must be decided per data flow."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/ddil-explainers.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it: the usable link is a margin question, [[The link budget: path loss, EIRP and fade margin]]; the node learns that the link is gone only by a deadline passing, [[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]; the network that survives DDIL is [[Multi-hop mesh and MANET routing: proactive against reactive on links that change by the second]], and what cannot be sent now is held by [[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/ddil-explainers.md
    source_confidence: thin
  - id: m1
    text: "'DDIL is an outage condition to be handled by retries and a longer timeout around the normal cloud path'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/ddil-explainers.md
    source_confidence: thin
  - id: m2
    text: "'an edge node is just a cache in front of the cloud, so the cloud still holds the truth and the node serves what it last fetched'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/anduril-lattice-mesh-public-statements.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A team ports a cloud-hosted fleet dashboard to a ruggedised laptop in a vehicle and adds retries with exponential backoff. In the field the vehicles stop responding to retasking whenever the convoy enters a valley. Explain what the port got wrong about the environment and which functions would have had to move, not just be retried."
  - lens: what_if
    text: "If the available bandwidth to a group of drones dropped from several megabits to a few kilobits per second for an hour, which data flows would you keep, which would you defer, and who should make that choice?"
  - lens: why_not
    text: "Why not solve disconnection by carrying a satellite terminal on every vehicle, which turns the problem back into a connected one?"
---

# DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge

**In one breath.** DDIL is shorthand for "the radio will let you down": denied, degraded, intermittent, limited. It is the normal state of a fleet in a contested or remote area, and it decides what has to live on the node.

**Why it exists.** Cloud design assumes the network is there and an outage is an incident. Out in the field that is backwards. Links are denied by jamming, destruction or terrain. They are degraded by loss and latency. They come and go as vehicles and relays move. And they are limited, so traffic has to be prioritised. If a decision waits on the cloud, it waits on all four.

**How it works.** The four words describe one physical quantity, the link margin from [[The link budget: path loss, EIRP and fade margin]], at different values and different rates of change. Since this is the environment and not an outage, you flip the default. Anything the node needs within its reaction time lives on the node: world state, planner, perception, safety limits, keys, time and position. Anything that can wait may live elsewhere: fleet-wide fusion, training, long-term storage, analytics. The rear enriches the edge when it can reach it, but it is never in the path of a decision with a deadline. Relaying ([[Multi-hop mesh and MANET routing: proactive against reactive on links that change by the second]]) and holding data until the link returns ([[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]]) are how the edge copes.

**Where it breaks.** You pay three times. State and compute are duplicated on every node. Views diverge and have to be reconciled. And updates, keys and priorities all have to be decided without a reliable channel to decide them over. You also only learn the link is gone by silence, which is the point of [[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]].

**Nearest thing you already know.** An offline-first mobile app with a local database and a sync queue. It stops at waiting: the phone's user can wait for the sync, while a vehicle has to keep acting on its local copy while the link is gone.

## Notes

Source confidence is `conflicting` on terminology, not substance: the acronym is expanded differently across DoD and industry documents (denied/degraded/intermittent/limited; denied/degraded/intermittent/low-bandwidth; disconnected/disrupted/intermittent/limited in the JWCC statement of work; denied/degraded/intermittent/latent in a Marine Corps thesis). No official DoD dictionary entry was found; the explanatory text comes from a vendor explainer and press material. The edge/cloud split is reasoned from those sources and from vendor statements (Anduril) that are not independently verified.

## Sources

- [DDIL explainers and usage](sources/autonomous-edge-systems/ddil-explainers.md)
- [Anduril Lattice Mesh public statements](sources/autonomous-edge-systems/anduril-lattice-mesh-public-statements.md)
