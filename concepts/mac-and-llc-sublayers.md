---
slug: mac-and-llc-sublayers
name: "MAC and LLC sublayers"
subjects: [osi-model]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[Data link layer]]"]
requires: ["[[Data link layer]]"]
causes: []
neighbour: ["[[Data link layer]]"]
same_principle: ["[[Layering and abstraction]]"]
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why the split exists: each medium (coaxial bus, token ring, radio) needs its own rules for who may transmit and how frames are addressed and checked, but the network layer wants one uniform link service regardless of medium, so IEEE 802 put the medium-dependent part in a MAC sublayer specified with each physical standard and the medium-independent part in one LLC sublayer (802.2)."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/rfc1042.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'MAC is the half that depends on the kind of network; LLC is the common top half'"
  - id: c2
    slot: mechanism
    text: "Explains the division of labour: MAC controls access to the shared medium, recognises MAC addresses and checks received frames for errors; LLC presents one interface to the network layer, its DSAP and SSAP fields (or SNAP with an EtherType) say which upper protocol a frame carries, and it can add connection-mode or acknowledged service (types 2 and 3) on top of the mandatory datagram type 1."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/wikipedia-ieee-802-2.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the Ethernet exception and what it shows: most IP-over-Ethernet frames carry an EtherType directly with no LLC header, while RFC 1042 uses LLC/SNAP on the other 802 networks, so the uniform upper half is a design goal that practice bypassed wherever a simpler field already did the job."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/wikipedia-ieee-802-2.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains that sublayers are not layers: a sublayer is a grouping of functions inside a layer that may be bypassed, whereas a whole layer may not be, so 'layer 2.5' is a misreading and the service LLC delivers is still the data-link service."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: it is the sublayering rule of [[Layering and abstraction]] applied inside the [[Data link layer]], so a MAC can be swapped without changing the service seen by the [[Network layer]], and the LLC SAP fields are concrete [[Service access point]] addresses that let several network protocols share one link."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m1
    text: "MAC and LLC are separate OSI layers, layer 2 and layer 2.5"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/rfc1042.md
    source_confidence: solid
  - id: m2
    text: "every Ethernet frame carries an LLC header"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/wikipedia-ieee-802-2.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "An IP datagram is sent on a token-ring network and then on an Ethernet. Walk through what sits between the IP header and the medium in each case and explain why the two differ."
  - lens: what_if
    text: "If a new wireless medium were added to the 802 family, which half of the second layer would need a new specification and which would not, and what does that tell you about where the cut was placed?"
  - lens: why_not
    text: "Why did the 802 committee split the second layer in two instead of writing one monolithic link protocol per medium?"
---

# MAC and LLC sublayers

**In one breath.** On 802 networks, layer 2 is split in two: MAC is the half that depends on the medium, LLC is the common half on top that the network layer talks to. In practice Ethernet mostly skips LLC.

**Why it exists.** Every medium needs its own rules for who may transmit and how frames are addressed and checked. A coaxial bus, a token ring and a radio channel all differ. But the [[Network layer]] wants one link service, whatever the medium. So the 802 committee put the medium-dependent part in a MAC sublayer, written into each physical standard, and the medium-independent part in one LLC sublayer shared by all of them.

**How it works.** MAC controls access to the shared medium, recognises its own MAC addresses and checks arriving frames for errors. LLC sits above every MAC and gives the network layer one interface. Its header carries a destination and a source service access point, which say which upper protocol the frame belongs to; SNAP extends that with an EtherType. Every device must support the basic unacknowledged datagram service. LLC can add a connection-mode service and an acknowledged connectionless one on top. This is the sublayering rule of [[Layering and abstraction]] applied inside the [[Data link layer]]: swap the MAC and the service the network layer sees stays the same. The LLC address fields are concrete [[Service access point]] addresses, letting several network protocols share one link.

**Where it breaks.** Most IP traffic on Ethernet carries the EtherType straight after the MAC header, with no LLC header at all. IP on the other 802 networks uses LLC with SNAP. So the uniform top half was a design goal that practice skipped wherever a simpler field already did the job. And sublayers are not layers. A sublayer is a group of functions inside a layer that may be bypassed; a whole layer may not. Calling LLC "layer 2.5" misreads the model, and what LLC delivers is still the data-link service.

**Nearest thing you already know.** It is like a database driver interface: one API above, a different driver per database below. The analogy breaks on Ethernet, where most traffic skips the common interface entirely and talks straight to the driver.

## Notes

Microsoft Learn describes LLC as acknowledging and retransmitting frames; that is the optional connection-mode service (type 2). IP normally uses the unacknowledged type 1 (RFC 1042). The three LLC service types are types 1, 2 and 3 in IEEE 802.2.

## Sources

- [RFC 1042](sources/osi-model/rfc1042.md)
- [Microsoft Learn: Windows network architecture and the OSI model](sources/osi-model/microsoft-learn-windows-osi.md)
- [Wikipedia: IEEE 802.2](sources/osi-model/wikipedia-ieee-802-2.md)
- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
