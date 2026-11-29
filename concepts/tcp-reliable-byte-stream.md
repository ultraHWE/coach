---
slug: tcp-reliable-byte-stream
name: "TCP: the reliable byte-stream service"
subjects: [internet-transport]
kind: protocol
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[Internet (TCP/IP) model]]"]
requires: ["[[Transport layer]]", "[[Connection-mode and connectionless-mode service]]", "[[Network layer]]", "[[Ports and demultiplexing]]"]
causes: ["[[Head-of-line blocking]]"]
neighbour: ["[[UDP: the datagram service]]", "[[QUIC]]"]
same_principle: ["[[End-to-end versus hop-by-hop functions]]"]
analogy:
  - target: "[[Numbered registered letters]]"
    breaks_where: "a letter is a unit with edges, whereas TCP numbers bytes and may split or merge what the sender wrote; and the post office never slows the writer down, whereas TCP does"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why TCP exists: IP delivers datagrams that may be lost, duplicated, reordered or corrupted, and most applications want a conversation they can trust, so the two end hosts have to turn best-effort datagrams into an ordered, loss-free stream once, rather than every application rebuilding that itself"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the post is unreliable, so the two ends number what they send and resend whatever goes missing'"
  - id: c2
    slot: mechanism
    text: "Describes the service and how it is kept: a connection-oriented, bidirectional byte stream with no message boundaries, carried as segments inside IP datagrams, where loss is detected because every byte is numbered, corruption because every segment is checksummed, and both are repaired by retransmission from the sender's copy"
    axes: {accuracy: 1, mechanism: 1}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States what the abstraction costs: the stream has no record boundaries, so an application's writes and reads need not line up; every byte waits behind any earlier byte still missing; and connection setup, per-connection state and congestion control add latency and overhead that a one-shot exchange or a live media flow may not want"
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Places it in the graph: it lives only in the end systems, because routers forward its segments without keeping any connection state, it needs the connectionless network layer beneath it and port numbers to name the program, and HTTP, SMTP, SSH and most wide-area applications are built on it"
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: m1
    text: "'routers keep TCP connection state and retransmit lost segments on its behalf'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: m2
    text: "'TCP preserves message boundaries, so one send call arrives as one receive call'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A capture shows a server writing 100 bytes, then 100, then 100, but the client's single read returns 300 bytes. Explain what happened on the way and why the protocol counts that as correct."
  - lens: what_if
    text: "If IP suddenly delivered every datagram exactly once and in order, which parts of this protocol's job would remain and which could be dropped? Justify each."
  - lens: why_not
    text: "Why is the repair of losses done by the two end hosts rather than by the boxes along the path that actually drop the packets?"
---

# TCP: the reliable byte-stream service

**In one breath.** TCP gives two programs a pipe of bytes that arrive in order, with nothing missing, in both directions, on top of an IP network that guarantees none of that. Most of the internet's applications sit on it.

**Why it exists.** IP delivers datagrams that may be lost, duplicated, reordered or corrupted. Most applications want a conversation they can trust. Rather than every application rebuilding reliability, the two end hosts do it once: they turn best-effort datagrams into an ordered, loss-free stream. HTTP, SMTP, SSH and most wide-area applications are built on that.

**How it works.** Two hosts set up a connection. The application writes bytes; TCP cuts them into segments as it sees fit, and each segment travels in one IP datagram across the [[Network layer]]. Every byte is numbered, so the receiver spots gaps and duplicates. Every segment carries a checksum, so the receiver spots corruption. Either way the fix is the same: the sender resends from its copy. All of the connection state lives in the two hosts; routers forward the segments without knowing a connection exists. [[Ports and demultiplexing]] tell the receiving host which program the bytes are for.

**Where it breaks.** It is a stream, not messages. Three writes of 100 bytes can come out as one read of 300, so the application has to mark its own boundaries. Every byte waits behind any earlier byte still missing, which is [[Head-of-line blocking]]. And you pay for setup: a round trip before data, per-connection state, and the sender's self-imposed congestion control. A one-shot query or live audio may not want any of that, which is why [[UDP: the datagram service]] exists and why [[QUIC]] reshaped the same service.

**Nearest thing you already know.** It is numbered registered letters: number everything, and resend whatever does not get signed for. The analogy stops twice: a letter is a unit with edges, while TCP numbers bytes and may split or merge what you wrote; and the post office never slows the writer down, while TCP does.

## Notes

No user notes yet. The registered-letters analogy is text only; its target is not a concept. RFC 9293 states the service as "a reliable, in-order, byte-stream service". RFC 1122's architectural assumption that routers keep no connection state is what makes TCP [[End-to-end versus hop-by-hop functions]] by construction.

## Sources

- [RFC 9293](sources/internet-transport/rfc9293.md)
- [CNP3: TCP](sources/internet-transport/cnp3-tcp.md)
- [RFC 1122](sources/osi-model/rfc1122.md)
