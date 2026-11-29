---
subject: osi-model
date: 2026-10-12
trigger: review-graph
decisions:
  - {kind: criteria, what: "criteria version 2 for all 25 concepts (four slots)", decision: approved}
added: []
merged: []
moved: []
cross_topic_links: []
---

---
subject: osi-model
date: 2026-10-12
kind: criteria-revision
status: proposed
---

# Proposal: OSI model criteria, version 2

Revised grading criteria for the 25 confirmed OSI-model concepts, written to the four-slot style now in `coach/researcher.md`. The revised files are in `inbox/criteria-v2/{slug}.md`; each is a byte-for-byte copy of `concepts/{slug}.md` with only `criteria_version`, `criteria` and `sample_prompts` replaced. Nothing under `concepts/`, `links.yaml`, `schedule.json` or `attempts/` was changed. `confirmed: true` is carried over because these are revisions of approved concepts; the user decides whether each revision replaces its version 1 file.

## What changed in style

- **Four slots.** Every point carries `slot: problem | mechanism | limits | connection`. *Problem*: why the thing exists and what breaks without it. *Mechanism*: how it works, with the causes, not the names of the steps. *Limits*: where it stops, the trade-off, what changes when a condition changes. *Connection*: what it needs from below and what it enables above, named as graph concepts in `[[wikilinks]]`.
- **At most five points, each a full sentence that carries the reasoning.** Lists of layer functions (v1 had one in data link, network, transport, presentation) are gone; what survives of them is the *why* (for example, why the transport layer's function set depends on the network service beneath it). This is the user's direction: convey what matters for understanding, not fewer words for their own sake. Several v2 points are longer than their v1 ancestors because they now contain the because-clause.
- **Misconceptions as the wrong belief itself.** `must_not` entries are the belief in the speaker's words, one line, no "Claims that" preamble, so the grader matches the belief rather than a description of it. In YAML they appear as `text: "a router works at layer 2"`; the quotes are YAML syntax and the stored value has no quote characters. Every v1 misconception was judged important enough to keep (44 of 44, most reworded into belief form); none was dropped and none added beyond two per concept.
- **Three prompts per concept**: `scenario`, `what_if` and `why_not` (why not the obvious alternative), each checked against `coach/question-quality-gate.md` (one idea, complete answer definable, maps to the criteria, black-box layer, not yes/no, no key term given away, no prompt history exists yet).
- **Axes** follow the slot by default (problem: accuracy; mechanism: mechanism with some accuracy; limits: transfer and mechanism; connection: transfer and structure) and are adjusted where a point is mainly a fact (accuracy) or mainly a cross-concept argument (transfer).
- **Sources.** Every point cites a cached page in `sources/osi-model/`. Where a v1 point relied on a clause of X.200 that the cached extract does not contain, the point was either rephrased against a cached source or dropped; the table says which. One point is marked `thin` for that reason (layer-addressing c4).

Totals: 25 concepts, 124 points (average 4.96 per concept), 44 misconceptions kept of 44 in version 1.

## Per-concept table

| Slug | Points v1 | Points v2 | Slots | Misc. v1 | Misc. v2 | Dropped or changed from v1, and why |
| --- | --- | --- | --- | --- | --- | --- |
| `application-layer` | 5 | 5 | PMLC | 2 | 2 | v1 c3 (list of what entities settle) is not in the cached X.200 extract (7.1.3 is trimmed) and was a list; its reasoning is folded into c3. v1 c5 (Internet instance) became the connection point. |
| `connection-mode-vs-connectionless` | 5 | 5 | PMLC | 1 | 1 | v1 c5 (OSI CLNP modelled on IP) folded into the connection point. v1 c3's restriction list is kept but now carries the reason. |
| `data-link-layer` | 6 | 5 | PMLC | 2 | 2 | v1 c5 (function list: sequence control, flow control, splitting, circuit control) dropped as a list of names. v1 c1, c2, c3 merged into the problem and mechanism points. 6 points to 5. |
| `encapsulation` | 6 | 5 | PMLC | 2 | 2 | v1 c5 (MTU overhead) and c6 (tunnelling) merged into one limits point. 6 points to 5. |
| `end-systems-and-relay-systems` | 5 | 5 | PMLC | 1 | 1 | Nothing dropped; v1 c4 (vocabulary) became the connection point and v1 c5 (application relays) became the limits point. |
| `end-to-end-vs-hop-by-hop` | 5 | 5 | PMLC | 1 | 1 | v1 c3 (duplication cost) and c5 (hop-by-hop pays off on lossy links) merged into one two-sided trade-off point. |
| `layer-addressing` | 5 | 5 | PMLC | 2 | 2 | v1 c5 (SAP-address versus identifier; routing translates titles) folded into the connection point. c4 is marked thin: the statement that a network address is independent of lower addressing is in X.200 clause 7.5.3, which the cache does not include; the Wikipedia suite article supports the scope claim. |
| `layering-and-abstraction` | 6 | 5 | PMLC | 2 | 2 | v1 c4 (interfaces not standardised) folded into the connection point; v1 c6 (sublayering) folded into c3. 6 points to 5. |
| `layering-principles` | 5 | 5 | PMLC | 1 | 1 | v1 c5 (level-of-abstraction principle) folded into c3 and the connection point. Source confidence stays thin throughout: only X.200 states these principles. |
| `mac-and-llc-sublayers` | 5 | 5 | PMLC | 2 | 2 | Nothing dropped; v1 c4 (why the split) became the problem point and a limits point about sublayers not being layers was added from X.200 5.2.2 note 2. |
| `multiplexing-across-layers` | 5 | 5 | PMLC | 1 | 1 | v1 c1 and c2 (definitions of multiplexing and of splitting) merged into the problem point. |
| `network-layer` | 6 | 5 | PMLC | 2 | 2 | v1 c3 (network addresses identify end systems; now in Addressing at each layer) and c4 (function list) dropped. The 'no better than the weakest subnetwork' wording of v1 c5 is from X.200 clause 7.5.3, which the cache does not include; the limits point is rephrased against RFC 1122 1.1.2(d). 6 points to 5. |
| `osi-as-reference-not-implementation` | 6 | 5 | PMLC | 2 | 2 | v1 c6 (examples of straddling protocols) folded into the connection point. 6 points to 5. |
| `osi-reference-model` | 6 | 5 | PMLC | 2 | 2 | v1 c2 (name the seven layers) folded into the mechanism point; v1 c6 (purpose, service, functions per layer; architectural possibilities) split between c2 and c3. 6 points to 5. |
| `osi-tcp-ip-mapping` | 5 | 5 | PMLC | 2 | 2 | Nothing dropped; v1 c2 (why the top three collapse) merged into the mechanism point, v1 c4 (five-layer compromise) became the connection point. |
| `peer-entities` | 5 | 5 | PMLC | 2 | 2 | Nothing dropped; v1 c1 (definition) and c2 (no direct exchange) merged into the mechanism point; v1 c5 (type versus invocation) kept as the limits point. |
| `physical-layer` | 6 | 5 | PMLC | 2 | 2 | v1 c4 (specification list) folded into the problem point; v1 c6 (NIC) folded into the connection point. v1 c2's 'fault notification and quality-of-service parameters' come from X.200 clause 7.7.3, which the cache does not include, so they are dropped. 6 points to 5. |
| `presentation-layer` | 6 | 5 | PMLC | 2 | 2 | v1 c3 (function list) merged into c2 and c4. 6 points to 5. |
| `protocol-data-unit` | 6 | 5 | PMLC | 2 | 2 | v1 c1 and c2 merged into one mechanism definition; v1 c6 (trailers) folded into c3; a limits point on the opacity rule's consequence added from the Wikipedia suite article. 6 points to 5. |
| `routing-and-relaying` | 6 | 5 | PMLC | 2 | 2 | v1 c2 (first-listed function) folded into the limits point. 6 points to 5. |
| `service-access-point` | 5 | 4 | PMLC | 1 | 1 | v1 c2 (local to one system) and c3 (SAP-address) merged; the attachment rules of v1 c4 folded into c2. 5 points to 4; the sources support no separate fifth point at black-box level. |
| `service-protocol-interface` | 5 | 5 | PMLC | 2 | 2 | Nothing dropped; v1 c1 and c2 (definitions) merged into one mechanism point, v1 c4 (interface) split between c1 and the limits point. |
| `session-layer` | 5 | 5 | PMLC | 2 | 2 | 'Activity management' dropped from v1 c2 because the cached X.200 extract does not define it (only token management and synchronisation are in 7.3.1). |
| `tcp-ip-model` | 6 | 5 | PMLC | 2 | 2 | v1 c6 (link layer loosely specified) folded into the limits point. 6 points to 5. |
| `transport-layer` | 6 | 5 | PMLC | 2 | 2 | v1 c4 (function list) dropped as a list of names; v1 c6 (TCP and UDP) folded into the connection point. 6 points to 5. |

## Three full examples, old beside new

### Encapsulation and decapsulation (`encapsulation`)

**Version 1**

- `c1` (point): Describes the sending direction: at each layer the unit from above becomes the SDU, the layer adds its PCI (header and/or trailer) to make its PDU and passes it down, until the physical layer transmits bits
- `c2` (point): Describes the receiving direction: each layer strips and interprets its own PCI and hands the SDU up, so the original data is consumed only at the top
- `c3` (point): Explains why it follows from layering: PCI is for the peer, and the layer below treats the whole PDU from above as opaque data, so one layer's control information never depends on another's format
- `c4` (point): Explains the relay case: an intermediate system decapsulates only up to its relay layer (a router removes the link header, examines and modifies the network header, and adds a new link header) and never opens the layers above
- `c5` (point): Gives the overhead consequence: each layer's PCI consumes part of the maximum unit size below (for example a 1500-byte MTU less 20-byte IP and 20-byte TCP headers leaves 1460 bytes of payload)
- `c6` (point): Notes that encapsulation can be recursive (tunnelling), where a whole lower-layer unit becomes the payload of another unit
- `m1` (must not): Claims a lower layer inspects or rewrites an upper layer's header as part of normal forwarding
- `m2` (must not): Claims headers are added once at the top and stay unchanged end to end

**Version 2 (proposed)**

- `c1` (problem): Explains why wrapping exists: each layer's peer needs its own control information and the layer below must be able to carry any upper-layer unit without knowing its format, so the only way to keep layers independent is for each layer to add its own information around an opaque payload rather than editing a shared header.
- `c2` (mechanism): Walks both directions with the causes: going down, the unit from above becomes the layer's SDU, the layer adds its PCI (header and/or trailer) addressed to its peer and passes the PDU down until the physical layer emits bits; coming up, each layer removes and acts on only its own PCI and hands the rest upward, so the original data is consumed only at the top.
- `c3` (mechanism): Explains the relay case: an intermediate system decapsulates only up to its relay layer, so a router strips the link header, reads and modifies the network header, and adds a fresh link header for the next hop, while the transport and application headers pass through byte-for-byte unread.
- `c4` (limits): Gives what wrapping costs and where one-to-one breaks: every layer's control information eats into the maximum unit size below (a 1500-byte MTU less 20-byte IP and 20-byte TCP headers leaves 1460 bytes), a unit may be segmented or blocked on the way, so the mapping is not always one SDU to one PDU, and tunnelling makes a whole lower-layer unit the payload of another.
- `c5` (connection): Connects it to the graph: it is the operational face of [[Layering and abstraction]], it uses the unit vocabulary of [[Protocol data unit, service data unit and control information]], and it is what makes [[Peer entities and virtual peer communication]] work, since a layer's peer finds its control information in the same place regardless of what any other layer did.
- `m1` (must not): "a lower layer reads or rewrites an upper layer's header as part of normal forwarding"
- `m2` (must not): "headers are added once at the top and stay unchanged end to end"

Prompts (v2): *scenario*: A capture of the same unit taken on both sides of a forwarding box shows some bytes changed and most unchanged. Explain which parts changed, which could not have, and what in the design guarantees that. | *what_if*: If a box in the middle of the path began rewriting the transport-level control fields of units it forwards, what in the model would it have broken, and how would the two ends notice? | *why_not*: Why does each layer add its own wrapper around an opaque payload, instead of all layers sharing one combined header in which each fills in its own fields?

### Network layer (`network-layer`)

**Version 1**

- `c1` (point): States its purpose: the means for transmission among transport entities across possibly many subnetworks, giving the transport layer independence from routing and relay considerations
- `c2` (point): Explains that it masks the differences between transmission and subnetwork technologies into one consistent service with a firm boundary to the transport layer
- `c3` (point): States that network addresses uniquely identify end systems (their transport entities) and may be independent of lower-layer addressing
- `c4` (point): Lists its characteristic functions: routing and relaying, network connections, multiplexing, segmenting and blocking, error detection and recovery, sequencing, flow control, and mapping network addresses to data-link addresses
- `c5` (point): Explains subnetworks in tandem: a path may cross several subnetworks of different quality, and the resulting service is no better than the weakest unless that subnetwork is enhanced
- `c6` (point): Gives the Internet instance: IP is the network layer, it is connectionless and gives no delivery guarantee, and a router is defined by examining the IP header
- `m1` (must not): Claims the network layer guarantees delivery
- `m2` (must not): Claims a router works at layer 2

**Version 2 (proposed)**

- `c1` (problem): Explains why the layer exists: the data link layer reaches only directly connected neighbours, so reaching a machine on another network means someone must choose a path across many links and subnetworks of different technologies; putting that here gives the transport layer independence from routing and relay considerations, which it could not have if every end system had to know the topology.
- `c2` (mechanism): Explains how it does it: each end system gets a network address, intermediate systems relay units hop by hop towards it on routing decisions made at each hop, and the layer maps the network address onto the data-link address of the next hop at every step, so differences between subnetworks are masked behind one consistent service with a firm boundary to the transport layer.
- `c3` (limits): Explains the quality limit and why: a path may cross several subnetworks in tandem with different bandwidth, delay and loss, and the layer must tolerate that variation rather than promise a quality the worst segment cannot deliver, so it need not be reliable; IP indeed gives no delivery guarantee (damaged, duplicated, out of order or lost) and leaves reliability to the layers above.
- `c4` (limits): Explains where routing lives and why not elsewhere: in this layer rather than the transport layer because only this layer is present in the relays and sees the chain of subnetworks, and rather than the data link layer because that layer's addresses and reach stop at one link; the Internet goes further and keeps routing complexity in routers so host software need not change when routing evolves.
- `c5` (connection): Connects it to the graph: it needs the [[Data link layer]]'s single-hop delivery and gives the [[Transport layer]] end-system-to-end-system transfer; [[Routing and relaying]] is its first-listed function, and a router is defined by examining this layer's header, which is why 'layer 3 device' means router.
- `m1` (must not): "the network layer guarantees delivery"
- `m2` (must not): "a router works at layer 2"

Prompts (v2): *scenario*: Traffic between two hosts crosses a satellite link and then a campus LAN. Explain what this layer does so that the endpoints see one service, and what it can and cannot promise about quality. | *what_if*: If this layer were removed and the transport layer had to reach distant machines by itself, what would every end system now have to know and do, and what in the model's design is that arrangement most determined to avoid? | *why_not*: Why does path selection live in this layer rather than in the transport layer, which after all knows both ends and what quality it needs?

### OSI as a reference, not an implementation (`osi-as-reference-not-implementation`)

**Version 1**

- `c1` (point): States that the model is a descriptive framework for coordinating standards and for teaching, not a specification of how any deployed stack is built: its service and function lists are 'architectural possibilities'
- `c2` (point): Explains the IETF position: Internet protocol development is not intended to be OSI-compliant, strict layering is an imperfect model, and implementations 'creatively break' strict layering
- `c3` (point): Gives the engineering cost of strict layering from RFC 3439: each layer's work must complete before hand-off, information lower layers could use is hidden, functionality is duplicated across layers, and more layers raise complexity and operating cost
- `c4` (point): Gives the historical critique: the ISO model slid from description into prescription (RFC 871), and the OSI protocol suite was judged too complex and too optional to interoperate, so TCP/IP won
- `c5` (point): Explains what survived and why it is useful: a shared vocabulary (layer numbers, 'layer 2 switch', 'layer 3 device') and a checklist of functions every stack must put somewhere
- `c6` (point): Gives examples of real protocols that straddle layers: TLS, GRE and other tunnelling, routing protocols carried over IP, ICMP
- `m1` (must not): Claims every real protocol belongs to exactly one OSI layer
- `m2` (must not): Claims the Internet runs the OSI protocol suite or was built to the OSI specification

**Version 2 (proposed)**

- `c1` (problem): Explains what the model is for and what it is not: a descriptive framework for coordinating standards and for teaching, whose function lists are 'architectural possibilities' that a real service or protocol may use some or all of; it was never a specification of how any deployed stack is built, and reading it as one is the error this concept guards against.
- `c2` (mechanism): Explains how the gap opens in practice: the IETF states that Internet protocol development is not intended to be OSI-compliant, that strict layering is an imperfect model for both the suite and implementations, and that implementers creatively break it because functions often involve several layers at once.
- `c3` (limits): Gives the engineering reason strict layering fails as a build plan, from RFC 3439: each layer's work must complete before hand-off, so layers cannot be optimised together; multiplexing and segmentation hide information lower layers need; functions are duplicated across layers; and each added layer raises complexity and operating cost.
- `c4` (limits): Gives the historical verdict: RFC 871 argued in 1982 that the ISO model had slid from description into prescription, and the OSI protocol suite built to it was judged too complex and too optional to interoperate, so TCP/IP won while the model survived.
- `c5` (connection): Explains what survived and why it is worth keeping: a shared vocabulary (layer numbers, 'layer 2 switch', 'layer 3 device') and a checklist of functions every stack must put somewhere, with protocols that straddle layers (TLS, GRE and other tunnelling, routing protocols carried over IP, ICMP) as the reminder that the [[Mapping between OSI and the Internet model]] is approximate and [[Layering and abstraction]] is a tool, not a law.
- `m1` (must not): "every real protocol belongs to exactly one OSI layer"
- `m2` (must not): "the Internet runs the OSI protocol suite, or was built to the OSI specification"

Prompts (v2): *scenario*: A design review rejects a proposal because 'TLS cannot sit in two layers at once'. Explain what that objection gets wrong about what the model is. | *what_if*: If a stack were built so that each layer fully finished its work before passing data on, exactly as the model draws it, what would its builders be unable to optimise, and why? | *why_not*: Why did a model that lost the protocol war remain the standard way to talk about networks, rather than being replaced by the winning suite's own layering?

## Decision

For each slug: accept (copy `inbox/criteria-v2/{slug}.md` over `concepts/{slug}.md`), edit, or reject. Version 1 stays in force until a file is copied over. Points to look at first: the `thin` point in `layer-addressing`, the two `conflicting` points carried over (`osi-tcp-ip-mapping` c3, `presentation-layer` c4), and the four-point set for `service-access-point`.
