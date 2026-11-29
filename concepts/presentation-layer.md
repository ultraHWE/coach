---
slug: presentation-layer
name: "Presentation layer"
subjects: [osi-model]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: conflicting
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Session layer]]"]
causes: []
neighbour: ["[[Application layer]]", "[[Session layer]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains the problem: machines store integers, floating point and characters differently, so two application entities need a common representation on the wire; the presentation layer provides it and so gives applications syntax independence, letting each side keep its own local format."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/cnp3-reference-models.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'agrees the format the two sides use on the wire so each can keep its own local format'"
  - id: c2
    slot: mechanism
    text: "Explains the three syntaxes and who owns which: the application entities choose the abstract syntax (what the data is); the presentation entities negotiate a transfer syntax (how it is encoded for transfer) and transform between it and each system's local concrete syntax, which is outside OSI; an abstract syntax paired with a transfer syntax is a presentation context, and whether any transformation actually happens does not change the protocol."
    axes: {mechanism: 1, accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where it stops: it preserves information content and chooses encoding but has no role in deciding what data is sent or what it means, and in connectionless mode the transfer syntax can only be selected, not negotiated."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Names the disagreement about encryption: textbooks and Wikipedia place encryption here, while X.200 lists only transfer-syntax negotiation, representation transformation (including compression) and use of session services, and defers security to X.800 as a cross-layer matter; a strong answer says which reading it follows and why."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: conflicting
  - id: c5
    slot: connection
    text: "Connects to the graph: it uses the [[Session layer]] and serves the [[Application layer]]; in the Internet suite this work lives inside application protocols and libraries (MIME, XDR under NFS) with no separate layer, which is why the Internet's single application layer maps onto OSI's top two."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/wikipedia-internet-protocol-suite.md
    source_confidence: solid
  - id: m1
    text: "HTTP is a presentation-layer protocol"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: m2
    text: "the presentation layer decides what data the application sends, not just how it is encoded"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A big-endian mainframe and a little-endian PC exchange a database record and both read it correctly. Explain what the sixth layer contributed and what it deliberately stayed out of."
  - lens: what_if
    text: "If this layer were removed from the model, where in a protocol stack would its work reappear, and what does the Internet suite's experience say about that?"
  - lens: why_not
    text: "Why does the model separate the agreement on how data is encoded on the wire from the agreement on what the data means, rather than letting the application protocol settle both?"
---

# Presentation layer

**In one breath.** Layer 6 agrees the format the two sides use on the wire, so each can keep its own local format. It decides how the data is encoded, never what the data says.

**Why it exists.** Machines store things differently. One uses 32-bit integers, another 64; one is big-endian, the other little-endian; character codes differ, and structured records are worse. Two programs exchanging a database record need a common representation in transit. The presentation layer provides it, so each application is free of the problem and keeps its own local format. The standard calls this syntax independence.

**How it works.** Three syntaxes are in play, owned by different parties. The [[Application layer]] entities choose the abstract syntax: what the data is. The presentation entities negotiate a transfer syntax: how it is encoded for the trip. Each side then translates between the transfer syntax and its own local concrete syntax, which stays outside OSI. One abstract syntax paired with one transfer syntax is a presentation context. Whether any translation actually happens changes nothing in the protocol; if both sides already match, the work is nil. Compression is allowed here as a transformation. Below, the layer uses the [[Session layer]] for the conversation itself.

**Where it breaks.** It has no say in what data is sent or what it means; it only preserves the information content. In connectionless mode the transfer syntax can only be picked, not negotiated, because there is no exchange to negotiate in. The Internet has no such layer at all. The same work lives inside application protocols and libraries, such as MIME for mail or XDR under NFS. So HTTP is not a presentation-layer protocol, and the Internet's single application layer covers OSI's top two. Encryption is the classic dispute. Textbooks and Wikipedia put it here. The standard itself lists only syntax negotiation, transformation and compression, and treats security as a cross-layer matter. Say which reading you follow.

**Nearest thing you already know.** It is content negotiation plus serialisation: two services agree on JSON or protobuf, and each turns its own objects into that and back. The analogy breaks because your serialisation code sits inside your application, whereas OSI makes it a separate layer the application only names a syntax to.

## Notes

Source conflict: the cached Wikipedia article (and many textbooks) list data encryption and decryption as presentation-layer functions. X.200 clause 7.2.4 lists only transfer-syntax negotiation, representation transformation including compression, and use of session services; clause 5.1.3 defers security to X.800 (ISO 7498-2), where security services are placed across several layers and clause 7.1.3.2 puts agreement on security aspects in the application layer. The criteria follow X.200 and record the disagreement in c4.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [CNP3 open textbook: The reference models](sources/osi-model/cnp3-reference-models.md)
- [Wikipedia: Internet protocol suite](sources/osi-model/wikipedia-internet-protocol-suite.md)
- [RFC 1122](sources/osi-model/rfc1122.md)
