---
slug: multi-hop-mesh-and-manet-routing
name: "Multi-hop mesh and MANET routing: proactive against reactive on links that change by the second"
subjects: [autonomous-edge-systems]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Routing and relaying]]", "[[The link budget: path loss, EIRP and fade margin]]"]
causes: []
neighbour: ["[[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]]", "[[Discovery without a registry: multicast, gossip, static peers and the discovery storm]]", "[[Delay-tolerant networking: why TCP fails on tactical links and what the bundle protocol does instead]]"]
same_principle: []
analogy:
  - target: "[[BGP or OSPF in a data-centre fabric: routers exchange reachability and converge on paths]]"
    breaks_where: "a fabric's links are up or down and change rarely, so convergence in seconds is fine; a mesh radio's links are a continuous quality that changes with every metre moved and every vehicle that passes, and every node is both a router and a mover, so the protocol must weigh links by measured loss and reconverge in well under a second without a reliable control channel"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: a radio reaches a limited distance, so a fleet spread over terrain cannot have every node hear every other, and with no infrastructure the nodes themselves must relay for one another, choosing at each hop a next node that is both reachable and closer to the destination; because every node moves, link quality rises and falls continuously and the set of neighbours changes by the second, so a route is a perishable estimate rather than a fact, and the routing protocol's job is to keep that estimate good enough while spending as little of the thin shared channel as possible on its own control traffic."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/manet-routing-olsr-babel-batman.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the vehicles pass messages along for each other, and keep re-deciding who passes to whom as they move'"
  - id: c2
    slot: mechanism
    text: "Explains proactive routing with OLSR as the instance: every node periodically sends HELLO messages to its neighbours to sense links (a link counts only once it is verified in both directions, since radio links are often asymmetric) and floods topology messages so that every node holds a map and can compute a route to anyone before it needs one; the flood is made affordable by each node choosing a few neighbours as multipoint relays, the only ones that retransmit, so 'the smaller a MPR set, the less control traffic overhead results'; the cost is constant control traffic whether or not anyone is talking, which is right when 'the traffic is random and sporadic between a larger set of nodes', as a fleet publishing state to everyone is."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/manet-routing-olsr-babel-batman.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the distance-vector and reactive alternatives and what they trade: reactive protocols (AODV and its kin) discover a route only when a packet needs one, so they spend nothing while idle but add a discovery delay and a flood at the first packet, which suits occasional point-to-point traffic and not a bus that talks continuously; Babel is a distance-vector protocol that avoids the loops and counting-to-infinity of naive Bellman-Ford with sequenced routes and a feasibility condition, estimates link quality from measured loss, and 'quickly reconverges' after a mobility event while converging slowly to an optimum; B.A.T.M.A.N. keeps no map at all, each node counting the originator messages it hears per neighbour and choosing only the best first hop, so that 'no single node has all the data', which tolerates lossy links at the price of slower convergence."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/manet-routing-olsr-babel-batman.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains what the mesh radio as a black box provides and where it stops: the tactical radios (Persistent Systems, Doodle Labs and others, by their own public descriptions) run the routing inside the radio, measure each link continuously, reroute in a fraction of a second and present an Ethernet-like interface, so the application sees a network whose capacity and latency change silently with every hop added; every relay hop roughly halves the usable throughput on a shared channel and adds its own latency and loss, multicast is forwarded only if the radio supports it, and the radio cannot route around a partition that has no path, so the application must still handle disconnection and must treat bandwidth as a variable it measures, not a figure from a datasheet."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/mesh-radio-vendor-notes.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it: it is [[Routing and relaying]] with every end system also a relay and the links set by [[The link budget: path loss, EIRP and fade margin]] of a moving node; it is the network that makes [[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]] survivable rather than fatal; whether it carries multicast decides what [[Discovery without a registry: multicast, gossip, static peers and the discovery storm]] can use, and when no path exists at all the next layer is [[Delay-tolerant networking: why TCP fails on tactical links and what the bundle protocol does instead]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/manet-routing-olsr-babel-batman.md
    source_confidence: solid
  - id: m1
    text: "'a mesh network's throughput is the radio's data rate, however many hops a packet takes'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/mesh-radio-vendor-notes.md
    source_confidence: thin
  - id: m2
    text: "'a radio link that works in one direction can be used as a route in both'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/manet-routing-olsr-babel-batman.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A convoy of eight vehicles with mesh radios gets perfect video from the lead vehicle when bunched up, but when it stretches into a line the rear vehicle's video stutters and its position updates arrive late even though every vehicle can still reach its neighbours. Explain what happened to the path and the capacity, and what the application could change."
  - lens: what_if
    text: "If a fleet's radios switched from a proactive routing protocol to a reactive one, what would change for a bus that publishes state continuously to everyone, and for an occasional large file transfer?"
  - lens: why_not
    text: "Why not have every node flood every packet to all neighbours, which needs no routing protocol and always finds a path if one exists?"
---

# Multi-hop mesh and MANET routing: proactive against reactive on links that change by the second

**In one breath.** A spread-out fleet has to relay its own traffic, radio to radio, while every relay is moving. A route is a perishable estimate, and the routing protocol's job is to keep re-estimating it.

**Why it exists.** A radio only reaches so far ([[The link budget: path loss, EIRP and fade margin]]), so nodes beyond range need others to pass traffic along, the job of [[Routing and relaying]]. Because every node moves, link quality and the set of neighbours change by the second. A route that was good a moment ago may be gone now.

**How it works.** There are two families. Proactive protocols keep a map. OLSR senses links with periodic HELLO messages and only counts a link once it is verified in both directions. It floods topology through a few chosen relays to keep overhead down, and has a route ready before anyone asks. That suits a bus that talks to everyone all the time. Reactive protocols find a route when the first packet needs one: cheap while idle, slow to start. Babel is distance-vector made loop-free with sequenced routes and a feasibility condition. It weighs links by measured loss and reconverges quickly after a move. B.A.T.M.A.N. keeps no map at all; each node picks only the best first hop from the originator messages it hears.

**Where it breaks.** Tactical radios usually run the routing inside the radio and show you an Ethernet-like port. So your application sees capacity and latency change silently. Each relay hop roughly halves throughput on a shared channel. Multicast is forwarded only if the radio supports it, which matters for [[Discovery without a registry: multicast, gossip, static peers and the discovery storm]]. And no radio routes around a partition when there is no path; that is where [[Delay-tolerant networking: why TCP fails on tactical links and what the bundle protocol does instead]] takes over.

**Nearest thing you already know.** BGP or OSPF in a data-centre fabric: routers exchange reachability and converge on paths. The analogy stops at the links. Fabric links are up or down and rarely change; mesh links are a continuous quality on moving nodes, so routes are weighed by measured loss and reconverged in under a second without a reliable control channel.

## Notes

Protocols from RFCs (solid): OLSR is RFC 3626, Babel RFC 8966. Radio behaviour from vendor pages (thin), used only for the black-box claims they agree on. OLSR's chosen relays are called multipoint relays. Mesh behaviour shapes [[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]].

## Sources

- [RFC 3626 OLSR, RFC 8966 Babel, B.A.T.M.A.N.](sources/autonomous-edge-systems/manet-routing-olsr-babel-batman.md)
- [Mesh radio vendor notes](sources/autonomous-edge-systems/mesh-radio-vendor-notes.md)
