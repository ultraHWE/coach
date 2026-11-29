---
slug: osi-as-reference-not-implementation
name: "OSI as a reference, not an implementation"
subjects: [osi-model]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[OSI reference model]]", "[[Internet (TCP/IP) model]]"]
causes: []
neighbour: ["[[Mapping between OSI and the Internet model]]", "[[Layering and abstraction]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains what the model is for and what it is not: a descriptive framework for coordinating standards and for teaching, whose function lists are 'architectural possibilities' that a real service or protocol may use some or all of; it was never a specification of how any deployed stack is built, and reading it as one is the error this concept guards against."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it is a map for talking about networks, not a blueprint anyone built the Internet from'"
  - id: c2
    slot: mechanism
    text: "Explains how the gap opens in practice: the IETF states that Internet protocol development is not intended to be OSI-compliant, that strict layering is an imperfect model for both the suite and implementations, and that implementers creatively break it because functions often involve several layers at once."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/rfc1812.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Gives the engineering reason strict layering fails as a build plan, from RFC 3439: each layer's work must complete before hand-off, so layers cannot be optimised together; multiplexing and segmentation hide information lower layers need; functions are duplicated across layers; and each added layer raises complexity and operating cost."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/rfc3439.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Gives the historical verdict: RFC 871 argued in 1982 that the ISO model had slid from description into prescription, and the OSI protocol suite built to it was judged too complex and too optional to interoperate, so TCP/IP won while the model survived."
    axes: {transfer: 1}
    must_not: false
    source: sources/osi-model/rfc871.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Explains what survived and why it is worth keeping: a shared vocabulary (layer numbers, 'layer 2 switch', 'layer 3 device') and a checklist of functions every stack must put somewhere, with protocols that straddle layers (TLS, GRE and other tunnelling, routing protocols carried over IP, ICMP) as the reminder that the [[Mapping between OSI and the Internet model]] is approximate and [[Layering and abstraction]] is a tool, not a law."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/wikipedia-osi-model.md
    source_confidence: solid
  - id: m1
    text: "every real protocol belongs to exactly one OSI layer"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/wikipedia-osi-model.md
    source_confidence: solid
  - id: m2
    text: "the Internet runs the OSI protocol suite, or was built to the OSI specification"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/wikipedia-internet-protocol-suite.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A design review rejects a proposal because 'TLS cannot sit in two layers at once'. Explain what that objection gets wrong about what the model is."
  - lens: what_if
    text: "If a stack were built so that each layer fully finished its work before passing data on, exactly as the model draws it, what would its builders be unable to optimise, and why?"
  - lens: why_not
    text: "Why did a model that lost the protocol war remain the standard way to talk about networks, rather than being replaced by the winning suite's own layering?"
---

# OSI as a reference, not an implementation

**In one breath.** The OSI model is a map for talking about networks, not a blueprint anyone built the Internet from. Treat it as vocabulary and a checklist, and stop arguing about which box a protocol "really" lives in.

**Why it exists.** The model was written to coordinate standards and, in practice, to teach. Its own text calls each layer's function list a set of architectural possibilities: a real service or protocol may use some or all of them. It never said how a deployed stack is built. Reading it as a build spec is the mistake this idea guards against, and it is a common one.

**How it works.** The gap opens the moment someone builds a real stack. The IETF has said plainly that Internet protocols are not meant to be OSI-compliant. Its router requirements call strict layering an imperfect model, for the suite and for implementations, and say implementers creatively break it because real functions span several layers. Internet architects give the engineering reasons. Each layer must finish before handing off, so layers cannot be optimised together. Multiplexing and segmentation hide information lower layers need. Functions get duplicated. Every extra layer adds complexity and running cost. History settled the rest. Early on, an ARPANET designer complained that the OSI model had slid from describing into prescribing. The OSI protocol suite built to it turned out too complex and too full of options to interoperate, and TCP/IP won.

**Where it breaks.** What survived is worth keeping: shared words like "layer 2 switch" and "layer 3 device", and a checklist of jobs every stack must put somewhere. But real protocols straddle layers. TLS has transport and presentation traits. GRE and other tunnels carry one layer inside another. Routing protocols ride over IP yet steer forwarding, and ICMP is carried by IP yet counts as part of it. So the [[Mapping between OSI and the Internet model]] is approximate, and [[Layering and abstraction]] is a tool, not a law. If a review rejects a design because "TLS cannot sit in two layers", the review has the model wrong.

**Nearest thing you already know.** It is like a reference architecture diagram for a cloud system: everyone points at it, nobody deploys it as drawn. The analogy stops at authority: a company can enforce its reference architecture, while nobody enforces the OSI model on the Internet, and the IETF explicitly declined to.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [RFC 1812](sources/osi-model/rfc1812.md)
- [RFC 3439](sources/osi-model/rfc3439.md)
- [RFC 871](sources/osi-model/rfc871.md), from 1982, on description versus prescription
- [Wikipedia: Internet protocol suite](sources/osi-model/wikipedia-internet-protocol-suite.md)
- [Wikipedia: OSI model](sources/osi-model/wikipedia-osi-model.md)
