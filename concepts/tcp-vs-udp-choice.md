---
slug: tcp-vs-udp-choice
name: "Choosing between TCP and UDP"
subjects: [internet-transport]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[Internet (TCP/IP) model]]"]
requires: ["[[TCP: the reliable byte-stream service]]", "[[UDP: the datagram service]]"]
causes: []
neighbour: ["[[QUIC]]", "[[Congestion control: slow start and AIMD]]"]
same_principle: ["[[Connection-mode and connectionless-mode service]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Frames the choice as what the application can tolerate: a transport can hide loss only by waiting, so the real question is whether late data is still useful; bulk and transactional data want completeness and will wait, while live media and games want the newest data now and would rather skip a loss than stall on it"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/cnp3-udp.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a file must arrive whole, a phone call must arrive now'"
  - id: c2
    slot: mechanism
    text: "Gives the decision factors with their reasons: need for ordering and completeness (TCP), the cost of a handshake for a one-shot exchange (UDP for DNS), need for message boundaries or multicast (UDP), tolerance for delay variation (UDP for voice), and whether the application is prepared to supply its own loss handling and, above all, its own congestion control"
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/internet-transport/rfc8085.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the traps: choosing UDP for speed buys nothing unless the application avoids the waiting TCP would have done; a UDP application that retransmits without rate control recreates TCP's problems without its safeguards; and middleboxes may block or time out UDP flows, so TCP is often the fallback"
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc8085.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it is the Internet's instance of the connection-mode versus connectionless trade-off with reliability as a separate axis (RFC 1122 names IP connectionless, TCP connection-oriented and reliable, UDP connectionless), and QUIC shows the third option of building a reliable, stream-aware transport on UDP when neither fits"
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/osi-model/rfc1122.md
    source_confidence: solid
  - id: m1
    text: "'UDP is for unimportant data and TCP is for important data'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/cnp3-udp.md
    source_confidence: solid
  - id: m2
    text: "'a UDP application need not worry about congestion because the network handles it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc8085.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A team moves a telemetry feed from a stream to datagrams to cut latency, and the latency does not change. Explain what the stream was actually spending time on and what the team would have to change in their own code to see the gain."
  - lens: what_if
    text: "If a video-conferencing application were forced onto a reliable stream, what would a viewer experience after a burst of loss, and why?"
  - lens: why_not
    text: "Why does DNS send its queries as single datagrams rather than opening a connection, when it plainly wants a reliable answer?"
---

# Choosing between TCP and UDP

**In one breath.** Pick TCP when the data must arrive whole and you can wait for it; pick UDP when late data is useless and you would rather skip a loss than stall. A file must arrive whole; a phone call must arrive now.

**Why it exists.** A transport can hide loss only by waiting for a resend. So the real question is not "is this data important" but "is it still useful if it arrives late". Bulk transfers and transactions want completeness and will wait. Live voice, video and games want the newest data now. [[TCP: the reliable byte-stream service]] promises an ordered, complete stream and pays with a setup round trip, per-connection state, waiting behind losses and built-in congestion control. [[UDP: the datagram service]] promises only that a datagram, if it arrives, is intact and reaches the right port, and costs almost nothing.

**How it works.** Walk the factors. Need everything, in order? TCP. A one-shot query where a handshake would double the cost? UDP; that is why DNS uses it. Need message boundaries or multicast? UDP. Interactive voice and video that need roughly 200 ms end to end and can conceal a gap? UDP. The three classic UDP users are short request-reply exchanges, games and live media. Then the last question: are you prepared to handle loss, duplication and reordering yourself, keep messages small, and above all control your own sending rate? If not, you want TCP.

**Where it breaks.** Choosing UDP "for speed" buys nothing unless your application actually avoids the waiting TCP would have done. A UDP application that retransmits without rate control rebuilds TCP's problems without TCP's safeguards; the network will not handle congestion for you, so you need your own version of [[Congestion control: slow start and AIMD]]. Middleboxes may block or time out UDP flows, so TCP is often the fallback. When neither fits, [[QUIC]] shows a third option: a reliable, stream-aware transport built on UDP.

**Nearest thing you already know.** It is a courier versus a postcard: the courier gets a signature and retries until it does, the postcard just goes. The analogy stops because a postcard never slows you down or speeds you up, while a responsible UDP application still has to pace itself to the network.

## Notes

No user notes yet. In OSI vocabulary this is the [[Connection-mode and connectionless-mode service]] choice with reliability as a separate axis; RFC 1122 names IP connectionless, TCP connection-oriented and reliable, UDP connectionless. CNP3's rule of thumb is that UDP "is used for applications where delay must be minimized or losses can be recovered by the application itself". RFC 8085 asks UDP applications to control their rate "because it can reduce self-induced packet loss, minimize retransmissions, and hence reduce delays".

## Sources

- [CNP3: UDP](sources/internet-transport/cnp3-udp.md)
- [RFC 8085](sources/internet-transport/rfc8085.md)
- [RFC 768](sources/internet-transport/rfc768.md)
- [RFC 9293](sources/internet-transport/rfc9293.md)
- [RFC 1122](sources/osi-model/rfc1122.md)
