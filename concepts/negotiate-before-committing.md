---
slug: negotiate-before-committing
name: "Negotiate before committing: detect the partner, exchange abilities at the weakest common mode, agree by one rule, then apply the power or the rate"
subjects: [internet-transport, embedded-interfaces, high-speed-digital-design, memory-technologies]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Connection-mode and connectionless-mode service]]"]
causes: []
neighbour: ["[[TCP three-way handshake]]", "[[Ethernet auto-negotiation]]", "[[USB-C orientation, the CC pins and power delivery]]", "[[Power over Ethernet]]", "[[PCIe link training, equalisation and the generations]]", "[[USB host and device roles, enumeration and descriptors]]", "[[DDR signalling: strobe, double data rate and training]]", "[[Maximum segment size and path MTU]]"]
same_principle: []
analogy:
  - target: "[[Two people who do not share a language first find one they both speak a little, agree in it which language to continue in, and only then talk]]"
    breaks_where: "people can improvise; a protocol's first exchange must use a signal the oldest or weakest partner cannot misread or be damaged by (a 16 ms link pulse, a resistor on a CC pin, 2.5 GT/s), and both sides must apply an identical rule so that they land on the same choice without a further round"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: at attach time nothing about the partner is known (its speed, its duplex, which way the plug is in, whether it can take 20 V or 57 V, what segment size it can receive), and committing to the strongest mode blindly either damages the partner, deadlocks the link or wastes it; so every interface that has to work across generations opens in the mode the weakest partner is guaranteed to understand, 10BASE-T link pulses, 2.5 GT/s with fixed de-emphasis, VBUS at 0 V until a sink is detected, a SYN that carries the sender's own receive limit, and nothing stronger is applied until the exchange has said it is safe."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/grl-pcie-link-equalization.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'start with the safe setting, ask what the other side can do, and only then turn things up'"
  - id: c2
    slot: mechanism
    text: "Explains the four moves and why each is there: detect (a signature the wrong kind of device cannot present, such as the 19 to 26.5 kohm resistance a PoE source looks for between 2.7 and 10.1 V, so that 'if the resistance is too high or too low ... no power is applied'), advertise (each side sends its ability list on the safe channel), resolve (both sides apply the same fixed ranking, because 'in order to ensure that all devices will choose the same Highest Common Denominator technology, they must implement the Priority Resolution Function'), and commit (power raised, rate changed, connection established); the ranking is shared so that no further round is needed to agree on the result, and the advertise step is confirmed by acknowledgement so that a corrupted ability list is not acted on."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/unh-iol-clause28-auto-negotiation.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains that the commit is staged and checked, not a single jump: PCIe reaches L0 at 2.5 GT/s and only then enters Recovery to change speed, and equalisation first requires a bit error rate of 1e-4 before each end tunes the other's transmitter 'until the BER requirement of <=1E-12 is met'; USB-C goes to 5 V on detecting Rd and raises VBUS to 9, 15 or 20 V only after the Power Delivery message exchange; a DDR controller trains write levelling per lane because fly-by topology 'causes flight-time skew between clock and strobe at every DRAM'; each stage proves the previous one before the next is risked, so a failure is caught where it can still be undone."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says what the negotiation costs and where it fails: it costs time (a TCP connection needs a round trip before data, three consistent link-pulse bursts before acknowledgement, a training sequence at every power-up) and it needs both sides to play, so every scheme carries a rule for a partner that does not negotiate (parallel detection of a fixed-speed PHY, the 25 kohm signature that protects a non-PoE device from ever seeing 48 V, a default MSS of 536 when no option is received) and a rule for stale or forged state (the third TCP segment exists to reject an old duplicate SYN); the trade is that the weakest-mode opening is slow and the fallback path is the one that is tested least."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the principle: it is the establishment phase of a [[Connection-mode and connectionless-mode service]] generalised to power and signalling; its instances are [[TCP three-way handshake]] with [[Maximum segment size and path MTU]] carried in the SYN, [[Ethernet auto-negotiation]], [[USB-C orientation, the CC pins and power delivery]] and [[Power over Ethernet]] on the power side, [[USB host and device roles, enumeration and descriptors]] for a device discovered from its own descriptors, and [[PCIe link training, equalisation and the generations]] and [[DDR signalling: strobe, double data rate and training]] where the thing negotiated is the analogue setting of the link itself."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-power-over-ethernet.md
    source_confidence: solid
  - id: m1
    text: "'a link tries its fastest mode first and falls back if that fails'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/unh-iol-clause28-auto-negotiation.md
    source_confidence: solid
  - id: m2
    text: "'a USB-C source puts 5 V on VBUS as soon as a plug is inserted'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-slyy109-usb-type-c-primer.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A new board's gigabit port links at 100 Mbit/s half duplex against one switch and at full gigabit against another; the cable is the same. Describe what the two switches must be doing differently and how the port decides what to become."
  - lens: what_if
    text: "If a powered-device designer omitted the 25 kohm signature resistor to save a part, what would a compliant source do, and what would a non-compliant passive injector do to a device that was never meant for it?"
  - lens: why_not
    text: "Why not have every PCIe link start at its highest supported rate, since both ends already know their own capabilities from their silicon?"
---

# Negotiate before committing: detect the partner, exchange abilities at the weakest common mode, agree by one rule, then apply the power or the rate

**In one breath.** When two things connect, they start in the safest mode both can survive, swap what each can do, pick the same answer by a shared rule, and only then turn up the speed or the power.

**Why it exists.** At attach time you know nothing about the other side: its speed, which way the plug went in, what voltage it takes, how big a segment it can receive. Commit to the strongest mode blindly and you damage the partner, deadlock the link or waste it. So anything that must work across generations opens in a mode the weakest partner is guaranteed to understand.

**How it works.** Four moves. Detect: look for a signature the wrong kind of device cannot present, the way a [[Power over Ethernet]] source probes for a signature resistance and classifies the load before applying 44 to 57 V. Advertise: each side sends its abilities on the safe channel, like [[Ethernet auto-negotiation]] link pulses that an old device mistakes for an idle link. Resolve: both sides apply the same fixed ranking, so they land on the same choice with no extra round. Commit, in stages that can be undone. A [[TCP three-way handshake]] SYN carries the sender's receive limit, the [[Maximum segment size and path MTU]]. [[USB-C orientation, the CC pins and power delivery]] reads a CC-pin resistor before VBUS carries anything and raises voltage only after a message exchange. [[PCIe link training, equalisation and the generations]] starts at the slowest rate and steps up, each stage gated by a measured bit error rate. [[DDR signalling: strobe, double data rate and training]] trains each lane's strobe before trusting a byte; [[USB host and device roles, enumeration and descriptors]] learns a device from its descriptors.

**Where it breaks.** It costs time: a round trip before data, training at every power-up. It needs both sides to play, so every scheme carries a rule for a partner that does not negotiate, and that fallback is the path tested least. It is the establishment phase of a [[Connection-mode and connectionless-mode service]], stretched to cover power and signalling.

**Nearest thing you already know.** Two strangers find a language they both speak a little, agree in it what to continue in, then talk. It stops because people improvise; a protocol's opening signal must be one the oldest partner cannot misread or be harmed by.

## Notes

Proposed by the cross-subject graph review. The graph already links these instances pairwise (auto-negotiation to the TCP handshake, PoE to USB-C power delivery) without naming the principle. No new sources were fetched.

## Sources

- [GRL: PCIe link equalisation and the LTSSM](sources/high-speed-digital-design/grl-pcie-link-equalization.md)
- [UNH-IOL: IEEE 802.3 clause 28 auto-negotiation](sources/embedded-interfaces/unh-iol-clause28-auto-negotiation.md)
- [Micron DDR4 datasheet: write levelling and training](sources/memory-technologies/micron-ddr4-datasheet.md)
- [RFC 9293: TCP, connection establishment and the MSS option](sources/internet-transport/rfc9293.md)
- [Wikipedia: Power over Ethernet, detection and classification](sources/embedded-interfaces/wikipedia-power-over-ethernet.md)
- [TI SLYY109: USB Type-C primer](sources/embedded-interfaces/ti-slyy109-usb-type-c-primer.md)
