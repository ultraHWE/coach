---
slug: peer-entities
name: "Peer entities and virtual peer communication"
subjects: [osi-model]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Layering and abstraction]]", "[[Service, protocol and interface]]"]
causes: []
neighbour: ["[[Encapsulation and decapsulation]]", "[[Service, protocol and interface]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains the problem: each layer's protocol has to be specified as a conversation between two parties with the same job on different systems, yet only the lowest layer has any physical path to the other side, so the model needs a way for every layer to talk to its twin without any direct channel."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'each layer thinks it is talking to its twin, but the message really goes down one stack and up the other'"
  - id: c2
    slot: mechanism
    text: "Explains how virtual peer communication works: peer entities cooperate by an (N)-protocol, but in every layer except the lowest they exchange nothing directly; each hands its unit to the layer below and receives its peer's unit from the layer below, down to the medium and back up, and the lower layer carries the peers' control information as uninterpreted data, which is what makes the conversation look direct."
    axes: {mechanism: 1, accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the invisibility of relays: when a chain of (N+1)-entities relays the data, neither the (N)-layer below nor the (N+2)-layer above knows it, because each layer sees only its own peer conversation; this is why a router is invisible to the transport conversation it carries."
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Gives the limit of the picture: a protocol describes an entity type, but actual communication occurs only between entity invocations (running instances), and not all peers can communicate (unconnected systems, different protocol subsets), so 'the layer 4 on both sides' is shorthand for two running instances that happen to share a protocol."
    axes: {accuracy: 0.5, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: it is [[Layering and abstraction]] seen horizontally, it is what [[Service, protocol and interface]] means by 'protocol is horizontal, service is vertical', and [[Encapsulation and decapsulation]] is the mechanism that delivers each peer's control information to the right place."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m1
    text: "each layer sends its data directly to the same layer on the other machine over the wire"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m2
    text: "an intermediate relay must understand the upper-layer protocols it forwards"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A capture on the wire shows a transport-level conversation between two hosts, yet the transport software on each host never touched the cable. Explain what is happening and why the picture is still accurate."
  - lens: what_if
    text: "If a box in the middle of the path started acting on the control fields of a layer above the one it relays, which guarantees of the model would it break, and for whom?"
  - lens: why_not
    text: "Why does the model describe each layer's protocol as a conversation between twins on two machines, rather than as a sequence of calls down one machine's stack, which is what actually executes?"
---

# Peer entities and virtual peer communication

**In one breath.** Each layer thinks it is talking to its twin on the other machine, but the message really goes down one stack, across the wire and up the other. TCP on your laptop "talks to" TCP on the server without ever touching the cable.

**Why it exists.** Every layer's protocol is written as a conversation between two parties doing the same job on different systems. But only the bottom layer has a physical path to the other side. The model needs a way for every layer to talk to its twin with no direct channel, and without caring how the layers below do their part.

**How it works.** Peer entities are entities in the same layer on different systems, and they cooperate by following the same protocol. In every layer except the lowest, they exchange nothing directly. Each one hands its unit to the layer below, and receives its peer's unit from the layer below. The data goes down to the medium and back up the other side. The lower layer carries the peers' control information as plain, uninterpreted data, which is what makes the conversation look direct. Relays stay invisible the same way. When a chain of relays in one layer forwards the data, neither the layer below nor the layer above knows. That is why a router does not appear in the transport conversation it carries, and why a relay never needs to understand the upper-layer protocols it forwards. This is [[Layering and abstraction]] seen sideways: in [[Service, protocol and interface]] terms, the protocol runs horizontally between peers and the service runs vertically between layers.

**Where it breaks.** "Layer 4 on both sides" is shorthand. A protocol describes a type of entity, but real communication happens only between running instances. And not every pair of peers can talk: they may sit on systems with no connection, or support different subsets of the protocol. So two peers are really two running instances that happen to share a protocol and a path.

**Nearest thing you already know.** Two executives exchanging letters through their assistants: each writes to the other, never handles the post, and the assistants never read the content. The analogy breaks on the envelopes: assistants pass the letter as is, while each layer adds its own wrapping on the way down and strips it on the way up, through [[Encapsulation and decapsulation]].

## Notes

RFC 871's description of layering ('control information... should be treated strictly as data by a protocol below it') is the ARPANET-side statement of the same mechanism and is cited for c3.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [RFC 871](sources/osi-model/rfc871.md)
