---
slug: udp-datagram-service
name: "UDP: the datagram service"
subjects: [internet-transport]
kind: protocol
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[Internet (TCP/IP) model]]"]
requires: ["[[Transport layer]]", "[[Connection-mode and connectionless-mode service]]", "[[Network layer]]", "[[Ports and demultiplexing]]"]
causes: []
neighbour: ["[[TCP: the reliable byte-stream service]]", "[[QUIC]]", "[[The transport checksum]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why a nearly empty transport protocol exists at all: IP reaches a host, not a program on it, so something must add ports (and an integrity check) with as little else as possible, for applications that cannot afford or do not want connection setup, ordering and retransmission"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/rfc768.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a postcard: cheap, no reply expected, might not arrive, but it gets to the right desk'"
  - id: c2
    slot: mechanism
    text: "Describes the service: each send becomes one datagram carried in one IP packet, message boundaries are preserved, there is no connection state, no acknowledgement, no ordering and no duplicate suppression, and a datagram that fails its checksum is discarded rather than delivered"
    axes: {accuracy: 1, mechanism: 1}
    must_not: false
    source: sources/internet-transport/rfc768.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what the application now has to do for itself: detect loss and duplicates, reorder, keep messages small enough to avoid IP fragmentation, and above all limit its own sending rate, because nothing in UDP stops a sender from flooding the path and contributing to congestion collapse"
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc8085.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Names where it fits: DNS, RPC, real-time voice and video, games and QUIC use it because a late unit is worth less than a dropped one or because the application handles loss better itself; it depends on the same ports and the same IP service as TCP and is the connectionless half of the Internet transport pair"
    axes: {structure: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/cnp3-udp.md
    source_confidence: solid
  - id: m1
    text: "'UDP is unreliable because it has no checksum'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc768.md
    source_confidence: solid
  - id: m2
    text: "'UDP is always faster than TCP, so it is the right choice whenever speed matters'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc8085.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A voice call sounds fine with one packet in a hundred missing, but the same call pushed through a reliable stream stutters badly. Explain what the datagram service lets the application do that the stream did not."
  - lens: what_if
    text: "If the designers had added acknowledgements and retransmission to this protocol but kept it connectionless, what else would they have been forced to add, and what would it have lost?"
  - lens: why_not
    text: "Why does the Internet have a transport protocol that adds almost nothing on top of IP, instead of letting such applications use IP directly?"
---

# UDP: the datagram service

**In one breath.** UDP is the thinnest possible layer over IP: it adds ports and a checksum and nothing else. You send a message, it goes, and if it gets lost nobody tells you.

**Why it exists.** IP reaches a host, not a program on it. Something has to add ports, and an integrity check, while adding as little else as possible. Some applications cannot afford, or do not want, connection setup, ordering and retransmission. A DNS query, a game update or a slice of live audio is worth more dropped than late.

**How it works.** Each send becomes one datagram in one IP packet, behind an 8-byte header: source port, destination port, length, checksum. Message boundaries survive: one send arrives as one receive. There is no connection, so no setup round trip and almost no per-flow state in the hosts. There are no acknowledgements, no ordering and no duplicate suppression. A datagram that fails [[The transport checksum]] is dropped rather than handed up. So "unreliable" means "may be lost or reordered", not "may be garbage". It uses the same [[Ports and demultiplexing]] and the same [[Network layer]] as TCP.

**Where it breaks.** Everything UDP leaves out, the application now owns. It must detect loss and duplicates and reorder if it cares. It must keep messages below the path MTU so IP does not fragment them. Above all it must limit its own sending rate. UDP has no congestion control, and a sender that ignores the network can help drive a path into collapse. Nor is UDP automatically faster: it is only faster if your application avoids the waiting that TCP would have done. Typical users are short request-reply protocols like DNS and RPC, games, interactive voice and video, and [[QUIC]], which builds a full reliable transport on top.

**Nearest thing you already know.** It is a postcard: cheap, no reply expected, might not arrive, but it gets to the right desk. The analogy stops because a postcard sender cannot hurt the postal system, while a UDP sender that blasts away can congest the path for everyone, so it still has to pace itself. Contrast [[TCP: the reliable byte-stream service]], which does that pacing for you.

## Notes

No user notes yet. RFC 768 calls the protocol transaction-oriented, with delivery and duplicate protection not guaranteed. RFC 8085 sets out the application's obligations.

## Sources

- [RFC 768](sources/internet-transport/rfc768.md)
- [RFC 8085](sources/internet-transport/rfc8085.md)
- [CNP3: UDP](sources/internet-transport/cnp3-udp.md)
