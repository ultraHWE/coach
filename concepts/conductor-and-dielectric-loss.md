---
slug: conductor-and-dielectric-loss
name: "Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency"
subjects: [high-speed-digital-design]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Edge rate against margin: rise time, not clock rate, sets the problem]]", "[[Characteristic impedance: what the trace geometry and the dielectric set]]"]
causes: ["[[Equalisation as a black box: de-emphasis, CTLE and DFE]]"]
neighbour: ["[[Eye diagrams, bathtub curves and BER]]", "[[Jitter: random, deterministic and total jitter at a BER]]", "[[Differential pairs on a board: coupling, differential impedance and intra-pair skew]]", "[[PCIe link training, equalisation and the generations]]"]
same_principle: []
analogy:
  - target: "[[A long corridor that muffles high notes more than low ones: a sharp clap arrives as a dull thud]]"
    breaks_where: "the corridor muffles by absorption only; a trace also loses high frequencies to the skin effect, which is a conductor phenomenon with a square-root law, and the two add with different slopes"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem loss creates: a real trace attenuates the high-frequency content of an edge more than the low-frequency content, so a fast edge arrives slowed and a short bit does not reach its full level before the next one starts (the Tektronix primer's low-pass example: the waveform reaches full HIGH or LOW only after several identical bits), which makes each bit's level and its crossing time depend on the bits before it; that is inter-symbol interference, it closes the eye vertically and horizontally, and it is the reason a 10 inch backplane trace can lose 12 dB at 5 GHz and a 15 inch one with via stubs 25 dB (Palermo, IBM data), numbers no driver swing can cover."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/palermo-ecen720-equalization.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the trace soaks up the sharp part of each edge, so fast bits arrive blurred into their neighbours'"
  - id: c2
    slot: mechanism
    text: "Explains the conductor part: alternating current induces eddy currents that oppose the current in the conductor's centre, so the current crowds into a skin whose depth falls with the square root of frequency (copper: 8.5 mm at 60 Hz, 2.1 um at 1 GHz, 0.65 um at 10 GHz), the effective cross-section shrinks and the resistance per unit length rises as the square root of frequency; because the skin at gigahertz is thinner than the roughness of the copper foil, the current must follow the tooth profile that keys the foil to the laminate, which adds further loss and is why smooth-foil laminates are specified for the fastest links."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-transmission-line-physics.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the dielectric part and why it wins at high frequency: the laminate's molecules are polarised by the field and lag it, dissipating energy in proportion to the loss tangent (tan delta, the ratio of the lossy to the lossless response), and because the attenuation per unit length is proportional to frequency times the square root of the dielectric constant times tan delta, dielectric loss grows linearly with frequency while conductor loss grows only as its square root, so above roughly 1 GHz on FR-4 (tan delta about 0.02) the dielectric dominates and the cure is a low-loss laminate (tan delta of a few thousandths) rather than wider copper."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-transmission-line-physics.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Explains how the loss is budgeted and what else counts: a link's specification allows a total insertion loss at the Nyquist frequency (half the bit rate, which is what the equaliser must recover) that the transmitter's de-emphasis and the receiver's equaliser together can undo, and the budget is spent not only on trace length but on via stubs (TI: stubs over 15 mils resonate and add insertion loss, so back-drill them), connectors, AC-coupling capacitors and package traces, so a channel is judged by its measured or simulated insertion loss, not its length; shortening the trace, back-drilling, larger anti-pads, a lower-loss laminate and a lower-Dk prepreg each buy decibels, and when the budget is still exceeded the answer is a redriver or retimer in the path."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it follows from [[Edge rate against margin: rise time, not clock rate, sets the problem]] (the edge's spectrum reaches the lossy region) and lives on the stack-up of [[Characteristic impedance: what the trace geometry and the dielectric set]]; it causes the inter-symbol interference that [[Equalisation as a black box: de-emphasis, CTLE and DFE]] exists to undo, it is the data-dependent part of [[Jitter: random, deterministic and total jitter at a BER]], it closes the [[Eye diagrams, bathtub curves and BER]], and the allowed loss per generation is what [[PCIe link training, equalisation and the generations]] negotiates against."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/palermo-ecen720-equalization.md
    source_confidence: solid
  - id: m1
    text: "a trace's loss is its DC resistance, so a wider trace fixes high-frequency loss"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/wikipedia-transmission-line-physics.md
    source_confidence: solid
  - id: m2
    text: "loss only reduces the amplitude of the signal; it does not affect timing"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/tektronix-jitter-primer.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 16 GT/s link trains at 8 GT/s on a 30 cm backplane built on standard FR-4 but at full speed on a 10 cm version of the same board. Doubling the trace width on the long board did not help. Reason through which loss mechanism dominates at these rates, why the width change was wasted, and what change to the board would actually buy the needed decibels."
  - lens: what_if
    text: "If the bit rate of a link doubled with no change to the channel, how would the conductor loss and the dielectric loss at the new Nyquist frequency each change, and which one would the equaliser now be fighting hardest?"
  - lens: why_not
    text: "Why is a channel specified by its insertion loss at a given frequency rather than by a maximum trace length?"
---

# Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency

**In one breath.** A real trace eats the high frequencies of an edge more than the low ones. The edge arrives smeared, and each bit starts to carry the ghost of the bits before it.

**Why it exists.** A short bit needs its sharp, high-frequency content to reach full level in time. Strip that content and the bit has not finished rising when the next one starts. Now each bit's level and crossing time depend on its history. That is inter-symbol interference, and it closes the eye in both height and width. The numbers get large fast: a 10 inch backplane trace can lose 12 dB at 5 GHz, and a 15 inch one with via stubs 25 dB. No driver swing covers that.

**How it works.** Two mechanisms, with different slopes. In the copper, eddy currents push the current out of the centre into a thin skin. The skin gets thinner with the square root of frequency: about 2.1 um in copper at 1 GHz. Less copper carries the current, so resistance rises as the square root of frequency. At gigahertz the skin is thinner than the foil's roughness, so the current follows the tooth profile and loses more. In the laminate, molecules polarised by the field lag behind it and dissipate energy in proportion to the loss tangent. That loss grows linearly with frequency. So above roughly 1 GHz on FR-4 the dielectric wins, and the cure is a low-loss laminate, not wider copper.

**Where it breaks.** Length is the wrong ruler. A link is budgeted by total insertion loss at the Nyquist frequency, half the bit rate, which is what the transmitter and receiver equalisers together can undo. That budget is spent on the trace, but also on via stubs (back-drill anything over 15 mils), connectors, AC-coupling capacitors and package traces. So you judge a channel by measured or simulated loss. Shorter traces, back-drilling, bigger anti-pads and lower-loss materials each buy decibels; past that you need a redriver or retimer.

**Nearest thing you already know.** A long corridor that muffles high notes more than low ones, so a sharp clap arrives as a dull thud. The corridor only absorbs; a trace also loses highs to the skin effect in the copper, with a square-root law, and the two add with different slopes.

## Notes

Intel AN 528 (loss tangent values, the 1 GHz crossover) was blocked; c3's FR-4 versus low-loss figures and the crossover are practice and the criterion is marked thin. The per-generation PCIe loss budgets often quoted (about 22 dB at 4 GHz for Gen 3, 28 dB at 8 GHz for Gen 4, 36 dB at 16 GHz for Gen 5) are from memory and deliberately kept out of the criteria.

## Sources

- [Wikipedia: skin effect, dielectric loss](sources/high-speed-digital-design/wikipedia-transmission-line-physics.md)
- [Palermo ECEN720 lecture 1 (channel loss data)](sources/high-speed-digital-design/palermo-ecen720-equalization.md)
- [TI SPRAAR7J (via stubs, anti-pads, insertion loss)](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
- [Tektronix jitter primer (ISI as DDJ)](sources/high-speed-digital-design/tektronix-jitter-primer.md)
