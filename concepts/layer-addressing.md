---
slug: layer-addressing
name: "Addressing at each layer"
subjects: [osi-model]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Service access point]]", "[[Network layer]]", "[[Transport layer]]"]
causes: []
neighbour: ["[[Multiplexing and splitting between layers]]", "[[Service access point]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why each layer needs its own addresses: each layer serves a different kind of entity at a different scope (a neighbour on one link, a machine anywhere on the internetwork, a program on that machine), and no single identifier can be both unique across the whole internetwork and meaningful to the hardware of one link, so each layer names what it serves."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'MAC address for the neighbour on the link, IP address for the machine anywhere, port for the program on it'"
  - id: c2
    slot: mechanism
    text: "Explains the mapping as what stitches the layers together: each layer maps the address of the layer above onto its own (transport address to network address, network address to the next-hop data-link address), so the end-to-end identifier stays constant while the per-link identifier is recomputed at every hop."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains why several transport addresses map onto one network address: one transport entity serves several session entities, so the transport layer needs an identifier below the machine level, which is what port numbers are and why they live in the transport header rather than in the network header."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the scope limits: a data-link address means something only among systems on one link, so it cannot deliver across a path, while a network address identifies an end system across the whole internetwork independently of the link technology, which is what lets a machine change links without changing who it is."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/wikipedia-internet-protocol-suite.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects to the graph: addresses are [[Service access point]] addresses, names of attachment points rather than of the things attached, so they can be reattached; and the per-layer identifier is what [[Multiplexing and splitting between layers]] relies on to sort units back to the right upper entity."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m1
    text: "the destination MAC address stays the same all the way to the far host"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m2
    text: "a port number identifies a machine"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A unit leaves a host for a server three networks away. Say which identifiers it carries on the first link, which of them change at each forwarding box and which never do, and why."
  - lens: what_if
    text: "If the model had used a machine's hardware address as its network-wide address too, what would break the first time a path crossed from one link technology to another?"
  - lens: why_not
    text: "Why does the identifier for a program live in the fourth layer's header, rather than in the third layer's header next to the machine address, where it would be simpler to find?"
---

# Addressing at each layer

**In one breath.** MAC address for the neighbour on the link, IP address for the machine anywhere, port for the program on that machine. Each layer names what it serves, and the layers translate one into the next.

**Why it exists.** Each layer serves a different kind of thing at a different scope. Layer 2 serves a neighbour on one link. Layer 3 serves a machine anywhere on the internetwork. Layer 4 serves a program on that machine. No single identifier can be unique across the whole internetwork and also mean something to the hardware of one link. So each layer gets its own addresses.

**How it works.** Each layer maps the address from the layer above onto its own. Transport turns a transport address into the network address of the far machine. The network layer turns that into the data-link address of the next hop. At each router the next-hop address is worked out again, and the frame gets a new destination MAC. The IP address stays the same end to end. One transport entity serves many programs, so several transport addresses share one network address. That is what a port number is, and why it sits in the transport header, not next to the IP address. Addresses here are [[Service access point]] addresses: they name the attachment point, not the thing attached, so a program can be reattached. The per-layer identifier is also what [[Multiplexing and splitting between layers]] uses to sort arriving units to the right entity above.

**Where it breaks.** A data-link address only means something among systems on one link; it cannot carry a unit across a path. A network address identifies an end system across the whole internetwork, independent of the link technology, so a machine can change links without changing who it is. Two common mistakes follow. "The destination MAC stays the same all the way to the far host": it changes at every hop. "A port identifies a machine": it identifies an attachment point on one machine, which is meaningless without the IP address in front of it.

**Nearest thing you already know.** A street address and a flat number: the street address gets the letter to the building, the flat number to the right door. The analogy breaks at the link layer: there is no postal equivalent of rewriting the delivery van's next stop at every depot, yet that is exactly what happens to the MAC address.

## Notes

X.200 also distinguishes SAP-addresses from entity identifiers and titles (clause 5.4); only the black-box consequence is in the criteria.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
