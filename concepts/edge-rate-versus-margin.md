---
slug: edge-rate-versus-margin
name: "Edge rate against margin: rise time, not clock rate, sets the problem"
subjects: [high-speed-digital-design]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Physical layer]]"]
causes: []
neighbour: ["[[When a trace becomes a transmission line: electrical length and the critical length rule]]", "[[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]]", "[[Measuring the channel: TDR and the oscilloscope bandwidth rule]]", "[[I2C bus capacitance as the speed limit]]"]
same_principle: []
analogy:
  - target: "[[Driving fast on a narrow road: the problem is not the average speed but how sharply you have to steer]]"
    breaks_where: "the road analogy suggests slowing down is free; in a bus the edge rate is set by the driver silicon, not by the clock, so a slow clock does not buy a slow edge unless the driver is slew-rate limited"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the principle and why it is counter-intuitive: the trouble on a board is set by how fast the edges are, not by how fast the clock ticks, because a digital edge contains sine-wave components up to roughly 0.35 divided by its 10 to 90 percent rise time (Bogatin: a 1 ns edge needs components to about 350 MHz, a 350 ps edge to about 1 GHz), so a 10 MHz bus driven by a modern buffer with 500 ps edges carries 700 MHz energy and suffers reflections, crosstalk and emissions as if it were a 700 MHz signal."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it is the sharpness of the edge that matters, a slow clock with sharp edges is still a fast signal'"
  - id: c2
    slot: mechanism
    text: "Explains where the 0.35 comes from and what it means: an ideal square wave has odd harmonics falling as 1/f, and if the spectrum is cut off at some harmonic the reconstructed edge has a rise time of about 0.35 over that cut-off frequency, so the rule is really a statement about which frequencies must get through a channel for the edge to arrive intact; above that 'bandwidth' the channel may do what it likes, below it every impairment (loss, reflection, coupling) shapes the edge the receiver sees."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the trade-off the principle names: every fast interface buys bandwidth with margin, because a faster edge shortens the critical length (more traces become transmission lines), raises crosstalk (coupling is proportional to dV/dt and dI/dt), widens the spectrum into the lossy region and tightens the timing window, so the engineer's choices (slew-rate limited drivers, series damping, controlled impedance, equalisation, training) are all ways of buying back margin that the edge rate spent; the rule is approximate (Bogatin: if you care whether the constant is 0.35 or 0.5, do not use it) and the constant depends on the edge's shape."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it to the graph: this is the opening principle of signal integrity, the reason [[When a trace becomes a transmission line: electrical length and the critical length rule]] is stated in rise times rather than in clock rates, the reason [[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]] matters more each generation, and the same relation gives the oscilloscope bandwidth rule in [[Measuring the channel: TDR and the oscilloscope bandwidth rule]]; it sits under the [[Physical layer]] and is cousin to [[I2C bus capacitance as the speed limit]], where the wire's RC, not the protocol, caps the speed."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: m1
    text: "a 10 MHz bus cannot have signal-integrity problems because 10 MHz is a low frequency"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md
    source_confidence: solid
  - id: m2
    text: "the bandwidth needed for a digital signal is its clock frequency, or a fixed small multiple of it"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A board that has shipped for years with a 25 MHz parallel bus starts failing EMC and showing glitches after the buffer chip is replaced by a pin-compatible part from a newer process. Nothing in the firmware or the clock changed. Reason through what changed electrically and why every one of the symptoms follows from it."
  - lens: what_if
    text: "If the drivers on an existing bus were replaced by ones with edges three times slower, which signal-integrity problems would ease, which would stay, and what new timing problem might appear?"
  - lens: why_not
    text: "Why do layout rules talk about rise times and not about the clock rate of the interface, when the clock rate is the number printed on the datasheet?"
---

# Edge rate against margin: rise time, not clock rate, sets the problem

**In one breath.** On a board, the trouble comes from how sharp the edges are, not how fast the clock ticks. A slow bus with fast edges is a fast signal.

**Why it exists.** The clock rate is the number on the datasheet, so people assume a 10 MHz bus is safe. Then a buffer gets replaced by a newer part with 500 ps edges, and the same bus starts ringing, coupling into its neighbours and failing emissions. Nothing in the clock changed. What changed is the edge, and the edge carries energy far above the clock frequency.

**How it works.** A digital edge contains sine-wave components up to roughly 0.35 divided by its 10 to 90 percent rise time. A 1 ns edge needs about 350 MHz; a 350 ps edge needs about 1 GHz; a 500 ps edge on that 10 MHz bus puts out 700 MHz. The 0.35 comes from a square wave's harmonics: cut the series off at some frequency and the rebuilt edge has a rise time of about 0.35 over that cut-off. So the rule tells you which frequencies the channel must pass for the edge to arrive intact. Below that bandwidth, every impairment (loss, reflection, coupling) shapes what the receiver sees.

**Where it breaks.** Every fast interface buys bandwidth with margin. A faster edge shortens the critical length, so more traces become transmission lines. It raises crosstalk, which follows how fast voltage and current change. It pushes the spectrum into the lossy region and tightens the timing window. Slew-rate limited drivers, series damping, controlled impedance, equalisation and link training are all ways of buying that margin back. The rule itself is rough: Bogatin says if you care whether the constant is 0.35 or 0.5, do not use it, and the constant depends on the edge's shape.

**Nearest thing you already know.** Driving a narrow road: the danger is how sharply you steer, not your average speed. The analogy suggests slowing down is free; on a board the driver silicon sets the edge, so a slower clock does not buy a slower edge unless the driver is slew-rate limited.

## Notes

Root of the subject. Named as a principle because the same relation reappears in the oscilloscope bandwidth rule, in the critical length rule and in the loss budget. The 0.35 constant is for a Gaussian-like edge; flat-response systems need 0.4 to 0.5 (Bogatin's readers, Tektronix XYZs chapter 3).

## Sources

- [Bogatin, EDN Rule of Thumb #1; Johnson, Guard Traces](sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md)
- [TI SPRAAR7J High-Speed Interface Layout Guidelines](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
- [Tektronix XYZs of Oscilloscopes, chapter 3](sources/high-speed-digital-design/tektronix-eye-diagram-and-scope-bandwidth.md)
