---
slug: propagation-delay-against-the-unit-time
name: "Propagation delay against the unit time: the ratio of the medium's delay to the bit, the edge or the round trip decides the design"
subjects: [embedded-interfaces, high-speed-digital-design, internet-transport]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Physical layer]]"]
causes: []
neighbour: ["[[Arbitration as distributed priority]]", "[[CAN FD: switching the bit rate after arbitration]]", "[[Setup, hold and flight time: the common-clock timing budget]]", "[[Source-synchronous clocking: send the clock with the data]]", "[[When a trace becomes a transmission line: electrical length and the critical length rule]]", "[[Sliding window and flow control]]"]
same_principle: []
analogy:
  - target: "[[A conversation by letter against one across a table: once the post takes longer than a sentence, you must write several letters before any reply and number them]]"
    breaks_where: "letters only need numbering; an electrical edge that is shorter than its trace's delay changes physical character and becomes a wave that reflects, so the fix on a board is impedance control and termination, not only bookkeeping"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: a signal takes time to cross its medium, and every protocol reasons in some unit of time, a bit, an edge, a clock period or a round trip; while that unit is long compared with the crossing time both ends see one shared state, but once the unit is shorter than the delay the ends are looking at different moments and any design that assumed a shared wire breaks; CAN requires that a transmitting node 'constantly monitors each bit of its own transmission' and that every node sees every other's bit within the same bit time, a common-clock bus finds that 'the transport delay or flight time of a signal limits the system's operating frequency', a trace becomes a transmission line when the edge is shorter than its propagation delay, and a stop-and-wait protocol on a 250 ms satellite link delivers under 2 kbit/s of a 50 kbit/s channel."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'if the wire is slower than one tick of the protocol, the two ends are no longer in the same moment, and the design has to deal with that'"
  - id: c2
    slot: mechanism
    text: "Explains that the decisive quantity is a ratio and that the regimes follow in order: while delay is a small fraction of the unit the medium is lumped and shared, a wire is a wire, arbitration by reading the bus back works, a common clock serves every agent; as the ratio approaches one the delay becomes a subtracted term in a budget ('Setup margin (ns) = CLK period - CLK skew - ... - flight time - setup CLK to input') and the maximum rate falls with length; once the ratio exceeds one the medium stores and transports energy or data in flight, the trace reflects at its ends, and the ends must run on their own copies of state, which is what pipelining is, 'allows a sender to transmit several consecutive frames without being forced to wait for an acknowledgment after each frame', with sequence numbers to tell the copies apart."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/source-synchronous-timing-bundle.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Lists the escapes and their prices: shorten the medium (short stubs, a bus length cap of tens of metres at 1 Mbit/s), lengthen the unit (a slower edge, a wider bus so that each bit time carries more, a lower nominal rate), or restructure so that the delay drops out, which is what source-synchronous clocking does ('implementing a self-timed strobe at the receiver eliminates the flight time variable from system timing equations'), what the sliding window does by letting W frames be in flight, and what CAN FD does by switching to a faster rate only 'after arbitration, only one device transmits' so that the bus-wide agreement that bound the nominal rate is no longer needed; each escape costs pins, buffers, terminators or complexity, and the arbitration and acknowledge fields that still need bus-wide agreement stay at the slow rate."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-interfaces/kvaser-can-fd-tutorial.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says that the ratio sets the numbers and that the fraction chosen is a judgement about allowed error, not a law: the critical-length rule treats a trace as a transmission line beyond about a sixth of the edge's spatial length, but 'critical length depends on the allowed impedance deviation between the line and its target impedance' and published fractions run from a half to a twentieth; a GTLP backplane runs out of setup margin just over 50 MHz; the window a reliable protocol needs is the bandwidth-delay product, the data that fits in the pipe during one round trip; and all of these move when the medium changes (stripline is slower than microstrip, a satellite hop is a thousand times longer than a LAN), so a rule copied from one medium to another is wrong by that ratio."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the principle: it is a fact about the [[Physical layer]] that every higher design has to live with; it bounds [[Arbitration as distributed priority]] and is the reason [[CAN FD: switching the bit rate after arbitration]] exists, it is the flight-time term in [[Setup, hold and flight time: the common-clock timing budget]] that [[Source-synchronous clocking: send the clock with the data]] removes, it is the comparison behind [[When a trace becomes a transmission line: electrical length and the critical length rule]], and in the network it is why [[Sliding window and flow control]] pipelines instead of stopping and waiting, with the bandwidth-delay product as the window it needs."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/internet-transport/cnp3-reliability.md
    source_confidence: solid
  - id: m1
    text: "'as long as the drivers are fast enough, the length of the bus does not matter'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: m2
    text: "'a reliable protocol must wait for each frame to be acknowledged before sending the next'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/cnp3-reliability.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A CAN network that ran for years at 500 kbit/s starts logging error frames after a new branch of cable is added to reach a sensor at the far end of a machine. Explain what the extra length did to the bus in terms of the bit time, and why raising the transceiver's speed grade would not help."
  - lens: what_if
    text: "If a file transfer protocol that works well across a building were run unchanged over a geostationary satellite link of the same bandwidth, what changes in its throughput, which single parameter is responsible, and what must grow to recover it?"
  - lens: why_not
    text: "Why does CAN FD not simply run the whole frame at the fast rate, when the transceivers and the cable are clearly able to carry it?"
---

# Propagation delay against the unit time: the ratio of the medium's delay to the bit, the edge or the round trip decides the design

**In one breath.** Every link has a delay and every protocol thinks in some unit of time; once the unit gets shorter than the delay, the two ends stop seeing the same thing and the design has to change.

**Why it exists.** CAN lets the wire arbitrate by having every node read back each bit, which only works while the whole bus sees each bit within that bit. A board bus on a common clock loses timing margin as traces get longer. A trace stops being a wire once the edge is faster than the trip along it. Stop-and-wait over a satellite link wastes most of the channel waiting for acks.

**How it works.** The deciding number is a ratio: the medium's delay over the unit the protocol reasons in. While it is small, a wire is a wire: reading the bus back works and one clock serves everyone. As it nears one, delay becomes a term you subtract in a timing budget, and the top rate falls with length. Past one, the medium holds data in flight. The trace reflects, and the ends must each keep their own copy of state, with sequence numbers to tell the copies apart.

**Where it breaks.** Three escapes, each paid for in pins, buffers, terminators or complexity. Shorten the medium, lengthen the unit (slower edges, a wider bus, a lower rate), or restructure so the delay drops out. [[Source-synchronous clocking: send the clock with the data]] removes the flight-time term from [[Setup, hold and flight time: the common-clock timing budget]]. [[Sliding window and flow control]] keeps several frames in flight. [[CAN FD: switching the bit rate after arbitration]] speeds up only once a single node owns the bus, but its arbitration and acknowledge fields stay slow. The threshold fraction is a judgement about allowed error, not a law, so a rule copied to a different medium is wrong by the ratio of their delays.

**Nearest thing you already know.** A conversation by letter against one across a table: once the post takes longer than a sentence, you write several letters before any reply and number them. The edge: letters only need numbering, while an edge shorter than its trace's delay becomes a wave that reflects, so on a board the fix is impedance control and termination, per [[When a trace becomes a transmission line: electrical length and the critical length rule]], not just bookkeeping. It is a [[Physical layer]] fact that bounds [[Arbitration as distributed priority]].

## Notes

Proposed by the cross-subject graph review. The CAN FD file and the setup-and-hold file each describe their own escape from this bound; the sliding-window file gives the network form. The bandwidth-delay product, the data that fits in the pipe during one round trip, is named here as the network instance and is the window a reliable protocol needs; no concept of that name exists in the graph. Examples in the sources: CAN at 1 Mbit/s with a bus of tens of metres; a stop-and-wait protocol on a 250 ms satellite link delivering under 2 kbit/s of a 50 kbit/s channel; a GTLP backplane out of setup margin just over 50 MHz; critical-length fractions from a half to a twentieth of the edge's spatial length, commonly a sixth. No new sources were fetched.

## Sources

- [TI SLOA101B: introduction to the Controller Area Network](sources/embedded-interfaces/ti-sloa101-can-introduction.md)
- [Electronic Design and Static Timing by Example: source-synchronous timing bundle](sources/high-speed-digital-design/source-synchronous-timing-bundle.md)
- [Kvaser: CAN FD tutorial](sources/embedded-interfaces/kvaser-can-fd-tutorial.md)
- [Altium and Q-Tech: crosstalk, termination and critical length](sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md)
- [CNP3: reliable transfer, the alternating bit protocol and pipelining](sources/internet-transport/cnp3-reliability.md)
