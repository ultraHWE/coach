---
slug: protocol-data-unit
name: "Protocol data unit, service data unit and control information"
subjects: [osi-model]
kind: data_structure
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Service, protocol and interface]]"]
causes: []
neighbour: ["[[Encapsulation and decapsulation]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why three names are needed for one unit: a layer must distinguish what it says to its peer (control information) from what it carries for the layer above (user data), and the layer below must be able to carry the whole thing without reading it, so the same bytes are a PDU to the layer that built them and an SDU to the layer beneath."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a PDU is a header plus payload; the header is for the layer's twin, the payload is somebody else's business'"
  - id: c2
    slot: mechanism
    text: "Defines the pieces precisely: (N)-PCI is what peer (N)-entities exchange to coordinate, (N)-user-data is what they carry for the (N+1)-entities, the (N)-PDU is PCI plus (possibly) user data, and the (N)-SDU is a unit whose identity is preserved across the (N)-service and which the (N)-entities do not interpret; an (N)-PDU handed down becomes an (N-1)-SDU and the (N-1)-layer adds its own PCI."
    axes: {mechanism: 1, accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains why one SDU is not always one PDU: a service need not bound SDU size but a protocol may bound PDU size, so segmenting and reassembling, blocking and deblocking, concatenation and separation reconcile them; and the standard fixes no position of control information relative to user data, so trailers count as PCI too."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the consequence of the opacity rule: because a layer does not interpret the SDU, it cannot route or prioritise on upper-layer content without breaking the model, which is why routers and switches normally pass encapsulated traffic through unread and deep packet inspection is a deliberate violation rather than normal operation."
    axes: {transfer: 1}
    must_not: false
    source: sources/osi-model/wikipedia-internet-protocol-suite.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Ties the vocabulary to real stacks and the graph: bits, frame, packet or datagram, segment and message are the conventional names of the PDU at each layer (used loosely in practice), and [[Encapsulation and decapsulation]] is this PDU-to-SDU mapping applied down and up the whole stack."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/cnp3-reference-models.md
    source_confidence: solid
  - id: m1
    text: "a layer reads the payload it was handed to decide what to do with it"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m2
    text: "one SDU always becomes exactly one PDU"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 4000-byte unit is handed down to a layer whose protocol allows at most 1500 bytes per unit. Walk through what the layer does with it and what the receiving peer must do."
  - lens: what_if
    text: "If a layer started making forwarding decisions on the contents of the unit it was handed from above, what in the model's definition of that unit would it be violating, and what would stop working when the upper protocol changed?"
  - lens: why_not
    text: "Why does the model insist on two names for the same bytes at a layer boundary, rather than one name for 'the packet' throughout, which is what most engineers say?"
---

# Protocol data unit, service data unit and control information

**In one breath.** A PDU is a header plus a payload. The header is for the layer's twin on the other machine; the payload is somebody else's business. Hand that PDU down and the layer below calls it an SDU.

**Why it exists.** A layer has to keep apart two things: what it says to its peer, and what it carries for the layer above. The layer below must carry the whole bundle without reading it. So the same bytes need two names depending on who is looking: a PDU to the layer that built them, an SDU to the layer beneath.

**How it works.** The protocol control information, PCI for short, is what two peers exchange to coordinate: sequence numbers, addresses, flags. The user data is what they carry on behalf of the layer above. PCI plus user data is the layer's protocol data unit. Pass it down and it becomes the service data unit of the layer below: a unit whose identity is kept intact across the service and whose contents nobody at that layer interprets. That layer adds its own PCI, and now it has its own PDU. Everyday names for the PDU at each layer are bits, frame, packet or datagram, segment and message, though people use them loosely. Doing this all the way down and back up is [[Encapsulation and decapsulation]]. The split between what a layer offers and how it talks to its peer is [[Service, protocol and interface]].

**Where it breaks.** One SDU is not always one PDU. A service need not cap SDU size, but a protocol may cap PDU size. Hand a 4000-byte unit to a layer that allows 1500, and it segments it; the peer reassembles. A layer can also pack several units into one. The standard fixes no position for the control information, so a trailer counts as PCI too. And opacity has a consequence: a layer that reads the SDU to route or prioritise is breaking the model. Routers normally pass upper-layer content through unread; deep packet inspection is a deliberate violation, not normal operation.

**Nearest thing you already know.** A labelled box inside a shipping container: the courier reads its own label, never the contents, and to the airline the whole box is just one piece of cargo with the airline's label on the container. The analogy breaks on size: a box always travels whole, while a layer may cut one unit into several or pack several into one.

## Notes

RFC 1122 section 1.3.3 and the CNP3 chapter give the everyday names (segment, datagram, packet, frame) and note that the terms are used loosely.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [CNP3 open textbook: The reference models](sources/osi-model/cnp3-reference-models.md)
