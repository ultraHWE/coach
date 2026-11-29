---
slug: osi-reference-model
name: "OSI reference model"
subjects: [osi-model]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Layering and abstraction]]"]
causes: []
neighbour: ["[[Internet (TCP/IP) model]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why the model exists: in the late 1970s vendors' networks could not interwork because each had its own protocol suite, so ISO and CCITT needed a common basis for coordinating interconnection standards; the model gives that by agreeing what services and protocols sit at each boundary rather than how any system is built inside."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/wikipedia-osi-model.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a shared map of the jobs networking software has to do, so systems from different vendors can talk'"
  - id: c2
    slot: mechanism
    text: "Explains its structure and how it is meant to be used: seven ordered layers from physical (1) to application (7), where layers 1 to 6 give a step-by-step enhancement of communication services, each boundary is where a service standard is defined and protocol standards govern the inside of a layer, and for each layer the model states a purpose, the service offered upward and the functions inside."
    axes: {mechanism: 1, accuracy: 0.5, structure: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States what the model does not do: it is ISO/IEC 7498-1 (identical to ITU-T X.200; 1984, revised 1994), not a protocol and not a complete service definition; its lists are architectural possibilities, and a derived service or protocol may use some or all of them but nothing outside them."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Distinguishes the model from the OSI protocol suite built for it: the suite (X.25, CLNP, TP0-TP4, X.400) was judged too complex and too optional to interoperate and largely died, while the model survived as the vocabulary of teaching and documentation, so citing the model says nothing about which protocols run."
    axes: {accuracy: 0.5, transfer: 1}
    must_not: false
    source: sources/osi-model/wikipedia-osi-model.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it is [[Layering and abstraction]] made concrete in seven cuts chosen by stated [[Principles for choosing the seven layers]], and it is the reference against which the [[Internet (TCP/IP) model]] is compared, not the thing the Internet was built from."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m1
    text: "TCP/IP was designed to comply with the OSI model"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/wikipedia-internet-protocol-suite.md
    source_confidence: solid
  - id: m2
    text: "the OSI model is itself a set of protocols that run on the wire"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/wikipedia-osi-model.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two vendors building stacks that must interoperate point at the model to settle a dispute. Say what the model actually settles between them and what it leaves to each vendor."
  - lens: what_if
    text: "If the 1980s had produced no shared reference model at all, what would two vendors whose products must interoperate have had to agree on instead, and why would that have been harder?"
  - lens: why_not
    text: "Why does the model define standards at the boundaries between layers rather than standardising each layer's internals, which would have made implementations more alike?"
---

# OSI reference model

**In one breath.** The OSI model is the seven-layer map everybody uses to say *where* in the networking stack something happens. Nobody runs OSI as a protocol; you use it as vocabulary: "that is a layer 2 problem", "the firewall works at layer 4".

**Why it exists.** Connecting two computers means solving a pile of unrelated problems at once: putting bits on a wire, getting a frame to the next box, finding a route across many networks, delivering a stream in order, and making the bytes mean something to an application. If one program did all of that, you could never replace any part of it. The model splits the pile into seven layers with one job each, stacked so that every layer talks only to the one above and the one below. That is why you can swap Wi-Fi for Ethernet and your browser does not notice; it is [[Layering and abstraction]] applied to networking.

**How it works.** Each layer offers a service to the layer above and uses the service of the layer below. On the way down, every layer wraps the data in its own header; on the way up, every layer peels its own header off and hands the rest upward. The boundary between layers is the contract (what you can ask for); the inside of a layer is the protocol (how it gets done with its peer on the other machine). The seven, from the bottom: physical moves bits over a medium, data link gets a frame to the next hop, network routes packets across networks, transport delivers end to end, and session, presentation and application sit above that and shape the conversation for the program.

**Where it breaks.** Real stacks do not follow it exactly. The internet's own model, the [[Internet (TCP/IP) model]], has four or five layers; session and presentation are mostly folded into applications; and plenty of real things straddle layers (TLS sits between transport and application, a VPN tunnels one layer inside another, NAT rewrites addresses in the middle of the path). So the model is a map for talking about a stack, not a blueprint for building one, and arguing about which exact layer something "really" belongs to is usually a sign the question is wrong.

**Nearest thing you already know.** It is like the postal system: you write a letter (application), put it in an addressed envelope (network), and hand it to a carrier who only cares about the next depot (data link). The analogy stops at the top: the post office never reads your letter, but the upper layers do transform the content (encrypt it, encode it) on the way through.

## Notes

The model and the OSI protocol suite built to it (X.25, CLNP, TP0 to TP4, X.400) are different things; the suite is history, the model is still how networking people talk.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md), the joint ITU-T and ISO/IEC edition
- [Wikipedia: OSI model](sources/osi-model/wikipedia-osi-model.md)
- [Wikipedia: Internet protocol suite](sources/osi-model/wikipedia-internet-protocol-suite.md)
