---
slug: crosstalk-and-guard-traces
name: "Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail"
subjects: [high-speed-digital-design]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The return path: current returns under the signal at high frequency]]", "[[Edge rate against margin: rise time, not clock rate, sets the problem]]"]
causes: ["[[Jitter: random, deterministic and total jitter at a BER]]"]
neighbour: ["[[Differential pairs on a board: coupling, differential impedance and intra-pair skew]]", "[[Differential signalling and common-mode rejection]]", "[[Return-path discontinuities: slots, splits and layer changes]]", "[[DDR board design: fly-by, length matching and on-die termination]]"]
same_principle: []
analogy:
  - target: "[[Two people talking in adjacent phone booths: the thinner the wall and the louder the speaker, the more leaks; a third booth between them helps only if its wall is thick]]"
    breaks_where: "the booth hides the two directions: coupled noise runs backward to the aggressor's source end and forward with the edge, with different sizes and shapes, and a solid floor (the plane) does more than any wall"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what crosstalk is and when it happens: a changing current and voltage on one trace induce current and voltage on a neighbour through the mutual inductance and mutual capacitance between them, so crosstalk exists only while the aggressor is switching (a DC signal cannot cause it but can be a victim), it is proportional to the edge rate, and it appears at the victim as a glitch that can be sampled as a bit or shift a crossing in time; it is the failure mode that spacing rules exist to prevent, and TI's rule for gigabit pairs is a pair-to-pair spacing of five trace widths (5W), 30 mils for 6 mil traces, rising to 50 mils next to a clock or any periodic signal."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a fast edge on one trace leaks a little copy of itself into the trace next to it, through the gap between them'"
  - id: c2
    slot: mechanism
    text: "Explains the two ends and why they differ: the capacitively coupled current flows both ways along the victim while the inductively coupled voltage drives current backward, so at the near end (the aggressor's source end) the two add and at the far end they subtract; near-end crosstalk is a long low pulse that saturates once the coupled length exceeds about half the edge's spatial length, far-end crosstalk is a short pulse that keeps growing with coupled length and with edge rate, and in a homogeneous stripline the two coupling terms cancel so far-end crosstalk is nearly zero, whereas a microstrip's air-and-laminate dielectric gives the even and odd modes different speeds and leaves a far-end pulse."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "Explains the levers and their order: crosstalk falls roughly with the square of the spacing and rises roughly with the square of the trace's height above its reference plane (Johnson), so a thinner dielectric under the signal layer cuts coupling more than widening the gap and lets rules such as 3W or 5W be relaxed, which is why the stack-up is the first crosstalk decision and TI's DDR4 guide spaces nets by the distance to their plane; parallel run length matters because coupling accumulates along it (keep parallel runs short, cross other layers at right angles), and clocks and strobes get extra spacing because a glitch on them costs a whole transfer rather than one bit."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains why guard traces usually disappoint on a digital board: a guard works only by offering the aggressor's return current a path closer than the one it already has, and over a solid plane the plane is already that path (Johnson calls it the biggest guard trace you will ever see), so a guard between two traces over a plane needs 3W of room that spacing alone would use better; a guard that is not grounded at both ends (and at intervals short compared with the edge length) floats or resonates and can raise crosstalk, Altium reports stitched pours forming an open resonant cavity between the coupled traces, and the only configuration shown to help is a stripline guard shorted at both ends against near-end crosstalk; on two-layer analogue boards without a plane the same guard cuts crosstalk by an order of magnitude, which is where the habit comes from."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it requires [[The return path: current returns under the signal at high frequency]] (the plane cancels what would otherwise couple) and [[Edge rate against margin: rise time, not clock rate, sets the problem]] (coupling scales with dV/dt); [[Return-path discontinuities: slots, splits and layer changes]] creates crosstalk by a detour that no spacing rule sees; [[Differential pairs on a board: coupling, differential impedance and intra-pair skew]] uses the same coupling inside the pair on purpose, and [[Differential signalling and common-mode rejection]] is why a pair tolerates crosstalk that hits both lines; at the receiver, crosstalk on an edge is the bounded uncorrelated component of [[Jitter: random, deterministic and total jitter at a BER]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: m1
    text: "a grounded guard trace between two signals always reduces the crosstalk between them"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md
    source_confidence: solid
  - id: m2
    text: "crosstalk depends only on the spacing between the two traces"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 64-bit parallel bus shows occasional bit errors only on the lines routed next to the strobe, and only on the board built on the thicker 8-layer stack-up; the 6-layer prototype with the same artwork was clean. Reason through what changed for those lines and why the strobe's neighbours are the ones affected."
  - lens: what_if
    text: "If two long parallel microstrip traces were moved, unchanged, to an inner stripline layer between two planes, what happens to the noise seen at the far end of the victim and at its near end, and why do the two ends behave differently?"
  - lens: why_not
    text: "Why do high-speed layout guides tell you to bring the ground plane closer instead of adding a grounded trace between two signals that are coupling?"
---

# Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail

**In one breath.** Crosstalk is one trace's switching leaking onto its neighbour. You fight it with the stack-up and spacing first; a guard trace is usually the wrong tool on a board with a plane.

**Why it exists.** Two traces side by side share mutual inductance and mutual capacitance. When the aggressor switches, it pushes current and voltage into the victim. A DC line cannot cause it but can still be hit. The victim sees a glitch that gets sampled as a bit, or a crossing shifted in time. And it scales with edge rate, so faster parts make it worse on the same artwork.

**How it works.** The coupled noise splits two ways. The capacitive part flows both directions along the victim; the inductive part drives current backward. At the near end, the aggressor's source end, they add: a long, low pulse that stops growing once the coupled length passes about half the edge's spatial length. At the far end they subtract: a short pulse that keeps growing with length and edge rate. In a uniform stripline the two cancel and far-end noise nearly vanishes. Microstrip has air above and laminate below, so its modes travel at different speeds and a far-end pulse is left. Crosstalk falls roughly with the square of spacing and rises with the square of height above the plane. That makes the stack-up the first lever. Spacing rules follow: 3W, TI's 5W between gigabit pairs, 50 mils next to a clock.

**Where it breaks.** Guard traces disappoint over a solid plane. A guard only helps by offering the aggressor's return current a closer path, and the plane already is that path. A guard needs 3W of room that plain spacing would use better. Ground it sparsely, or leave an end floating, and it can resonate and make things worse. The only configuration shown to help is a stripline guard shorted at both ends, against near-end noise. The habit comes from two-layer analogue boards with no plane, where a guard really does cut crosstalk a lot.

**Nearest thing you already know.** Two people in adjacent phone booths: the thinner the wall and the louder the speaker, the more leaks. The booth hides the two directions, backward and forward noise with different sizes and shapes, and a solid floor (the plane) does more than any extra wall.

## Notes

The near-end saturation and far-end growth statements (c2) are from the search index's summary of secondary articles plus the Altium page's sign and stripline statements, so c2 is marked thin. The In Compliance measurements with dB figures per guard configuration returned HTTP 403.

## Sources

- [Johnson, Guard Traces; Bogatin](sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md)
- [Altium: crosstalk analysis and reduction](sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md)
- [TI SPRAAR7J (5W rule, keep-outs)](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
- [TI SPRACU1A (spacing by plane distance)](sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md)
