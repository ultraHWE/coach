---
slug: application-layer
name: "Application layer"
subjects: [osi-model]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Presentation layer]]"]
causes: []
neighbour: ["[[Presentation layer]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why the model needs a top layer at all: the application process (the program) lives outside OSI, so something inside the model must stand for the part of it that communicates; the application layer is that sole point of entry, which is why it has no boundary above it and offers no service upward."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the layer the program itself talks to; there is nothing above it'"
  - id: c2
    slot: mechanism
    text: "Explains the cut between the application process and the application entity: the entity is only the communication-relevant part of the program (a reservation site has an HTTP entity and a database-protocol entity, but the reservation logic belongs to neither), and one process may have several entities."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/wikipedia-osi-model.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the layer's content by subtraction: it holds every communication function the six lower layers do not already perform, including functions carried out by people and the pre-knowledge an entity must keep about how its peers can be reached, which is why anything that depends on what the data means lands here rather than lower."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains where the layer stops: it is not the program and not the user interface, so what a browser renders or how a database stores a booking is outside OSI, and the model's own function list is only 'architectural possibilities', which makes this the least pinned-down of the seven layers."
    axes: {accuracy: 0.5, transfer: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Places it in the graph: it relies on the [[Presentation layer]] for how data is encoded while owning what the data means; the Internet suite has no such split, so its single application layer (HTTP, SMTP, DNS) absorbs presentation and part of session, which is why 'layer 7' maps only loosely onto Internet protocols."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: m1
    text: "the application layer is the user's program itself, for example the whole browser"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m2
    text: "the application layer offers a service to a layer above it"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A booking site runs HTTP towards browsers and a database protocol towards its storage back end, and a reviewer insists the whole site is 'layer 7'. Say which parts the model would place in the top layer, which it would leave outside, and what rule decides."
  - lens: what_if
    text: "If the Internet suite had copied the model and split data representation out of its single top layer, what would HTTP have had to hand over to its new neighbour, and what would it keep?"
  - lens: why_not
    text: "Why does the model stop short of taking the whole program into the top layer, when doing so would make 'layer 7' a far simpler thing to point at?"
---

# Application layer

**In one breath.** Layer 7 is the part of your program that talks to the network, not the program itself. HTTP, SMTP and DNS live here; your booking logic and your UI do not.

**Why it exists.** The program sits outside the model. OSI does not care how you store a booking or draw a page. But something inside the model has to stand for the slice of the program that communicates, and that is the application layer. It is the only door from a program into the stack. So nothing sits above it, and it offers no service upward. Every other layer has a layer above it as its customer; this one has the program.

**How it works.** The layer is made of application entities: the communication-facing parts of a program. A booking site might have two, one speaking HTTP to browsers and one speaking a database protocol to its storage. Neither knows anything about bookings; that logic stays in the program. One program can have several entities. An entity finds and authorises its partner, agrees on quality of service, who handles error recovery, security and which abstract syntaxes to use. Then it exchanges data through the [[Presentation layer]], which owns how the data is encoded while this layer owns what it means. What goes in the layer is defined by subtraction: every communication function the six layers below do not already do. That includes steps done by people, and the pre-knowledge an entity keeps about how its peers can be reached.

**Where it breaks.** It is the least pinned-down of the seven layers. The model's own function list is a set of possibilities, not a spec. People call the whole browser "layer 7", which is wrong: what the browser renders, or how the database stores the booking, is outside OSI. The Internet blurs it further. The [[Internet (TCP/IP) model]] has one application layer that also swallows presentation and part of session, so HTTP or DNS maps onto layer 7 only loosely.

**Nearest thing you already know.** An application entity is to the program what an HTTP client library is to your service: the part that speaks the wire protocol, with the business logic wrapped around it. Where it stops: your client library usually encodes its own bytes too, whereas OSI hands encoding down to the layer below.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [RFC 1122](sources/osi-model/rfc1122.md)
