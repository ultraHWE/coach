---
slug: usb-c-cc-pins-and-power-delivery
name: "USB-C orientation, the CC pins and power delivery"
subjects: [embedded-interfaces]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[USB host and device roles, enumeration and descriptors]]"]
causes: []
neighbour: ["[[USB signalling and speed tiers]]", "[[Power over Ethernet]]", "[[Ethernet auto-negotiation]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the three problems the connector had to solve at once: a plug that works either way up means the device cannot know which contacts carry which signals, a single port that may be host or device and may supply or draw power means the roles can no longer be fixed by the plug shape, and delivering more than 5 V at 3 A over the same pins is unsafe unless both ends have agreed first; the configuration channel (CC) pins are the one mechanism that answers all three."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/ti-slyy109-usb-type-c-primer.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'two little pins in the plug tell each side that something is connected, which way up it is, who is giving power and how much'"
  - id: c2
    slot: mechanism
    text: "Explains the resistor mechanism: a downstream-facing port (source) pulls both CC pins up with Rp, an upstream-facing port (sink) pulls both down with Rd, and the cable connects only one CC line through, so the source sees a pull-down on exactly one CC pin, which tells it a sink is attached and which way the plug is in (CC1 means not flipped, CC2 flipped), while the other pin, if a powered cable is present, is pulled down with Ra for cable power (VCONN); the value of Rp encodes the current the source offers (default, 1.5 A or 3 A), and the sink reads it as the divider voltage across Rd."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slyy109-usb-type-c-primer.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains roles and power delivery as a layer above the resistors: a port is a DFP, UFP or dual-role port that presents Rp or Rd and swaps them (with a dead battery it defaults to Rd so it can be charged), VBUS is kept at 0 V until a sink is detected and then at 5 V, and only after a USB PD exchange of messages over the CC line (source capabilities, request, accept) may the source raise VBUS to 9, 15 or 20 V at up to 3 A, or 5 A at 20 V (100 W) when an electronically marked cable reports it can carry it; PD can also swap data and power roles independently."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slyy109-usb-type-c-primer.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the costs and the hazards: the reversible plug means a device with SuperSpeed pairs needs a multiplexer steered by the orientation result, the 20 V on VBUS sits one pin away from 5 V and signal pins so adjacent-pin short protection is required, a source must discharge VBUS within 650 ms of detach so the next device does not meet a charged line, and cables above 3 A must be marked and powered through VCONN, which is why cheap unmarked cables cap the current."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slyy109-usb-type-c-primer.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: all of this happens before the data-layer protocol in [[USB host and device roles, enumeration and descriptors]] can begin, the orientation result steers the extra pairs in [[USB signalling and speed tiers]], the detect-then-classify-then-power order is the same safety idea as [[Power over Ethernet]], and the capability exchange that picks the best common operating point is the same shape as [[Ethernet auto-negotiation]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slyy109-usb-type-c-primer.md
    source_confidence: solid
  - id: m1
    text: "a USB-C source puts 20 V on VBUS as soon as a cable is plugged in"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-slyy109-usb-type-c-primer.md
    source_confidence: solid
  - id: m2
    text: "the plug is reversible because every pin is duplicated and both copies are always used"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-slyy109-usb-type-c-primer.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A battery-powered gadget with a USB-C socket will not charge from a certain laptop, while a wall adapter charges it fine and the laptop charges other devices. Explain what the two ports each present on the configuration pins and why neither may be taking the role the user expects."
  - lens: what_if
    text: "If the cable connected both configuration lines through instead of one, what could the source no longer determine, and what else would break?"
  - lens: why_not
    text: "Why does the connector use a pair of resistors and a voltage divider to detect attach and orientation, rather than having the device announce itself over the data lines as earlier USB did?"
---

# USB-C orientation, the CC pins and power delivery

**In one breath.** Two little CC pins let a USB-C port work out that something is plugged in, which way up, who powers whom, and whether it is safe to go above 5 V.

**Why it exists.** The connector had three problems at once. A plug that fits either way up means the device cannot know which contacts carry what. One port that might be host or device, and might give or take power, means roles can no longer be fixed by the plug's shape. And pushing more than 5 V at 3 A over the same pins is unsafe unless both ends agree first.

**How it works.** The source pulls both CC pins up through a resistor; the sink pulls both down. The cable connects only one CC line through. So the source sees a pull-down on exactly one pin. That tells it a sink is there, and which pin tells it which way the plug is in. In a powered cable, the other pin carries a different resistor asking for cable power. The size of the source's pull-up advertises how much current it offers, and the sink reads that as a divider voltage. The power line stays at 0 V until a sink shows up, then goes to 5 V. Anything higher needs a Power Delivery message exchange over CC: the source lists what it can do, the sink asks, the source accepts. Only then can it go to 9, 15 or 20 V, and to 5 A only if the cable is electronically marked for it. A dual-role port swaps its resistors, and defaults to sink on a dead battery so it can be charged.

**Where it breaks.** Reversibility costs a multiplexer, steered by the orientation result, on any device with the fast pairs from [[USB signalling and speed tiers]]. Twenty volts sits one pin from signal pins, so short protection is needed. The source must drain the power line quickly after unplug so the next device does not meet a charged line. Cheap unmarked cables cap the current at 3 A.

**Nearest thing you already know.** [[Ethernet auto-negotiation]]: swap capabilities, pick the best common point, then start. The detect-then-agree-then-power order is the same safety idea as [[Power over Ethernet]]. The edge: auto-negotiation only picks a data mode, while here a wrong answer puts 20 V where 5 V was expected. All of it happens before the protocol in [[USB host and device roles, enumeration and descriptors]] can start.

## Notes

The TI primer predates the 48 V extended-power-range (240 W) revision of USB PD; that extension is not sourced here and not in the criteria. Names and numbers: source pull-up Rp, sink pull-down Rd, cable Ra for VCONN; CC1 means not flipped, CC2 flipped; Rp advertises default, 1.5 A or 3 A; PD messages are source capabilities, request, accept; 5 A at 20 V is 100 W; VBUS must be discharged within 650 ms of detach. Port roles: DFP, UFP, dual-role.

## Sources

- [TI SLYY109: A primer on USB Type-C and USB Power Delivery](sources/embedded-interfaces/ti-slyy109-usb-type-c-primer.md)
