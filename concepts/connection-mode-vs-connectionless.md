---
slug: connection-mode-vs-connectionless
name: "Connection-mode and connectionless-mode service"
subjects: [osi-model]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Service, protocol and interface]]"]
causes: []
neighbour: ["[[Transport layer]]", "[[Network layer]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains the problem both modes answer: a set of related transmissions may need shared agreement (which transmissions belong together, in what order, at what quality) or may not; paying for a connection when each unit stands alone (a name lookup) wastes a round trip and state, while sending related units with no connection forces every unit to carry its whole context."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a phone call versus posting letters: you only dial when there is a conversation to have'"
  - id: c2
    slot: mechanism
    text: "Explains what a connection actually is: an association set up by the layer at the request of the layer above that explicitly identifies a set of transmissions and fixes the services agreed for that set, with distinct establishment, transfer and release phases; connectionless transmission keeps no logical relationship between units, so each must be self-contained."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains that reliability is a separate axis from mode: a connection-mode service may do no error recovery (OSI transport class 0) and a connectionless one may acknowledge (IEEE 802.2 type 3), so a connection buys identification and agreement, not delivery guarantees by itself."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/wikipedia-osi-model.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains why conversion between modes is restricted: the network layer may convert in either direction, the transport layer only with limited extensions and only between end systems that support it, and the session layer maps connectionless one-to-one onto connectionless, because manufacturing a connection over a connectionless service means one layer must invent state and ordering the layer beneath does not keep."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the Internet instance and the graph: IP is the connectionless [[Network layer]] service (OSI's own connectionless network protocol was modelled on it), and TCP and UDP are the two [[Transport layer]] modes over it, which is why reliability on the Internet is manufactured end to end rather than inherited from below."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: m1
    text: "connectionless always means unreliable and connection-mode always means reliable"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/wikipedia-ieee-802-2.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "One service answers a single short query per client; another streams gigabytes to each client for an hour. Explain what the second gains by establishing something before sending, and why the first would only lose by doing the same."
  - lens: what_if
    text: "If a layer offering only connectionless transfer had to present a connection-mode service upward, what would it have to manufacture that the layer beneath does not keep, and why does the model let only certain layers do that?"
  - lens: why_not
    text: "Why does the model treat whether a connection exists and whether delivery is reliable as two separate questions, rather than bundling reliability into the connection as most people assume?"
---

# Connection-mode and connectionless-mode service

**In one breath.** A layer either sets up a connection before sending, or just sends each unit on its own. Whether you dial first and whether delivery is reliable are two separate questions, and people mix them up all the time.

**Why it exists.** Some traffic belongs together: a long transfer whose pieces must stay in order and share agreed settings. Other traffic is one-off, like a single name lookup. Setting up a connection for one lookup wastes a round trip and leaves state behind. Sending a long related exchange with no connection forces every unit to carry its whole context. So a layer may offer either mode or both, and each instance of communication uses one mode of a given service.

**How it works.** A connection is something a layer sets up when the layer above asks for it. It marks a set of transmissions as belonging together and fixes the service they get. It has three phases: establish, transfer, release. Connectionless mode keeps no relationship between units, so each one must stand alone. On the Internet, IP is the connectionless [[Network layer]] service; OSI's own connectionless network protocol was modelled on it. Over IP the [[Transport layer]] offers both modes: [[TCP: the reliable byte-stream service]] and [[UDP: the datagram service]]. That is why reliability on the Internet is built end to end rather than inherited from below. The rules for what a mode promises sit in the service definition, as described in [[Service, protocol and interface]].

**Where it breaks.** A connection does not mean reliable. OSI transport class 0 is connection-mode with no error recovery. The acknowledged connectionless mode of 802.2 LLC (type 3) is connectionless but confirms delivery. A connection buys identification and agreement, not guarantees. Converting between modes is restricted too, because building a connection over a connectionless service means one layer must invent state and ordering the layer below does not keep. The network layer may convert either way. The transport layer may, only with limited protocol extensions and only between end systems that support them. Session and presentation do not convert; session maps connectionless one-to-one onto connectionless.

**Nearest thing you already know.** A phone call versus posting letters: you only dial when there is a conversation to have. The analogy breaks on reliability. People assume the call always gets through and letters get lost, but in networking either mode can be reliable or not.

## Notes

Reliability is a separate axis from mode: IEEE 802.2 type 3 is acknowledged connectionless, and OSI transport class 0 is connection-mode with no error recovery (Wikipedia pages cached).

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [RFC 1122](sources/osi-model/rfc1122.md)
- [Wikipedia: IEEE 802.2](sources/osi-model/wikipedia-ieee-802-2.md)
