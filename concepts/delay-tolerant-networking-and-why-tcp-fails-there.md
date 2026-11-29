---
slug: delay-tolerant-networking-and-why-tcp-fails-there
name: "Delay-tolerant networking: why TCP fails on tactical links and what the bundle protocol does instead"
subjects: [autonomous-edge-systems]
kind: protocol
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Multi-hop mesh and MANET routing: proactive against reactive on links that change by the second]]", "[[Congestion control: slow start and AIMD]]", "[[Retransmission and the retransmission timeout]]"]
causes: []
neighbour: ["[[Loss as the congestion signal: fast retransmit and recovery]]", "[[Choosing between TCP and UDP]]", "[[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]]"]
same_principle: ["[[End-to-end versus hop-by-hop functions]]"]
analogy:
  - target: "[[Email: a message is handed to a mail server that stores it and forwards it when the next server is reachable]]"
    breaks_where: "mail servers are always on and always reachable from each other, so the store is brief and the route fixed; a bundle may wait hours on a vehicle that physically carries it into range of the next hop, so the bundle carries a lifetime, custody can move with it, and the name of the destination may be resolved only at the last hop"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why the Internet's transport does not fit: TCP assumes 'that an end-to-end path between source and destination exists for the duration of a communication session' and that loss is rare and caused by congestion, so on a tactical link it fails three ways at once: its handshake and chatty exchanges need several round trips before data flows ('as many as eight round trips' for an FTP put), it reads radio loss as congestion and halves its sending rate into a link that was not congested, and its retransmission timer, estimated from a round trip that can swing by orders of magnitude and then vanish, either fires spuriously or waits so long that the link has gone; an intermittent path has no 'duration of a session' at all."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'TCP needs a steady two-way conversation and treats every loss as a traffic jam, and a radio link gives it neither'"
  - id: c2
    slot: mechanism
    text: "Explains the bundle layer: an overlay above whatever transport each network segment has (the convergence layer: TCP on a wired segment, UDP or a radio-specific protocol on a mesh), in which an application message becomes a bundle that a node stores in persistent storage, carries, and forwards whenever a contact to a next hop exists, 'forming a store-carry-forward overlay network'; contacts may be persistent, scheduled (a satellite pass), opportunistic ('present themselves unexpectedly') or predicted from history; names are bound late ('the binding may occur at the source, during transit, or possibly at the destination'), so a bundle can be launched toward a destination whose address is not yet known; and each bundle carries a lifetime after which nodes 'need no longer retain or forward the bundle'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains custody transfer as the move of reliability from the ends to the hops: in the DTN architecture a node may accept custody of a bundle, taking on the responsibility to deliver it and freeing the previous custodian to discard its copy, 'analogous to a database commit transaction', with optional end-to-end acknowledgement on top; this means reliability is enforced hop by hop where the link is bad and no end-to-end timer need run across a path that may not exist for hours, which is the hop-by-hop recovery that the end-to-end argument reserves for exactly such links; Bundle Protocol version 7 moved custody out of the core into extensions, keeping the lifetime and the store-carry-forward model."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the limits and the applications it fits: 'The Bundle Protocol itself does not ensure delivery', storage per node is finite and a lifetime must be chosen so that stale bundles are dropped before they crowd out useful ones, and nothing interactive can be built on it, since a request may be answered hours later; so it suits reports, imagery, logs and intent that are worth delivering late (and the design advice is to 'minimize the number of round-trip exchanges'), while the live state that a fleet acts on continues to flow best-effort over the mesh, with the two tiers chosen per data flow rather than one transport for everything."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it and names the shared principle: TCP's misreading of radio loss is [[Loss as the congestion signal: fast retransmit and recovery]] and [[Congestion control: slow start and AIMD]] applied where their assumption fails, and its timer trouble is [[Retransmission and the retransmission timeout]] with an unstable round trip, which is why [[Choosing between TCP and UDP]] leans to UDP under the bus; the bundle layer sits above [[Multi-hop mesh and MANET routing: proactive against reactive on links that change by the second]] and is the network form of [[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]]; custody is the hop-by-hop case of [[End-to-end versus hop-by-hop functions]], the principle that recovery belongs at the hops when the links are bad enough."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md
    source_confidence: solid
  - id: m1
    text: "'TCP over a mesh radio only needs a larger retransmission timeout to work well'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md
    source_confidence: solid
  - id: m2
    text: "'the bundle protocol guarantees delivery because every hop stores the bundle'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A team uploads imagery from a drone to a ground server over TCP through two mesh hops. Throughput collapses to a trickle whenever the drone banks, recovers slowly, and the transfer aborts entirely when the drone passes behind a hill for a minute. Explain each of the three symptoms in terms of what TCP assumed."
  - lens: what_if
    text: "If a bundle's lifetime were set to a week for every kind of data, what would happen to a vehicle's storage and to the usefulness of what finally arrives, and which data would you give a short lifetime instead?"
  - lens: why_not
    text: "Why not run everything over the delay-tolerant layer, since it handles the connected case too?"
---

# Delay-tolerant networking: why TCP fails on tactical links and what the bundle protocol does instead

**In one breath.** TCP assumes there is a path from end to end for the whole session and that a lost packet means congestion. On a tactical link neither is true, so delay-tolerant networking drops the session and moves messages hop by hop, storing them until the next link appears.

**Why it exists.** Put TCP on a tactical radio and watch it struggle. It needs several round trips before any data flows. It halves its rate when the radio drops a packet, because to TCP loss means [[Congestion control: slow start and AIMD]]. And its [[Retransmission and the retransmission timeout]] runs on a round trip that swings wildly and sometimes vanishes. A path that will not exist for hours defeats any end-to-end timer.

**How it works.** The unit is the bundle, carried by an overlay that sits above whatever transport each segment has. A node stores the bundle in persistent storage, carries it, and forwards it when a contact exists. Contacts can be persistent, scheduled, opportunistic or predicted. Names may bind late, so the destination can be resolved near the end. Each bundle has a lifetime, after which it is dropped. Custody transfer hands responsibility for delivery from hop to hop, with a commit at each custodian. So reliability lives where the link is bad, and no timer has to span the whole path. The newer protocol version keeps this model and moves custody into extensions. It is [[End-to-end versus hop-by-hop functions]] decided firmly in favour of the hop.

**Where it breaks.** Delivery is not guaranteed, storage is finite, and nothing interactive fits. So bundles carry reports, imagery, logs and intent that are still worth delivering late, while live state keeps flowing best-effort over the [[Multi-hop mesh and MANET routing: proactive against reactive on links that change by the second]].

**Nearest thing you already know.** Email through store-and-forward mail servers. The analogy stops at reachability: mail servers can always reach each other, while a bundle may ride a vehicle for hours, carries a lifetime, and may find out its destination only at the last hop.

## Notes

Both RFCs are primary; RFC 4838 gives the architecture, RFC 9171 is Bundle Protocol version 7 (BPv7), which moves custody to extensions. The TCP symptoms are the transport subject's concepts applied (see [[Loss as the congestion signal: fast retransmit and recovery]]); no conflicts.

## Sources

- [RFC 4838 and RFC 9171](sources/autonomous-edge-systems/rfc4838-and-rfc9171-dtn.md)
- [RFC 3626, RFC 8966, B.A.T.M.A.N.](sources/autonomous-edge-systems/manet-routing-olsr-babel-batman.md)
