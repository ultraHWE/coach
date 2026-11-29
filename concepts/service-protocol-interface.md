---
slug: service-protocol-interface
name: "Service, protocol and interface"
subjects: [osi-model]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Layering and abstraction]]"]
causes: []
neighbour: ["[[Service access point]]", "[[Peer entities and virtual peer communication]]", "[[Layering and abstraction]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why three words are needed: a layer has two different relationships, a vertical one with the layer above inside one machine and a horizontal one with its peer across the network, and conflating them makes it impossible to say what can change without breaking what; the service is the vertical promise, the protocol the horizontal agreement, the interface the local means of reaching the service."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the service is what a layer promises the layer above; the protocol is how it keeps that promise with its twin on the other machine'"
  - id: c2
    slot: mechanism
    text: "Defines each precisely: an (N)-service is the capability of layer N and the layers beneath it, offered to (N+1)-entities at the boundary; an (N)-protocol is the set of rules and formats (syntax and semantics) governing communication between peer (N)-entities; an interface is how an upper entity reaches the service within one system."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the consequence of the separation: because the service is defined by what can be asked for and what comes back, not by how, the same service can be delivered by different protocols, and a protocol can be replaced without the layer above noticing as long as the service holds."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "States what the model deliberately leaves out: programming interfaces inside a system are not standardised, and adherence to any internal interface standard is no condition of openness, because openness is about what crosses the network (protocols) and what is promised at boundaries (service definitions), not about code."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: service definitions are written at the boundaries and protocol specifications govern the inside of each layer of the [[OSI reference model]], the service is delivered at a [[Service access point]], and the protocol runs between [[Peer entities and virtual peer communication]]; interworking needs both a matching service and a matching protocol."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m1
    text: "a layer's protocol is what the layer above calls"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m2
    text: "conformance to OSI requires a standard programming interface between layers"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two vendors implement the same transport-level promise to their upper layers, yet their stacks cannot talk to each other. Explain which of the three notions in this concept they matched and which they missed."
  - lens: what_if
    text: "If two stacks agreed on the rules and formats exchanged across the network but promised different things to the layers above them, what would work and what would not, and why?"
  - lens: why_not
    text: "Why does the model leave the programming interface between two layers unstandardised, when standardising it would make implementations more portable?"
---

# Service, protocol and interface

**In one breath.** The service is what a layer promises the layer above; the protocol is how it keeps that promise with its twin on the other machine; the interface is how you reach the service locally. Mix them up and you cannot say what can change without breaking what.

**Why it exists.** A layer has two different relationships. One is vertical, with the layer above, inside one machine. The other is horizontal, with its peer, across the network. They change for different reasons and break different things. So the model gives each its own word, plus a third for the local plumbing.

**How it works.** A service in layer N is what that layer and everything beneath it can do, offered to the layer above at the boundary between them. It is defined by what you can ask for and what comes back, not by how it is done. A protocol is the set of rules and formats, both syntax and meaning, that two peers in the same layer follow to produce that service. An interface is how an upper entity reaches the service within one system. Because the service says nothing about how, the same service can be delivered by different protocols. Swap the protocol, keep the service, and the layer above never notices. Across the [[OSI reference model]], service definitions are written at the boundaries and protocol specifications govern the inside of each layer. The service is handed over at a [[Service access point]]; the protocol runs between [[Peer entities and virtual peer communication]].

**Where it breaks.** Matching services is not enough to interwork. Two vendors can offer identical transport promises to their upper layers and still fail to talk, because their protocols differ; you need both to match. The interface is the part people over-weight. The model deliberately does not standardise programming interfaces inside a system, and following one is no condition of openness. Openness is about what crosses the network and what is promised at boundaries, not about code. A common slip is "the protocol is what the layer above calls". It is not; the layer above calls the service, through an interface.

**Nearest thing you already know.** An API contract, the wire format between two instances of a distributed service, and the client library you link against. The analogy breaks at the interface: in your stack the client library is often the real standard everyone depends on, while OSI says the local interface is nobody's business but the implementer's.

## Notes

The Microsoft Learn page's one-paragraph summary of the model ('each layer offers specific services to higher layers while shielding these layers from the details') is a good newcomer phrasing of the service side.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
