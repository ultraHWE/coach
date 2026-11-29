---
slug: transport-layer
name: "Transport layer"
subjects: [osi-model]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Network layer]]"]
causes: []
neighbour: ["[[Session layer]]", "[[End-to-end versus hop-by-hop functions]]", "[[Connection-mode and connectionless-mode service]]", "[[Network layer]]"]
same_principle: []
analogy:
  - target: "[[Post office sorting mail]]"
    breaks_where: "a post office does not number letters, retransmit lost ones or slow the sender down, and it sits in the middle of the path like a relay, whereas this layer lives only at the two ends"
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why the layer exists: the network service delivers between end systems at whatever quality the chain of subnetworks allows, while each application wants a particular quality at minimum cost, so a layer at the two ends must turn what the network gives into what the session entity asked for, relieving it of any concern with how reliable, cost-effective transfer is achieved."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'turns whatever the network gives you into the quality of delivery the application asked for'"
  - id: c2
    slot: mechanism
    text: "Explains that what it does depends on what is beneath it: over a reliable network a minimal transport layer suffices; over a connectionless best-effort datagram network it must number units, acknowledge, retransmit and control flow end to end because nothing below will; so the functions invoked are a response to the network service's quality, not a fixed list."
    axes: {mechanism: 1, transfer: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains how it serves several conversations on one machine: it identifies session entities by transport addresses, several per network address, and multiplexes their connections onto the network service, so the per-conversation identifier (a port) lives in its header and lets two programs on one host talk to two on another over a single pair of network addresses."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "States its boundary and why: all transport protocols have end-to-end significance and run only between end systems, never in relays, and the layer has no concern with routing because the network layer already delivers from any transport entity to any other; a router that holds transport state is therefore outside the model."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: it needs the [[Network layer]]'s end-system-to-end-system transfer and serves the [[Session layer]]; it is the clearest case of [[End-to-end versus hop-by-hop functions]]; TCP (reliable, connection-oriented, resequencing, flow control) and UDP (connectionless datagram) are the Internet's instances, and TCP also absorbs some OSI session functions such as graceful close."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: m1
    text: "TCP is a layer-5 (session) protocol"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: m2
    text: "transport protocols run in routers"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two programs on one machine talk to two programs on another, with one network address each. Explain how this layer keeps the two conversations apart and what it adds to each unit to do so."
  - lens: what_if
    text: "If the network service underneath became perfectly reliable and in order, which of this layer's jobs would disappear and which would remain, and why?"
  - lens: why_not
    text: "Why does the model forbid intermediate systems from taking part in this layer, when they could in principle help with error recovery?"
---

# Transport layer

**In one breath.** Layer 4 turns whatever the network gives you into the delivery the application asked for. TCP and UDP live here, and it runs only on the two end machines.

**Why it exists.** The network delivers between machines at whatever quality the chain of subnetworks allows. Each application wants something specific: reliable and ordered, or just fast, at the lowest cost. Something at the two ends has to bridge that gap, so the layers above never worry about how reliable, cost-effective transfer is achieved.

**How it works.** What it does depends on what is underneath. Over a reliable network, a thin transport layer is enough. Over a connectionless, best-effort network like IP, nothing below will help, so it must number units, acknowledge them, retransmit lost ones and control flow end to end. Its functions are a response to the network's quality, not a fixed list. It also keeps conversations apart. It names the entities it serves by transport addresses, several per network address, and multiplexes their connections onto the [[Network layer]]. That per-conversation identifier is a port, and it lives in the transport header. So two programs on one host can talk to two on another over a single pair of IP addresses. On the Internet, [[TCP: the reliable byte-stream service]] gives a reliable, ordered, flow-controlled connection, and [[UDP: the datagram service]] gives connectionless datagrams.

**Where it breaks.** Its protocols run only between end systems, never in relays, which makes it the clearest case of [[End-to-end versus hop-by-hop functions]]. It has nothing to do with routing; the network layer already delivers between any two transport entities. So "transport protocols run in routers" is wrong, and a router that holds transport state has stepped outside the model. Placing TCP is not perfectly clean either. TCP absorbs some OSI session work, such as graceful close. That does not make it a layer 5 protocol; it is transport. Above it sits the [[Session layer]] in OSI, and nothing separate on the Internet.

**Nearest thing you already know.** A post office sorting mail: you hand over a letter with an address and it handles delivery. The analogy breaks in two places. A post office does not number letters, retransmit lost ones or slow the sender down. And it sits in the middle of the path like a relay, whereas this layer lives only at the two ends.

## Notes

The post office analogy comes from the cached Wikipedia article; its target is not a concept file and is listed in the links inbox for the user to decide.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [RFC 1122](sources/osi-model/rfc1122.md)
