---
slug: can-error-confinement
name: "CAN error detection and error confinement"
subjects: [embedded-interfaces]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[CAN: differential bus with dominant and recessive arbitration]]"]
requires: ["[[CAN: differential bus with dominant and recessive arbitration]]"]
causes: []
neighbour: ["[[The transport checksum]]", "[[End-to-end versus hop-by-hop functions]]", "[[CAN FD: switching the bit rate after arbitration]]"]
same_principle: ["[[End-to-end versus hop-by-hop functions]]"]
analogy:
  - target: "[[A chorus where anyone who hears a wrong note shouts stop, and a singer who keeps causing stops is asked to mime]]"
    breaks_where: "a chorus has a conductor; on CAN every node keeps its own count and demotes itself, and the shout (the error flag) is itself a deliberate rule violation that everyone recognises"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the two problems: on a shared bus a corrupted frame must be rejected by every node consistently, so that no node acts on data another node discarded, and a node whose transceiver or clock has failed must not be allowed to keep destroying everyone else's frames; CAN solves the first with five overlapping checks and a bus-wide error flag, and the second with counters that push a faulty node off the bus by itself."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/kvaser-can-error-handling.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'every node checks every frame and shouts if it is bad, so everyone throws it away; a node that keeps shouting or keeps failing is made to go quiet'"
  - id: c2
    slot: mechanism
    text: "Names the five checks and what each catches: bit monitoring (a transmitter reads back a different level than it sent, outside arbitration and the ACK slot), bit stuffing (six equal bits in a row), the 15-bit CRC, form check (a dominant bit in a field that must be recessive: CRC delimiter, ACK delimiter, end of frame) and acknowledgement (no receiver overwrote the ACK slot); together they catch single bits, bursts and dead receivers."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the error frame as a deliberate stuffing violation: a node that detects an error sends six dominant bits, which breaks the five-bit stuffing rule for every other node, so they all discard the frame and send their own flags (6 to 12 dominant bits in total), then eight recessive delimiter bits, after which the transmitter re-arbitrates and retransmits automatically; this is why a single bad receiver can cause a frame to be rejected bus-wide."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains confinement with its numbers: each node keeps a transmit and a receive error counter (TEC +8 per transmit error, REC +1 per receive error, both decremented on success); below 128 a node is error-active and sends dominant flags, above 127 it becomes error-passive and may only send six recessive bits that disturb nobody, and a TEC above 255 puts it bus-off where it transmits nothing; the asymmetry (+8 versus +1) is the design's guess that a node whose own transmissions keep failing is the one at fault."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-interfaces/kvaser-can-error-handling.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it is why [[CAN: differential bus with dominant and recessive arbitration]] can run in a hostile vehicle, it is a hop-level acknowledgement and check in the sense of [[End-to-end versus hop-by-hop functions]] (every receiver acknowledges on the wire, unlike [[The transport checksum]] which only the end host verifies), and [[CAN FD: switching the bit rate after arbitration]] has to revisit the CRC because faster, longer frames exposed a weakness in the stuffing-plus-CRC combination."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/kvaser-can-fd-tutorial.md
    source_confidence: solid
  - id: m1
    text: "the CAN acknowledge bit tells the transmitter that the intended recipient received the message"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: m2
    text: "a bus-off node keeps receiving and acknowledging frames; it only stops transmitting its own data"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/kvaser-can-error-handling.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "One node on a bus has a cracked crystal and samples bits slightly late. Describe what the other nodes experience over the first few seconds, what the faulty node's own counters do, and in what state the bus settles."
  - lens: what_if
    text: "If the error flag were a special reserved bit pattern instead of a violation of the stuffing rule, what property would the bus lose, and why does the violation approach work on every node at once?"
  - lens: why_not
    text: "Why does a single receiver's complaint cause every node on the bus to discard the frame, rather than letting the nodes that received it correctly keep it?"
---

# CAN error detection and error confinement

**In one breath.** Every CAN node checks every frame, and if anyone sees a bad one they all throw it away together. A node that keeps causing trouble demotes itself until it goes quiet.

**Why it exists.** On a shared bus two things can go wrong. A corrupted frame might be kept by some nodes and dropped by others, so they act on different data. And a node with a dead transceiver or a drifting clock might keep wrecking everyone else's frames. There is no master to sort either out. CAN handles the first with overlapping checks and a bus-wide error flag, and the second with counters each node keeps on itself.

**How it works.** Five checks run at once. A transmitter reads back what it sent and complains if it differs (outside arbitration and the acknowledge slot). Receivers flag six equal bits in a row, since stuffing forbids that. The CRC catches corrupted contents. A form check catches a dominant bit where the frame says recessive. And if no receiver overwrote the acknowledge slot, the sender knows nobody heard it. Whoever spots an error sends six dominant bits. That breaks the stuffing rule for everyone, so every node discards the frame and adds its own flag, then eight recessive delimiter bits follow. The transmitter re-arbitrates and sends again on its own. Meanwhile each node counts: a failed transmission adds 8 to its transmit counter, a failed reception adds 1 to its receive counter, and successes count down.

**Where it breaks.** One receiver with a bad clock can get a good frame rejected bus-wide; consistency costs that. The counters set the states. Under 128 a node is error-active and sends dominant flags. Above 127 it turns error-passive and may only send recessive flags that disturb nobody. Past 255 on transmit it goes bus-off and sends nothing. The 8-to-1 asymmetry is a guess that the node whose own transmissions keep failing is the faulty one. This is why [[CAN: differential bus with dominant and recessive arbitration]] survives in a car. [[CAN FD: switching the bit rate after arbitration]] had to revisit the CRC, because longer, faster frames exposed a gap in the stuffing-plus-CRC combination.

**Nearest thing you already know.** A checksum, but per hop: every receiver checks and acknowledges on the wire, unlike [[The transport checksum]], which only the end host verifies. That is the hop-level side of [[End-to-end versus hop-by-hop functions]]. The edge: a checksum failure is private, while a CAN error flag is a deliberate rule violation that forces every node to agree.

## Notes

The counter thresholds come from the Kvaser page; the TI note describes confinement qualitatively. Neither cached source gives the bus-off recovery condition (128 occurrences of 11 recessive bits in ISO 11898-1), so it is not in the criteria. CAN's CRC is 15 bits; the error flags total 6 to 12 dominant bits.

## Sources

- [Kvaser: CAN Error Handling](sources/embedded-interfaces/kvaser-can-error-handling.md)
- [TI SLOA101B: Introduction to the Controller Area Network](sources/embedded-interfaces/ti-sloa101-can-introduction.md)
- [Kvaser: CAN FD Protocol Tutorial](sources/embedded-interfaces/kvaser-can-fd-tutorial.md)
