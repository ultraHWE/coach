---
slug: receiver-dynamic-range-ip3-and-agc
name: "Receiver dynamic range: IP3, blocking and AGC"
subjects: [rf-engineering]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The transmit and receive chains]]"]
requires: ["[[The LNA, the noise-figure cascade and receiver sensitivity]]", "[[The power amplifier: linearity against efficiency]]"]
causes: []
neighbour: ["[[Image rejection and selectivity]]", "[[Duplexers and RF switches]]", "[[Congestion control: slow start and AIMD]]"]
same_principle: []
analogy:
  - target: "[[The eye's iris: it opens in the dark and closes in glare so the retina is neither starved nor saturated]]"
    breaks_where: "the iris reacts to the total light; an AGC that reacts to the total power lets a strong neighbour on another channel turn the gain down and bury the wanted weak signal"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the range a receiver must span and why one setting cannot: the wanted signal may be at -100 dBm with a neighbour at -20 dBm a channel away, 80 dB apart, while an ADC or demodulator accepts perhaps 60 dB; the chain therefore needs both a floor low enough to hear the weak signal and a ceiling high enough that the strong one does not compress the stages, and the two requirements pull on the same gain in opposite directions."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/marki-noise-figure-sensitivity.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the receiver must hear a whisper while someone shouts nearby; turning up the hearing aid for the whisper makes the shout painful'"
  - id: c2
    slot: mechanism
    text: "Explains how the ceiling is set by third-order behaviour: a stage's cube term makes two strong signals produce products at 2f1 - f2 and 2f2 - f1 that grow 3 dB for every 1 dB of input and land in the wanted channel, where no filter helps; the input-referred third-order intercept IIP3 is the extrapolated level at which those products would equal the signal (about 10 dB above the 1 dB compression point), and the spurious-free dynamic range is two thirds of the gap between IIP3 and the noise floor, because the products climb three times as fast as the signal; in a cascade each stage's IIP3 is referred to the input through the gain in front of it, so the stages after the LNA, which see the amplified signal, usually set the chain's linearity."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-receiver-fundamentals.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "Describes what AGC can and cannot fix: automatic gain control is a feedback loop that measures the level after some gain and turns earlier gain down so the demodulator or ADC sees a constant level, which extends the usable range for a single varying signal; but if the detector sees total power, a strong off-channel blocker drives the gain down and the weak wanted signal sinks into the noise (desensitisation), and the loop's attack and decay times are a trade-off, too fast and it follows the modulation and distorts, too slow and a burst overloads the ADC before it reacts, so time constants of tens to hundreds of milliseconds in analogue receivers and per-packet settling in digital ones are chosen deliberately."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-receiver-fundamentals.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the floor is set by [[The LNA, the noise-figure cascade and receiver sensitivity]] and the ceiling by the same P1dB and IP3 vocabulary as [[The power amplifier: linearity against efficiency]]; the preselect and channel filters of [[Image rejection and selectivity]] and the isolation of [[Duplexers and RF switches]] decide how much blocker reaches the nonlinear stages; and AGC is a closed loop with a rate-of-adaptation trade-off, the same shape as [[Congestion control: slow start and AIMD]], which also adapts a quantity to a measured condition and must choose how fast to react."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/marki-noise-figure-sensitivity.md
    source_confidence: solid
  - id: m1
    text: "'the third-order intercept point is the input power at which the amplifier starts to distort'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-receiver-fundamentals.md
    source_confidence: solid
  - id: m2
    text: "'AGC lets the receiver cope with any strong signal, so the front end's linearity hardly matters'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/marki-noise-figure-sensitivity.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A sensor gateway works perfectly in the lab and loses packets from its farthest node only when a nearby base station on a neighbouring band is transmitting. The wanted channel on a spectrum analyser looks clean. Give two mechanisms inside the receiver that produce this and the cheapest test that separates them."
  - lens: what_if
    text: "If two interfering signals each rose by 6 dB, by how much would you expect their in-channel third-order product to rise, and what does that imply about the value of a 6 dB attenuator in front of the receiver?"
  - lens: why_not
    text: "Why not give the receiver's front end the highest gain the noise budget allows and rely on gain control after it to handle strong signals?"
---

# Receiver dynamic range: IP3, blocking and AGC

**In one breath.** A receiver has to hear a whisper while someone shouts on the next channel. Dynamic range is the gap between the weakest signal it can hear and the strongest it can take before its own stages start making garbage.

**Why it exists.** The wanted signal might sit near the noise floor while a neighbour a channel away is 80 dB louder, and the ADC or demodulator handles far less range than that. The floor comes from [[The LNA, the noise-figure cascade and receiver sensitivity]], which wants gain up front. The ceiling wants less gain, so strong signals do not compress anything. Both pull on the same gain.

**How it works.** The ceiling is set by third-order behaviour. A stage's cube term turns two strong signals into products at 2f1 - f2 and 2f2 - f1. Those rise about 3 dB for every 1 dB of input and land right next to the signals, where no filter helps. The third-order intercept is the extrapolated point where those products would equal the fundamental, about 10 dB above the 1 dB compression point for many amplifiers. It is not a power level you would ever actually reach. Spurious-free dynamic range is two thirds of the gap between IP3 and the noise floor, because the products climb three times as fast as the signal. The vocabulary is the same as for [[The power amplifier: linearity against efficiency]].

**Where it breaks.** Stages after the LNA see the amplified signal, so linearity is usually set near the back of the chain while noise is set near the front. A very low-noise LNA may saturate under strong signals, so its gain should be limited by the largest expected input. Automatic gain control is a closed feedback loop: measure the detected level, turn earlier gain down. It helps with one varying signal. But if its detector sees total power, a strong off-channel blocker turns the gain down and buries the wanted signal. Its time constant is a deliberate trade: too fast and it follows the modulation, too slow and a burst overloads the stage before it reacts. How much blocker arrives depends on [[Image rejection and selectivity]] and the isolation of [[Duplexers and RF switches]].

**Nearest thing you already know.** The eye's iris: it opens in the dark and closes in glare. It stops at what it measures: the iris reacts to total light, and an AGC that reacts to total power lets a loud neighbour shrink the gain until the weak wanted signal disappears.

## Notes

AGC is a rate-of-adaptation loop with the same shape as [[Congestion control: slow start and AIMD]]. Historical time constants: Wheeler's 1/40 s, Terman's 1/5 to 1/10 s for broadcast. The SFDR formula is from Wikipedia citing Pozar; Keysight AN 150 derives the 3 dB per dB slope from the diode law. The cascade formula for IIP3 (1/IIP3_total = 1/IIP3_1 + G1/IIP3_2 + ...) is stated in c2 from general knowledge; no fetched source writes it out (the Qorvo page that does was rate-limited), so that criterion is marked `thin`. AGC in digital receivers (per-packet settling before the ADC) is likewise from general knowledge and should be confirmed against a transceiver datasheet.

## Sources

- [Wikipedia bundle: receiver fundamentals (IP3, SFDR, AGC)](sources/rf-engineering/wikipedia-receiver-fundamentals.md)
- [Marki Microwave: Noise figure and receiver sensitivity](sources/rf-engineering/marki-noise-figure-sensitivity.md)
- [Keysight AN 150: Spectrum Analysis Basics (dynamic range versus internal distortion)](sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md)
