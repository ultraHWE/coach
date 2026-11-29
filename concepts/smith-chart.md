---
slug: smith-chart
name: "The Smith chart"
subjects: [rf-engineering]
kind: tool
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[S-parameters, return loss and VSWR]]"]
causes: []
neighbour: ["[[Matching networks: L and pi sections and why they are narrow-band]]", "[[The vector network analyser]]"]
same_principle: []
analogy:
  - target: "[[A map projection that fits the whole infinite impedance plane onto one disc]]"
    breaks_where: "a map's distances mean something; on the chart radial distance is reflection magnitude, and equal steps in impedance are not equal steps on the page"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why a plain impedance plot is unusable at RF and what the chart fixes: an open circuit sits at infinity on the real axis and a transmission line turns a fixed load into an impedance that spirals with length, so a rectangular R plus jX grid cannot show the cases that matter; plotting the reflection coefficient instead puts every passive impedance inside a unit circle, the match at the centre, and makes line length a simple rotation."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it is a round map of how far an impedance is from the ideal 50 ohm point, with the perfect match at the bull's-eye'"
  - id: c2
    slot: mechanism
    text: "Describes how to read it: the chart is the Gamma plane with Gamma = (z - 1)/(z + 1) for impedance normalised to Z_0 (usually 50 ohm); constant-resistance loci are circles and constant-reactance loci are arcs, the right-hand edge is an open and the left a short, the upper half inductive and the lower capacitive; radial distance from the centre is |Gamma|, so circles about the centre are constant-VSWR circles, and moving along a lossless line rotates the point clockwise toward the generator, a full turn every half wavelength."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-matching-and-smith-chart.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States what the chart assumes and where it misleads: it is drawn for one frequency at one reference impedance, so a matching solution found at the band centre must be checked by sweeping, and a lossy line spirals inward rather than circling; series elements move a point along constant-resistance circles while shunt elements move it along constant-conductance circles of the admittance chart, so a designer must flip between the two or use an overlay, and a mistaken reference plane rotates every reading."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-matching-and-smith-chart.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it is the display of the S11 measured by [[The vector network analyser]] and defined in [[S-parameters, return loss and VSWR]]; it is the working surface on which [[Matching networks: L and pi sections and why they are narrow-band]] are designed as two moves from the load to the centre, which is how TI's guide shows series and parallel capacitors and inductors; and it remains the standard view in simulators because it shows stability and noise circles on the same axes."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
  - id: m1
    text: "'the Smith chart is a plot of impedance against frequency'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-matching-and-smith-chart.md
    source_confidence: solid
  - id: m2
    text: "'adding a shunt capacitor moves the point along the same circle as adding a series capacitor, just the other way'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-matching-and-smith-chart.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A measured antenna trace on the chart sits on the real axis at the left of centre at the band centre and sweeps a tight loop around that point across the band. Describe what the transmitter sees and what single component, in which position, would bring the centre frequency to the match."
  - lens: what_if
    text: "If the cable between the analyser and the antenna were lengthened by a quarter wavelength without recalibrating, how would the plotted trace move, and what would a technician wrongly conclude about the antenna?"
  - lens: why_not
    text: "Why is a load's impedance plotted through its reflection coefficient rather than directly as resistance and reactance, when the latter is what the component values are in?"
---

# The Smith chart

**In one breath.** The Smith chart is a plot of the reflection coefficient with impedance gridlines drawn on it. The match is the centre, every passive load fits inside the circle, and adding line length just spins the point around.

**Why it exists.** Try plotting impedance on an ordinary resistance-and-reactance grid. An open circuit sits at infinity on the real axis, so you cannot show it. Add a transmission line and a fixed load turns into an impedance that changes with length. Plot the reflection coefficient in polar form instead and the whole passive half of the impedance plane folds into one disc.

**How it works.** The mapping is Gamma = (z - 1)/(z + 1), with z normalised to the reference impedance, usually 50 ohm. Constant-resistance lines become circles, constant-reactance lines become arcs. The match sits at the centre, pure reactances on the edge, an open on the right and a short on the left. Distance from the centre is the reflection magnitude, so a circle about the centre is constant VSWR. Moving along a lossless line rotates the point around that circle, a full turn every half wavelength. On a lossy line it spirals inward.

**Where it breaks.** The chart is drawn for one frequency and one reference impedance. A match you find at the band centre still has to be checked by sweeping. Series elements add as impedances and move the point along constant-resistance circles. Shunt elements add as admittances and move it along constant-conductance circles of the admittance chart, the impedance chart rotated 180 degrees. So you flip between the two, or use an overlay, when building [[Matching networks: L and pi sections and why they are narrow-band]]; TI's antenna guide shows the four moves for series and parallel capacitors and inductors, and points at free tools for the job. Get the reference plane wrong and every reading rotates. It stays the standard display in simulators and in [[The vector network analyser]], which plots the S11 defined in [[S-parameters, return loss and VSWR]].

**Nearest thing you already know.** A map projection that squeezes an infinite plane onto one disc. It stops at distance: on a map distances mean something, but on the chart radial distance is reflection magnitude, and equal steps in impedance are not equal steps on the page.

## Notes

Keysight AN 1287-1 motivates the chart from the open circuit at infinity; line length multiplies Gamma by exp(-j 4 pi l / lambda). TI's figure 18 shows the series and parallel moves.

## Sources

- [Keysight AN 1287-1: Vector network analysis fundamentals](sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md)
- [Wikipedia bundle: matching and the Smith chart](sources/rf-engineering/wikipedia-matching-and-smith-chart.md)
- [TI AN058: Antenna selection guide](sources/rf-engineering/ti-swra161b-antenna-selection-guide.md)
