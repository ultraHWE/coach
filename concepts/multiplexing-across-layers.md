---
slug: multiplexing-across-layers
name: "Multiplexing and splitting between layers"
subjects: [osi-model]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Service access point]]", "[[Protocol data unit, service data unit and control information]]"]
causes: []
neighbour: ["[[Addressing at each layer]]", "[[Service access point]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why multiplexing exists: lower-layer connections and attachments are scarce or costly (one network attachment, one data link, one network connection) while the layer above has many conversations, so several upper connections must share one lower connection; the reverse, one upper connection spread over several lower ones (splitting), is needed when one lower connection is not enough."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'several conversations share one pipe, and a label on each unit says which conversation it belongs to'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism and its one requirement: the multiplexing layer's control information must carry a connection or SAP identifier so the receiving peer can demultiplex, because the lower layer delivers everything on the shared connection to one place; port numbers and LLC DSAP/SSAP are that identifier."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/wikipedia-ieee-802-2.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains that it is a generic layer function, not a transport-only trick: transport connections over network connections, network connections over data links, several network protocols over one LLC, each for the same reason of cost and use of resources."
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Gives the cost RFC 3439 names and the burden splitting adds: multiplexing hides per-flow information that lower layers might use to optimise, and splitting obliges the receiving peer to recombine units that arrived over different lower connections."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/rfc3439.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: the identifier it needs is the address of a [[Service access point]], which is why [[Addressing at each layer]] and multiplexing are two sides of one design, and the sharing it allows is why one [[Network layer]] address can serve many [[Transport layer]] conversations."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m1
    text: "multiplexing is a transport-layer thing done with port numbers only"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two browser tabs and a mail client are all sending at once through one network attachment. Walk through how the units are kept apart on the way out and sorted on the way in."
  - lens: what_if
    text: "If a lower layer could spread one upper conversation across two of its own links, what must the upper layer's peer do on receipt that it did not have to do before, and why?"
  - lens: why_not
    text: "Why does the model make each layer carry its own sorting identifier, rather than giving every conversation its own lower-layer connection, which would avoid sorting altogether?"
---

# Multiplexing and splitting between layers

**In one breath.** Several conversations share one pipe, and a label on each unit says which conversation it belongs to. People think of ports, but every layer can do it.

**Why it exists.** Lower-layer connections are scarce or costly. A machine has one network attachment, one data link, perhaps one network connection, while the layer above has many conversations going at once. So several upper connections have to share one lower connection. Sometimes the problem runs the other way: one lower connection is not enough for one upper connection, so the upper one is spread over several. That is splitting.

**How it works.** On the way out, the multiplexing layer puts an identifier in its own header, saying which upper connection or attachment point this unit belongs to. The lower layer delivers everything on the shared connection to one place, so on arrival the peer reads that identifier and hands each unit to the right entity above. That sorting is demultiplexing. Port numbers do this for the [[Transport layer]], which is how one [[Network layer]] address serves many conversations. The LLC address fields do it for several network protocols over one link. Transport connections over network connections, network connections over data links: same function, same reason, different layers. The identifier is the address of a [[Service access point]], which is why [[Addressing at each layer]] and multiplexing are two sides of one design. It travels in the layer's control information, as described in [[Protocol data unit, service data unit and control information]].

**Where it breaks.** Multiplexing hides information. Once many flows share one lower connection, the lower layer cannot tell them apart and cannot optimise for any one of them; Internet architects list this among the costs of layering. Splitting has its own bill: the receiving peer must recombine units that arrived over different lower connections. And the common mistake is to treat multiplexing as a transport-only trick done with ports. It is a generic layer function.

**Nearest thing you already know.** A company post room: one van brings all the mail, and the name on each envelope says which desk it goes to. The analogy breaks on splitting: no post room spreads one letter over several vans and glues it back together, yet a splitting layer does exactly that.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [Wikipedia: IEEE 802.2](sources/osi-model/wikipedia-ieee-802-2.md)
- [RFC 3439](sources/osi-model/rfc3439.md)
