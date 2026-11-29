---
slug: matching-networks
name: "Matching networks: L and pi sections and why they are narrow-band"
subjects: [rf-engineering]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[S-parameters, return loss and VSWR]]", "[[Maximum power transfer and the matched termination]]", "[[The bandwidth-versus-efficiency trade-off]]"]
causes: []
neighbour: ["[[The Smith chart]]", "[[PCB and chip antennas and their ground-plane dependence]]", "[[The vector network analyser]]"]
same_principle: []
analogy:
  - target: "[[A gearbox between an engine and the wheels]]"
    breaks_where: "a gearbox transforms at every speed; a reactive match transforms correctly at one frequency and drifts away on either side, which is the whole point of the concept"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why a network is needed and why it is built from reactances: the antenna, the amplifier and the line rarely present the same impedance, and a mismatch reflects power, so something must transform one impedance into the other; resistors could do it but would dissipate the power, whereas capacitors and inductors store and return energy without loss in principle, so a lossless transformer is built from reactances alone, at the cost of working only near one frequency."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-matching-and-smith-chart.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'two small parts, a coil and a capacitor, make the antenna look like 50 ohm to the radio, but only around the frequency they were chosen for'"
  - id: c2
    slot: mechanism
    text: "Describes the L-section and why its bandwidth is fixed: one reactance in shunt with the higher resistance and one in series with the lower, chosen so that at the design frequency the shunt element pulls the conductance to the target and the series element cancels the leftover reactance; the loaded Q is forced to sqrt(R_high / R_low - 1) by the ratio alone, so a 50 to 5 ohm transformation has Q of 3 and a bandwidth of roughly a third of the centre frequency, while a 50 to 500 ohm one is the same; on the Smith chart each element is one move along a constant-resistance or constant-conductance circle to the centre."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-matching-and-smith-chart.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States why pi and T networks exist and what no network can do: adding a third element gives a free choice of Q, so a pi network can be made narrower (to help filter harmonics) or, by cascading two low-ratio L-sections, broader than the single L; but a reactive network is exact at one frequency and its match degrades on either side, component tolerance and inductor Q eat into the result, and no finite lossless network can match a reactive load perfectly over a band, so the designer sets a bandwidth and accepts a VSWR limit across it."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the goal is [[Maximum power transfer and the matched termination]], the success criterion is [[S-parameters, return loss and VSWR]] read on [[The Smith chart]] from [[The vector network analyser]]; the narrowness is one face of [[The bandwidth-versus-efficiency trade-off]]; and the reason every product reserves a pi footprint at the antenna feed is that [[PCB and chip antennas and their ground-plane dependence]] shift with the enclosure, so TI recommends the network so that the antenna can always be matched in place."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
  - id: m1
    text: "'a matching network makes the antenna itself more efficient'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-antenna-fundamentals.md
    source_confidence: solid
  - id: m2
    text: "'an L-section can be designed to any bandwidth; it is only a question of choosing the right component values'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-matching-and-smith-chart.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 915 MHz match that gives 20 dB return loss at 915 MHz shows only 8 dB at 928 MHz, the top of the band. The load is a short loaded monopole. Explain why the match collapses so quickly and what, other than better components, could widen it."
  - lens: what_if
    text: "If the impedance to be matched to 50 ohm changed from 10 ohm to 2 ohm, what would happen to the network's loaded Q and bandwidth, and what would a designer change in the topology to keep the band?"
  - lens: why_not
    text: "Why is an antenna not matched with a simple resistive pad, which would present 50 ohm at every frequency?"
---

# Matching networks: L and pi sections and why they are narrow-band

**In one breath.** A matching network is two or three capacitors and inductors that make one impedance look like another, so the power goes where you want instead of bouncing back. It works properly at one frequency and drifts off on either side.

**Why it exists.** The antenna, the amplifier and the line almost never present the same impedance, and a mismatch reflects power ([[Maximum power transfer and the matched termination]]). A resistor network could fix the mismatch, but it would burn the power you are trying to deliver. Capacitors and inductors store energy and give it back, so in principle a network made only of reactances transforms impedance with no loss. The price is frequency.

**How it works.** The simplest is the L-section. One element goes in parallel with the higher resistance, one in series with the lower. At the design frequency the shunt element pulls the impedance onto the right resistance, and the series element cancels the reactance that is left. On [[The Smith chart]] each element is one move along a circle, ending at the centre. Here is the catch: the network's Q is fixed by the impedance ratio alone, sqrt(R_high / R_low - 1). So the bandwidth of an L-section is not a design choice. Add a third element, as a pi or T, and you get a free choice of Q.

**Where it breaks.** Any reactive network is exact at one frequency. A perfect match at all frequencies is not theoretically possible, so you specify a band and a VSWR limit across it and check it with [[S-parameters, return loss and VSWR]] on [[The vector network analyser]]. The narrowness is one face of [[The bandwidth-versus-efficiency trade-off]]. The network cannot make the antenna more efficient; it only delivers the available power to it. Small antennas detune with their surroundings ([[PCB and chip antennas and their ground-plane dependence]]), so TI recommends a pi footprint at every antenna feed, populated with a zero-ohm link if the antenna is already matched. Tune it with the antenna in the environment where it will be used.

**Nearest thing you already know.** A gearbox between engine and wheels: it lets one side's impedance suit the other's. It stops at speed: a gearbox transforms correctly at every speed, while a reactive match is correct at one frequency and drifts away either side, which is the whole point.

## Notes

The L-section element values are |X_1| = R_1 / Q and |X_2| = Q R_2. The Bode-Fano limit, which bounds the achievable match over a band for a given load Q, is the formal statement behind c3; no fetched source states it, so c3 relies on the single-frequency statements in the Wikipedia and TI texts.

## Sources

- [Wikipedia bundle: matching and the Smith chart](sources/rf-engineering/wikipedia-matching-and-smith-chart.md)
- [TI AN058: Antenna selection guide](sources/rf-engineering/ti-swra161b-antenna-selection-guide.md)
- [Wikipedia bundle: antenna fundamentals](sources/rf-engineering/wikipedia-antenna-fundamentals.md)
