---
slug: harmonics-and-spurious-emissions
name: "Harmonics and spurious emissions"
subjects: [rf-engineering]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The transmit and receive chains]]"]
requires: ["[[The power amplifier: linearity against efficiency]]", "[[Mixers and frequency conversion]]"]
causes: []
neighbour: ["[[The spectrum analyser: occupied bandwidth, spurs and ACLR]]", "[[The link budget: path loss, EIRP and fade margin]]", "[[Conducted versus radiated testing and the anechoic chamber]]"]
same_principle: []
analogy:
  - target: "[[A loud party: the music is allowed, the overtones leaking through the wall into the neighbours' flats are not]]"
    breaks_where: "a neighbour hears the leak only when it is loud; a radio receiver on the harmonic frequency is designed to hear microvolts, so leakage that is tiny next to the carrier is still a problem"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why a transmitter emits where it should not and why that is policed: any nonlinearity, chiefly the power amplifier's compression and the mixer's switching, turns a clean carrier into the carrier plus integer multiples (harmonics) and plus mixing products of the LO, its harmonics and the IF (spurs); those fall on other services' frequencies, where a receiver designed to hear microvolts can be jammed by a leak that is 60 dB below the carrier, so regulators cap the emissions outside the band rather than trust the designer."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'anything that bends the signal makes copies of it at other frequencies, and those copies land on somebody else's channel'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism by order: a device whose transfer curve has a square term produces a second harmonic that rises 2 dB for every 1 dB of drive, a cube term produces a third harmonic and the two-tone intermodulation products 2f1 - f2 and 2f2 - f1 that rise 3 dB per dB; harmonics sit far away and are removed by a low-pass or band-pass filter after the PA, but the third-order products of a modulated signal fall inside and just beside the channel, cannot be filtered, and appear as spectral regrowth that only back-off or linearisation reduces; LO and image leakage from the up-converter add discrete spurs at fixed offsets."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Gives the limits that make it a pass-or-fail item: under 47 CFR 15.247(d) emissions outside the band in any 100 kHz must be at least 20 dB below the highest 100 kHz inside it, and anything falling in the restricted bands of 15.205 must meet the absolute field-strength table of 15.209 (for example 500 uV/m at 3 m above 960 MHz, about -41 dBm EIRP), which is far stricter than 20 dBc for a 1 W transmitter; the harmonic of a 2.4 GHz device at 4.8 GHz is such a case, so the output filter and the PA's back-off are sized by the regulation, not by the wanted signal."
    axes: {transfer: 1, accuracy: 1}
    must_not: false
    source: sources/rf-engineering/fcc-part-15-247-209.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the sources are [[The power amplifier: linearity against efficiency]] and [[Mixers and frequency conversion]]; the measurement is [[The spectrum analyser: occupied bandwidth, spurs and ACLR]], which has its own internally generated distortion that must be kept below the device's; the limit lives in the same regulation that caps EIRP in [[The link budget: path loss, EIRP and fade margin]]; and because the harmonic may radiate from the board rather than the antenna, it is one of the reasons [[Conducted versus radiated testing and the anechoic chamber]] both exist."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/fcc-part-15-247-209.md
    source_confidence: solid
  - id: m1
    text: "'if the transmitter is below the power limit, its emissions outside the band are automatically fine'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/fcc-part-15-247-209.md
    source_confidence: solid
  - id: m2
    text: "'the output filter will remove any distortion the amplifier produces'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 2.4 GHz product passes conducted harmonic tests at the antenna port with margin, then fails the radiated test at 4.8 GHz in the chamber. Give two mechanisms that produce that pair of results and the cheapest check that separates them."
  - lens: what_if
    text: "If the amplifier's drive were raised by 3 dB to gain range, by how much would you expect the second-harmonic and the third-order intermodulation levels to move relative to the carrier, and which of the two is the output filter able to do anything about?"
  - lens: why_not
    text: "Why do the rules impose an absolute field-strength ceiling in some bands rather than the simple relative 20 dB below the carrier that applies elsewhere?"
---

# Harmonics and spurious emissions

**In one breath.** Anything nonlinear in the transmitter makes copies of your signal at frequencies you never asked for. The regulator does not care how clean your carrier is; it cares how much leaks onto everyone else's channel.

**Why it exists.** The power amplifier compresses and the mixer switches, and both are nonlinear. Out comes the carrier plus its integer multiples, the harmonics, plus mixing products of the LO, its harmonics and the IF, the spurs. Those land on other services' frequencies. A receiver there is built to hear microvolts, so a leak far below your carrier can still jam it. That is why the limits are rules, not advice.

**How it works.** Expand a nonlinear device's transfer curve as a power series. The square term gives a second harmonic that rises 2 dB for every 1 dB of drive. The cube term gives a third harmonic and, with two tones, intermodulation products at 2f1 - f2 and 2f2 - f1, just below and above the pair by their spacing, rising 3 dB per dB. Harmonics sit far from the carrier, so a filter after the PA ([[The power amplifier: linearity against efficiency]]) removes them. Third-order products of a modulated signal land in and beside the channel. No filter reaches them; they show as spectral regrowth that only back-off or linearisation cuts. LO and image leakage from [[Mixers and frequency conversion]] add discrete spurs at fixed offsets.

**Where it breaks.** Out-of-band emissions must sit at least 20 dB below the strongest 100 kHz inside the band. But in the restricted bands an absolute field-strength ceiling applies instead: 500 uV/m at 3 m above 960 MHz, measured with an average detector above 1 GHz. For a 1 W transmitter that is far stricter than 20 dBc. The second harmonic of a 2.4 GHz radio lands at 4.8 GHz, under the absolute limit. So the regulation, not the wanted signal, sizes the output filter and the PA back-off. You measure it on [[The spectrum analyser: occupied bandwidth, spurs and ACLR]], whose own distortion must stay below the device's. A harmonic can also radiate from the board, not the antenna, one reason [[Conducted versus radiated testing and the anechoic chamber]] both exist.

**Nearest thing you already know.** A loud party: the music is allowed, the overtones bleeding into the neighbours' flats are not. It stops at sensitivity: a neighbour notices only loud leaks, but a receiver on the harmonic frequency hears microvolts, so a leak tiny next to the carrier still counts.

## Notes

The relative limit is 47 CFR 15.247(d); the restricted bands are 15.205 and the absolute table is 15.209. The same regulation caps EIRP in [[The link budget: path loss, EIRP and fade margin]]. The power-series derivation is Keysight AN 150's. ETSI EN 300 328, the European counterpart, was not fetched; its limits differ in detail (for example 10 mW/MHz in-band density and -30 dBm/MHz spurious above 1 GHz) and are not used in criteria.

## Sources

- [Keysight AN 150: Spectrum Analysis Basics](sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md)
- [47 CFR 15.247 and 15.209](sources/rf-engineering/fcc-part-15-247-209.md)
- [Wikipedia bundle: receiver fundamentals (third-order intercept point)](sources/rf-engineering/wikipedia-receiver-fundamentals.md)
