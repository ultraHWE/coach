---
slug: equalisation-de-emphasis-ctle-dfe
name: "Equalisation as a black box: de-emphasis, CTLE and DFE"
subjects: [high-speed-digital-design]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]]", "[[SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery]]"]
causes: []
neighbour: ["[[PCIe link training, equalisation and the generations]]", "[[USB signalling and speed tiers]]", "[[Simulating the channel: IBIS models, S-parameter channels and IBIS-AMI]]", "[[Eye diagrams, bathtub curves and BER]]"]
same_principle: []
analogy:
  - target: "[[A hi-fi tone control turned up at the treble end to undo a muffling room]]"
    breaks_where: "a tone control boosts noise and hiss along with the music, which is exactly the CTLE's weakness; the DFE has no hi-fi equivalent because it uses the already-decided bits, not the waveform, to subtract the blur"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why equalisation exists and what each block is for at the black-box level: a long channel attenuates the edge's high frequencies so much that the eye at the receiver pin is closed, and no increase in drive swing can reopen it because the loss is relative; an equaliser restores the ratio of high-frequency to low-frequency content so that each bit stands alone again, and the three standard blocks are a transmitter feed-forward filter (de-emphasis, pre-shoot), a receiver continuous-time linear equaliser (CTLE) and a receiver decision-feedback equaliser (DFE), combined because each has a different weakness; Palermo's IBM data shows a 25 dB channel's eye opening from closed to 40 to 60 percent with them."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/palermo-ecen720-equalization.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the link deliberately sharpens the edges before sending and again after receiving, to undo the blurring the trace causes'"
  - id: c2
    slot: mechanism
    text: "Explains transmitter de-emphasis: the driver is a short FIR filter across successive bits, and because its peak swing is fixed it cannot boost the first bit after a transition, so instead it attenuates the bits that follow (de-emphasis, PCIe 1.0 used a fixed -3.5 dB, 2.0 added -6 dB) and may pre-shoot the bit before, which reduces the low-frequency content relative to the transitions and so pre-distorts the pulse by the inverse of the channel; the price is less signalling power and that the taps must be chosen for the specific channel, which needs a back-channel (PCIe's presets P0 to P10, each a pre-shoot and de-emphasis pair) because the transmitter cannot see its own received eye."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/palermo-ecen720-equalization.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the two receiver blocks and why both are needed: the CTLE is a high-pass peaking network (passive RC or active) that boosts the frequencies the channel lost, is cheap and can be tuned without a back-channel, but it cannot tell signal from noise or crosstalk and boosts them too (Palermo: the signal-to-ISI ratio improves while SNR stays unchanged); the DFE is nonlinear, it takes the bits already decided by the slicer and subtracts their known trailing interference from the incoming waveform, so it opens the eye without amplifying noise, but it can only cancel interference from past bits (post-cursor, not pre-cursor), a wrong decision feeds a wrong correction (error propagation, rare at 1e-12), and the first tap must feed back within one bit time, which is the critical path that limits speed and costs power."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/palermo-ecen720-equalization.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the limits and what they imply for the board: equalisers restore the ratio of frequencies but not the absolute signal lost to noise, so a channel with too much loss or too much crosstalk stays closed however the taps are set, and reflections from stubs and connectors appear as long post-cursor tails that a short DFE cannot reach (hence the via-stub rules); the settings are channel-specific and drift with temperature and voltage, so links adapt them at start-up (PCIe link training to BER 1e-12) and some track continuously; and because the compliance eye is measured after a reference equaliser, the board designer's budget is stated as insertion loss, with a redriver (a CTLE in the path) or a retimer (a full receiver and transmitter that re-clocks) as the escape when the budget is exceeded."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/grl-pcie-link-equalization.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it exists because of [[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]] and lives inside [[SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery]]; [[PCIe link training, equalisation and the generations]] is the procedure that negotiates its settings and [[USB signalling and speed tiers]] carries the same blocks on SuperSpeed pairs; its effect is judged on the [[Eye diagrams, bathtub curves and BER]], and because it is an algorithm rather than a circuit table it forced the IBIS-AMI extension described in [[Simulating the channel: IBIS models, S-parameter channels and IBIS-AMI]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/grl-pcie-link-equalization.md
    source_confidence: solid
  - id: m1
    text: "de-emphasis boosts the transmitted edge above the normal swing to punch through the channel"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/palermo-ecen720-equalization.md
    source_confidence: solid
  - id: m2
    text: "a decision-feedback equaliser amplifies high-frequency noise in the same way as a linear equaliser"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/palermo-ecen720-equalization.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A link passes its eye mask on the bench with a reference receiver but shows a 1e-9 error rate in the product, and the errors come in short bursts of two or three consecutive bad bits rather than singly. Reason through which equaliser block that burst pattern points to and why the bench measurement missed it."
  - lens: what_if
    text: "If a channel's loss were unchanged but the crosstalk from a neighbouring lane doubled, which of the three equaliser blocks would make things worse, which would not, and why?"
  - lens: why_not
    text: "Why does a transmitter weaken the bits after a transition rather than simply driving the whole signal harder to overcome the channel's loss?"
---

# Equalisation as a black box: de-emphasis, CTLE and DFE

**In one breath.** Equalisation undoes the channel's treble loss so each bit stands alone again. Three blocks share the job: de-emphasis at the transmitter, a linear equaliser (CTLE) and a decision-feedback equaliser (DFE) at the receiver.

**Why it exists.** A long channel strips so much high-frequency content that the eye at the receiver pin is shut. Turning up the drive swing does nothing, because the loss is relative: highs and lows both scale. What you need is the ratio of high to low frequencies put back. With all three blocks, Palermo's data shows a 25 dB channel going from a closed eye to 40 to 60 percent open.

**How it works.** The transmitter cannot exceed its peak swing, so it cannot boost the first bit after a transition. Instead it turns down the bits that follow (de-emphasis) and may pre-shoot the bit before. That pre-distorts the pulse by the inverse of the channel. It costs signalling power, and the taps must suit the channel, which needs a back-channel because the transmitter cannot see its own received eye. PCIe uses presets for this. At the receiver, the CTLE is a high-pass peaking network. It is cheap and tunes itself, but it boosts noise and crosstalk along with the signal. The DFE takes bits already decided and subtracts their known trailing interference. So it opens the eye without boosting noise.

**Where it breaks.** The DFE only cancels interference from past bits, not from the bit ahead. A wrong decision feeds a wrong correction. Its first tap must close within one bit time, the path that limits speed and burns power. None of the blocks recover signal already lost to noise, so too much loss or crosstalk stays closed. Reflections from stubs make long tails a short DFE cannot reach, hence the via-stub rules. Settings are channel-specific and drift with temperature and voltage, so links adapt at start-up. Past the loss budget, add a redriver or a retimer.

**Nearest thing you already know.** A hi-fi tone control turned up at the treble end to undo a muffling room. It boosts hiss along with the music, which is exactly the CTLE's weakness; the DFE has no hi-fi equivalent, because it uses decided bits, not the waveform.

## Notes

Black box: the user is expected to say what each block does, what it costs and when it fails, not to derive tap weights. Sources are Palermo's lecture slides and the GRL compliance blog; the PCIe preset values themselves are in the members-only specification. PCIe 1.0 used a fixed -3.5 dB de-emphasis and 2.0 added -6 dB; Gen 3 onward uses presets P0 to P10.

## Sources

- [Palermo ECEN720 lectures 7 and 8](sources/high-speed-digital-design/palermo-ecen720-equalization.md)
- [Granite River Labs: PCIe dynamic link equalization](sources/high-speed-digital-design/grl-pcie-link-equalization.md)
- [Tektronix jitter primer (ISI)](sources/high-speed-digital-design/tektronix-jitter-primer.md)
