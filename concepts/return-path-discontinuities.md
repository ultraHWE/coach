---
slug: return-path-discontinuities
name: "Return-path discontinuities: slots, splits and layer changes"
subjects: [high-speed-digital-design]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The return path: current returns under the signal at high frequency]]"]
causes: ["[[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]]"]
neighbour: ["[[DDR board design: fly-by, length matching and on-die termination]]", "[[Differential pairs on a board: coupling, differential impedance and intra-pair skew]]", "[[Characteristic impedance: what the trace geometry and the dielectric set]]"]
same_principle: []
analogy:
  - target: "[[A footbridge removed from a riverside path: everyone walking back has to detour to the next bridge, and the detour crowds every path it passes]]"
    breaks_where: "walkers detour at the same speed; current detouring round a slot adds inductance that delays and rounds the edge and, at high enough frequency, radiates, which has no walking equivalent"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the failure and its symptoms: when a fast signal crosses a slot, a split between planes, a void under a connector or pad field, or changes layers without a nearby stitching via, its return current cannot stay under it and must detour around the obstacle, which enlarges the current loop; TI lists the results as excess radiated emissions from the unbalanced current, extra delay from the added series inductance, interference with adjacent signals, and degraded signal integrity (more jitter, reduced amplitude), and an IEEE EMC case reports 17 dB less emission from bridging one slot with copper tape."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a gap in the ground under a fast trace makes its current take a long way round, and that long loop acts like an antenna and a resistor-inductor in the signal path'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism in the signal's own terms: the trace over the slot loses its reference, so for that stretch its characteristic impedance jumps (less capacitance, more inductance) and the edge sees an inductive discontinuity that reflects part of it and rounds the rest; the detouring return current is a common-mode current that no longer cancels the signal's field, so the loop radiates at the edge's spectral content and couples magnetically into every trace whose own return shares the detour, which is why a slot turns one aggressor into many and why the victims are often far from the aggressor trace."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/archambeault-ieee-emc-return-current.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the cures and their limits: the first-order fix is not to cross (route around, or do not split the plane at all and partition by placement instead); where a crossing is unavoidable a stitching capacitor across the split (1 uF or less, as close to the crossing as possible) or a stitching via between same-net planes within about 200 mils of the signal via gives the return a short path, but a capacitor is only a bridge within its useful frequency range and adds its own inductance, so it buys back part of the margin, not all; and the failure scales with edge rate, so a board that passes with one driver family can fail when a faster pin-compatible part is fitted."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it to the graph: it is the violation of [[The return path: current returns under the signal at high frequency]]; it manifests as a local step in [[Characteristic impedance: what the trace geometry and the dielectric set]]; it causes [[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]] by a route that spacing rules do not catch; [[DDR board design: fly-by, length matching and on-die termination]] applies the stitching rules at every reference change; and [[Differential pairs on a board: coupling, differential impedance and intra-pair skew]] explains why a tightly coupled pair tolerates a short slot that would wreck a single-ended trace."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md
    source_confidence: solid
  - id: m1
    text: "a split ground plane keeps digital noise out of the analogue section regardless of where the traces run"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/archambeault-ieee-emc-return-current.md
    source_confidence: solid
  - id: m2
    text: "a stitching capacitor across a split restores the return path completely, so crossing a split is harmless if one is fitted"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A product fails radiated emissions at 240 MHz and 720 MHz. The only trace with that content is an 80 MHz SPI clock with 1 ns edges, 4 cm long, which the layout shows crossing a 2 mm gap between the digital and analogue ground pours. Reason through why those two frequencies appear, why the gap matters more than the trace length, and what the cheapest confirming experiment is."
  - lens: what_if
    text: "If the same clock trace were changed into a tightly coupled differential pair but still crossed the gap, what would improve and what would remain, and why?"
  - lens: why_not
    text: "Why do layout guides prefer rerouting a trace around a plane void over simply adding a capacitor across the void next to the crossing?"
---

# Return-path discontinuities: slots, splits and layer changes

**In one breath.** Cut the plane under a fast trace and its return current has to go around the cut. That detour is a bigger loop, and a bigger loop radiates, couples and slows the edge.

**Why it exists.** At high frequency the return wants to run directly under the signal. Plenty of things take that path away: a slot, a split between planes, a void under a connector or pad field, or a layer change with no stitching via nearby. TI lists what follows: excess radiated emissions, added delay from the extra inductance, interference with neighbouring signals, and worse signal integrity (more jitter, less amplitude). One EMC case study cut emissions by 17 dB just by bridging a slot with copper tape.

**How it works.** Over the gap, the trace loses its reference. Its impedance jumps for that stretch: less capacitance, more inductance. The edge meets an inductive bump that reflects part of it and rounds the rest. Meanwhile the return current detours around the gap. Now it no longer cancels the signal's field, so it behaves as a common-mode current. The loop radiates at the edge's frequencies and couples magnetically into every trace whose return shares the detour. That is why one slot turns one aggressor into many, and why the victims can sit far from the aggressor trace.

**Where it breaks.** The real fix is not to cross: route around, or do not split the plane and partition by placement instead. If you must cross, put a stitching capacitor across the split (1 uF or less, right at the crossing), or a stitching via between same-net planes within about 200 mils of the signal via. A capacitor only bridges within its useful frequency range and adds its own inductance, so it buys back part of the margin, not all of it. And the damage scales with edge rate: a board that passes with one driver can fail when a faster pin-compatible part goes in.

**Nearest thing you already know.** Taking out a footbridge on a riverside path: everyone walking back detours to the next bridge and crowds every path on the way. Walkers detour at the same speed; current detouring round a slot adds inductance that delays and rounds the edge, and it radiates, which walking has no equivalent for.

## Notes

The 17 dB figure is from an IEEE EMC troubleshooting deck surfaced by the search index, not fetched in full. The differential-pair caveat (a coupled pair tolerates a short slot) is engineering practice stated in the differential-pair concept and marked thin there.

## Sources

- [TI SPRAAR7J High-Speed Interface Layout Guidelines](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
- [Archambeault, IEEE EMC Newsletter](sources/high-speed-digital-design/archambeault-ieee-emc-return-current.md)
- [TI SPRACU1A DDR4 guide (stitching at reference changes)](sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md)
