---
slug: head-of-line-blocking
name: "Head-of-line blocking"
subjects: [internet-transport]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[TCP: the reliable byte-stream service]]"]
requires: ["[[TCP: the reliable byte-stream service]]", "[[Sequence numbers and cumulative acknowledgements]]"]
causes: []
neighbour: ["[[QUIC]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the phenomenon: when several independent messages share one in-order stream, a single lost segment stops delivery of every byte behind it, even though those bytes have arrived and belong to messages that never needed the missing one, so one loss stalls all the conversations multiplexed on the stream"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9114.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'one person fumbling at the front of the queue holds up everyone behind, even those going to a different counter'"
  - id: c2
    slot: mechanism
    text: "Explains the cause as a consequence of correctness rather than a bug: the stream promises in-order delivery and the receiver cannot know that the data behind the hole is independent, so it must hold it; the stall lasts at least one round trip when fast retransmit catches the loss, or a full timeout when it does not, and it grows with loss rate and distance"
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where it bites and where it does not: it is invisible for one sequential file, painful for HTTP/2, which multiplexes many requests on one connection whose parallelism TCP cannot see, and a reason HTTP/1.1 opened parallel connections instead, which in turn defeated shared congestion control; the same queueing shape appears in switch input buffers and in totally ordered broadcast"
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc9114.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the cause is TCP's single byte stream with cumulative acknowledgement, and the cures are several connections, giving up ordering altogether (UDP), or a transport with independent streams inside one connection, which is what QUIC provides and why HTTP/3 was moved onto it"
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc9000.md
    source_confidence: solid
  - id: m1
    text: "'head-of-line blocking is caused by the receiver's buffer filling up'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9114.md
    source_confidence: solid
  - id: m2
    text: "'HTTP/2 multiplexing removed head-of-line blocking entirely'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9114.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A page loads ten images over one connection; one lost packet belonging to the third image delays the display of images four to ten although all their bytes have arrived. Explain what the receiver is doing with those bytes and why it has no choice."
  - lens: what_if
    text: "If an application put each of its messages on its own connection instead, which problem disappears and which two new ones appear?"
  - lens: why_not
    text: "Why can the receiver not simply hand up the bytes that arrived after the gap, since they form complete messages?"
---

# Head-of-line blocking

**In one breath.** Head-of-line blocking is when one lost packet stalls everything queued behind it in an ordered stream, including data that has already arrived and never needed the lost bit.

**Why it exists.** It is the price of a promise. [[TCP: the reliable byte-stream service]] guarantees bytes come out in order. It cannot see message boundaries, so it cannot know that the bytes after a hole belong to a different request. Put several independent conversations on one TCP connection and a single loss freezes all of them. HTTP/2 does exactly that: it multiplexes many requests on one connection, and TCP's loss recovery cannot see the parallelism, so one lost or reordered packet stalls every active transaction.

**How it works.** A segment goes missing. Later segments arrive fine and the receiver buffers them. It cannot hand them up, because the stream contract says in order, and the [[Sequence numbers and cumulative acknowledgements]] keep pointing at the gap. The application waits. If fast retransmit catches the loss, the stall lasts at least one round trip. If it does not, the stall lasts a full timeout. Higher loss and longer paths make it worse. This is correctness, not a bug, and it is not the receive buffer filling up.

**Where it breaks.** For one sequential file you never notice it; you needed those bytes in order anyway. It hurts when the stream carries independent things. HTTP/1.1 dodged it by opening several connections, which hurt congestion control because TCP does not share it across connections. HTTP/2 multiplexing did not remove it; it moved it down into TCP. The real cures are dropping ordering altogether, as UDP does, or independent streams inside one connection, which is what [[QUIC]] provides and why HTTP/3 runs on it. The same queueing shape shows up in switch input buffers and in totally ordered broadcast.

**Nearest thing you already know.** It is a single checkout queue where one customer's card is declined and everyone behind waits, even people heading to a different counter. The analogy stops because those people could walk around; the stream's bytes cannot, since the transport has no idea which ones are independent.

## Notes

No user notes yet. The term also names a switch-fabric effect (input-queued switches); the concept here is the transport-stream form. QUIC's streams give "no means of ensuring ordering between bytes on different streams" (RFC 9000), which is exactly why a loss on one does not block the others.

## Sources

- [RFC 9114](sources/internet-transport/rfc9114.md)
- [RFC 9000](sources/internet-transport/rfc9000.md)
- [RFC 9293](sources/internet-transport/rfc9293.md)
