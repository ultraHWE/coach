---
slug: bandwidth-efficiency-trade-off
name: "The bandwidth-versus-efficiency trade-off"
subjects: [rf-engineering]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The transmit and receive chains]]"]
requires: []
causes: []
neighbour: ["[[PCB and chip antennas and their ground-plane dependence]]", "[[Matching networks: L and pi sections and why they are narrow-band]]"]
same_principle: []
analogy:
  - target: "[[A bell: a heavy, low-loss bell rings long and pure at one pitch; a damped one answers many pitches but weakly]]"
    breaks_where: "a bell's damping only wastes energy, whereas an antenna's resistance can be either useful radiation or loss, and only the loss part buys bandwidth for nothing"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: a resonant structure stores energy and gives it back each cycle, and the ratio of stored to delivered energy per cycle is its Q, so anything that stores a lot of energy relative to what it radiates or passes (a small antenna, a sharp filter, a high-ratio matching network) answers only a narrow band of frequencies; the designer wants both a wide band and low loss, and the physics says the two pull against each other."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-antenna-fundamentals.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a small antenna is like a small bell: it works at one note and dies away fast if you try to make it broader'"
  - id: c2
    slot: mechanism
    text: "Explains the limit for antennas from its cause: Chu showed that a lossless antenna fitting in a sphere of radius a has Q at least 1/(ka)^3 + 1/(ka) with k = 2 pi / lambda, because the reactive near field stored around a small radiator grows as the cube of 1/(ka) while the radiated power is tied to a radiation resistance that falls with the square of size; fractional bandwidth is about 1/Q, so halving the size of an electrically small antenna cuts its bandwidth by roughly eight."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-antenna-fundamentals.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Names the escape hatch and its price: adding loss resistance lowers Q and widens the measured bandwidth, so a small antenna can be made to show a broad VSWR dip, but the extra bandwidth is bought with efficiency, because efficiency is R_rad / (R_rad + R_loss); the limit applies to lossless structures only, which is why claims of beating it are checked by measuring efficiency, not return loss."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-antenna-fundamentals.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Names where the same trade-off appears: a chip or meandered PCB antenna in [[PCB and chip antennas and their ground-plane dependence]] is small, so it is narrow or lossy or both, which is why TI's 2.4 GHz antenna loses most of its 250 MHz bandwidth when the ground plane changes; a high-ratio L-section in [[Matching networks: L and pi sections and why they are narrow-band]] has Q = sqrt(R_high / R_low - 1) fixed by the ratio and is narrow for the same reason; and a sharp channel filter trades passband loss for stopband rejection."
    axes: {transfer: 1, structure: 1}
    must_not: false
    source: sources/rf-engineering/ti-swra117d-2p4ghz-pcb-antenna.md
    source_confidence: solid
  - id: m1
    text: "'a wide VSWR bandwidth on a small antenna proves it is a good antenna'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-antenna-fundamentals.md
    source_confidence: solid
  - id: m2
    text: "'with a clever enough matching network any antenna can be made broadband and efficient'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-matching-and-smith-chart.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two 868 MHz chip antennas are on the bench. One shows a return loss better than 10 dB over 60 MHz, the other over only 20 MHz. The narrow one gives 3 dB more range in the chamber. Explain how both observations can be true at once."
  - lens: what_if
    text: "If the enclosure forced a 2.4 GHz antenna to shrink to half its current size, what would you expect to happen to its usable bandwidth and to its efficiency, and which of the two could the designer trade for the other?"
  - lens: why_not
    text: "Why can a designer not recover the bandwidth of an electrically small antenna by putting a better matching network in front of it?"
---

# The bandwidth-versus-efficiency trade-off

**In one breath.** Small, sharp or high-ratio RF parts are narrow-band, and the only free way to widen them is to add loss. You can have small, wide or efficient; pick two.

**Why it exists.** Designers want an antenna, filter or match that works across the whole band and wastes nothing. Every resonant structure stores energy and hands it back each cycle. The ratio of stored energy to what it radiates or passes per cycle is its Q. High Q means a narrow band, and making the thing smaller or sharper drives Q up.

**How it works.** For antennas the floor is the Chu-Harrington limit. A lossless antenna that fits inside a sphere of radius a has a Q of at least 1/(ka)^3 + 1/(ka), with k = 2 pi / lambda. The reason: as the radiator shrinks, the reactive field stored around it grows much faster than its radiation resistance. Fractional bandwidth is roughly 1/Q, so halving an electrically small antenna cuts its bandwidth by about eight. Now add loss resistance. Q drops and the measured match widens, but efficiency is radiation resistance over radiation plus loss, so you paid for the bandwidth in radiated power.

**Where it breaks.** The limit binds lossless structures, so a small antenna with a broad return-loss dip is as likely to be lossy as clever. Check efficiency, not return loss. A matching network cannot rescue it either: a high-ratio L-section in [[Matching networks: L and pi sections and why they are narrow-band]] has its Q fixed by the impedance ratio and is narrow for the same reason. A sharp channel filter makes the same trade, passband loss against rejection. And the environment moves things: TI's 2.4 GHz PCB antenna has about 250 MHz of bandwidth in free space and about 100 MHz once the dongle sits in a laptop and its ground plane changes, the practical face of [[PCB and chip antennas and their ground-plane dependence]].

**Nearest thing you already know.** A heavy, low-loss bell rings long and pure at one pitch; a damped bell answers many pitches, weakly. The analogy stops at the damping: a bell's damping is pure waste, while an antenna's resistance can be useful radiation or loss, and only the loss part buys bandwidth for nothing.

## Notes

The Bode-Fano bound on matching bandwidth is the counterpart for matching networks; no fetched source states it, so it is not used in the criteria.

## Sources

- [Wikipedia bundle: antenna fundamentals (Chu-Harrington limit, radiation resistance)](sources/rf-engineering/wikipedia-antenna-fundamentals.md)
- [TI AN043: Small size 2.4 GHz PCB antenna](sources/rf-engineering/ti-swra117d-2p4ghz-pcb-antenna.md)
- [Wikipedia bundle: matching and the Smith chart (L-section Q)](sources/rf-engineering/wikipedia-matching-and-smith-chart.md)
