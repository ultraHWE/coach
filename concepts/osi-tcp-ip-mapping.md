---
slug: osi-tcp-ip-mapping
name: "Mapping between OSI and the Internet model"
subjects: [osi-model]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: conflicting
is_a: []
part_of: []
requires: ["[[Internet (TCP/IP) model]]", "[[OSI reference model]]"]
causes: []
neighbour: ["[[OSI as a reference, not an implementation]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why a mapping is needed and why it is approximate: the two models cut by different principles (OSI by narrowly separated function, the Internet by operating scope), so layers do not line up one-to-one and any mapping is a translation between vocabularies, not an identity."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/wikipedia-osi-model.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the top three OSI layers collapse into one, the bottom two collapse into one, the middle two match'"
  - id: c2
    slot: mechanism
    text: "Gives the agreed core and the reason for the collapse at the top: Internet application = OSI application + presentation (+ some or most of session); Internet transport = OSI transport (+ some session establishment and close); internet layer = a subset of OSI network; link = OSI data link (and arguably physical); the top three collapse because the Internet suite treats formatting and dialogue control as the business of libraries and application protocols, not of separate protocols."
    axes: {mechanism: 1, accuracy: 1}
    must_not: false
    source: sources/osi-model/rfc1812.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Names where the sources disagree and why that matters: RFC 1122 says application = presentation + application, RFC 1812 adds some session functions to both application and transport, Wikipedia says 'most of' session, and authors differ on whether the link layer includes OSI layer 1; the disagreement is itself the lesson that there is no authoritative mapping."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/wikipedia-internet-protocol-suite.md
    source_confidence: conflicting
  - id: c4
    slot: limits
    text: "Gives the protocols that resist placement and why: ICMP is carried by IP like a transport yet counts as part of the internet layer; routing protocols run over IP, so the IETF calls them application while Tanenbaum puts them with IP because they inform forwarding; TLS has transport and presentation characteristics; placement depends on whether you classify by what carries a protocol or by what it does."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/wikipedia-internet-protocol-suite.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: the five-layer teaching stack (physical, data link, network, transport, application) is a textbook compromise found in neither standard, built so the lower layers of the [[OSI reference model]] and the upper layers of the [[Internet (TCP/IP) model]] can be taught together; it is useful as long as one remembers [[OSI as a reference, not an implementation]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/cnp3-reference-models.md
    source_confidence: solid
  - id: m1
    text: "there is one exact, authoritative one-to-one mapping between the two models"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/wikipedia-internet-protocol-suite.md
    source_confidence: solid
  - id: m2
    text: "the OSI network layer and the internet layer are identical in scope"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/wikipedia-osi-model.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A colleague's diagram draws the Internet suite as seven boxes with TCP in box 4, IP in box 3 and HTTP in box 7, and calls it exact. Say what is defensible in that picture and what is not."
  - lens: what_if
    text: "If the Internet suite had kept a separate dialogue-control layer the way the OSI model does, which parts of TCP and of HTTP would have had to move, and why does the suite not bother?"
  - lens: why_not
    text: "Why do textbooks teach a five-layer stack that appears in neither standard, rather than teaching one of the two real models as written?"
---

# Mapping between OSI and the Internet model

**In one breath.** The top three OSI layers collapse into one Internet application layer, the bottom two collapse into the link layer, and transport and network roughly match. Roughly is the important word.

**Why it exists.** Engineers use OSI layer numbers to talk about Internet protocols every day, so they need a translation. But the two models cut by different principles. OSI separates functions narrowly. The [[Internet (TCP/IP) model]] groups protocols by how far they reach: the application, the host-to-host path, the internetwork, the local link. So the layers do not line up one to one. Any mapping is a translation between vocabularies, not an identity.

**How it works.** The core everyone agrees on goes like this. Internet application covers OSI application and presentation, plus some or most of session. Internet transport is OSI transport, plus some session work such as connection setup and graceful close. The internet layer does a subset of what the OSI network layer does. The link layer matches data link, and arguably physical too. The top collapses because the Internet treats data formatting and dialogue control as the business of libraries and application protocols, not separate protocols. Textbooks often teach a five-layer hybrid: physical, data link, network, transport, application. It appears in neither standard. It exists so the lower layers of the [[OSI reference model]] and the upper Internet layers can be taught together.

**Where it breaks.** The sources do not agree. The host requirements say Internet application equals presentation plus application. The router requirements add some session functions to both application and transport. Wikipedia says "most of" session. Authors differ on whether the link layer includes OSI layer 1 at all. That disagreement is itself the lesson: there is no authoritative mapping. Some protocols resist placement. ICMP rides inside IP like a transport, yet counts as part of the internet layer. Routing protocols run over IP, so the IETF calls them application; Tanenbaum puts them with IP because they steer forwarding. TLS has transport and presentation traits. Where a protocol lands depends on whether you classify it by what carries it or by what it does, which is why [[OSI as a reference, not an implementation]] matters.

**Nearest thing you already know.** It is like translating between two languages that carve up colours differently: most words have a clean match, a few need a phrase. The analogy breaks because translators eventually settle on a standard dictionary, and here nobody has.

## Notes

Source conflict: RFC 1122 (1989) says the Internet application layer 'essentially combines' OSI presentation and application; RFC 1812 (1995) repeats that and adds that it 'also includes some of the function relegated to the Session Layer' and that the transport layer 'incorporates some of OSI's Session Layer establishment and destruction functions'; the Wikipedia OSI article says 'most of the session layer'. On the bottom, the CNP3 textbook says the link layer 'combines the functions of the physical and datalink layers', while the Wikipedia Internet-protocol-suite article reports that authors disagree whether the link layer covers physical-layer issues at all. The concept records the disagreement rather than choosing.

## Sources

- [RFC 1812](sources/osi-model/rfc1812.md)
- [Wikipedia: Internet protocol suite](sources/osi-model/wikipedia-internet-protocol-suite.md)
- [CNP3 open textbook: The reference models](sources/osi-model/cnp3-reference-models.md)
- [Wikipedia: OSI model](sources/osi-model/wikipedia-osi-model.md)
