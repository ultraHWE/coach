---
slug: congestion-control-slow-start-aimd
name: "Congestion control: slow start and AIMD"
subjects: [internet-transport]
kind: algorithm
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[TCP: the reliable byte-stream service]]"]
requires: ["[[Sliding window and flow control]]", "[[Network layer]]"]
causes: []
neighbour: ["[[Loss as the congestion signal: fast retransmit and recovery]]", "[[Routing and relaying]]", "[[UDP: the datagram service]]"]
same_principle: ["[[End-to-end versus hop-by-hop functions]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the problem from the router's side: every path has a bottleneck, routers queue and then drop when offered load exceeds it, and senders that answer the resulting delay and loss by retransmitting can drive a network into congestion collapse, where links are busy but almost nothing useful is delivered; since routers keep no per-flow state, the senders must regulate themselves"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/cnp3-sharing.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'if everyone shouts, nobody is heard, so each speaker starts quietly, gets louder while it works, and backs off the moment it stops working'"
  - id: c2
    slot: mechanism
    text: "Describes the control loop with its reasons: the sender keeps a congestion window beside the receiver's; it starts at a few segments and doubles every round trip (slow start) to find the capacity quickly, then adds one segment per round trip (additive increase) and halves on loss (multiplicative decrease), because Chiu and Jain showed that only additive increase with multiplicative decrease converges to a share that is both fair and efficient among competing flows"
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/internet-transport/rfc5681.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the trade-offs: a short transfer may finish before slow start reaches the bottleneck rate (hence larger initial windows over the years); the sawtooth leaves capacity idle on long, fast paths; loss-based control fills router buffers before it reacts, which is the bufferbloat delay; and fairness is per connection, so an application that opens many connections takes more than its share"
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/cnp3-tcp.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it rides on the sliding window (the sender obeys the smaller of the two windows) and on the acknowledgement clock to pace itself, it treats a timeout and three duplicate ACKs differently, it is the end-to-end answer to a network-layer resource problem, and applications on UDP must reproduce it themselves"
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc8085.md
    source_confidence: solid
  - id: m1
    text: "'congestion control is done by the routers, which tell the senders to slow down'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/cnp3-sharing.md
    source_confidence: solid
  - id: m2
    text: "'slow start is slow: it adds one segment to the window per round trip'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc5681.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "In 1986 the throughput between two sites a few hops apart fell from 32 kbit/s to 40 bit/s while every host kept sending. Explain the mechanism that produced that collapse and what the fix had to change in the senders."
  - lens: what_if
    text: "If every sender used additive increase and additive decrease instead, what would happen to two flows sharing one bottleneck that started with unequal rates? Argue it through a few rounds."
  - lens: why_not
    text: "Why begin a connection with a tiny window and grow it, rather than starting at the rate the sender's own link allows?"
---

# Congestion control: slow start and AIMD

**In one breath.** Congestion control is how a TCP sender decides how fast the network, not the receiver, lets it go. It starts small, ramps up fast, then creeps up and backs off hard when packets start dropping.

**Why it exists.** Every path has a bottleneck. When more traffic arrives than it can carry, the router queues, delay climbs, and then it drops. Senders that read the delay as loss retransmit, which adds more load. Push that far enough and you get congestion collapse: links stay busy carrying copies of the same data while almost nothing useful arrives. Routers keep no per-flow state, so they cannot tell each sender to slow down. The senders have to regulate themselves, which makes this an end-to-end answer to a [[Network layer]] resource problem.

**How it works.** The sender keeps a congestion window next to the receiver's window from [[Sliding window and flow control]], and sends no more than the smaller of the two beyond the last acknowledged byte. Slow start opens the window by one segment for every segment acknowledged, so it doubles each round trip and finds the capacity quickly. At the slow-start threshold it switches to congestion avoidance and adds about one segment per round trip. On loss the threshold is cut in half. That shape, additive increase and multiplicative decrease, is not taste: Chiu and Jain showed it is the linear rule that converges to a fair and efficient share when the only feedback is "congested or not".

**Where it breaks.** A short transfer can finish before slow start ever reaches the bottleneck rate, which is why initial windows have grown. The sawtooth leaves capacity idle on long, fast paths. Loss-based control fills router buffers before it reacts, and that standing queue is bufferbloat delay. Fairness is per connection, so an app that opens many connections takes more than its share. Apps on [[UDP: the datagram service]] get none of this and must build their own.

**Nearest thing you already know.** It is a crowded room: each speaker starts quietly, gets louder while people hear them, and drops right down when they stop being heard. The analogy stops at the signal: people hear the noise directly, while TCP only infers congestion from missing acknowledgements, as in [[Loss as the congestion signal: fast retransmit and recovery]].

## Notes

The TCP standard makes slow start, congestion avoidance and exponential retransmission-timeout backoff mandatory "to avoid creating congestion collapse conditions" (RFC 9293 MUST-19, pointing to RFC 5681; also RFC 1122). The collapse story is RFC 896 and Jacobson 1988, retold in the CNP3 sharing chapter.

The initial window has grown over time: RFC 5681 allows up to 4 segments; CNP3 notes RFC 6928 raised it to 10. Not a conflict, but the number a learner quotes depends on the vintage of the source.

## Sources

- [RFC 5681](sources/internet-transport/rfc5681.md)
- [CNP3: sharing resources](sources/internet-transport/cnp3-sharing.md)
- [CNP3: TCP](sources/internet-transport/cnp3-tcp.md)
- [RFC 8085](sources/internet-transport/rfc8085.md)
- [RFC 1122](sources/osi-model/rfc1122.md)
