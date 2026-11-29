---
slug: retransmission-timeout
name: "Retransmission and the retransmission timeout"
subjects: [internet-transport]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: conflicting
is_a: []
part_of: ["[[TCP: the reliable byte-stream service]]"]
requires: ["[[Sequence numbers and cumulative acknowledgements]]"]
causes: []
neighbour: ["[[Loss as the congestion signal: fast retransmit and recovery]]", "[[Congestion control: slow start and AIMD]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why a timer is needed and why it cannot be a constant: a sender without an acknowledgement cannot tell loss from delay, and round-trip times range from under a millisecond to seconds and change during one connection, so a fixed timeout is either too slow on fast paths or fires spuriously on slow ones, resending data that was merely late"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'wait a bit longer than a reply usually takes, and if nothing comes, send it again'"
  - id: c2
    slot: mechanism
    text: "Describes the estimator with its reasons: the sender keeps a smoothed round-trip time and a smoothed deviation, sets the timeout to the mean plus four times the deviation so that variability rather than only the average sets the margin, restarts the timer whenever new data is acknowledged, and on expiry resends the oldest unacknowledged data"
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/internet-transport/rfc6298.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the safeguards and their costs: samples from retransmitted segments are discarded because the ACK is ambiguous (Karn's rule) unless timestamps resolve it; each expiry doubles the timeout so a dead path is not hammered; and a floor of about a second avoids spurious retransmissions but makes a timeout a slow, expensive way to discover a loss"
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc6298.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it is the last-resort loss detector behind fast retransmit, its expiry is also the strongest congestion signal (the window collapses to one segment), and the same estimation problem reappears in any protocol over UDP that retransmits, which is why the UDP guidelines point back to this algorithm"
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc8085.md
    source_confidence: solid
  - id: m1
    text: "'the retransmission timeout is a fixed value, typically a few hundred milliseconds'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc6298.md
    source_confidence: solid
  - id: m2
    text: "'a timeout only means a segment was lost; it says nothing about the state of the network'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc5681.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A transfer across a satellite link makes progress, but the sender keeps resending segments the receiver already has. Explain what is being misjudged, how the estimator is meant to prevent it, and what happens to the connection if it keeps happening."
  - lens: what_if
    text: "If a sender timed the retransmitted copy of a segment and fed that sample into its estimate, what would go wrong, in which direction, and why does the error feed on itself?"
  - lens: why_not
    text: "Why double the timer after each expiry instead of simply retrying at the same interval until the data gets through?"
---

# Retransmission and the retransmission timeout

**In one breath.** The retransmission timeout (RTO) is how long TCP waits for an acknowledgement before it decides a segment is lost and sends it again. It is measured, not configured.

**Why it exists.** A sender with no acknowledgement cannot tell loss from delay. Round-trip times run from under a millisecond on a LAN to seconds over a satellite, and they change during one connection. Any fixed timeout is wrong somewhere. Too long and you sit idle on a fast path. Too short and you resend data that was only late, which adds load to a path that is already slow.

**How it works.** The sender times its segments and keeps two running numbers: a smoothed round-trip time and a smoothed deviation. The timeout is the smoothed time plus four times the deviation, so a jittery path gets a wide margin and a steady one a tight margin. The timer restarts whenever new data is acknowledged. When it fires, the sender resends the oldest unacknowledged data and doubles the timeout, so a dead path is not hammered. The numbers it times are the [[Sequence numbers and cumulative acknowledgements]] coming back.

**Where it breaks.** An ACK for a retransmitted segment is ambiguous: was it for the first copy or the second? So those samples are thrown away (Karn's rule) unless timestamps tell them apart. Feeding them in would skew the estimate and could feed on itself. There is a floor of about a second to avoid spurious resends, which makes a timeout a slow, expensive way to find a loss. That is why [[Loss as the congestion signal: fast retransmit and recovery]] usually catches loss first, and the timer is the last resort. A timeout also says something about the network: it is the strongest congestion signal, and [[Congestion control: slow start and AIMD]] drops the window to one segment after it. Anything over UDP that retransmits faces the same estimation problem, and the UDP guidelines point back to this algorithm.

**Nearest thing you already know.** It is deciding when to call back after an unanswered message: you wait a bit longer than that person usually takes, and longer still each time they stay silent. The analogy stops because people do not get confused about which message a reply answers, while TCP has to discard exactly those ambiguous replies.

## Notes

The algorithm is RFC 6298, made mandatory by RFC 9293, which says the timeout "must be dynamically determined" because of the variability of internetwork paths (section 3.8.1).

Sources disagree on the initial RTO before any sample exists: RFC 6298 (2011) says 1 second (and permits larger); the CNP3 chapter still gives the older 3-second value from RFC 2988, which RFC 6298 obsoleted. The concept is marked conflicting for that reason; the standard's value is the one to teach.

## Sources

- [RFC 6298](sources/internet-transport/rfc6298.md)
- [RFC 9293](sources/internet-transport/rfc9293.md)
- [RFC 5681](sources/internet-transport/rfc5681.md)
- [RFC 8085](sources/internet-transport/rfc8085.md)
- [CNP3: TCP](sources/internet-transport/cnp3-tcp.md)
