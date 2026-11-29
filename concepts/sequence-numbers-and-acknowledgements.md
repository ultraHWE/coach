---
slug: sequence-numbers-and-acknowledgements
name: "Sequence numbers and cumulative acknowledgements"
subjects: [internet-transport]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[TCP: the reliable byte-stream service]]"]
requires: ["[[TCP: the reliable byte-stream service]]", "[[TCP segment and UDP datagram headers]]"]
causes: []
neighbour: ["[[Retransmission and the retransmission timeout]]", "[[Sliding window and flow control]]", "[[Loss as the congestion signal: fast retransmit and recovery]]"]
same_principle: ["[[Data link layer]]", "[[End-to-end versus hop-by-hop functions]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why retransmission alone is not enough: if an acknowledgement is lost the sender resends data the receiver already has, so the receiver must be able to tell a repeat from new data, and the sender must learn exactly how far the receiver has got, which requires numbering what is sent"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/cnp3-reliability.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'number every byte, and reply with the number of the next one you are waiting for'"
  - id: c2
    slot: mechanism
    text: "Describes the mechanism: every byte of the stream has a number, a segment carries the number of its first byte, and an acknowledgement carries the next byte the receiver expects, which cumulatively confirms everything before it; this lets the receiver discard duplicates and reorder arrivals, and lets one later ACK stand in for any earlier ACKs that were lost"
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the limits: a cumulative ACK cannot describe a hole after a loss, so the sender may resend data the receiver already holds (go-back-n behaviour) unless selective acknowledgements are negotiated; and the 32-bit space wraps, so comparisons are modular and fast links need timestamps to tell an old segment from a new one with the same number"
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/cnp3-tcp.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it is the same number-acknowledge-retransmit idea as a reliable data link, applied end to end across the whole path; the handshake fixes the starting numbers, the retransmission timer decides when silence means loss, and the window is counted in the same byte units"
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/internet-transport/cnp3-reliability.md
    source_confidence: solid
  - id: m1
    text: "'the acknowledgement number is the number of the last segment received'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: m2
    text: "'every segment is acknowledged separately, so a lost ACK always forces a retransmission'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A receiver gets bytes 1-1000, then 2001-3000, then 1001-2000. Describe every acknowledgement it sends and what the sender learns from each."
  - lens: what_if
    text: "If the numbers counted segments instead of bytes, what would break when a lost segment is resent with different boundaries after the path's packet size changed?"
  - lens: why_not
    text: "Why reply with 'everything up to here' instead of naming each unit received, as a simpler design would?"
---

# Sequence numbers and cumulative acknowledgements

**In one breath.** TCP numbers every byte it sends, and the receiver answers with the number of the next byte it wants. "ACK 5001" means "I have everything up to 5000".

**Why it exists.** A retransmission timer on its own is not enough. If the data arrives but the acknowledgement is lost, the sender resends, and without numbers the receiver would deliver the same data twice. The receiver has to tell a repeat from new data, and the sender has to learn exactly how far the receiver has got. Both need numbers.

**How it works.** Every byte of the stream has a number. A segment carries the number of its first byte. The receiver uses the numbers to drop duplicates and put out-of-order arrivals back in place. Its acknowledgement carries the next byte it expects, which confirms everything before it in one go. So if an ACK is lost, the next one covers it, and the receiver stays simple. The opening SYN and the closing FIN each take up one number, so they too get acknowledged exactly once. The [[TCP three-way handshake]] picks the starting numbers; [[Retransmission and the retransmission timeout]] decides when silence means loss; [[Sliding window and flow control]] counts in the same byte units. The numbers live in the [[TCP segment and UDP datagram headers]].

**Where it breaks.** A cumulative ACK cannot describe a hole. After a loss the receiver keeps repeating the same number, which is what [[Loss as the congestion signal: fast retransmit and recovery]] reads, but the sender cannot see what arrived past the gap, so it may resend data the receiver already has. Selective acknowledgements fix that when both ends negotiate them. The number space is 32 bits and wraps, so comparisons are modular, and on fast links timestamps are needed to tell an old segment from a new one with the same number.

**Nearest thing you already know.** It is like reading back a phone number: "got it up to the 4". The analogy stops because a listener would say which digits came through garbled, while a plain cumulative ACK only ever reports the first gap.

## Notes

No user notes yet. The idea is the same number-acknowledge-retransmit scheme a reliable [[Data link layer]] uses, applied end to end across the whole path ([[End-to-end versus hop-by-hop functions]]). RFC 9293 section 3.4 calls numbering every octet "a fundamental notion in the design"; comparisons are modulo 2^32.

## Sources

- [RFC 9293](sources/internet-transport/rfc9293.md)
- [CNP3: reliable data transfer](sources/internet-transport/cnp3-reliability.md)
- [CNP3: TCP](sources/internet-transport/cnp3-tcp.md)
