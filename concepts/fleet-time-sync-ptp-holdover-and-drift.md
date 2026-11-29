---
slug: fleet-time-sync-ptp-holdover-and-drift
name: "Time across a fleet: PTP, holdover and drift"
subjects: [autonomous-edge-systems]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[Clocks, oscillators and the PLL]]"]
causes: []
neighbour: ["[[GNSS denied: jamming, spoofing and navigating by dead reckoning]]", "[[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]]", "[[CRDTs and hybrid logical clocks: convergence without coordination]]"]
same_principle: ["[[Propagation delay against the unit time: the ratio of the medium's delay to the bit, the edge or the round trip decides the design]]"]
analogy:
  - target: "[[NTP on servers in a data centre: good enough that nobody thinks about it, with the occasional leap-second incident]]"
    breaks_where: "the data centre's clocks all see the same reference over a symmetric wired path and the consequences of a millisecond are a log line out of order; a fleet's reference may be jammed, its paths are asymmetric radio hops, and a millisecond of skew moves a track of a fast object by metres and breaks the fusion of reports from two sensors"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why a fleet needs a shared time and what skew does: a track is fused from reports taken by different sensors on different nodes, and the fusion places each report where the object was at its timestamp, so if two nodes' clocks differ by ten milliseconds the same object reported by both appears in two places thirty metres apart at 100 m/s and the tracker either splits it or jitters it; ordering of events across nodes, expiry of facts, replay of recordings and the merging of logs all lean on the same assumption that a timestamp means the same instant everywhere, and every node's crystal drifts away from every other's unless corrected."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'if the clocks disagree, the same thing seen by two sensors looks like two things, so the clocks must be kept together'"
  - id: c2
    slot: mechanism
    text: "Explains how a clock is disciplined over a network: a reference (the grandmaster, chosen by comparing the candidates' declared quality) broadcasts its time, a follower records when it sent a request and when the reply came back, and from the four timestamps computes its offset as half the difference of the two one-way intervals, which assumes the path delay is the same in both directions; hardware timestamping at the network interface removes the software's jitter, which is how PTP reaches sub-microsecond on a wired LAN where NTP reaches milliseconds; and the follower does not jump its clock but steers its oscillator's rate so that time stays monotonic, the same discipline loop as a PLL locking to a reference."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains holdover and the drift budget: when the reference is lost (the GNSS receiver that disciplined the grandmaster is jammed, or the node is partitioned from it) each clock free-runs on its own oscillator and its error grows at the oscillator's drift rate, tens of parts per million for a plain crystal (one part per million is 86 milliseconds a day), far less for a temperature-compensated or oven-controlled one, so the quality of the oscillator sets how long the fleet can stay apart before its timestamps stop being comparable at the precision the fusion needs, and holdover time is a budget to be computed from the required precision and the drift, not a hope."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Explains why the radio makes it harder and what the fallback is: PTP's offset calculation assumes symmetric delay, and a multi-hop radio path is asymmetric and variable, so the achievable accuracy over a mesh is bounded by the asymmetry rather than by the hardware, and the best master selection does not consider link quality at all; so a fleet either gives every node its own disciplined reference (a GNSS-disciplined oscillator per node, which fails together when GNSS is denied), accepts coarser sync over the mesh with holdover on good oscillators, or stops depending on absolute time where it can by ordering with hybrid logical clocks and stamping each report with its own uncertainty."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/crdt-hlc-and-cap.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it and names the shared principle: the disciplined oscillator is [[Clocks, oscillators and the PLL]]; whether the path delay can be ignored or must be measured and subtracted is the ratio of that delay to the precision required, the same comparison as [[Propagation delay against the unit time: the ratio of the medium's delay to the bit, the edge or the round trip decides the design]]; the usual reference is the same signal lost in [[GNSS denied: jamming, spoofing and navigating by dead reckoning]]; skew makes tracks jump, a case of [[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]], and the escape from absolute time is [[CRDTs and hybrid logical clocks: convergence without coordination]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md
    source_confidence: thin
  - id: m1
    text: "'once the clocks are synchronised they stay synchronised until something resets them'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md
    source_confidence: thin
  - id: m2
    text: "'PTP measures the one-way delay to the grandmaster directly, so path asymmetry does not matter'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "After two hours in a GNSS-jammed valley, the operator's picture shows a fast-moving track that flickers between two positions a few hundred metres apart, each reported by a different vehicle. Explain the mechanism behind the flicker and the number you would compute to predict when it would start."
  - lens: what_if
    text: "If a fleet replaced the plain crystals in its nodes with oven-controlled oscillators but changed nothing else, what would improve, what would not, and in which operating condition would the difference be felt?"
  - lens: why_not
    text: "Why not stamp every report with the sender's clock and let the receiver correct it using the measured network delay, instead of synchronising clocks at all?"
---

# Time across a fleet: PTP, holdover and drift

**In one breath.** Every node's clock drifts, and a fleet that fuses reports from many nodes needs their timestamps to mean the same instant. PTP keeps them aligned while there is a reference; holdover is how long you survive once the reference is gone.

**Why it exists.** Fusion places each report where the object was at its timestamp. If two nodes' clocks differ by ten milliseconds, a fast object reported by both shows up in two places thirty metres apart, and the tracker splits it or jitters it. Ordering events, expiring facts, replaying recordings and merging logs all lean on the same assumption. And every crystal drifts from every other unless something corrects it.

**How it works.** A follower exchanges timestamps with a reference. It records when it sent a request and when the reply came back. From those times it computes its offset as half the difference of the two one-way intervals. That step assumes the delay is the same in both directions. Hardware timestamping at the network interface removes software jitter, which is how PTP reaches sub-microsecond accuracy on a wired LAN. The follower never jumps its clock; it steers its oscillator's rate, like a PLL locking to a reference ([[Clocks, oscillators and the PLL]]). When the reference is lost, the clock holds over on its own oscillator. Its error grows at the drift rate. A plain crystal drifts tens of parts per million, and one part per million is 86 milliseconds a day. So holdover time is a budget you compute from required precision and drift.

**Where it breaks.** The radio. A multi-hop radio path is asymmetric, so PTP's accuracy over a mesh is bounded by that asymmetry, not by the hardware. The usual reference is GNSS, which is exactly what gets jammed ([[GNSS denied: jamming, spoofing and navigating by dead reckoning]]). So fleets give each node its own disciplined reference, accept coarser sync with good holdover, or stop depending on absolute time: they order with [[CRDTs and hybrid logical clocks: convergence without coordination]] and stamp each report with its uncertainty. Get it wrong and tracks jump, a case of [[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]].

**Nearest thing you already know.** NTP on servers in a data centre: good enough that nobody thinks about it. The analogy stops at the environment. The fleet's reference may be jammed, its paths are asymmetric radio hops, and a millisecond moves a track by metres.

## Notes

Marked `thin`: IEEE 1588 (PTP) itself is paywalled and the PTP and drift descriptions are from reference summaries; the holdover budget is reasoned from drift rates, not from a fetched standard. No conflicts. Whether path delay can be ignored is the same ratio test as [[Propagation delay against the unit time: the ratio of the medium's delay to the bit, the edge or the round trip decides the design]].

## Sources

- [PTP, clock drift, inertial navigation, DHS PNT](sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md)
- [Kulkarni et al. 2014 (HLC)](sources/autonomous-edge-systems/crdt-hlc-and-cap.md)
