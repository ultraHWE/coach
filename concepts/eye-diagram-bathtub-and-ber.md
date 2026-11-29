---
slug: eye-diagram-bathtub-and-ber
name: "Eye diagrams, bathtub curves and BER"
subjects: [high-speed-digital-design]
kind: tool
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Jitter: random, deterministic and total jitter at a BER]]", "[[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]]"]
causes: []
neighbour: ["[[EVM and BER as quality measures]]", "[[Equalisation as a black box: de-emphasis, CTLE and DFE]]", "[[Measuring the channel: TDR and the oscilloscope bandwidth rule]]", "[[PCIe link training, equalisation and the generations]]"]
same_principle: []
analogy:
  - target: "[[Photographing every car crossing a junction on one long exposure: the clear patch in the middle is where you could safely stand]]"
    breaks_where: "a photograph shows what happened in a minute; a link must be judged at one error in a trillion bits, which no exposure is long enough to show, so the clear patch has to be extrapolated from the blur's statistics"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what the eye shows and why it is the standard view: overlaying every unit interval of a data stream on one plot, triggered by the clock or by a recovered clock, turns a long waveform into a picture whose open centre is the region in voltage and time where a bit can be sampled correctly, so vertical closure shows noise, crosstalk and loss, horizontal closure shows jitter, the crossing region shows rise and fall times and duty-cycle distortion, and a mask test (a keep-out region the signal must not enter) gives a pass-or-fail check; its limit is that a scope collects only so many edges, so it cannot show events rarer than about 1e-5 while links need 1e-12."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/tektronix-eye-diagram-and-scope-bandwidth.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'pile every bit on top of every other bit; the hole left in the middle is where the receiver can safely look'"
  - id: c2
    slot: mechanism
    text: "Explains the bathtub curve and the role of the error rate: because random jitter is Gaussian, any eye closes completely if you wait long enough, so an eye opening only means something at a stated confidence; sliding a sampling point across the unit interval and counting the fraction of bits in error gives a curve that is high near the crossings and falls steeply toward the centre, and reading its width at a chosen error rate (1e-12 is the usual specification point) gives the eye opening at that BER; Tektronix's worked example shows a 0.5 UI opening at 1e-3 shrinking to 0.25 UI at 1e-5, and a system whose scope eye looked identical to another's being only 26 percent open at 1e-12."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/tektronix-jitter-primer.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains how the low-probability region is reached and what the measurement depends on: direct measurement to 1e-12 needs a bit-error-rate tester that sees every bit (10^12 bits at 10 Gbit/s is 100 s per point, so a full bathtub is hours), so in practice the floor of the curve is extrapolated from the jitter decomposition on a smaller sample, which makes the result only as good as the random-versus-deterministic separation; the eye also depends on what clock triggered it (a recovered clock hides the jitter the receiver would track) and on the scope's bandwidth and the probe's loading, and for an equalised link the compliance eye is taken after a specified reference equaliser, so a closed eye at the receiver pin does not mean a failing link."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/tektronix-eye-diagram-and-scope-bandwidth.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it to the graph: it is the picture of [[Jitter: random, deterministic and total jitter at a BER]] (horizontal) and [[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]] (vertical); it is read after [[Equalisation as a black box: de-emphasis, CTLE and DFE]] for compliance, drawn by an oscilloscope subject to the bandwidth rule in [[Measuring the channel: TDR and the oscilloscope bandwidth rule]], targeted at the 1e-12 BER that [[PCIe link training, equalisation and the generations]] trains to, and it is the binary-link cousin of the RF subject's [[EVM and BER as quality measures]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/grl-pcie-link-equalization.md
    source_confidence: solid
  - id: m1
    text: "an eye that looks open on the oscilloscope proves the link will run error-free"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/tektronix-jitter-primer.md
    source_confidence: solid
  - id: m2
    text: "a closed eye measured at the receiver pin means the link cannot work"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/grl-pcie-link-equalization.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A production test uses a 2 ms oscilloscope capture of the eye with a mask and passes every board, yet field returns show about one link failure per thousand units per month, always on the longest cable. Reason through what the test can and cannot see, and what the field failures say about the shape of the bathtub curve."
  - lens: what_if
    text: "If the eye of a link were captured triggered by the transmitter's clock and then again triggered by the receiver's recovered clock, which of the two would look better, which one matters for the receiver, and why do they differ?"
  - lens: why_not
    text: "Why is a link's eye quoted at an error rate such as one in a trillion rather than as a single opening in picoseconds?"
---

# Eye diagrams, bathtub curves and BER

**In one breath.** The eye diagram stacks every bit on top of each other so you can see where it is safe to sample. The bathtub curve tells you how big that safe zone really is at the error rate you care about.

**Why it exists.** A long waveform tells you very little at a glance. Overlay every unit interval on one plot, triggered by the clock or a recovered clock, and you get a picture with an open centre. That opening is where a bit samples correctly. Vertical closure shows noise, crosstalk and loss. Horizontal closure shows jitter. The crossings show rise and fall times and duty-cycle distortion. Draw a mask, a keep-out the trace must not touch, and you have a pass-or-fail check.

**How it works.** Random jitter is Gaussian, so any eye closes if you wait long enough. An opening only means something at a stated confidence. So you slide the sampling point across the interval and count the fraction of bits in error. The result is high near the crossings and drops steeply toward the centre: the bathtub. Read its width at the spec's error rate, usually 1e-12, and that is the eye opening that counts. Tektronix shows a 0.5 UI opening at 1e-3 shrinking to 0.25 UI at 1e-5. Two systems with identical scope eyes can differ: one was only 26 percent open at 1e-12.

**Where it breaks.** A scope collects too few edges to show anything rarer than about 1e-5. Measuring to 1e-12 needs a bit-error-rate tester that sees every bit: at 10 Gbit/s that is 100 s per point, hours for a full curve. So the floor is usually extrapolated from the jitter decomposition, and the answer is only as good as that split. The eye also depends on the trigger (a recovered clock hides jitter the receiver would track), on scope bandwidth and probe loading. For an equalised link, compliance is judged after a reference equaliser, so a closed eye at the pin does not mean a failing link.

**Nearest thing you already know.** A long-exposure photo of every car crossing a junction; the clear patch in the middle is where you could stand. A photo shows a minute, but a link is judged at one error in a trillion bits, so the clear patch has to be extrapolated from the blur's statistics.

## Notes

Tool concept at the black-box layer: what the picture shows, how the bathtub is read, and what the measurement depends on. The 100 s per point arithmetic is the researcher's, from the definition of BER.

## Sources

- [Tektronix: Anatomy of an Eye Diagram; XYZs chapter 3](sources/high-speed-digital-design/tektronix-eye-diagram-and-scope-bandwidth.md)
- [Tektronix jitter primer (bathtub)](sources/high-speed-digital-design/tektronix-jitter-primer.md)
- [Granite River Labs (compliance after reference equaliser, 1e-12 target)](sources/high-speed-digital-design/grl-pcie-link-equalization.md)
