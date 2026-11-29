---
slug: data-link-layer
name: "Data link layer"
subjects: [osi-model]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Physical layer]]"]
causes: []
neighbour: ["[[Network layer]]", "[[MAC and LLC sublayers]]", "[[Physical layer]]", "[[End-to-end versus hop-by-hop functions]]"]
same_principle: ["[[Transport layer]]"]
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why the layer exists: the physical layer delivers a raw bit stream that can alter, lose or create bits and has no notion of where a unit starts, so something directly above it must turn bits into recognisable units and detect (and possibly correct) the errors the medium introduced before anyone can reason about delivering a packet."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'gets a frame across one link to a directly connected neighbour and notices when it got mangled'"
  - id: c2
    slot: mechanism
    text: "Explains framing and error detection as a pair: delimiting and synchronisation let the receiver recognise a run of physical-layer bits as one data-link unit, and only once units have boundaries can a check over the unit catch transmission errors; sequencing, flow control and recovery are optional extras built on that same unit."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the scope limit and why it holds: the layer joins directly connected systems and its addresses mean something only on that link, so it cannot by itself carry a unit across a second link; crossing links is the [[Network layer]]'s job, though bridging between local networks is allowed inside this layer."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/cnp3-reference-models.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the variability and the trade-off behind it: some data link layers are reliable and connection-oriented and others are not, because hop-by-hop recovery pays off on lossy links where end-to-end retransmission would be slow and is wasted on clean ones, which is why the transport layer must never assume this layer was reliable."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/microsoft-learn-windows-osi.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Places it in the stack: it needs the [[Physical layer]]'s bit transmission (one data-link connection may span several physical connections) and gives the [[Network layer]] units with boundaries and an error check so that routing can be reasoned about in whole packets; IEEE 802 realises it as the [[MAC and LLC sublayers]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m1
    text: "the data link layer carries a frame through routers to the final destination"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/cnp3-reference-models.md
    source_confidence: solid
  - id: m2
    text: "every data link layer guarantees reliable, in-order delivery"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/cnp3-reference-models.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two machines on the same cable exchange a file perfectly; the same two machines, now one network apart, cannot reach each other at all even though the cable to the first router is fine. Explain what the second layer could do in the first case that it cannot do in the second, and why."
  - lens: what_if
    text: "If a medium delivered bits with no errors and no losses, what of this layer's work would still be needed before the layer above could use it, and what could be dropped?"
  - lens: why_not
    text: "Why does the model place error detection in this layer at all, rather than leaving every check to the two end hosts, which must check again anyway?"
---

# Data link layer

**In one breath.** Layer 2 gets a frame across one link to the box at the other end and notices if it arrived mangled. Its reach is one hop.

**Why it exists.** The [[Physical layer]] hands up a raw bit stream. Bits get flipped, lost or invented on the way, and nothing marks where one unit ends and the next begins. You cannot reason about delivering a packet on top of that. Something right above the wire has to cut the stream into recognisable units and catch the errors the medium introduced.

**How it works.** First comes framing: delimiting and synchronisation let the receiver recognise a run of bits as one frame. Once frames have edges, the sender can add a check over the whole frame, and the receiver can detect transmission errors and sometimes correct them. Everything else is optional and built on that same frame: keeping frames in order, flow control, setting up and releasing a data-link connection, recovering from errors. One data-link connection may run over several physical connections. The [[Network layer]] above gets whole units with an error check, so it can reason in packets. The 802 family of LANs splits this layer into the [[MAC and LLC sublayers]].

**Where it breaks.** Layer 2 addresses mean something only on one link, so a frame cannot get through a router to a far destination on its own. Joining hops into a path is the network layer's job. The exception is bridging between local networks, which the model allows inside this layer. Reliability varies too. Some data link layers are reliable and connection-oriented; others are not. Retrying per hop pays off on a lossy link, where end-to-end retransmission would be slow, and is wasted on a clean one. So the [[Transport layer]] must never assume layer 2 delivered reliably. That split is [[End-to-end versus hop-by-hop functions]] in practice.

**Nearest thing you already know.** A courier who only drives between two neighbouring depots and checks the seal on every parcel at arrival. The analogy breaks on recovery: a courier redelivers a damaged parcel, but many data link layers only detect the damage and leave recovery to a layer higher up.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [CNP3 open textbook: The reference models](sources/osi-model/cnp3-reference-models.md)
