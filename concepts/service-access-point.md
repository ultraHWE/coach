---
slug: service-access-point
name: "Service access point"
subjects: [osi-model]
kind: interface
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Service, protocol and interface]]"]
causes: []
neighbour: ["[[Addressing at each layer]]", "[[Multiplexing and splitting between layers]]", "[[Service, protocol and interface]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why there must be a named point between adjacent layers: an entity in layer N may serve several entities in layer N+1 and an upper entity may use several lower ones, so the model needs a point that identifies which pair is interacting and that the upper entity can name when it asks for communication; that point is the SAP, local to one system."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may call it 'the door between two neighbouring layers inside one machine'"
  - id: c2
    slot: mechanism
    text: "Explains how it works: an (N)-SAP is where an (N)-entity provides its service to one (N+1)-entity; it is located by its SAP-address, which the upper entity uses to request an instance of communication, and it serves one entity on each side at a time, though an entity may be attached to several SAPs and several connections may run through one."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the limit that trips people: both entities attached to a SAP are in the same system, so a SAP never spans the network; and a SAP-address names the attachment point, not the entity, which can be detached and another attached, so an address does not permanently identify a program."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to real stacks and the graph: the LLC DSAP/SSAP fields and transport port numbers are concrete SAP-addresses, which is what lets several upper protocols share one lower layer ([[Multiplexing and splitting between layers]]) and what [[Addressing at each layer]] names; it is the point at which the service side of [[Service, protocol and interface]] is delivered."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/wikipedia-ieee-802-2.md
    source_confidence: solid
  - id: m1
    text: "a service access point connects an entity to its peer on another machine"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two upper-layer protocols on one host both hand data to the same lower layer. Walk through how the receiving host knows which of the two to deliver each arriving unit to."
  - lens: what_if
    text: "If a lower layer offered exactly one attachment point per machine, what could no longer be done, and which of the model's rules forbids that design?"
  - lens: why_not
    text: "Why does the model name the point where a service is delivered rather than naming the entity that receives it, which would seem the more natural thing to address?"
---

# Service access point

**In one breath.** A service access point is the door between two neighbouring layers inside one machine. A port number is the one you already know.

**Why it exists.** One entity in a layer may serve several entities in the layer above, and an upper entity may use several below it. So the model needs a named point that says which pair is talking, and that the upper entity can name when it asks for communication. That point is the SAP, and it is local to one system.

**How it works.** A SAP in layer N is where an entity in that layer gives its service to one entity in the layer above. It is found by its SAP-address, which the upper entity uses to ask for an instance of communication. Each SAP serves one entity on each side at a time. An entity may be attached to several SAPs, and several connections may run through one SAP. Concrete SAP-addresses are everywhere: the LLC destination and source SAP fields, and transport port numbers. They are what lets several upper protocols share one lower layer, through [[Multiplexing and splitting between layers]], and they are what [[Addressing at each layer]] is naming. The SAP is also where the service half of [[Service, protocol and interface]] is actually handed over.

**Where it breaks.** Two things trip people up. First, both entities attached to a SAP are in the same machine. A SAP never spans the network; it does not connect an entity to its peer on another machine. Second, a SAP-address names the attachment point, not the entity. The entity can be detached and another attached in its place, so an address does not permanently identify a program. Port 443 tells you where to knock, not who answers.

**Nearest thing you already know.** It is like a numbered counter at a government office: you go to counter 7, and whoever is staffing it serves you. The analogy breaks on scope: you walk to the counter yourself, whereas a remote peer never touches your SAP. Its data arrives through the layers below and is delivered to the SAP by your own stack.

## Notes

X.200 5.5 is the full list of SAP properties. The Wikipedia IEEE 802.2 page shows the SAP idea in a concrete header.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [Wikipedia: IEEE 802.2](sources/osi-model/wikipedia-ieee-802-2.md)
