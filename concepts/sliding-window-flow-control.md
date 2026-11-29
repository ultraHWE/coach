---
slug: sliding-window-flow-control
name: "Sliding window and flow control"
subjects: [internet-transport]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[TCP: the reliable byte-stream service]]"]
requires: ["[[Sequence numbers and cumulative acknowledgements]]"]
causes: []
neighbour: ["[[Congestion control: slow start and AIMD]]", "[[Session layer]]"]
same_principle: ["[[Data link layer]]"]
analogy:
  - target: "[[A conveyor belt with a fixed number of trays]]"
    breaks_where: "trays come back at a fixed rate, whereas acknowledgements return at the pace of the receiver and the path, and the receiver can change the number of trays at any moment"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the two problems one mechanism solves: sending one unit and waiting for its acknowledgement wastes the path (one unit per round trip, however fast the link), so several units must be in flight at once; but a fast sender can then overrun a slow receiver's buffer, so the receiver must be able to say how much it can take"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/cnp3-reliability.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'you may have this many letters in the post to me at once; when I have read some, I tell you to send more'"
  - id: c2
    slot: mechanism
    text: "Describes the window: the receiver advertises in every segment how many bytes beyond the acknowledged point it can accept; the sender may have at most that many unacknowledged bytes outstanding; each acknowledgement slides the window forward, so throughput is bounded by window divided by round-trip time, and a zero window stops the sender without ending the connection"
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the edges: the 16-bit field caps throughput at 64 KB per round trip until window scaling is negotiated; a zero window must be probed, or a reopening update could be lost and both sides wait forever; and tiny window advances or tiny writes produce silly-window syndrome, so both sides wait for a worthwhile amount before acting"
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Separates it from congestion control: the receiver's window protects the receiver, the congestion window protects the network, and the sender obeys the smaller of the two; the same window principle governs reliable data links one layer down, and OSI's session layer has no flow control of its own because it leans on this one"
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc5681.md
    source_confidence: solid
  - id: m1
    text: "'flow control and congestion control are the same thing seen from the two ends'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc5681.md
    source_confidence: solid
  - id: m2
    text: "'the window is a fixed size agreed once at connection setup'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 1 Gbit/s path between two continents carries a single transfer at 5 Mbit/s with no loss at all. Give the arithmetic that explains the ceiling and the negotiated setting that lifts it."
  - lens: what_if
    text: "If the receiving program stops reading for a minute, trace what the receiver advertises, what the sender does meanwhile, and how the transfer resumes without losing anything."
  - lens: why_not
    text: "Why let the receiver dictate how much may be in flight, instead of dropping what it cannot buffer and letting retransmission sort it out?"
---

# Sliding window and flow control

**In one breath.** The receiver tells the sender how many bytes it may have in flight, and the sender never goes past that. It keeps the pipe full without drowning a slow receiver.

**Why it exists.** Two problems at once. Send one unit and wait for its acknowledgement, and you get one unit per round trip however fast the link is; a stop-and-wait protocol gets under 2 kbit/s out of a 50 kbit/s satellite link. So several units must be in flight. But then a fast sender can overrun a slow receiver's buffer. The receiver needs a way to say how much it can take.

**How it works.** In every segment the receiver advertises a window: how many bytes past the acknowledged point it is currently prepared to accept, tied to its free buffer space. The sender may have at most that many unacknowledged bytes outstanding. Each acknowledgement slides the window forward and lets more out. So throughput can never beat the window divided by the round-trip time. If the application stops reading, the window shrinks to zero and the sender pauses; the connection stays open. The window is counted in the byte numbers of [[Sequence numbers and cumulative acknowledgements]], and it changes all the time; it is not fixed at setup.

**Where it breaks.** The window field is 16 bits, so throughput tops out at 64 KB per round trip until both ends negotiate window scaling; that is why a fat, long path can crawl with no loss at all. A zero window must be probed, or a lost "window open" update leaves both sides waiting forever. Tiny window advances or tiny writes cause silly-window syndrome, so both sides wait for a worthwhile amount before acting. And flow control is not congestion control. The receiver's window protects the receiver; the window in [[Congestion control: slow start and AIMD]] protects the network; the sender obeys the smaller of the two.

**Nearest thing you already know.** It is a conveyor belt with a fixed number of trays: you only load a tray when one comes back empty. The analogy stops because trays return at a steady rate, while acknowledgements come back at the pace of the receiver and the path, and the receiver can change the number of trays at any moment.

## Notes

The conveyor-belt analogy is text only; its target is not a concept. The same window principle runs reliable links one layer down in the [[Data link layer]], and OSI's [[Session layer]] has no flow control of its own because it leans on this one. RFC 9293 section 3.8.6 has the window rules; RFC 5681 states that "the minimum of cwnd and rwnd governs data transmission".

## Sources

- [RFC 9293](sources/internet-transport/rfc9293.md)
- [RFC 5681](sources/internet-transport/rfc5681.md)
- [CNP3: reliable data transfer](sources/internet-transport/cnp3-reliability.md)
- [ITU-T X.200](sources/osi-model/itu-t-x200.md)
