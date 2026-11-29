---
slug: session-layer
name: "Session layer"
subjects: [osi-model]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Transport layer]]"]
causes: []
neighbour: ["[[Presentation layer]]", "[[Transport layer]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains the problem it addresses: once two applications can exchange bytes reliably they still need to organise a dialogue (whose turn it is, where they are in a long piece of work, how to resume after a failure, how to end without losing data), and the transport layer knows nothing of that structure, so the model gives dialogue management its own layer between transport and presentation."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it manages the conversation: whose turn it is, checkpoints, and a tidy goodbye'"
  - id: c2
    slot: mechanism
    text: "Explains its distinctive services and what each is for: tokens that control whose right it is to use a service (turn-taking in half-duplex mode), synchronisation points the two sides can define, identify and resynchronise to, and orderly release as distinct from abort, so that a long exchange can be structured and resumed."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the relation to transport connections and why it is useful: a session is mapped one-to-one onto a transport connection at any instant, but their lifetimes differ, so one transport connection can carry several consecutive sessions and a session can hide the failure of a transport connection from the layer above, which the textbook view calls the layer's main objective."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/cnp3-reference-models.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "States what it does not do: there is no peer flow control in the session layer (it applies back pressure through the transport layer's flow control), it does no end-to-end error recovery, and in connectionless mode its only function is mapping transport addresses to session addresses."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: it sits on the [[Transport layer]] and serves the [[Presentation layer]]; the Internet suite has no session protocol, its functions went partly into TCP (connection establishment and graceful close) and partly into application protocols, which is why the Internet's transport and application layers each absorb some of OSI's session."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/rfc1812.md
    source_confidence: solid
  - id: m1
    text: "the session layer does end-to-end flow control or error recovery"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m2
    text: "TCP/IP has a distinct session-layer protocol that logs users in and out"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/rfc1812.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A long transfer's underlying connection drops halfway and the two sides resume from the last agreed point without resending everything. Explain which services of this layer make that possible and how."
  - lens: what_if
    text: "If the fifth layer's services vanished from the model, where would an application that needs turn-taking and checkpoints have to put that logic, and what does the Internet suite's history say about that?"
  - lens: why_not
    text: "Why does the model give dialogue control its own layer rather than folding checkpoints and turn-taking into the transport connection, which already tracks state at both ends?"
---

# Session layer

**In one breath.** Layer 5 manages the conversation: whose turn it is, checkpoints in a long piece of work, and a tidy goodbye. The Internet never built one; TCP and the applications took over its jobs.

**Why it exists.** Once two applications can swap bytes reliably, they still need to organise a dialogue. Whose turn is it? How far through a long transfer are we? How do we resume after a failure? How do we end without losing data? The [[Transport layer]] knows nothing of that structure; it just moves bytes. So the model gives dialogue management its own layer, between transport and the [[Presentation layer]].

**How it works.** It sets up a session connection, keeps the exchange orderly while it runs, and releases it without losing data, which is different from an abort. Three services make it distinctive. Tokens say whose right it is to use a service, which is how turn-taking works in half-duplex mode. Synchronisation points are markers both sides can define, identify and roll back to. Activities group a dialogue into logical units of work. A session maps one-to-one onto a transport connection at any moment, but their lifetimes differ. One transport connection can carry several sessions in a row, and a session can hide a transport failure from the layer above: the connection drops, a new one comes up, and both sides resume from the last agreed point. Textbooks call that hiding the layer's main purpose.

**Where it breaks.** It does no flow control between peers; it pushes back through the transport layer's flow control instead. It does no end-to-end error recovery. In connectionless mode its only job is mapping transport addresses to session addresses. And there is no session protocol in the Internet suite at all. TCP took connection setup and graceful close; application protocols took the rest. So "TCP/IP has a session layer that logs users in and out" is wrong, even though popular descriptions put logon in the session layer.

**Nearest thing you already know.** It is like resumable uploads: the client and server agree on checkpoints, and after a dropped connection they carry on from the last one. The analogy breaks on placement: resumable uploads are built into one application protocol, while OSI wanted a single shared layer to offer them to every application.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [RFC 1812](sources/osi-model/rfc1812.md)
