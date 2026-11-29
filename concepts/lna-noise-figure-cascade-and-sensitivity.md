---
slug: lna-noise-figure-cascade-and-sensitivity
name: "The LNA, the noise-figure cascade and receiver sensitivity"
subjects: [rf-engineering]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The transmit and receive chains]]"]
requires: ["[[Independent noise adds in quadrature]]", "[[The transmit and receive chains]]"]
causes: []
neighbour: ["[[Receiver dynamic range: IP3, blocking and AGC]]", "[[Duplexers and RF switches]]", "[[The link budget: path loss, EIRP and fade margin]]"]
same_principle: []
analogy:
  - target: "[[A photocopy of a photocopy: the first copy's smudges are enlarged by every later copy, so the first machine must be the clean one]]"
    breaks_where: "a copier does not amplify; the real point is that the first stage's gain shrinks every later stage's contribution, which a chain of copiers cannot show"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the floor the receiver works against: a matched antenna delivers thermal noise of kTB, -174 dBm per hertz at room temperature, so a 1 MHz channel already carries -114 dBm of noise before the receiver adds anything, and the receiver's own noise, expressed as a noise figure in dB, raises that floor; the wanted signal must sit a required signal-to-noise ratio above the floor to demodulate, so sensitivity is -174 + 10 log(bandwidth) + NF + SNR_min, and every dB of noise figure is a dB of range the link budget does not have."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-receiver-fundamentals.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'even a perfect receiver hears a hiss set by temperature and bandwidth; the real one adds its own, and the signal has to rise above both'"
  - id: c2
    slot: mechanism
    text: "Explains the Friis cascade and why the first stage decides: the total noise factor is F1 + (F2 - 1)/G1 + (F3 - 1)/(G1 G2) + ..., each stage's excess noise divided by all the gain in front of it, which follows from independent noise powers adding and later noise being referred back to the input; so a 20 dB LNA with 0.5 dB noise figure makes a 6 dB mixer behind it almost invisible, whereas a passive loss ahead of the LNA (a filter, a switch, a duplexer, a cable) has noise figure equal to its loss and no gain to hide it, adding dB for dB: 2 dB of loss in front of a 0.5 dB LNA gives about 2.5 dB."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/marki-noise-figure-sensitivity.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the trade-off the LNA's gain creates: more front-end gain suppresses later noise but presents a larger signal to the mixer and IF stages, which have finite linearity, so a strong neighbouring signal compresses them and the receiver goes deaf; the LNA's gain is therefore limited by the largest expected input, and a receiver with a superb noise figure can have poor dynamic range; and sensitivity defined by SNR or BER is not the same as the displayed noise level of an instrument."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/marki-noise-figure-sensitivity.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the cascade is [[Independent noise adds in quadrature]] applied stage by stage through [[The transmit and receive chains]]; the loss term in front is [[Duplexers and RF switches]] and the preselect filter of [[Image rejection and selectivity]]; the linearity side of the same gain decision is [[Receiver dynamic range: IP3, blocking and AGC]]; and the sensitivity figure is the receive-end anchor of [[The link budget: path loss, EIRP and fade margin]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/wikipedia-receiver-fundamentals.md
    source_confidence: solid
  - id: m1
    text: "'the noise figures of the stages add up in dB to give the receiver's noise figure'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-receiver-fundamentals.md
    source_confidence: solid
  - id: m2
    text: "'a filter in front of the LNA costs nothing in sensitivity because it is passive and adds no noise of its own'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/microwaves101-noise-figure.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two receivers use the same LNA and mixer. One has a 1.5 dB-loss SAW filter before the LNA for interference reasons, the other has it after. Predict the difference in their sensitivity and in their behaviour next to a strong out-of-band transmitter, and say which you would ship in a city."
  - lens: what_if
    text: "If the LNA's gain were raised from 15 dB to 30 dB with the same noise figure, what would happen to the receiver's noise figure, and what would happen to its tolerance of a strong adjacent signal, and why do the two move in opposite directions?"
  - lens: why_not
    text: "Why does a receiver not simply place a very high-gain amplifier at the antenna so that nothing after it can matter?"
---

# The LNA, the noise-figure cascade and receiver sensitivity

**In one breath.** The first amplifier in a receiver sets its noise figure, and noise figure sets how weak a signal you can hear. Anything lossy you put in front of that amplifier comes straight off your sensitivity.

**Why it exists.** Even a perfect receiver starts with a floor. A matched resistor delivers thermal noise of kTB regardless of its value: about -174 dBm in 1 Hz at room temperature, -114 dBm in 1 MHz. Every stage then adds its own noise. Noise figure is how much a stage degrades the signal-to-noise ratio, input over output, in dB. The wanted signal has to sit some required SNR above the resulting floor to demodulate.

**How it works.** Friis's cascade: total noise factor is F1 + (F2 - 1)/G1 + (F3 - 1)/(G1 G2) and so on. Each stage's excess noise is divided by all the gain in front of it, because independent noise powers add ([[Independent noise adds in quadrature]]) and later noise is referred back to the input. So the first amplifying stage mostly decides the receiver's noise figure, which is why it is the low-noise amplifier. Microwaves101's example: with 19.5 dB of gain and 3.5 dB noise figure up front, a filter, mixer and IF amplifier totalling 12 dB of noise figure cost only 0.3 dB. Sensitivity then falls out: -174 dBm/Hz plus 10 log of the bandwidth plus noise figure plus required SNR.

**Where it breaks.** Loss before the LNA adds dB for dB to the system noise figure. A passive part's noise figure equals its loss, and nothing in front hides it: 2 dB of filter, switch, cable or [[Duplexers and RF switches]] ahead of a 0.5 dB LNA gives about 2.5 dB. The preselector of [[Image rejection and selectivity]] pays the same tax. And you cannot just crank the LNA's gain. A bigger signal at the mixer and IF stages compresses them when a strong interferer turns up, the linearity side covered in [[Receiver dynamic range: IP3, blocking and AGC]]. Gain should be limited by the largest expected input. Every dB of noise figure is a dB [[The link budget: path loss, EIRP and fade margin]] does not have.

**Nearest thing you already know.** A photocopy of a photocopy: the first copy's smudges get carried into every later copy, so the first machine has to be the clean one. It stops at gain: copiers do not amplify, and the real point, that the first stage's gain shrinks every later stage's noise, has no copier equivalent.

## Notes

The cascade runs stage by stage through [[The transmit and receive chains]]. Sensitivity defined by SNR or BER is not the same as an instrument's displayed noise level. Keysight AN 57-1, the classic noise-figure note, could only be fetched as a landing excerpt (definitions only) and is not cached; the Friis derivation is taken from Wikipedia and corroborated by the two vendor pages.

## Sources

- [Wikipedia bundle: receiver fundamentals (Friis formulas for noise, Johnson-Nyquist noise)](sources/rf-engineering/wikipedia-receiver-fundamentals.md)
- [Marki Microwave: Noise figure and receiver sensitivity](sources/rf-engineering/marki-noise-figure-sensitivity.md)
- [Microwaves101: Noise figure](sources/rf-engineering/microwaves101-noise-figure.md)
- [Keysight AN 150: Spectrum Analysis Basics (sensitivity versus DANL)](sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md)
