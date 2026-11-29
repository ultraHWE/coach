---
slug: tcp-connection-teardown
name: "TCP connection teardown"
subjects: [internet-transport]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[TCP: the reliable byte-stream service]]"]
requires: ["[[TCP three-way handshake]]", "[[Sequence numbers and cumulative acknowledgements]]"]
causes: []
neighbour: ["[[Session layer]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what closing must guarantee: both sides must know that everything sent before the close was received, each direction must be able to end on its own because the stream is two simplex flows, and no straggling segment from this connection may be mistaken for one of a later connection on the same four-tuple"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'each side says I have nothing more to send, waits to hear the other say it, and then hangs around a little in case the last goodbye got lost'"
  - id: c2
    slot: mechanism
    text: "Narrates the close with its reasons: a side that has finished sends FIN, which occupies a sequence number and is retransmitted until acknowledged like data; the other side may keep sending (half-close) until it sends its own FIN; the side that sends the last ACK then waits twice the maximum segment lifetime (TIME-WAIT) so that a lost final ACK can be answered again and old duplicates die before the ports are reused"
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the costs and the shortcut: TIME-WAIT holds state for minutes, which a busy server multiplies into millions of records, so some implementations abort with RST instead, giving up the delivery guarantee and leaving the peer with stale state; RST is also the answer to a port with no listener and to a half-open connection after a crash"
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/cnp3-tcp.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it mirrors the opening (FIN is the SYN of closing and is numbered for the same reason), it relies on sequence numbers and retransmission to make the FIN reliable, and it is where TCP absorbs the orderly, lossless release that OSI assigned to the session layer"
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m1
    text: "'a connection is closed as soon as one side sends FIN'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: m2
    text: "'TIME-WAIT is a leak; a well-written server never has sockets in it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/cnp3-tcp.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A server shows two million connections in a waiting state though it has only ten thousand live clients. Explain what the state is for, why this side rather than the other holds it, and what would go wrong if it were skipped."
  - lens: what_if
    text: "If the final acknowledgement of a close is lost, trace what each side does next and how the design still ends the connection cleanly on both sides."
  - lens: why_not
    text: "Why does the protocol need four messages to close when it needed only three to open?"
---

# TCP connection teardown

**In one breath.** Closing a TCP connection is each side saying "I have nothing more to send" and getting that acknowledged, then one side waiting a while in TIME-WAIT in case the last goodbye got lost.

**Why it exists.** Closing has to guarantee three things. Both sides must know everything sent before the close actually arrived. Each direction must be able to stop on its own, because the stream is really two one-way flows. And no straggling segment from this connection may be mistaken for part of a later connection on the same addresses and ports.

**How it works.** A side that has finished sends FIN. The FIN takes up a sequence number and is retransmitted until acknowledged, just like data. Sending FIN closes only your direction: the other side can keep sending, which is a half-close, until it sends its own FIN. So the normal close is FIN, ACK, FIN, ACK, and the middle two can ride in one segment. The side that sends the last ACK then waits twice the maximum segment lifetime. If that final ACK was lost, the peer resends its FIN and gets another answer. Meanwhile any old duplicates die off before the ports can be reused. It mirrors the opening in the [[TCP three-way handshake]]: FIN is numbered for the same reason SYN is, so the [[Sequence numbers and cumulative acknowledgements]] can make it reliable.

**Where it breaks.** TIME-WAIT holds state for minutes. A busy server closing lots of connections can pile up millions of those records, and that is the design working, not a leak. Some implementations skip it by aborting with RST, which drops state at once but gives up the delivery guarantee and leaves the peer with stale state. RST is also what you get from a port with no listener and from a half-open connection after one side crashed.

**Nearest thing you already know.** It is ending a phone call: "that's all from me", "OK, that's all from me too", "bye". The analogy stops at the end: people just hang up, while TCP's last speaker keeps the line half-open for minutes in case its "bye" was not heard.

## Notes

No user notes yet. RFC 9293 section 3.6 defines CLOSE as "I have no more data to send", in simplex fashion. OSI's [[Session layer]] promised orderly release distinct from abort; in the Internet suite that function lives here. The TIME-WAIT wait is 2 x MSL.

## Sources

- [RFC 9293](sources/internet-transport/rfc9293.md)
- [CNP3: TCP](sources/internet-transport/cnp3-tcp.md)
- [ITU-T X.200](sources/osi-model/itu-t-x200.md)
