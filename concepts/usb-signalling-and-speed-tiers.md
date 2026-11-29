---
slug: usb-signalling-and-speed-tiers
name: "USB signalling and speed tiers"
subjects: [embedded-interfaces]
kind: interface
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Differential signalling and common-mode rejection]]"]
causes: []
neighbour: ["[[USB host and device roles, enumeration and descriptors]]", "[[USB-C orientation, the CC pins and power delivery]]", "[[Termination as impedance matching]]", "[[UART: asynchronous framing on an agreed baud rate]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why USB's wire looks the way it does: a consumer cable up to a few metres long must carry data at 12 or 480 Mbit/s past noisy supplies with no clock wire, so the data goes on one differential pair (D+ and D-) encoded NRZI with bit stuffing so that the receiver can recover the clock from the transitions, and the same two wires are also used, driven single-ended, to signal attach, speed, reset and suspend."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'two data wires carrying the bit as a difference, with the clock hidden inside the data, plus power and ground'"
  - id: c2
    slot: mechanism
    text: "Explains how speed and attach are signalled with resistors: the hub holds both lines down with 15 kohm, a device announces itself with a 1.5 kohm pull-up to 3.3 V on D- for low speed (1.5 Mbit/s) or D+ for full speed (12 Mbit/s), so the idle level tells the hub both that something is attached and how fast it is; a high-speed device (480 Mbit/s) attaches as full speed, then during reset sends a chirp, and if the hub answers it removes the pull-up and switches to the 400 mV high-speed signalling."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the line states and what they are for: a differential 1 is D+ 200 mV above D- and a 0 the reverse, but both lines low (single-ended zero, SE0) is a separate state that means end-of-packet for two bit times and reset when held over 10 ms, a device enters suspend after 3 ms of silence and must then draw at most 500 uA, and start-of-frame packets every 1 ms (125 us at high speed) are what keep an idle bus awake."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the tiers and why a new pair was needed above 480 Mbit/s: the USB 2.0 pair is a 90 ohm half-duplex line whose clock recovery tolerates plus or minus 500 ppm at high speed, 0.25 percent at full speed and 1.5 percent at low speed (so only low speed can use a resonator), and SuperSpeed (5 Gbit/s, USB 3.1 Gen 1) and SuperSpeed+ (10 Gbit/s, Gen 2) are not faster versions of it but separate full-duplex transmit and receive pairs in the same connector, with the USB 2.0 pair kept alongside for compatibility."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slyy109-usb-type-c-primer.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it to the graph: it is [[Differential signalling and common-mode rejection]] with a 90 ohm pair that needs [[Termination as impedance matching]], its embedded clock is the opposite choice from the pre-agreed baud of [[UART: asynchronous framing on an agreed baud rate]], the pull-up scheme is what lets [[USB host and device roles, enumeration and descriptors]] begin, and the extra SuperSpeed pairs are why [[USB-C orientation, the CC pins and power delivery]] needs a multiplexer to cope with the reversible plug."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md
    source_confidence: solid
  - id: m1
    text: "a USB device tells the host its speed in its device descriptor"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md
    source_confidence: solid
  - id: m2
    text: "SuperSpeed runs the D+ and D- pair at a higher clock"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-slyy109-usb-type-c-primer.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A full-speed device built with a cheap ceramic resonator works on most computers but is intermittently dropped by one laptop, and the failures stop when the resonator is swapped for a crystal. Explain what the laptop's receiver depends on that the resonator was failing to provide."
  - lens: what_if
    text: "If a device's pull-up resistor were fitted on the wrong data line, what would the hub conclude about the device and what would the host then do during enumeration?"
  - lens: why_not
    text: "Why does USB bury the clock in the data stream instead of adding a clock wire as the board-level buses do?"
---

# USB signalling and speed tiers

**In one breath.** Classic USB runs everything over one twisted pair, D+ and D-, with the clock buried in the data; the faster SuperSpeed tiers are not that pair sped up but extra pairs in the same plug.

**Why it exists.** A consumer cable a few metres long has to carry 12 or 480 Mbit/s past noisy supplies, with no clock wire. So data goes on one differential pair, coded so there are enough transitions for the receiver to rebuild the clock from them. The same two wires, driven single-ended, also signal attach, speed, reset and suspend.

**How it works.** The hub holds both data lines low through weak resistors. A device announces itself with a pull-up: on D- for low speed, on D+ for full speed. So the idle level tells the hub both that something is there and how fast it is. The device does not report its speed in a descriptor. A high-speed device first attaches as full speed. During reset it sends a chirp; if the hub answers, it drops the pull-up and switches to small-swing high-speed signalling. Data bits are D+ above D- or the reverse. Both lines low is a separate state: briefly, end of packet; held long enough, reset. After a few milliseconds of silence a device suspends and must draw almost nothing. That is why the host sends a start-of-frame packet every millisecond, to keep an idle bus awake.

**Where it breaks.** Clock recovery has limits. At high speed the two clocks must match to within 500 ppm, at full speed 0.25 percent, and only low speed is loose enough at 1.5 percent for a ceramic resonator. The pair is a 90 ohm half-duplex line that needs [[Termination as impedance matching]]. Above 480 Mbit/s it ran out of road: SuperSpeed (5 Gbit/s) and SuperSpeed+ (10 Gbit/s) add separate full-duplex transmit and receive pairs, with the old pair kept alongside. Those extra pairs are why [[USB-C orientation, the CC pins and power delivery]] needs a multiplexer for the reversible plug.

**Nearest thing you already know.** The UART's start bit, scaled up: [[UART: asynchronous framing on an agreed baud rate]] resyncs once per frame on a pre-agreed rate, while USB resyncs on every transition. The edge: the UART tolerates a few percent of clock error, and USB high speed tolerates a fraction of that. Electrically it is [[Differential signalling and common-mode rejection]], and the pull-up scheme is what lets [[USB host and device roles, enumeration and descriptors]] begin.

## Notes

The SuperSpeed tier facts come from the TI Type-C primer's overview table and block diagram only; the USB 3.x electrical layer itself is not sourced here, so c4 and m2 are marked thin. Figures: hub pull-downs 15 kohm, device pull-up 1.5 kohm to 3.3 V; low speed 1.5 Mbit/s, full 12 Mbit/s, high 480 Mbit/s; high-speed swing 400 mV; differential threshold 200 mV; coding NRZI with bit stuffing; SE0 is end-of-packet for two bit times and reset when held over 10 ms; suspend after 3 ms, 500 uA; start-of-frame every 1 ms (125 us at high speed). Clock tolerances and the 90 ohm figure are for USB 2.0. SuperSpeed is USB 3.1 Gen 1, SuperSpeed+ Gen 2.

## Sources

- [Beyond Logic: USB in a NutShell](sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md)
- [TI SLYY109: A primer on USB Type-C and USB Power Delivery](sources/embedded-interfaces/ti-slyy109-usb-type-c-primer.md)
