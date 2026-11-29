---
slug: duplexers-and-rf-switches
name: "Duplexers and RF switches"
subjects: [rf-engineering]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: ["[[The transmit and receive chains]]"]
requires: ["[[The transmit and receive chains]]", "[[The LNA, the noise-figure cascade and receiver sensitivity]]"]
causes: []
neighbour: ["[[Receiver dynamic range: IP3, blocking and AGC]]", "[[Harmonics and spurious emissions]]"]
same_principle: ["[[Multiplexing and splitting between layers]]"]
analogy:
  - target: "[[A single-track railway: a duplexer is two tracks that share a station by using different platforms; a switch is a signal box that lets trains run one way at a time]]"
    breaks_where: "a train that is not on your platform does you no harm; a transmitter leaking into a receiver at even one millionth of its power can deafen it, so isolation is the whole specification"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why one antenna has to be shared and what the sharing threatens: a second antenna costs space, money and a worse pattern, so transmitter and receiver use one, but the transmitter puts out a watt where the receiver is listening for a femtowatt, a difference of 150 dB, so the component joining them must keep the transmitter's power, and its noise at the receive frequency, out of the receiver without eating the signal in either direction."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'the radio shouts and listens through the same antenna, and this part keeps it from deafening itself'"
  - id: c2
    slot: mechanism
    text: "Describes the two mechanisms and when each applies: for frequency-division systems, where transmit and receive bands are a few percent apart, a duplexer is a pair of sharp band-pass (or notch) filters joined at the antenna, each passing its own band and rejecting the other by tens of dB, so both paths are live at once; for time-division systems, where the same band is used in turns, an RF switch connects the antenna to one path at a time and the isolation comes from the open switch rather than from filtering, which is cheaper and broadband but forbids simultaneous operation."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "States the costs and the figures that bound them: both devices sit between the antenna and the LNA, so their insertion loss (typically under 1 dB for a good duplexer, a few tenths for a switch) adds dB for dB to the receiver's noise figure and subtracts dB for dB from transmit power; a duplexer's isolation (75 dB is typical for a commercial filter) must be enough that the leaked transmit signal does not compress the LNA, and it only works if the two bands are far enough apart for a realisable filter; a switch must handle the full transmit power and its own distortion adds spurs."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: thin
  - id: c4
    slot: connection
    text: "Connects it: the device is the first element of the receive side of [[The transmit and receive chains]], so its loss is the first term of [[The LNA, the noise-figure cascade and receiver sensitivity]] and its isolation is what protects [[Receiver dynamic range: IP3, blocking and AGC]] from the transmitter; sharing one antenna between two flows separated by frequency or time is the hardware form of [[Multiplexing and splitting between layers]], where one lower resource carries several upper connections told apart by a key."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/marki-noise-figure-sensitivity.md
    source_confidence: solid
  - id: m1
    text: "'a duplexer is just a splitter that sends half the signal each way'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: thin
  - id: m2
    text: "'the loss of the antenna switch does not matter because the LNA has plenty of gain to make it up'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/marki-noise-figure-sensitivity.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A full-duplex module's receiver sensitivity is fine with the transmitter off and 12 dB worse with it on at full power, even though no transmit energy is visible in the receive channel on a spectrum analyser. Explain what is happening inside the receiver and which specification of the duplexer is at fault."
  - lens: what_if
    text: "If a system moved from using the same band in alternate time slots to using two bands at once, what would have to change in the antenna-sharing component, and what new constraint on the band plan would appear?"
  - lens: why_not
    text: "Why not simply fit two antennas, one for transmit and one for receive, and avoid the isolation problem altogether?"
---

# Duplexers and RF switches

**In one breath.** They let the transmitter and receiver share one antenna without the transmitter deafening the receiver. A duplexer does it by frequency, a switch does it by time.

**Why it exists.** A second antenna costs space, money and usually a worse pattern, so the radio uses one. But the transmitter is shouting at around a watt while the receiver listens for a femtowatt, roughly 150 dB apart. Whatever joins them must keep the transmitter's power out of the receiver, and its noise at the receive frequency too, without eating the signal on either path.

**How it works.** In a frequency-division system, transmit and receive sit in different bands. The duplexer is a pair of sharp filters, band-pass or notch, joined at the antenna. Each passes its own band and rejects the other, so both paths are live at once. Commercial two-way radio manages this with bands only about 2 to 5 percent apart. In a time-division system both directions use the same band in turns. An RF switch connects the antenna to one path at a time, the way radar transmit/receive switches always have. The isolation comes from the open switch, not from filtering, so it is cheap and broadband but never simultaneous.

**Where it breaks.** Both parts sit ahead of the LNA, so their loss adds dB for dB to the noise figure in [[The LNA, the noise-figure cascade and receiver sensitivity]]. On transmit, the same loss comes straight off output power. A good commercial duplexer lists isolation above 75 dB and loss under 1 dB; not enough isolation and the leaked transmitter compresses the front end, the desensitisation problem of [[Receiver dynamic range: IP3, blocking and AGC]]. The filters only work if the bands are far enough apart for a realisable filter, and professionally engineered sites ban notch types. A switch has to carry full transmit power, and its own distortion adds spurs, feeding [[Harmonics and spurious emissions]].

**Nearest thing you already know.** A single-track railway: the duplexer is two platforms sharing a station, the switch a signal box letting trains run one way at a time. It stops at the danger: a train on another platform does you no harm, but a transmitter leaking even a millionth of its power into a receiver can deafen it, so isolation is the whole specification.

## Notes

The duplexer is the first element of the receive side of [[The transmit and receive chains]]; sharing one antenna between flows told apart by frequency or time is the hardware form of [[Multiplexing and splitting between layers]]. Source confidence is `thin`: the only fetched source on duplexers is the Wikipedia page, which is oriented to two-way radio and radar rather than to SAW/BAW handset duplexers; vendor material (Qorvo, Skyworks, Murata) was not fetched. Typical isolation and loss figures should be confirmed against a datasheet before being used as numbers in a question.

## Sources

- [Wikipedia bundle: transmitter, link and test (duplexer)](sources/rf-engineering/wikipedia-transmitter-and-link.md)
- [Marki Microwave: Noise figure and receiver sensitivity](sources/rf-engineering/marki-noise-figure-sensitivity.md)
