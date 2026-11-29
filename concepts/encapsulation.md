---
slug: encapsulation
name: "Encapsulation and decapsulation"
subjects: [osi-model]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Protocol data unit, service data unit and control information]]", "[[Peer entities and virtual peer communication]]"]
causes: []
neighbour: ["[[Peer entities and virtual peer communication]]", "[[Protocol data unit, service data unit and control information]]"]
same_principle: []
analogy:
  - target: "[[Nested envelopes]]"
    breaks_where: "an envelope is opened only by its addressee, but relay systems open and rewrite the lower-layer envelopes at every hop, and one unit may be split or merged on the way"
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why wrapping exists: each layer's peer needs its own control information and the layer below must be able to carry any upper-layer unit without knowing its format, so the only way to keep layers independent is for each layer to add its own information around an opaque payload rather than editing a shared header."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/rfc871.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'each stage wraps the message in its own envelope before handing it down'"
  - id: c2
    slot: mechanism
    text: "Walks both directions with the causes: going down, the unit from above becomes the layer's SDU, the layer adds its PCI (header and/or trailer) addressed to its peer and passes the PDU down until the physical layer emits bits; coming up, each layer removes and acts on only its own PCI and hands the rest upward, so the original data is consumed only at the top."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/wikipedia-osi-model.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the relay case: an intermediate system decapsulates only up to its relay layer, so a router strips the link header, reads and modifies the network header, and adds a fresh link header for the next hop, while the transport and application headers pass through byte-for-byte unread."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/rfc1812.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Gives what wrapping costs and where one-to-one breaks: every layer's control information eats into the maximum unit size below (a 1500-byte MTU less 20-byte IP and 20-byte TCP headers leaves 1460 bytes), a unit may be segmented or blocked on the way, so the mapping is not always one SDU to one PDU, and tunnelling makes a whole lower-layer unit the payload of another."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/wikipedia-osi-model.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it is the operational face of [[Layering and abstraction]], it uses the unit vocabulary of [[Protocol data unit, service data unit and control information]], and it is what makes [[Peer entities and virtual peer communication]] work, since a layer's peer finds its control information in the same place regardless of what any other layer did."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m1
    text: "a lower layer reads or rewrites an upper layer's header as part of normal forwarding"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m2
    text: "headers are added once at the top and stay unchanged end to end"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/rfc1812.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A capture of the same unit taken on both sides of a forwarding box shows some bytes changed and most unchanged. Explain which parts changed, which could not have, and what in the design guarantees that."
  - lens: what_if
    text: "If a box in the middle of the path began rewriting the transport-level control fields of units it forwards, what in the model would it have broken, and how would the two ends notice?"
  - lens: why_not
    text: "Why does each layer add its own wrapper around an opaque payload, instead of all layers sharing one combined header in which each fills in its own fields?"
---

# Encapsulation and decapsulation

**In one breath.** On the way down, every layer wraps the data in its own header; on the way up, every layer strips its own header and passes the rest along. That is how layers stay out of each other's business.

**Why it exists.** Each layer's peer on the other machine needs its own control information. The layer below must carry any upper-layer unit without knowing its format. If all layers edited one shared header, a change in one would break the others. So each layer adds its own information around a payload it treats as opaque, and the layer below treats that whole bundle as opaque in turn. It is the working face of [[Layering and abstraction]].

**How it works.** Going down, the unit from above becomes this layer's payload. The layer adds a header, sometimes a trailer, addressed to its peer, and passes the result down. That repeats until the physical layer sends bits. Coming up, each layer reads only its own header, acts on it, removes it and hands the rest up, so the original data is consumed only at the top. The names for these pieces are in [[Protocol data unit, service data unit and control information]]. A relay does half the trip. A router strips the link header, reads and changes the network header, adds a fresh link header for the next hop and sends it on. The transport and application headers pass through byte for byte, unread. This is what makes [[Peer entities and virtual peer communication]] work: each peer finds its information in the same place, whatever the other layers did.

**Where it breaks.** Wrapping costs space. Every header eats into the largest unit the layer below can carry: a 1500-byte Ethernet MTU, minus 20 bytes of IP header and 20 of TCP, leaves 1460 bytes of data. The mapping is not always one unit in, one unit out; a layer may split one unit into several or pack several into one. And tunnelling makes a whole lower-layer unit the payload of another.

**Nearest thing you already know.** Nested envelopes, each with its own address. The analogy breaks at relays: a real envelope is opened only by its addressee, but routers open and replace the outer envelope at every hop, and units can be split or merged on the way.

## Notes

The analogy target 'nested envelopes' is not a concept file; it is listed in the links inbox so the user can decide whether analogies should become nodes. RFC 1812's description of what a router does to a datagram (p. 6) is the clearest primary statement of the relay case.

## Sources

- [Wikipedia: OSI model](sources/osi-model/wikipedia-osi-model.md)
- [RFC 871](sources/osi-model/rfc871.md)
- [RFC 1812](sources/osi-model/rfc1812.md)
- [Wikipedia: Internet protocol suite](sources/osi-model/wikipedia-internet-protocol-suite.md)
- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
