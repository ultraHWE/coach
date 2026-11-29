---
slug: tcp-ip-model
name: "Internet (TCP/IP) model"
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
neighbour: ["[[OSI reference model]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains what it is and why it is loose: RFC 1122 and RFC 1123 (host requirements) set out four named layers (application, transport, internet, link) as a frame for stating requirements, not as a theory of layering; the Internet's goals were written down only after TCP/IP was deployed, so the model describes a working system rather than prescribing one."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'four named floors instead of seven numbered ones'"
  - id: c2
    slot: mechanism
    text: "Explains how its layers are derived: by operating scope rather than by narrowly separated function, namely the application's scope, the host-to-host path, the internetworking range and the direct link to neighbours, which is why there is one application layer and why the link layer is simply 'the protocol used to interface to the directly connected network'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/wikipedia-osi-model.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "States the architectural assumptions that do the real work: the Internet is a network of networks, routers keep no connection state, routing complexity belongs in routers not hosts, and the system must tolerate wide variation in bandwidth, delay, loss, reordering and packet size, so robustness comes from the ends and from independent datagram forwarding."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains where its layering stops being a guide: the RFCs stress principles over layering, name rather than number layers, call strict layering an imperfect model for both suite and implementations, and leave the link layer so loose that authors disagree whether it includes the physical layer; ICMP is layered on IP yet counted as part of the internet layer."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/rfc1812.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph and the history: the ARPANET model had three broad layers with only one mandatory, against ISO's seven narrow ones all traversed (RFC 871), and the two were developed contemporaneously, not one from the other; comparing it with the [[OSI reference model]] needs the [[Mapping between OSI and the Internet model]] and the caveat in [[OSI as a reference, not an implementation]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/rfc871.md
    source_confidence: solid
  - id: m1
    text: "RFC 1122 numbers its layers or defines a seven-layer stack"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: m2
    text: "the Internet model was derived from the OSI model"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/rfc871.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A colleague says the Internet model is just the OSI model with some layers merged for convenience. Explain how each of the two models actually decides where a boundary goes."
  - lens: what_if
    text: "If the Internet's architects had required every protocol to fit exactly one of their four layers, which existing protocols would have been hard to place, and why?"
  - lens: why_not
    text: "Why do the host-requirements RFCs spend their effort on architectural assumptions rather than on a precise layering, which is what a reference model is supposed to supply?"
---

# Internet (TCP/IP) model

**In one breath.** Four named floors instead of seven numbered ones: application, transport, internet, link. It describes a system that already worked, rather than prescribing one.

**Why it exists.** The Internet's host requirements needed a frame to hang their rules on, so they named four layers. It was never a theory of layering. The Internet's goals were written down only after TCP/IP was deployed, and the two models grew up at the same time, neither derived from the other. The ARPANET's own earlier view had just three broad layers, only one of them mandatory, against OSI's seven narrow ones that every unit was expected to pass through.

**How it works.** The layers are cut by reach, not by narrowly separated function. Application is the program's scope. Transport is the host-to-host path, with TCP and UDP. Internet is the range across networks, with IP, plus ICMP and IGMP. Link is simply whatever protocol the host uses to talk to the network it is directly attached to. That is why there is one application layer, and why the link layer is defined so loosely. The real work is done by a few architectural assumptions, not by the layers. The Internet is a network of networks. Routers keep no connection state. Routing complexity belongs in routers, not hosts. The system must tolerate wide variation in bandwidth, delay, loss, reordering and packet size. Robustness comes from the ends and from forwarding every datagram on its own.

**Where it breaks.** The documents put principles ahead of layering, name layers instead of numbering them, and call strict layering an imperfect model for both the suite and its implementations. The link layer is so loose that authors disagree on whether it includes the physical layer. ICMP is carried by IP, yet counts as part of the internet layer. And the model was not derived from OSI, and does not number its layers or define seven. Comparing it with the [[OSI reference model]] needs the [[Mapping between OSI and the Internet model]], and the caveat in [[OSI as a reference, not an implementation]]. Its layers are still [[Layering and abstraction]], just drawn more loosely.

**Nearest thing you already know.** It is like a codebase's folder structure written up after the product shipped: accurate about what exists, relaxed about the rules. The analogy breaks because folder structures are rarely studied, while this one became the stack the whole Internet actually runs.

## Notes

RFC 871 is the historical ARPANET-side statement; the CNP3 chapter notes that the Internet's goals were written down only after TCP/IP was deployed. The four layers come from RFC 1122 and RFC 1123 (host requirements); RFC 1812 calls strict layering an imperfect model.

## Sources

- [RFC 1122](sources/osi-model/rfc1122.md)
- [Wikipedia: OSI model](sources/osi-model/wikipedia-osi-model.md)
- [RFC 1812](sources/osi-model/rfc1812.md)
- [RFC 871](sources/osi-model/rfc871.md)
