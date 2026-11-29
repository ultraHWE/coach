---
slug: usb-host-device-and-enumeration
name: "USB host and device roles, enumeration and descriptors"
subjects: [embedded-interfaces]
kind: protocol
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Clocking, framing and addressing on serial links]]"]
causes: []
neighbour: ["[[USB signalling and speed tiers]]", "[[USB-C orientation, the CC pins and power delivery]]", "[[Addressing at each layer]]", "[[Service, protocol and interface]]"]
same_principle: ["[[Layering and abstraction]]", "[[Sliding window and flow control]]"]
analogy:
  - target: "[[A hotel reception that gives each arriving guest a room number and reads their booking before handing over a key]]"
    breaks_where: "a guest can speak first; a USB device never can, it only answers the host's polls, and its booking (the descriptors) is read in a fixed order starting with the one line that says how long its answers may be"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the design choice behind USB: to make a bus that any consumer can plug anything into, the designers put all the intelligence and all the initiative in one place, the host, so a device is cheap, never speaks unasked, and needs no configuration, and the host discovers what it is, gives it an address, chooses a driver and sets a power budget entirely from data the device holds in a fixed format."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the computer is in charge; it asks the gadget what it is, gives it a number, and loads the right driver'"
  - id: c2
    slot: mechanism
    text: "Explains the transaction model that follows: the host starts every transaction with a token (IN, OUT or SETUP) carrying a 7-bit address and a 4-bit endpoint, data flows in a data packet, and a handshake closes it; a device answers NAK when it has nothing or no room, which is the bus's flow control, STALL when it needs the host to intervene, and ACK otherwise; endpoint 0 exists on every device as the control pipe and is the only thing that exists before enumeration."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Walks through enumeration and why the order is forced: the hub reports a pull-up on D+ or D- (which also tells the speed), the host resets the port, the device answers at address 0 on endpoint 0 drawing at most 100 mA, the host reads the first 8 bytes of the device descriptor because byte 8 is bMaxPacketSize0 and it cannot size any later request until it knows it, then sends SET_ADDRESS (the device switches only after the status stage), reads the full device, configuration, interface and endpoint descriptors, loads a driver by vendor/product ID or class, and SET_CONFIGURATION moves the device to Configured, where it may draw up to 500 mA."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/microchip-an1003-usb-enumeration.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the descriptors as the device's contract and what the host does with each: the device descriptor names the vendor, product and class and how many configurations exist; a configuration descriptor states the power draw in 2 mA units and whether the device is self-powered, which the host checks against the port's budget; interface descriptors declare the function (HID, mass storage) that selects a class driver; and endpoint descriptors give transfer type, packet size and polling interval, from which the host reserves bandwidth; a device that lies in any of them misbehaves in ways the bus cannot detect."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: address assignment at attach is a run-time form of [[Addressing at each layer]], the descriptor set is the device's published service in the sense of [[Service, protocol and interface]] and the class-driver scheme is [[Layering and abstraction]] applied to drivers, NAK is the same receiver-paces-sender idea as [[Sliding window and flow control]], and the whole protocol sits on the electrical layer described in [[USB signalling and speed tiers]], with the connector-level negotiation in [[USB-C orientation, the CC pins and power delivery]] happening before any of this."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md
    source_confidence: solid
  - id: m1
    text: "a USB device can send data to the host whenever it has some ready"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md
    source_confidence: solid
  - id: m2
    text: "a newly attached USB device may draw its full rated current as soon as it is powered"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/microchip-an1003-usb-enumeration.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A new device's firmware returns a 64-byte device descriptor correctly on the bench analyser but the operating system reports that the device failed enumeration. Explain what the host asks for first and why answering it fully can be the fault."
  - lens: what_if
    text: "If devices could choose their own addresses at attach instead of being assigned one, what would two identical devices on one hub do to the bus, and which step of enumeration prevents it?"
  - lens: why_not
    text: "Why does USB make the host poll every device for data, rather than letting a device raise an interrupt line the way a sensor on a board would?"
---

# USB host and device roles, enumeration and descriptors

**In one breath.** On USB the host runs everything: a device never talks unless asked, and when you plug it in the host reads its self-description, gives it an address, and picks a driver.

**Why it exists.** The goal was a bus any consumer could plug anything into. So all the brains and all the initiative went to one place, the host. The device stays cheap and needs no setup; the host learns everything, power budget included, from data the device holds in a fixed format.

**How it works.** The host starts every transaction with a token: IN, OUT or SETUP, aimed at an address and an endpoint. Data follows, then a handshake. A device with nothing to send, or no room, answers NAK; that is the bus's flow control. STALL means "host, I need help". Endpoint 0, the control pipe, is all a device has before enumeration. Enumeration runs in a forced order. The hub sees a pull-up on a data line, which also tells it the speed. The host resets the port. The device answers at address 0, drawing at most 100 mA. The host reads just the first 8 bytes of the device descriptor, because one of them is the max packet size and it cannot size any later request without it. Then it assigns an address, reads the full descriptors, loads a driver by vendor and product ID or by class, and sets the configuration. Only now may the device draw up to 500 mA.

**Where it breaks.** The descriptors are the device's contract: class, power draw, and for each endpoint the transfer type, packet size and polling interval. The host checks the power against the port's budget and reserves bandwidth from the rest. A device that lies in any of them misbehaves in ways the bus cannot catch.

**Nearest thing you already know.** A hotel reception that gives each arriving guest a room number and reads their booking before handing over a key. The edge: a guest can speak first; a device never can, and its booking is read in a fixed order starting with the one line that says how long its answers may be. Assigning addresses at attach is a run-time form of [[Addressing at each layer]]. The descriptors are the published service of [[Service, protocol and interface]], class drivers are [[Layering and abstraction]], and NAK is the receiver pacing the sender, as in [[Sliding window and flow control]]. Underneath sit [[USB signalling and speed tiers]], and before all of it the connector work in [[USB-C orientation, the CC pins and power delivery]].

## Notes

The enumeration sequence is cached from an archived copy of Microchip AN1003 rather than the original PDF; the Beyond Logic chapters supply the packet and descriptor detail. Detail: 7-bit address and 4-bit endpoint in the token; the field in byte 8 is bMaxPacketSize0; the requests are SET_ADDRESS and SET_CONFIGURATION; power draw is stated in 2 mA units.

## Sources

- [Beyond Logic: USB in a NutShell](sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md)
- [Microchip AN1003 (archived copy): USB device enumeration process](sources/embedded-interfaces/microchip-an1003-usb-enumeration.md)
