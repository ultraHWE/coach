---
slug: end-to-end-vs-hop-by-hop
name: "End-to-end versus hop-by-hop functions"
subjects: [osi-model]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Transport layer]]", "[[Network layer]]"]
causes: []
neighbour: ["[[Data link layer]]", "[[Transport layer]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains the question the principle answers: errors and losses can arise on any link, in any relay, and in the correspondent entities themselves, so a design must decide at which scope to check and recover; a per-link check cannot see a faulty relay, and an end-to-end check cannot react quickly to one bad link."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'some checks are done at every stop along the way, others only at the two ends'"
  - id: c2
    slot: mechanism
    text: "Explains the split the model makes and why: transport protocols have end-to-end significance and run only between end systems, while relaying and hop-by-hop service enhancement live in the network layer and below, because only the ends see the whole path and only the hops see the individual links."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the Internet's sharpening of it: routers keep no connection state and forward each datagram independently, and all state for end-to-end flow control and reliability lives in the hosts, so a failed router loses nothing the endpoints cannot recover and redundant paths can be used freely."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Gives the trade-off in both directions: hop-by-hop recovery pays off on links with high loss where end-to-end retransmission would be too slow (which is why some data link layers are reliable and a weak subnetwork may be enhanced), while recovery at both scopes duplicates work, which RFC 3439 counts among the costs of layering."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/rfc3439.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it is why the [[Transport layer]] is end-system-oriented and never runs in relays, why the [[Data link layer]] may or may not be reliable, and why the [[Network layer]] is allowed to be best-effort."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m1
    text: "if every link checks for errors, the end hosts do not need to"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A path crosses five links, each with its own checksum and retransmission, yet a file still arrives corrupted once in a while. Explain where the corruption can have come from and why the per-link checks could not catch it."
  - lens: what_if
    text: "If every forwarding box on the Internet began keeping per-conversation state to help with recovery, what property of the design would be lost, and what would a box failure now cost?"
  - lens: why_not
    text: "Why not do all recovery at the two ends and leave every link dumb, which would be simplest? Describe the condition under which that choice flips."
---

# End-to-end versus hop-by-hop functions

**In one breath.** Some checks happen at every stop along the path, some only at the two ends. The ends are the only place that sees the whole trip, so the final word on "did it arrive intact" belongs there.

**Why it exists.** Things go wrong everywhere: on a link, inside a relay, in the two end systems themselves. A design has to decide at which scope to check and recover. A per-link check cannot see a faulty relay: each link only vouches for what it was handed. An end-to-end check sees everything, but it reacts slowly to one bad link, because a retry has to cross the whole path again.

**How it works.** The model draws the line between layers. The [[Transport layer]] is end-to-end by definition: its protocols run only between end systems, never in relays. Relaying, and any hop-by-hop improvement of a weak link, lives in the [[Network layer]] and below. The Internet sharpens this. Routers keep no connection state and forward each datagram on its own. All the state for reliability and flow control lives in the hosts. So when a router dies, nothing is lost that the ends cannot recover, and traffic can simply take another path.

**Where it breaks.** Neither scope wins outright. On a very lossy link, end-to-end retransmission alone is too slow, which is why some [[Data link layer]] protocols are reliable and a weak subnetwork may be shored up locally. On a clean link, per-hop recovery is wasted work. Doing recovery at both scopes duplicates effort, and Internet architects count that among the costs of layering. The mistake to avoid: "every link checks for errors, so the hosts need not." The hosts must check anyway, because the links cannot see the relays.

**Nearest thing you already know.** It is like a parcel tracked at every depot versus the customer opening the box at home. Depot scans catch a lost parcel early; only the customer knows the contents survived. The analogy stops on cost: depot scans are nearly free, while hop-by-hop retransmission on a network costs buffers and delay at every hop.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [RFC 1122](sources/osi-model/rfc1122.md)
- [RFC 3439](sources/osi-model/rfc3439.md)
