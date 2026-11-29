---
slug: power-over-ethernet
name: "Power over Ethernet"
subjects: [embedded-interfaces]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[Ethernet magnetics and galvanic isolation]]"]
causes: []
neighbour: ["[[USB-C orientation, the CC pins and power delivery]]", "[[Ethernet auto-negotiation]]"]
same_principle: ["[[USB-C orientation, the CC pins and power delivery]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the problem and the constraint: cameras, phones and access points want one cable for data and power, but the same socket must stay safe for the millions of devices that expect no voltage on it, so the standard's whole shape is detect first, classify second, power last, and never put the supply on the pairs until a compliant load has proved it is there."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-power-over-ethernet.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'the switch first checks that the thing at the other end wants power, asks how much, and only then switches it on'"
  - id: c2
    slot: mechanism
    text: "Explains detection and classification with their numbers: the power sourcing equipment probes the pairs with 2.7 to 10.1 V and powers the port only if it measures a signature of 19 to 26.5 kohm (nominally 25 kohm) that a non-PoE device, an open or a short can never present; it then applies a classification voltage and reads a current (or, in 802.3at and later, two events or an LLDP exchange) that places the device in class 0 to 8, from under 4 W to 71 W at the device, before raising the line to 44 to 57 V."
    axes: {mechanism: 1, accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-power-over-ethernet.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains how the power shares the wires with the data: in Alternative A the supply is applied between the centre taps of two data pairs' transformers, so both wires of a pair sit at the same DC level, which the differential receiver and the transformer ignore (phantom feeding), while Alternative B uses the two pairs 10/100 leaves idle and four-pair PoE uses all four, the only option for gigabit and above since every pair then carries data; the source, not the load, chooses the mode."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-power-over-ethernet.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Explains the limits and the housekeeping: the budget is set by cable resistance (12.5 ohm per pairset for Category 5 at 100 m) and per-pair current (350 mA for 802.3af up to 960 mA per pair for Type 4), which is why the 15.4 W at the source becomes 12.95 W at the device and why four pairs were needed for 90 W; the powered device must keep drawing at least 5 to 10 mA for 60 ms in every 400 ms or the source assumes it was unplugged and cuts power; and magnetics carrying DC must be rated for it."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-power-over-ethernet.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it to the graph: it is injected and extracted through the centre taps of [[Ethernet magnetics and galvanic isolation]] and works only because the data is differential, its detect-classify-power order is the same safety idea as the CC-pin detection and PD negotiation in [[USB-C orientation, the CC pins and power delivery]], and its LLDP refinement rides on a link that [[Ethernet auto-negotiation]] has already brought up."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-snla079-phyter-design-guide.md
    source_confidence: thin
  - id: m1
    text: "a PoE switch puts 48 V on every port so that any device plugged in is powered"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/wikipedia-power-over-ethernet.md
    source_confidence: thin
  - id: m2
    text: "power on the data pairs corrupts the data unless the link drops to a lower speed"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/wikipedia-power-over-ethernet.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A camera that draws 20 W powers up on one switch, reboots in a loop on a second switch that also claims PoE support, and never powers at all on a third. Explain what each switch concluded during the first second after the cable was plugged in."
  - lens: what_if
    text: "If the powered device's signature resistor were 10 kohm instead of 25 kohm, what would the source do and why is that the safe outcome?"
  - lens: why_not
    text: "Why does the standard feed the supply between transformer centre taps rather than on a spare wire, when a spare wire would be simpler?"
---

# Power over Ethernet

**In one breath.** PoE lets a camera, phone or access point run on the Ethernet cable alone, and the switch only turns the power on once the far end has proved it actually wants it.

**Why it exists.** One cable for data and power is the whole appeal. But the same socket has to stay safe for the huge number of devices that expect no voltage on it at all. So the design is detect first, classify second, power last. The supply never goes onto the pairs until a compliant load has shown it is there. A PoE switch does not just put 48 V on every port.

**How it works.** The switch probes the pairs with a low voltage and looks for a signature resistance around 25 kohm. A non-PoE device, an open circuit or a short can never look like that, so they never get power. Next it classifies the device by the current it draws at a class voltage, or by a later two-event or link-layer exchange. That sorts it into a class from under 4 W to 71 W at the device. Only then does it raise the line to roughly 44 to 57 V. The power shares wires with data by phantom feeding: it goes between the centre taps of two pairs' transformers, so both wires of a pair sit at the same DC level. The differential receiver and the transformer ignore it, and the data is untouched. The other option uses the two pairs 10/100 leaves idle. Gigabit uses every pair for data, so four-pair PoE puts power on all of them. The switch, not the device, picks the mode.

**Where it breaks.** Cable resistance and per-pair current set the budget, which is why 15.4 W at the switch is only 12.95 W at the device, and why the 90 W class needed all four pairs. The device has to keep drawing a small current regularly, or the switch decides it was unplugged and cuts power. Magnetics carrying DC must be rated for it, and the usual centre-tap network does not carry over unchanged to a PoE port.

**Nearest thing you already know.** USB-C charging: detect the device, agree on how much, then raise the voltage, the same safety idea as [[USB-C orientation, the CC pins and power delivery]]. The edge: PoE checks for a resistor and shares the data pairs through [[Ethernet magnetics and galvanic isolation]], while USB-C negotiates on its own CC pin. The link-layer refinement rides on a link that [[Ethernet auto-negotiation]] has already brought up.

## Notes

Source confidence is thin: the only cached source for the numbers is the Wikipedia article; the IEEE 802.3bt text and vendor PoE controller notes were not fetched (the TI TPS2376-H page and the Electronic Design article were found but not cached). Treat the class table as a summary to be checked against the standard. Figures: detection at 2.7 to 10.1 V, valid signature 19 to 26.5 kohm, classes 0 to 8; Alternative A is phantom feeding, Alternative B uses the spare pairs; four-pair is mandatory above 60 W. Budget: 12.5 ohm per pairset for Category 5 at 100 m; 350 mA per pair for 802.3af up to 960 mA for Type 4; classification by two events from 802.3at, or by LLDP. Maintain power: at least 5 to 10 mA for 60 ms in every 400 ms.

## Sources

- [Wikipedia: Power over Ethernet](sources/embedded-interfaces/wikipedia-power-over-ethernet.md)
- [TI SNLA079D: PHYTER Design and Layout Guide (Bob Smith termination does not apply to PoE)](sources/embedded-interfaces/ti-snla079-phyter-design-guide.md)
