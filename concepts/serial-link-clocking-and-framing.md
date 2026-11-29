---
slug: serial-link-clocking-and-framing
name: "Clocking, framing and addressing on serial links"
subjects: [embedded-interfaces]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Physical layer]]", "[[Data link layer]]"]
causes: []
neighbour: ["[[Protocol data unit, service data unit and control information]]", "[[Sliding window and flow control]]", "[[MAC and LLC sublayers]]"]
same_principle: ["[[Sliding window and flow control]]"]
analogy:
  - target: "[[Dictating a telephone number to someone who writes it down]]"
    breaks_where: "a human listener re-synchronises on every spoken digit and asks to repeat; a receiver gets one chance per bit at a sampling instant it must work out for itself"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why a serial link needs more than a wire: a receiver sees only level changes in time, so before any byte can be recovered the two ends must agree on when to sample each bit (a clock, shared or reconstructed), where a unit starts and ends (framing), who the unit is for when more than two devices share the wires (addressing), and how to tell a corrupted unit from a good one; every interface in this subject is one set of answers to those four questions."
    axes: {accuracy: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'both sides have to agree how fast, where a message starts, who it is for and how to spot a bad one'"
  - id: c2
    slot: mechanism
    text: "Explains the clocking choice as a trade: a synchronous link (SPI, I2C, the Ethernet MII) spends a wire on the clock so the receiver samples on that clock's edges and the rate is limited only by the drivers and the wire, whereas an asynchronous link (UART) spends no wire and instead re-synchronises on each frame's start edge, which forces both ends to pre-agree the bit rate and limits how long a frame can be before the two clocks drift the sampling point off the bit (Maxim AN2141 derives about 2 to 3.3 percent total mismatch over a 10-bit frame with a 16x sampling clock)."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains framing and addressing as the receiver's two questions: a delimiter the data can never produce marks the unit (a start bit falling from an idle-high line, an SDA transition while SCL is high on I2C, a single dominant start-of-frame bit on CAN, a chip-select edge on SPI), and on shared wires the unit then carries an address (7-bit I2C, 7-bit USB device address, 11- or 29-bit CAN identifier) or is picked out by a dedicated select line, which is why SPI needs a pin per device and the bus-addressed interfaces do not."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains error detection and flow control as what each interface does or refuses to do: a parity bit catches only an odd number of flipped bits, a CRC catches bursts (15-bit on classical CAN, 16-bit on USB data packets), and SPI checks nothing at all; flow control, where present, is the receiver pacing the sender by holding the clock low (I2C clock stretching), answering NAK (USB) or a handshake wire, and an interface without it can only lose data when the receiver falls behind, so the designer must pace it in software."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-sloa101-can-introduction.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Places the interfaces in the stack: the signalling rules (voltages, edges, termination) are [[Physical layer]] matter and the framing, addressing, acknowledgement and error check are [[Data link layer]] functions, each frame a [[Protocol data unit, service data unit and control information]] whose control bits (address, length, CRC) wrap the payload; the receiver-paces-sender idea here is the one-hop form of the end-to-end pacing in [[Sliding window and flow control]], and bus arbitration is what the [[MAC and LLC sublayers]] call medium access."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/cnp3-reference-models.md
    source_confidence: solid
  - id: m1
    text: "if both ends are set to the same baud rate the link is synchronous"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md
    source_confidence: solid
  - id: m2
    text: "a parity bit detects any corruption of the byte"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A sensor talks to a microcontroller over two wires and the data turns to garbage only once the microcontroller's cheap resonator warms up; the same sensor over a four-wire link with the same resonator is fine. Explain what the second link has that the first lacks, and why temperature matters to one and not the other."
  - lens: what_if
    text: "If a receiver joined a shared bus in the middle of a transfer, what would it need from the line itself before it could ever recover a byte, and why can the payload bits alone never provide it?"
  - lens: why_not
    text: "Why do most of these interfaces add a check field to every frame rather than leaving all error detection to the software that eventually consumes the bytes?"
---

# Clocking, framing and addressing on serial links

**In one breath.** Every serial interface on a board answers the same four questions: when do I sample, where does a message start, who is it for, and did it arrive intact. UART, SPI, I2C, CAN and USB are just different answers.

**Why it exists.** A receiver sees nothing but a line changing level over time. Before it can recover a single byte, it needs to know when to sample each bit. It needs to know where a unit starts and ends. If several devices share the wires, it needs to know whom the unit is for. And it needs some way to tell a corrupted unit from a good one. Skip any of these and the bytes are garbage.

**How it works.** Clocking is a trade. A synchronous link (SPI, I2C, the Ethernet MII) spends a wire on the clock, and the receiver samples on its edges. An asynchronous link, the UART, saves the wire and resyncs on each frame's start edge. Matching baud rates does not make it synchronous. Both ends must agree the rate in advance, and frames stay short so clock drift cannot walk the sample point off a bit. Framing uses a signal the data can never produce: a start bit falling from an idle-high line, an SDA edge while SCL is high, a dominant start bit on CAN, a chip-select edge on SPI. Addressing then lives in the frame (I2C, USB, CAN) or on a select pin per device (SPI), which is why SPI scales badly.

**Where it breaks.** Error detection runs from nothing (SPI) through parity (UART), which only catches an odd number of flipped bits, to a CRC (CAN, USB) that catches bursts. Flow control, where it exists, is the receiver pacing the sender: holding the clock, answering NAK, or a handshake wire. Without it, a receiver that falls behind just loses data, and software must pace the link.

**Nearest thing you already know.** Dictating a phone number to someone who writes it down. The edge: a listener resyncs on every spoken digit and can ask you to repeat; a receiver gets one chance per bit, at a sampling instant it must work out for itself. In stack terms, signalling is [[Physical layer]] matter, while framing, addressing and the check field are [[Data link layer]] work; each frame is a [[Protocol data unit, service data unit and control information]]. Receiver pacing is the one-hop form of [[Sliding window and flow control]], and bus arbitration is what the [[MAC and LLC sublayers]] call medium access.

## Notes

The cross-subject link to the transport layer's sliding window is deliberate: clock stretching and NAK are the same receiver-paces-sender idea, applied to one hop instead of the whole path. UART frame: one start bit, 5 to 9 data bits, a stop bit; Maxim AN2141 derives about 2 to 3.3 percent total clock mismatch over a 10-bit frame with 16x sampling. Address and check sizes: 7-bit I2C and USB device addresses, 11- or 29-bit CAN identifiers, 15-bit CRC on classical CAN, 16-bit on USB data packets.

## Sources

- [Maxim AN2141: Determining Clock Accuracy Requirements for UART Communications](sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md)
- [Motorola/NXP AN991: Using the Serial Peripheral Interface](sources/embedded-interfaces/nxp-an991-spi.md)
- [NXP UM10204: I2C-bus specification and user manual](sources/embedded-interfaces/nxp-um10204-i2c-spec.md)
- [TI SLOA101B: Introduction to the Controller Area Network](sources/embedded-interfaces/ti-sloa101-can-introduction.md)
- [Beyond Logic: USB in a NutShell](sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md)
- [ITU-T X.200](sources/osi-model/itu-t-x200.md), [CNP3: The reference models](sources/osi-model/cnp3-reference-models.md)
