---
slug: end-systems-and-relay-systems
name: "End systems and relay systems"
subjects: [osi-model]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Network layer]]", "[[Layering and abstraction]]"]
causes: []
neighbour: ["[[Routing and relaying]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why the distinction exists: when the medium does not link every open system directly, some systems must pass data on for others, and because the upper layers exist only to serve application entities, a system that merely forwards has nothing for those layers to do, so the model must allow systems with only the lower layers."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a router is a half-height stack: it only needs the bottom floors'"
  - id: c2
    slot: mechanism
    text: "Defines the roles by what happens to the data: an end system is the ultimate source or destination for an instance of communication, and an (N)-relay system uses functions up to layer N and forwards within layer N, so the forwarding functions live in the lower three layers, or in the application layer for application relays."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains that the role is per instance of communication: the same machine can be an end system for its own management traffic and a relay for everyone else's at the same moment, because the roles describe what happens to a given flow, not what kind of box it is."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "States where the short stack stops being enough: transport entities take part only where a system acts as an end system or relays in the application layer, so a box that must read transport or application data (an application gateway) is no longer a layer-3 relay but an end system for that flow, with the full stack and its costs."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Maps the vocabulary and the dependence: Internet hosts are OSI end systems and routers (gateways) are intermediate systems, and the whole idea rests on the [[Network layer]] delivering between end systems and on [[Routing and relaying]] being invisible to the layers above."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: m1
    text: "a router needs all seven layers to forward a packet"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A box in the middle of a path forwards traffic for thousands of pairs of machines and also runs its own management server. Describe what the model says about which layers it needs for each of those two jobs, and why the answers differ."
  - lens: what_if
    text: "If an operator inserted a device that had to inspect and rewrite the application-level content of every flow it passed on, what would the model say that device has become for those flows, and what does it pay for that?"
  - lens: why_not
    text: "Why does the model let a forwarding system stop at the third layer, instead of requiring every participating system to run the full stack so that the picture is uniform?"
---

# End systems and relay systems

**In one breath.** A host is an end system: the data starts or stops there. A router is a relay: it runs only the bottom of the stack and passes data on, which is why it is drawn as a half-height stack.

**Why it exists.** Wires do not join every machine to every other, so some machines must forward traffic for the rest. The upper layers exist only to serve applications, and a box that only forwards has no application to serve. [[Layering and abstraction]] means those layers can simply be left out. So the model lets a system carry just the lower layers.

**How it works.** For one exchange, the end system is the ultimate source or destination of the data. An N-relay system runs the layers up to N and forwards inside layer N. Forwarding lives in the lower three layers, so a router is a layer 3 relay; the model also allows relaying in the application layer. The role belongs to the flow, not the box. One machine can be an end system for its own management traffic and a relay for everyone else's at the same moment. In Internet terms, hosts are end systems, and routers (old documents say gateways) are what OSI calls intermediate systems. The whole arrangement leans on the [[Network layer]] delivering between end systems, and on [[Routing and relaying]] staying invisible to the layers above.

**Where it breaks.** Transport runs only where a system is an end system or relays at the application layer. So a box that must read transport or application data, such as an application gateway, is no longer a layer 3 relay. For that flow it has become an end system, with the full stack and its cost. The common mistake runs the other way: thinking a router needs all seven layers to forward a packet. It needs three.

**Nearest thing you already know.** A sorting depot handles a parcel only by the label on the outside, while the house at the end opens it. The analogy breaks because a building is either a depot or a house, but a network box can be both at once, depending on which flow you look at.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [RFC 1122](sources/osi-model/rfc1122.md)
