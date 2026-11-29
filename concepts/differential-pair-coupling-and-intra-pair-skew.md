---
slug: differential-pair-coupling-and-intra-pair-skew
name: "Differential pairs on a board: coupling, differential impedance and intra-pair skew"
subjects: [high-speed-digital-design]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Differential signalling and common-mode rejection]]", "[[Characteristic impedance: what the trace geometry and the dielectric set]]"]
causes: []
neighbour: ["[[Skew and length matching: why the rules are what they are]]", "[[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]]", "[[USB signalling and speed tiers]]", "[[Ethernet magnetics and galvanic isolation]]", "[[Return-path discontinuities: slots, splits and layer changes]]"]
same_principle: []
analogy:
  - target: "[[Two rowers in a pair boat: it goes straight only while both strokes land together, and the harder they row the more a small mistiming shows]]"
    breaks_where: "the boat's mistiming is a steering error; a pair's mistiming converts part of the signal into common mode, which radiates and which the receiver cannot use, and the conversion grows with the edge's bandwidth, not with the swing"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what a board pair adds to the cable picture: two traces routed side by side over a plane couple to each other as well as to the plane, so the pair has two modes with two impedances, the odd mode (the traces driven oppositely, which is the signal) and the even mode (driven together, which is common-mode noise), and the specification's differential impedance (100 ohm for PCIe and SATA, 90 ohm for USB, 80 ohm for DDR4 strobes) is twice the odd-mode impedance; because coupling lowers the odd-mode impedance, a tightly coupled pair needs narrower or higher traces than two single-ended lines of the same target, and TI's DDR4 guide sets the pair gap at twice the width or slightly more so that the differential impedance is twice the single-ended value."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the two wires of a pair also talk to each other, so the pair has its own impedance, which the fabricator sets by how close together they run'"
  - id: c2
    slot: mechanism
    text: "Explains the trade-off between tight and loose coupling: a tightly coupled pair carries much of its return current in the other trace, so it is less sensitive to the plane (it survives a short slot or a connector pin field), rejects common-mode coupling better and takes less room, but its impedance depends on the gap, which every pad, via and serpentine disturbs, and the two traces must stay symmetric throughout (TI: route pairs together, symmetric and parallel, with equal via counts and deviations only at the package and connector); a loosely coupled pair is two single-ended lines that happen to be subtracted, easier to hold at impedance through discontinuities and easier to length-match, but it returns through the plane and so needs the plane intact."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "Explains intra-pair skew and mode conversion: if one trace of the pair is longer or runs through a slower dielectric, its edge arrives late and for that interval the receiver sees half the swing while the other half appears as a common-mode step, so skew both narrows the differential eye and manufactures common-mode noise that radiates and that the common-mode rejection cannot remove; TI's budgets are 5 mils of intra-pair mismatch for PCIe, SATA and USB 3 pairs (0.4 ps for a DDR4 strobe pair), with serpentine corrections added at the point of the mismatch, and the glass weave of the laminate (epoxy with a dielectric constant near 3, glass near 6) can skew a pair that is perfectly matched on paper, which TI mitigates by rotating the image 10 to 35 degrees, zig-zag routing or a tighter weave style."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it to the graph: it requires [[Differential signalling and common-mode rejection]] (why the difference carries the bit) and [[Characteristic impedance: what the trace geometry and the dielectric set]] (odd-mode impedance is that definition for two traces); its skew budget is [[Skew and length matching: why the rules are what they are]] applied inside one signal, its coupling is the same physics as [[Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail]], a coupled pair's tolerance of [[Return-path discontinuities: slots, splits and layer changes]] follows from where its return flows, [[USB signalling and speed tiers]] is an instance, and the common-mode current that skew creates is what the choke in [[Ethernet magnetics and galvanic isolation]] absorbs."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-snla187-lvds-owners-manual.md
    source_confidence: solid
  - id: m1
    text: "a 100 ohm differential pair is two 100 ohm single-ended traces"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md
    source_confidence: solid
  - id: m2
    text: "intra-pair skew only reduces the signal amplitude a little and has no other effect"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Ten boards from one fabrication lot pass a radiated-emissions test and three fail at a frequency that matches a SuperSpeed link, even though the artwork is identical and the pairs are matched to 2 mils. Reason through what could differ between boards from the same artwork and why the failure appears as emission rather than as data errors."
  - lens: what_if
    text: "If a 100 ohm pair with a 4 mil gap were spread to a 20 mil gap for a short stretch to pass between two vias, what happens to its impedance in that stretch, and what would have to change to keep it at 100 ohm?"
  - lens: why_not
    text: "Why do layout guides insist that the two traces of a pair take the same number of vias and bend together, when a single-ended trace is allowed any number of vias within its loss budget?"
---

# Differential pairs on a board: coupling, differential impedance and intra-pair skew

**In one breath.** A differential pair on a board is two traces that talk to each other as well as to the plane. Keep them symmetric and matched, or the signal leaks into common mode.

**Why it exists.** Put two traces side by side over a plane and they couple. Now the pair has two ways to move: driven in opposite directions (odd mode, the signal) and driven together (even mode, common-mode noise). Each has its own impedance. The spec's differential impedance is twice the odd-mode value: 100 ohm for PCIe and SATA, 90 ohm for USB, 80 ohm for DDR4 strobes. Coupling pulls the odd-mode impedance down, so a tight pair needs narrower traces than two single-ended lines at the same target. That is why "100 ohm differential" does not mean two 100 ohm traces.

**How it works.** In a tight pair, much of the return current runs in the other trace. So the pair cares less about the plane: it survives a short slot or a connector pin field, rejects common-mode coupling better and takes less room. The catch is that its impedance now depends on the gap, and every pad, via and serpentine disturbs the gap. So TI says route pairs together, symmetric and parallel, with equal via counts. A loose pair is really two single-ended lines that happen to be subtracted. It is easier to hold at impedance and to length-match, but it returns through the plane and needs the plane intact.

**Where it breaks.** If one trace is longer, or runs through slower dielectric, its edge arrives late. For that moment the receiver sees half the swing, and the other half becomes a common-mode step. So skew narrows the differential eye and creates common-mode noise that radiates and that the receiver cannot remove. TI budgets 5 mils of intra-pair mismatch for gigabit pairs and fixes it at the point of mismatch. Even a pair matched on paper can skew if one trace rides over glass and the other over epoxy; TI counters that by rotating the image or zig-zagging the route.

**Nearest thing you already know.** Two rowers in one boat: pull together and it goes straight. Where it stops: their mistiming is a steering error, while a pair's mistiming turns part of the signal into common mode that radiates, and that grows with the edge's bandwidth, not the swing.

## Notes

The tight-versus-loose coupling trade-off (c2) is engineering practice supported by TI's symmetry and gap rules but not stated as such in a fetched source, so it is marked thin. The fibre-weave numbers (epoxy about 3, glass about 6) are TI's.

## Sources

- [TI SPRAAR7J (fibre weave, symmetry, intra-pair skew)](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
- [TI SPRACU1A (pair gap and differential impedance)](sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md)
- [TI SNLA187 LVDS Owner's Manual (via the existing differential concept)](sources/embedded-interfaces/ti-snla187-lvds-owners-manual.md)
