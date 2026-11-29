---
slug: s-parameters-return-loss-and-vswr
name: "S-parameters, return loss and VSWR"
subjects: [rf-engineering]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The transmit and receive chains]]"]
requires: ["[[Maximum power transfer and the matched termination]]"]
causes: []
neighbour: ["[[The Smith chart]]", "[[The vector network analyser]]", "[[Matching networks: L and pi sections and why they are narrow-band]]"]
same_principle: ["[[Layering and abstraction]]"]
analogy:
  - target: "[[Light at a pane of glass: part reflects, part transmits, measured without touching the glass]]"
    breaks_where: "glass does not have a phase that depends on how far you stand from it; S-parameters carry phase, and the reference plane must be stated"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why a different description is needed above a few hundred megahertz: the Z, Y and H parameters of low-frequency circuit theory need total voltage and current at a port and open or short terminations, but at RF voltage and current vary along the connection, opens and shorts make amplifiers oscillate or fail, and what physically exists at a port is an incident and a reflected wave; so blocks are described by the ratios of those waves, which are what can actually be measured."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'instead of asking what the voltage is, we ask how much of the wave bounces back and how much gets through'"
  - id: c2
    slot: mechanism
    text: "Defines the quantities and their relations: for a two-port, S11 and S22 are the reflection coefficients at each port with the other port matched, S21 and S12 the forward and reverse transmission (gain or insertion loss with phase); the reflection coefficient rho = |(Z_L - Z_0)/(Z_L + Z_0)| runs from 0 (matched) to 1 (open or short); return loss is -20 log rho, positive and larger for a better match; VSWR is the ratio of standing-wave maximum to minimum on the line, (1 + rho)/(1 - rho), from 1 to infinity; the three say the same thing in different units."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States what the numbers mean in power and where they stop meaning anything: VSWR 2 is return loss 9.5 dB and 11 percent of the power reflected (TI's acceptable limit), VSWR 1.5 is 14 dB and 4 percent (a good match), so chasing 20 dB buys only 1 percent; S-parameters assume a linear block at a stated reference impedance and reference plane, so they do not describe a compressed amplifier or a mixer's frequency translation, and a phase read at the wrong plane turns a short into an open half a wavelength away."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: S11 is the measurable face of [[Maximum power transfer and the matched termination]]; the measurement is made by [[The vector network analyser]] and read on [[The Smith chart]]; the fact that a block is fully described by its port behaviour, so blocks can be cascaded and designed in isolation to a common 50 ohm, is [[Layering and abstraction]] applied to hardware, the same reason a protocol layer is specified by its interface and not its internals."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
  - id: m1
    text: "'a return loss of -15 dB is worse than one of -5 dB because it is more negative'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
  - id: m2
    text: "'S21 is the ratio of output voltage to input voltage, like an op-amp gain'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A filter's datasheet claims 1 dB insertion loss and 15 dB return loss, yet the whole chain loses 3 dB more than expected when the filter is inserted between a mixer and an amplifier. Explain what the two datasheet numbers do and do not promise about the filter in that position."
  - lens: what_if
    text: "If the reference plane of a measurement were moved a quarter wavelength along a lossless line, what would happen to the magnitude and to the phase of the reflection coefficient, and what would a short circuit look like?"
  - lens: why_not
    text: "Why not characterise an RF amplifier with the same open-circuit and short-circuit measurements used for low-frequency two-port parameters?"
---

# S-parameters, return loss and VSWR

**In one breath.** S-parameters describe an RF block by how much of an incoming wave it reflects and how much it passes, with phase. Return loss and VSWR are just two other ways of quoting the reflection.

**Why it exists.** At low frequency you characterise a circuit with voltages and currents, using open and short terminations. At RF that stops working. Total voltage and current are hard to measure because they vary along the connection. Open or short an active device and it may oscillate or destroy itself. What you can measure is an incident wave and a reflected wave at each port, so you describe the block by their ratios.

**How it works.** The first subscript is the port where energy comes out, the second where it went in. S11 is the reflection at port 1; S21 is transmission from port 1 to port 2, the gain or insertion loss. The reflection coefficient is reflected over incident voltage: 0 for a matched load, 1 for an open or short. Return loss is -20 log of it, always a positive number: infinite for a perfect match, 0 dB for total reflection. VSWR is the ratio of the standing wave's maximum to minimum on the line, (1 + rho)/(1 - rho), from 1 to infinity. Same fact, three units.

**Where it breaks.** The numbers flatten out fast. VSWR 1.5, 14 dB return loss, is a good match. Above VSWR 2, 9.5 dB, review the matching network; VSWR 2 is also the usual edge of an antenna's bandwidth. Chasing 20 dB buys you very little extra power. S-parameters describe a linear block at a stated reference impedance and reference plane. They say nothing useful about a compressed amplifier or a mixer, and a phase read at the wrong plane turns a short into an open half a wavelength away. You measure them on [[The vector network analyser]] and read them on [[The Smith chart]].

**Nearest thing you already know.** Light at a pane of glass: part reflects, part passes, and you measure both without touching the glass. It stops at phase: the glass does not care how far away you stand, but S-parameters carry phase, so the reference plane has to be stated.

## Notes

S11 is the measurable face of [[Maximum power transfer and the matched termination]], and the result is what [[Matching networks: L and pi sections and why they are narrow-band]] aim at. Because a block is fully described by its ports, measured S-parameters of several devices can be cascaded to predict the whole system: [[Layering and abstraction]] in hardware. Sign convention: return loss is a positive number of dB in the Keysight and TI texts; many instruments display S11 in dB, which is the negative of return loss. The concept treats them as the same quantity with opposite sign.

## Sources

- [Keysight AN 1287-1: Vector network analysis fundamentals](sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md)
- [TI AN058: Antenna selection guide](sources/rf-engineering/ti-swra161b-antenna-selection-guide.md)
- [Wikipedia bundle: matching and the Smith chart](sources/rf-engineering/wikipedia-matching-and-smith-chart.md)
