---
slug: network-layer
name: "Network layer"
subjects: [osi-model]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Data link layer]]"]
causes: []
neighbour: ["[[Transport layer]]", "[[Routing and relaying]]", "[[Connection-mode and connectionless-mode service]]", "[[Data link layer]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why the layer exists: the data link layer reaches only directly connected neighbours, so reaching a machine on another network means someone must choose a path across many links and subnetworks of different technologies; putting that here gives the transport layer independence from routing and relay considerations, which it could not have if every end system had to know the topology."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'gets a packet from one machine to another anywhere on the internetwork, hop by hop, so the layer above never thinks about the path'"
  - id: c2
    slot: mechanism
    text: "Explains how it does it: each end system gets a network address, intermediate systems relay units hop by hop towards it on routing decisions made at each hop, and the layer maps the network address onto the data-link address of the next hop at every step, so differences between subnetworks are masked behind one consistent service with a firm boundary to the transport layer."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the quality limit and why: a path may cross several subnetworks in tandem with different bandwidth, delay and loss, and the layer must tolerate that variation rather than promise a quality the worst segment cannot deliver, so it need not be reliable; IP indeed gives no delivery guarantee (damaged, duplicated, out of order or lost) and leaves reliability to the layers above."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains where routing lives and why not elsewhere: in this layer rather than the transport layer because only this layer is present in the relays and sees the chain of subnetworks, and rather than the data link layer because that layer's addresses and reach stop at one link; the Internet goes further and keeps routing complexity in routers so host software need not change when routing evolves."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it needs the [[Data link layer]]'s single-hop delivery and gives the [[Transport layer]] end-system-to-end-system transfer; [[Routing and relaying]] is its first-listed function, and a router is defined by examining this layer's header, which is why 'layer 3 device' means router."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/rfc1812.md
    source_confidence: solid
  - id: m1
    text: "the network layer guarantees delivery"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: m2
    text: "a router works at layer 2"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/rfc1812.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Traffic between two hosts crosses a satellite link and then a campus LAN. Explain what this layer does so that the endpoints see one service, and what it can and cannot promise about quality."
  - lens: what_if
    text: "If this layer were removed and the transport layer had to reach distant machines by itself, what would every end system now have to know and do, and what in the model's design is that arrangement most determined to avoid?"
  - lens: why_not
    text: "Why does path selection live in this layer rather than in the transport layer, which after all knows both ends and what quality it needs?"
---

# Network layer

**In one breath.** Layer 3 gets a packet from one machine to another anywhere on the internetwork, hop by hop, so the layer above never thinks about the path. IP lives here, and "layer 3 device" means router.

**Why it exists.** The [[Data link layer]] only reaches directly connected neighbours. To reach a machine on another network, someone has to pick a path across many links and subnetworks, often of different technologies. If every end system had to know the topology, host software would have to change every time routing did. Putting the path-finding here frees the [[Transport layer]] from routing and relaying altogether.

**How it works.** Each end system gets a network address. Intermediate systems relay each unit towards that address, making a routing decision at every hop; [[Routing and relaying]] is the layer's first job. At each step, the layer maps the destination's network address onto the data-link address of the next hop, so the frame changes but the packet's destination does not. The differences between a satellite link and a campus LAN are hidden behind one consistent service, with a firm boundary to the transport layer above. A router is defined by reading this layer's header, which is why routers are layer 3 boxes, not layer 2. The layer may also segment, keep order, control flow and detect errors, and it can offer either kind of [[Connection-mode and connectionless-mode service]].

**Where it breaks.** It does not promise delivery. A path may cross several subnetworks in a row with different bandwidth, delay and loss, and the layer cannot promise better than the worst of them. IP makes no guarantee at all: datagrams may arrive damaged, duplicated, out of order or not at all, and reliability is left to the layers above. Routing sits here and nowhere else for a reason. Transport is not present in the relays, so it cannot see the chain of subnetworks. Data link addresses stop at one link. The Internet goes further and keeps routing complexity in the routers, so host software need not change when routing evolves.

**Nearest thing you already know.** It is like a sat-nav that works out the route junction by junction while you only give it the destination. The analogy breaks because a sat-nav plans the whole route up front, whereas each router decides only the next hop and may send the next packet a different way.

## Notes

X.200 notes (7.5.4.1.1) that the network layer may itself be sublayered when several subnetworks are involved; Wikipedia names the three sublayers (3a, 3b, 3c). That detail is left out of the black-box criteria.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [RFC 1122](sources/osi-model/rfc1122.md)
- [RFC 1812](sources/osi-model/rfc1812.md)
