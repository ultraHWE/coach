---
slug: via-design-anti-pads-and-stubs
name: "Via design: the barrel, the anti-pad, the stub and back-drilling"
subjects: [pcb-layout]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Characteristic impedance: what the trace geometry and the dielectric set]]", "[[The stack-up: layer count, layer order and which plane each signal sees]]"]
causes: []
neighbour: ["[[Reflections and the termination schemes: series, parallel, Thevenin and AC]]", "[[Measuring the channel: TDR and the oscilloscope bandwidth rule]]", "[[HDI and microvias as a black box: when pitch forces sequential lamination]]", "[[Return-path discontinuities: slots, splits and layer changes]]", "[[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]]"]
same_principle: []
analogy:
  - target: "[[A lift shaft that continues below the lowest floor anyone uses: the empty section still echoes every call made in the shaft]]"
    breaks_where: "an echo in a shaft is a nuisance at all pitches; a via stub cancels the signal only near the frequency where the stub is a quarter wavelength, so it is harmless at low data rates and a deep notch at one specific frequency that the data rate may or may not reach"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what a via is electrically and why it is a problem for fast signals: a plated barrel passing through the board with a pad on each layer it touches and an anti-pad (a clearance hole) in every plane it passes, so it is a short section whose impedance differs from the trace, capacitive where the pads and the barrel face the planes and inductive along its length; TI's statement is that 'A via presents a short section of change in geometry to a trace and can appear as a capacitive and/or an inductive discontinuity. These discontinuities result in reflections and some degradation of a signal as it travels through the via.'"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a via is a tiny vertical wire with a hole cut around it in every copper sheet it passes; the signal feels it as a bump'"
  - id: c2
    slot: mechanism
    text: "Explains the stub as the dominant effect: when the signal enters on layer 1 and leaves on layer 3 of a twelve-layer board, the barrel below layer 3 carries no signal but is still connected, so part of the wave runs down it, reflects off the open end and returns delayed, cancelling the main signal where the stub is a quarter wavelength, f = c / (4 L sqrt(Dk_eff)), so 'longer via stubs resonate at lower frequencies and increase insertion loss', and TI says 'In most cases, the stub portion of the via present significantly more signal degradation than the signal portion of the via'; the anti-pad sets the via's capacitance against the planes, so 'Increasing the via anti-pad diameter reduces the capacitive effects of the via and the overall insertion loss' (30 mil suggested); and the via is also a return-path discontinuity, so it needs a ground via beside it."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Gives the remedies and their limits: route fast signals to the layer that leaves the shortest stub (top-to-bottom transitions leave none), keep stubs under 15 mil (TI), and back-drill the rest, a second larger drill from the far side that removes the unused barrel, which leaves 5-10 mil of residual stub by drill tolerance and costs a process step; blind, buried and microvias avoid the stub altogether at HDI cost; an anti-pad that is too large removes the plane under the neighbouring traces and becomes a void; and all of this is invisible below a few gigabits per second, where the via's ordinary parasitics are the whole story and the fab's aspect-ratio and annular-ring limits (drill at least 0.15 mm, ring 0.15-0.25 mm) are the only via rules that matter."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the discontinuity is measured against [[Characteristic impedance: what the trace geometry and the dielectric set]] and seen with [[Measuring the channel: TDR and the oscilloscope bandwidth rule]]; its reflection is one more term in [[Reflections and the termination schemes: series, parallel, Thevenin and AC]]; the stub length is set by [[The stack-up: layer count, layer order and which plane each signal sees]]; the via's missing return is [[Return-path discontinuities: slots, splits and layer changes]]; the stub-free alternative is [[HDI and microvias as a black box: when pitch forces sequential lamination]]; and drill size, aspect ratio and annular ring are [[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/jlcpcb-capabilities-stackups-thermal-relief.md
    source_confidence: solid
  - id: m1
    text: "'a via's effect on a signal is set by its length through the board, so the layer it exits on makes no difference'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: m2
    text: "'a smaller anti-pad is always better because it keeps the plane as solid as possible'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 10 Gbps link on a 2.4 mm thick backplane shows a deep notch in its insertion loss near 8 GHz and fails; the same link on a 1.0 mm board passes. The traces, pairs and connectors are identical. Explain what in the thick board produces the notch, why its frequency is where it is, and the two fabrication options that would move or remove it."
  - lens: what_if
    text: "If a designer enlarged every anti-pad on a high-speed via from 20 mil to 40 mil to cut via capacitance, what improves on the via and what gets worse for the traces that pass beside it on the adjacent layer?"
  - lens: why_not
    text: "Why not back-drill every signal via on a board as a matter of course, since removing unused copper can only help?"
---

# Via design: the barrel, the anti-pad, the stub and back-drilling

**In one breath.** A via is a small impedance bump in a fast signal's path, and the unused bit of barrel hanging below the exit layer, the stub, is usually the worst part of it.

**Why it exists.** A via is a plated tube through the board, with a pad on each layer it touches and a clearance hole, the anti-pad, in every plane. To a fast signal it is a short section that does not match the trace. It looks capacitive where pads and barrel face the planes, and inductive along its length. So it reflects and degrades the signal.

**How it works.** Say the signal enters on layer 1 and leaves on layer 3 of a twelve-layer board. The barrel below layer 3 carries no signal but stays connected. Part of the wave runs down it, bounces off the open end and returns late. Where the stub is a quarter wavelength, the echo cancels the signal: a notch. Longer stubs notch lower frequencies. TI says the stub usually does more damage than the part of the via that carries the signal. The anti-pad sets the via's capacitance to the planes, so a bigger anti-pad lowers it and the loss with it. The via also breaks the return path, so it wants a ground via beside it, per [[Return-path discontinuities: slots, splits and layer changes]].

**Where it breaks.** Every fix costs something. Route to the layer that leaves the shortest stub; a top-to-bottom transition leaves none. Keep stubs under 15 mil. Back-drill the rest with a larger drill from the far side, which leaves 5 to 10 mil by tolerance and adds a process step. Blind, buried and microvias avoid stubs entirely, at the cost of [[HDI and microvias as a black box: when pitch forces sequential lamination]]. An anti-pad that is too big removes plane from under neighbouring traces and becomes a void. Below a few gigabits per second none of this shows, and the fab's drill and ring limits are the only via rules that matter.

**Nearest thing you already know.** It is a lift shaft that continues below the lowest floor anyone uses, and the empty section still echoes every call. It breaks because a shaft echoes at every pitch, while a stub only cancels near its quarter-wave frequency, so it is harmless at low data rates and a deep notch at one frequency.

## Notes

The IPC APEX paper on via-stub and anti-pad sensitivity (electronics.org E2S18_02) could not be fetched (TLS failure); TI SPRAAR7's via section carries the stub rule and the anti-pad recommendation (30 mil suggested), and the resonance formula f = c / (4 L sqrt(Dk_eff)) is standard transmission-line physics. Fab limits: drill at least 0.15 mm, ring 0.15-0.25 mm. Related: [[Characteristic impedance: what the trace geometry and the dielectric set]], [[The stack-up: layer count, layer order and which plane each signal sees]], [[Reflections and the termination schemes: series, parallel, Thevenin and AC]], [[Measuring the channel: TDR and the oscilloscope bandwidth rule]], [[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]].

## Sources

- [TI SPRAAR7J High-Speed Interface Layout Guidelines (sections 3.6-3.9)](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
- [JLCPCB capabilities (drill, via and annular-ring limits)](sources/pcb-layout/jlcpcb-capabilities-stackups-thermal-relief.md)
- [Altium HDI white paper; Atlas HDI guide (stub-free alternatives)](sources/pcb-layout/hdi-microvias-altium-atlas.md)
