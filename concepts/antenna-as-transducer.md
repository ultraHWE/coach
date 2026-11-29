---
slug: antenna-as-transducer
name: "The antenna as a transducer: radiation resistance, gain and polarisation"
subjects: [rf-engineering]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The transmit and receive chains]]"]
requires: ["[[Maximum power transfer and the matched termination]]", "[[The bandwidth-versus-efficiency trade-off]]"]
causes: []
neighbour: ["[[The half-wave dipole and the quarter-wave monopole]]", "[[The link budget: path loss, EIRP and fade margin]]"]
same_principle: []
analogy:
  - target: "[[A loudspeaker cone turning current into sound pressure]]"
    breaks_where: "a loudspeaker radiates roughly the same in all directions and polarisation has no counterpart; an antenna's pattern and polarisation are half of its specification"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what the antenna must do and why that is hard: it has to turn a guided current into a free-space wave and back, which only happens efficiently when the conductor is a sizeable fraction of a wavelength so that the accelerating charges' fields do not cancel; the transmitter sees that conversion as a resistance at the feedpoint, the radiation resistance, which is not a heating resistance but the price of power leaving as waves, and if that resistance is small the ohmic losses take most of the power instead."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-antenna-fundamentals.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the antenna is the part that lets the signal leave the wire; to the transmitter it just looks like a resistor that happens to radiate'"
  - id: c2
    slot: mechanism
    text: "Defines the figures and ties them together: efficiency is R_rad / (R_rad + R_loss); directivity says how much the pattern concentrates power in its best direction compared with an isotropic radiator; gain is directivity times efficiency and is quoted in dBi (or dBd, 2.15 dB lower, relative to a dipole); a receiving antenna's effective aperture scales with gain times lambda^2, which is why the same link loses more at higher frequency; polarisation is the direction of the electric field, and a cross-polarised pair couples poorly until reflections scramble the field."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States what gain cannot buy and where small antennas fail: gain does not create power, it redistributes it, so a high-gain antenna has nulls where a mobile node may sit and regulators cap the product of power and gain, not the power alone; an electrically short antenna has radiation resistance falling with the square of its length (20 pi^2 (l/lambda)^2 for a short dipole) while its loss resistance does not, so efficiency collapses and the Chu limit makes it narrow-band as well."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-antenna-fundamentals.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the feedpoint impedance is what [[Maximum power transfer and the matched termination]] must be satisfied against, measured as [[S-parameters, return loss and VSWR]]; the gain figure enters [[The link budget: path loss, EIRP and fade margin]] as EIRP on one end and aperture on the other; the concrete shapes are [[The half-wave dipole and the quarter-wave monopole]] and their compact derivatives, and the size-versus-bandwidth pull is [[The bandwidth-versus-efficiency trade-off]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
  - id: m1
    text: "'a 6 dBi antenna makes the transmitter put out four times more power'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
  - id: m2
    text: "'radiation resistance is the ohmic resistance of the antenna metal'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-antenna-fundamentals.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A sensor node is moved from a 433 MHz radio to a 2.4 GHz one with the same transmit power, the same antenna gain figures and the same receiver sensitivity, and its open-field range drops to roughly a fifth. Explain where the lost signal went."
  - lens: what_if
    text: "If an antenna's ohmic loss resistance were doubled while its geometry stayed the same, what would change in the transmitter's view of it, in the radiated power, and in the measured return loss?"
  - lens: why_not
    text: "Why is a higher-gain antenna not always the right fix for a short-range link between devices that move around?"
---

# The antenna as a transducer: radiation resistance, gain and polarisation

**In one breath.** The antenna is where current on a wire becomes a wave in free space, and back again on the receive side. To the transmitter it looks like a resistor at the feedpoint; the trick is that most of that resistor's power should leave as radiation, not heat.

**Why it exists.** Everything upstream moves power along conductors. At some point it has to leave the board and cross a room or a field. A conductor only does that well when it is a decent fraction of a wavelength long. Shrink it and the radiating part of its resistance drops away, while the ordinary metal loss stays put and takes over.

**How it works.** The power that leaves as waves shows up as the radiation resistance, the radiated power divided by the current squared. It sits in series with the loss resistance, and efficiency is radiation resistance over the sum of the two. A half-wave dipole shows about 73 ohm and a quarter-wave monopole over good ground about 36 ohm (see [[The half-wave dipole and the quarter-wave monopole]]). A short dipole shows far less, falling with the square of its length. Directivity says how much the pattern piles power into its best direction compared with an isotropic radiator. Gain is directivity times efficiency, quoted in dBi; 0 dBd is 2.15 dBi. Polarisation is the direction of the electric field, and two antennas couple best when theirs match. On receive, the antenna's effective aperture scales with gain times wavelength squared.

**Where it breaks.** Gain does not add power; it steers it. So a dipole stands vertical, putting its doughnut on the horizon and its null at the sky, and a high-gain antenna has nulls where a mobile node may end up. The aperture term is the real reason a 2.4 GHz link loses more than a 433 MHz one over the same distance in [[The link budget: path loss, EIRP and fade margin]], even with identical gain figures. Polarisation matters most outdoors on line of sight; indoors, reflections scramble it anyway. The feedpoint still has to be matched, per [[Maximum power transfer and the matched termination]], and small antennas hit [[The bandwidth-versus-efficiency trade-off]].

**Nearest thing you already know.** A loudspeaker cone turning current into sound pressure is the same job. It stops there: a speaker spreads roughly evenly and has nothing like polarisation, whereas pattern and polarisation are half of an antenna's specification.

## Notes

TI's AN058 states the antenna's purpose as transforming electrical signals into free-space RF waves on transmit and back on receive. Short-dipole radiation resistance is 20 pi^2 (l/lambda)^2.

## Sources

- [TI AN058: Antenna selection guide](sources/rf-engineering/ti-swra161b-antenna-selection-guide.md)
- [Wikipedia bundle: antenna fundamentals (radiation resistance, dipole, ERP)](sources/rf-engineering/wikipedia-antenna-fundamentals.md)
- [Wikipedia bundle: transmitter, link and test (free-space path loss)](sources/rf-engineering/wikipedia-transmitter-and-link.md)
