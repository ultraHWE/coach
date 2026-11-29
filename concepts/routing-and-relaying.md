---
slug: routing-and-relaying
name: "Routing and relaying"
subjects: [osi-model]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[Network layer]]"]
requires: ["[[Network layer]]"]
causes: ["[[End systems and relay systems]]"]
neighbour: ["[[End systems and relay systems]]", "[[Network layer]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why the function exists: when the medium does not link every system directly, some entity must forward data received from one peer towards another and some function must choose which way, so relaying and routing are what turn a set of separate subnetworks into one reachable whole."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'routing picks the path; relaying is the act of passing the packet along it'"
  - id: c2
    slot: mechanism
    text: "Explains what a router actually does to a unit and why: it removes the link header the unit arrived with (that header was only for the last hop), examines and modifies the network header (the end-to-end part it owns), and adds a new link header for the next hop; it is the examination of the network header that makes it a router rather than another kind of switch."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/rfc1812.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains invisibility and its consequence: relaying by intermediate (N)-entities is known neither to the layers above nor below, so the transport conversation never sees the routers; in the Internet design routers keep no connection state and forward each datagram independently, which is why a router failure costs the endpoints nothing they cannot recover."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains that it is a generic function with a home: X.200 lists it first among network-layer functions, performed by intermediate systems interconnecting subnetworks, but also allows it in the data link layer (bridging between local networks) and in application entities (application relays), so 'routing is layer 3' is the common case, not a rule."
    axes: {accuracy: 0.5, transfer: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: it is the function that defines [[End systems and relay systems]], it lives in the [[Network layer]] because only that layer is present in relays and sees the whole path, and the Internet keeps its complexity in routers rather than hosts so host software is insulated from changes in routing."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: m1
    text: "a router keeps track of the transport connections passing through it"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m2
    text: "routing happens only at layer 3 and nowhere else in the model"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A unit arrives at a forwarding box on one interface and leaves on another. Step through what the box reads, what it changes, what it leaves alone, and why."
  - lens: what_if
    text: "If forwarding boxes kept per-conversation state, what property of the Internet design would be lost, and who does the design say should hold that state instead?"
  - lens: why_not
    text: "Why is the path chosen hop by hop inside the network, rather than by the sending host, which knows where it wants to go and could pick the whole route itself?"
---

# Routing and relaying

**In one breath.** Routing picks the path; relaying is the act of passing the packet along it. Together they turn a pile of separate networks into one reachable whole.

**Why it exists.** Wires do not join every system to every other. So some entity has to take data from one peer and forward it to another, and some function has to decide which way. Without that, each subnetwork is an island.

**How it works.** Relaying is an entity forwarding data it received from one peer on to the next. Routing is the decision about where to send it, often looked up in a routing table. Here is what a router does to each unit. It strips the link header the unit arrived with, because that header was only for the last hop. It reads and updates the network header, the end-to-end part it owns. Then it wraps the unit in a new link header for the next hop and sends it on. Reading the network header is what makes it a router rather than some other kind of switch. Nobody else notices. Neither the layers above nor the layers below know relaying happened, so the transport conversation never sees the routers. In the Internet, routers keep no connection state and forward each datagram on its own, so a router failure costs the endpoints nothing they cannot recover.

**Where it breaks.** "Routing is layer 3" is the common case, not a rule. The standard lists routing and relaying first among the [[Network layer]]'s functions, done by intermediate systems joining subnetworks. It lives there because only that layer is present in the relays and sees the whole path. But the model also allows it in the data link layer, as bridging between local networks, and in applications, as application relays. The other common mistake is thinking a router tracks the transport connections passing through it. It does not. The Internet keeps routing complexity in the routers so host software is shielded from changes in routing. This function is what defines [[End systems and relay systems]].

**Nearest thing you already know.** A postal sorting office: it reads the address, picks the next van and puts the letter in a new mailbag. The analogy breaks on memory: a sorting office logs tracked parcels, while an Internet router keeps no record of the conversations it forwards.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [RFC 1812](sources/osi-model/rfc1812.md)
- [RFC 1122](sources/osi-model/rfc1122.md)
