---
slug: quic
name: "QUIC"
subjects: [internet-transport]
kind: protocol
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[Internet (TCP/IP) model]]"]
requires: ["[[UDP: the datagram service]]", "[[TCP: the reliable byte-stream service]]", "[[Head-of-line blocking]]"]
causes: []
neighbour: ["[[TCP: the reliable byte-stream service]]", "[[TCP three-way handshake]]", "[[Mapping between OSI and the Internet model]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what QUIC set out to fix in TCP as deployed: a round trip for the handshake and more for TLS on top, head-of-line blocking across multiplexed requests, a connection pinned to one address pair that dies when a phone changes network, and a cleartext header that middleboxes inspect and so freeze, which made TCP itself nearly impossible to change"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9000.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a new reliable transport built inside UDP packets so it could ship in a browser instead of waiting for every operating system'"
  - id: c2
    slot: mechanism
    text: "Describes the design: a connection-oriented transport carried in UDP datagrams so it can be deployed in applications and pass existing networks; the TLS 1.3 handshake fused into the transport handshake so one round trip (or none, with prior state) yields both keys and transport parameters; many independent ordered streams with per-stream reliability and flow control; and connection identifiers so a connection survives a change of address"
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9000.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the costs: it reimplements reliability and congestion control outside the kernel (CPU and deployment burden), must validate addresses to stop UDP amplification, hides headers from operators who used them for diagnosis, and where UDP is blocked or throttled it can only fall back to TCP"
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc9000.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Places it: a neighbour of TCP offering the same reliable, congestion-controlled service in a different shape, dependent on UDP for ports and transit, the reason HTTP/3 does not stall on one loss, and a protocol that sits in neither reference model's transport box cleanly because it also does what TLS and the session layer did"
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc9114.md
    source_confidence: solid
  - id: m1
    text: "'QUIC is unreliable because it runs over UDP'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9000.md
    source_confidence: solid
  - id: m2
    text: "'QUIC is just TCP with encryption added'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9000.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A phone moves from Wi-Fi to cellular in the middle of a download. Describe what happens to a classic stream connection and to a QUIC connection, and name the design element that makes the difference."
  - lens: what_if
    text: "If QUIC had been given its own IP protocol number instead of riding inside datagrams, what would its designers have gained and what would they have lost in practice?"
  - lens: why_not
    text: "Why build a new transport in user space on top of a datagram service, rather than fixing the existing stream protocol in the operating system where it already lives?"
---

# QUIC

**In one breath.** QUIC is a reliable, encrypted transport built inside UDP packets, so it can ship in an app or browser instead of waiting for every operating system. HTTP/3 runs on it.

**Why it exists.** TCP as deployed had four problems that were hard to fix. Setup took a round trip for the handshake and more for TLS on top. Many requests on one connection meant [[Head-of-line blocking]]: one loss stalled them all. A connection was pinned to one address pair, so it died when a phone switched from Wi-Fi to cellular. And TCP's header is cleartext, so middleboxes inspect it and break when it changes, which made TCP itself nearly impossible to evolve.

**How it works.** QUIC rides in [[UDP: the datagram service]] datagrams, which pass existing networks and let the protocol live in user space. The TLS 1.3 handshake is folded into the transport handshake, so one round trip yields both the keys and the transport parameters; with saved state from an earlier visit, the client can send data immediately. Inside a connection there can be many streams, each an ordered byte sequence with its own reliability and flow control. Nothing orders bytes across streams, so a loss on one stream does not hold up the others. A connection is named by connection IDs, not by the address pair, so it can survive a network change or a NAT rebinding. QUIC still provides acknowledgements and congestion control; it is not unreliable because it uses UDP.

**Where it breaks.** Reliability and congestion control move out of the kernel, which costs CPU and puts the deployment burden on each application. Servers must validate client addresses so QUIC cannot be used for UDP amplification attacks. Encrypted headers hide what operators used to diagnose problems. Where UDP is blocked or throttled, the only fallback is TCP. It also does not fit either layer model's transport box cleanly, because it does what TLS and the session layer did too; see [[Mapping between OSI and the Internet model]].

**Nearest thing you already know.** It is like [[TCP: the reliable byte-stream service]] with TLS bolted in and a [[TCP three-way handshake]] that sets up security at the same time. That breaks quickly: TCP is one stream per connection, QUIC carries many independent ones, and its connections move between addresses.

## Notes

No user notes yet. Where QUIC sits in the layer models is contested; the existing concept on the OSI-to-Internet mapping is the place for that discussion, hence the neighbour link. Loss recovery and congestion control are specified separately (RFC 9002). RFC 9114 gives HTTP/3's reasons: stream-level reliability with connection-level congestion control, and TLS at the transport with the setup latency of TCP Fast Open.

## Sources

- [RFC 9000](sources/internet-transport/rfc9000.md)
- [RFC 9114](sources/internet-transport/rfc9114.md)
