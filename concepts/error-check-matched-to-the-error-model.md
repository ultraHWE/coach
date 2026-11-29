---
slug: error-check-matched-to-the-error-model
name: "A check matched to its error model: parity, checksum, CRC and ECC each catch what their own medium breaks"
subjects: [internet-transport, embedded-interfaces, memory-technologies, high-speed-digital-design]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[End-to-end versus hop-by-hop functions]]"]
causes: []
neighbour: ["[[The transport checksum]]", "[[CAN error detection and error confinement]]", "[[Soft errors and ECC]]", "[[PCIe: lanes, links and the three-layer stack]]", "[[UART: asynchronous framing on an agreed baud rate]]", "[[CAN FD: switching the bit rate after arbitration]]"]
same_principle: []
analogy:
  - target: "[[A lock chosen for the burglar you expect: a latch against the wind, a deadbolt against a shoulder, a safe against tools]]"
    breaks_where: "a lock either holds or does not; a code has a stated distance and gives a probabilistic guarantee beyond it, and the response to a detected error (correct, retransmit, drop) depends on whether a sender still exists to ask"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: every medium corrupts in its own way, a cosmic-ray neutron flips one bit in a DRAM word, an arcing contact bursts several adjacent bits on a cable, a router delivers a datagram to the wrong host, and a check sized to the wrong model passes the errors that actually happen while costing bits and time on every unit; RFC 8085 states the limit of the cheapest check plainly, the UDP checksum 'provides a statistical guarantee that the payload was not corrupted in transit' but these checks 'are not strong from a coding or cryptographic perspective and are not designed to detect physical-layer errors or malicious modification', so an application that needs more must add a CRC or a hash of its own."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/rfc8085.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the check you add should be built for the kind of damage that wire or chip actually does, and no check catches everything'"
  - id: c2
    slot: mechanism
    text: "Explains how the code's structure follows the error model: a ones'-complement sum is cheap in software and, because it covers a pseudo-header of addresses and ports, catches misdelivery as well as random corruption; a cyclic redundancy check is built to catch bursts and single-bit slips on a serial line, which is why CAN pairs a 15-bit CRC with bit monitoring, stuffing and form checks so that five overlapping tests cover five different ways a bit can go wrong; a Hamming SECDED code 'corrects single-bit errors and detects double-bit errors in each word' with 8 check bits per 64, because a soft error flips one bit and the code must repair it without a sender to ask; and a per-hop 32-bit LCRC on every PCIe packet with sequence numbers lets a link discard and replay locally, so that a corrupted packet never reaches the layer that would have to interpret it."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/wikipedia-ecc-memory.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "Explains the response to a detected error and why it differs: correct in place when there is no sender (ECC, scrubbing before a second strike accumulates), retransmit when the sender still holds the data (PCIe replay from the retry buffer, CAN re-arbitration after an error flag, TCP after a lost acknowledgement), and drop silently when the layer promised nothing (a UDP datagram with a bad checksum is discarded rather than handed up, so 'unreliable' means lost, never garbage); every code has a distance beyond which it only detects or is fooled, 'multi-bit errors can exceed its correction capability', so chipkill and interleaving spread a word across chips and a CRC's length is chosen against the longest burst the medium produces."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Says that the error model drifts and the check must follow it: when CAN FD lengthened the data field, the 15-bit CRC that excluded stuff bits no longer covered the frame, so ISO CAN FD uses 17- and 21-bit CRCs that include the stuff bits and sends a stuff-bit count, because a stuff error could otherwise cancel a data error; shrinking DRAM cells collect less charge and have become more robust while SRAM latches have become more vulnerable, which moved ECC into caches; and a loss signal tuned for queue drops on wired paths reads wireless corruption as congestion, so the check's assumptions are part of the design and are revisited whenever the medium, the frame or the deployment changes."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/kvaser-can-fd-tutorial.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects the principle: where the check sits is a question of [[End-to-end versus hop-by-hop functions]], a per-link check catches what it can cheaply and the end-to-end check catches the faulty relay; its instances are [[The transport checksum]], [[CAN error detection and error confinement]] and its revision in [[CAN FD: switching the bit rate after arbitration]], [[Soft errors and ECC]] for stored data, the data link layer of [[PCIe: lanes, links and the three-layer stack]], and the single parity bit of [[UART: asynchronous framing on an agreed baud rate]], which catches only an odd number of flipped bits and shows what the weakest check buys."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/embedded-interfaces/kvaser-can-error-handling.md
    source_confidence: thin
  - id: m1
    text: "'a checksum that passes proves the data is intact'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc8085.md
    source_confidence: solid
  - id: m2
    text: "'ECC memory makes a system immune to memory errors'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/wikipedia-ecc-memory.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A sensor network sends readings over UDP and a few per million arrive with one byte wrong although the checksum field is present and the links are wired. Give two hypotheses about where the corruption gets past the check and the cheapest test that separates them."
  - lens: what_if
    text: "If a CAN network were upgraded to CAN FD but kept the classic 15-bit CRC over the longer frames, which class of error would start to slip through, and why does including the stuff bits in the new CRC matter?"
  - lens: why_not
    text: "Why does a memory controller correct a flipped bit in place rather than asking for the word to be sent again, when a PCIe link facing the same flipped bit does exactly the opposite?"
---

# A check matched to its error model: parity, checksum, CRC and ECC each catch what their own medium breaks

**In one breath.** Every error check is built for a particular kind of damage. Pick the check for the way your wire, chip or network actually fails, and know what it does when it catches something.

**Why it exists.** Media break data differently. A neutron flips one bit in a memory word. An arcing contact smears a burst across adjacent bits on a cable. A router hands a datagram to the wrong host. A check sized for the wrong failure passes the errors that really happen, while still costing bits and time on every unit. Even the cheap transport checksum only gives a statistical guarantee; it was never designed for physical-layer errors or for someone tampering. If you need more, you add a CRC or a hash yourself.

**How it works.** The structure follows the failure. [[The transport checksum]] is a ones'-complement sum that software computes cheaply, and because it covers the addresses and ports, it catches misdelivery too. A serial bus uses a CRC because wires produce bursts. CAN wraps its CRC in bit monitoring, stuffing, form and acknowledge checks, five tests for five ways a bit goes wrong. Memory uses a Hamming SECDED code that fixes one flipped bit and flags two, because nobody can resend a stored word. A PCIe link CRCs every packet and replays it locally, so corruption never reaches the layer that would interpret it. What happens next depends on whether a sender still exists: correct in place, retransmit, or drop silently.

**Where it breaks.** Every code has a distance. Past it, the check only detects, or gets fooled. And the error model drifts. When CAN FD made frames longer, the CRC had to grow and start covering the stuff bits. Cell sizes change, frames grow, deployments move, and each time the check has to be revisited.

**Nearest thing you already know.** It is choosing a lock for the burglar you expect: a latch against the wind, a deadbolt against a shoulder, a safe against tools. The analogy stops because a lock simply holds or fails, while a code gives a guarantee up to a stated distance and only odds beyond it, and its response depends on whether anyone is left to ask.

## Notes

Proposed by the cross-subject graph review; the graph already carries a transport-checksum to ECC neighbour link and a CAN-to-checksum link without naming what they share. Marked thin: RFC 8085 is primary, but the CAN, ECC and PCIe details rest on the cached secondary pages (Kvaser, Wikipedia). The ISO 11898-1 and JEDEC texts would raise it to solid. The PCIe per-packet check is a 32-bit LCRC.

## Sources

- [RFC 8085: UDP usage guidelines, checksum guidelines](sources/internet-transport/rfc8085.md)
- [Wikipedia: ECC memory](sources/memory-technologies/wikipedia-ecc-memory.md)
- [Wikipedia: PCI Express and line codes](sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md)
- [Kvaser: CAN FD tutorial, CRC](sources/embedded-interfaces/kvaser-can-fd-tutorial.md)
- [Kvaser: CAN error handling](sources/embedded-interfaces/kvaser-can-error-handling.md)
- [CNP3: reliable transfer, checksums and CRCs](sources/internet-transport/cnp3-reliability.md)
