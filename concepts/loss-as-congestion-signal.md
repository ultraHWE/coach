---
slug: loss-as-congestion-signal
name: "Loss as the congestion signal: fast retransmit and recovery"
subjects: [internet-transport]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[TCP: the reliable byte-stream service]]"]
requires: ["[[Congestion control: slow start and AIMD]]", "[[Retransmission and the retransmission timeout]]"]
causes: []
neighbour: ["[[Sequence numbers and cumulative acknowledgements]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why the sender needs a signal and why loss became it: routers originally gave no explicit feedback, so TCP's designers took packet loss, which a router produces exactly when its queue overflows, as the implicit sign that the path is full; the sender then also needs a faster way to notice a loss than waiting for its timer"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/cnp3-sharing.md
    source_confidence: solid
  - id: c2
    slot: mechanism
    text: "Describes the detection and the two reactions: a receiver that gets an out-of-order segment immediately repeats its last ACK; three such duplicates tell the sender that one segment is missing but later ones are still arriving, so it retransmits at once and halves its window (fast retransmit and fast recovery); a timer expiry means nothing is getting through, so the window drops to one segment and slow start begins again"
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/internet-transport/rfc5681.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where the signal misleads: on a wireless link a corrupted packet is lost with no congestion and the sender slows for nothing; reordering can fake duplicates; the loss is seen only after the queue is already full; and explicit congestion notification lets routers mark instead of drop, but only when both ends and the path support it"
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/cnp3-tcp.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the duplicate ACK exists because acknowledgements are cumulative, the timer is the retransmission timeout, the halving is AIMD's multiplicative decrease, and the mild-versus-severe distinction is why one loss caught by fast retransmit costs a transfer far less than a timeout"
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/internet-transport/cnp3-tcp.md
    source_confidence: solid
  - id: m1
    text: "'every lost packet is caused by congestion'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/cnp3-sharing.md
    source_confidence: solid
  - id: m2
    text: "'after any loss TCP goes back to slow start from one segment'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc5681.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A file transfer over a noisy radio link gets a tenth of what the link can carry although only one packet in a hundred is corrupted. Explain what the sender concludes from each corrupted packet and why that conclusion is wrong here."
  - lens: what_if
    text: "If a receiver delayed its acknowledgement of an out-of-order segment the way it delays ordinary ones, what would happen to loss recovery, and which mechanism would end up doing the work?"
  - lens: why_not
    text: "Why treat three repeated acknowledgements as a loss rather than one, and why react to that loss more gently than to a timer expiry?"
---

# Loss as the congestion signal: fast retransmit and recovery

**In one breath.** TCP treats a dropped packet as the network saying "slow down". Three duplicate ACKs mean a mild hint, so it halves and carries on; a timeout means trouble, so it starts over from one segment.

**Why it exists.** Routers originally gave senders no explicit feedback. But a router drops packets exactly when its queue overflows, so loss became the implicit sign that the path is full; the TCP congestion spec says outright that it uses loss as the signal of congestion. The sender also needs to notice a loss faster than its timer allows, because waiting out a [[Retransmission and the retransmission timeout]] wastes a lot of time.

**How it works.** When a segment arrives out of order, the receiver immediately repeats its last ACK. Acknowledgements are cumulative, so that duplicate says "I am still missing the same byte", as covered in [[Sequence numbers and cumulative acknowledgements]]. Three duplicates with no new ACK in between tell the sender one segment is gone but later ones are still getting through. It resends the missing segment straight away: fast retransmit. Each duplicate also proves a segment has left the network, so the sender halves its threshold and continues from there instead of from one segment: fast recovery. That halving is the multiplicative decrease of [[Congestion control: slow start and AIMD]]. A timer expiry is the severe case: nothing is getting through, so the window drops to one segment and slow start begins again. That is why one loss caught by fast retransmit costs far less than a timeout.

**Where it breaks.** The signal assumes loss means a full queue. On a wireless link a corrupted packet is lost with no congestion at all, and the sender slows down for nothing. Reordering can fake duplicate ACKs. And the loss only shows up after the queue is already full. Explicit congestion notification lets routers mark packets instead of dropping them, but only when both ends and the path support it.

**Nearest thing you already know.** It is a smoke alarm: you cannot see the fire, so you react to the alarm. It stops working as an analogy because burnt toast also sets it off, and TCP has no way to tell burnt toast (a corrupted packet) from a fire (a full queue).

## Notes

No user notes yet. CNP3 calls the two cases mild and severe congestion. ECN is RFC 3168; RFC 5681 says TCP endpoints should implement it.

## Sources

- [RFC 5681](sources/internet-transport/rfc5681.md)
- [CNP3: TCP (congestion control section)](sources/internet-transport/cnp3-tcp.md)
- [CNP3: sharing resources](sources/internet-transport/cnp3-sharing.md)
