---
slug: ethernet-mac-phy-split
name: "Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO)"
subjects: [embedded-interfaces]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Data link layer]]", "[[Physical layer]]", "[[MAC and LLC sublayers]]"]
causes: []
neighbour: ["[[Service, protocol and interface]]", "[[Service access point]]", "[[Ethernet auto-negotiation]]", "[[Ethernet magnetics and galvanic isolation]]", "[[I2C: the open-drain two-wire bus]]"]
same_principle: ["[[Layering and abstraction]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why Ethernet silicon is split in two: the framing, addressing and medium-access logic (the MAC) is the same whatever the cable, but turning bits into signals differs completely between twisted pair, fibre and backplane and changes with every speed, so IEEE defined a medium-independent interface between them so that any MAC can be used with any PHY and a processor vendor need not re-spin its chip when the medium changes."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-media-independent-interface-and-mdio.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the MAC builds the frames, the PHY turns them into signals on the cable, and a standard set of pins joins them so you can mix and match'"
  - id: c2
    slot: mechanism
    text: "Explains the data interface family as a pin-count trade: MII moves 4-bit nibbles each way at 25 MHz for 100 Mbit/s over 18 signals; RMII halves that to 9 with a shared 50 MHz clock and 2-bit paths; GMII needs 8-bit paths at 125 MHz (24 or more pins) for gigabit; RGMII cuts it to about 12 to 14 by clocking 4 bits on both edges of the 125 MHz clock, at the price of a 1.5 to 2 ns clock-to-data skew that the board or the PHY's internal delay (RGMII-ID) must supply; SGMII replaces the parallel bus with an 8b/10b-coded 1.25 Gbaud differential pair in each direction."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-media-independent-interface-and-mdio.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains the management interface as a separate, slow control plane: MDIO/MDC is a two-wire bus (clock from the MAC at up to 2.5 MHz, a bidirectional data line with a pull-up of 1.5 to 10 kohm) over which the MAC reads and writes the PHY's 16-bit registers (a 5-bit PHY address so 32 PHYs can share it, a 5-bit register address, a turnaround where the MAC releases the line for a read), and the standard registers (control, status, identifier, auto-negotiation advertisement) are how software brings a link up and reads its state."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-media-independent-interface-and-mdio.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Explains what the split costs and where it leaks: the parallel interfaces consume dozens of pins per port (an eight-port MII switch would need 130), which is why switches moved to serial SGMII and why RGMII's skew rule is a recurring layout fault; the MAC still needs the PHY's link state, speed and duplex to run, so the PHY reports them in-band (RGMII during idle) or over MDIO; and the PHY-side termination (49.9 ohm to the supply per line on the TI PHYTER) and reference clock are PHY matters the MAC never sees."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-snla079-phyter-design-guide.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Places it in the graph: the MAC is the medium-access half of the [[MAC and LLC sublayers]] of the [[Data link layer]], the PHY is the [[Physical layer]] in silicon, and the MII between them is a concrete [[Service, protocol and interface]] boundary with the MDIO bus as its management [[Service access point]]; it is [[Layering and abstraction]] cast in pins, [[Ethernet auto-negotiation]] runs inside the PHY and is read out over MDIO, and the PHY's analogue front end continues into [[Ethernet magnetics and galvanic isolation]]; MDIO itself is a cousin of [[I2C: the open-drain two-wire bus]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m1
    text: "the PHY decides which frames to accept by their destination MAC address"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/wikipedia-media-independent-interface-and-mdio.md
    source_confidence: solid
  - id: m2
    text: "MDIO carries the Ethernet frames between MAC and PHY"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/wikipedia-media-independent-interface-and-mdio.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A gigabit board links up at full speed, the PHY registers read correctly, but every received frame is reported with a bad checksum while transmitted frames are fine. Explain which boundary in the design is the likely culprit and what physical quantity on that boundary was probably missed."
  - lens: what_if
    text: "If the MAC and PHY were fused into one chip with no defined interface between them, what would a processor vendor have to do each time a new cable type or speed appeared, and what would be saved in exchange?"
  - lens: why_not
    text: "Why does the MAC talk to the PHY's registers over a separate two-wire bus rather than sending configuration frames down the same data interface?"
---

# Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO)

**In one breath.** Every Ethernet port is two chips' worth of logic: the MAC builds and filters frames, the PHY turns bits into signals on the cable, and a standard interface between them means you can pair any MAC with any PHY.

**Why it exists.** Framing, addressing and deciding when to transmit are the same whatever the cable. Turning bits into signals is completely different on twisted pair, fibre and backplane, and changes again with every speed. Without a fixed boundary, a processor vendor would have to re-spin its chip each time the medium changed. So a medium-independent interface was defined between the two halves. It is [[Layering and abstraction]] cast in pins: the MAC is the medium-access half of the [[MAC and LLC sublayers]] in the [[Data link layer]], the PHY is the [[Physical layer]] in silicon.

**How it works.** Two links run between them. The data path trades pins against clock speed. MII moves 4-bit nibbles at 25 MHz for 100 Mbit/s. RMII halves the pin count with a shared 50 MHz clock. GMII widens to 8 bits at 125 MHz for gigabit. RGMII gets back down to about a dozen pins by clocking 4 bits on both edges. SGMII drops the parallel bus for one coded serial pair each way. Beside the data path runs MDIO, a slow two-wire management bus. The MAC clocks it and reads and writes the PHY's registers: control, status, identifier, auto-negotiation. That is how software brings a link up and learns its speed and duplex. Up to 32 PHYs can share one MDIO bus.

**Where it breaks.** Parallel interfaces eat pins: an eight-port MII switch would need 130, which is why switches went serial. RGMII needs a clock-to-data skew of 1.5 to 2 ns, from the board or the PHY's internal delay, and missing it is a recurring layout fault. The MAC still needs the PHY's link state, so the PHY reports it in-band or over MDIO. Termination and the reference clock are PHY matters the MAC never sees.

**Nearest thing you already know.** A device driver and its hardware abstraction: one side never changes, the other is swapped per platform. The MII is a concrete [[Service, protocol and interface]] boundary and MDIO its management [[Service access point]]. The edge: a software interface costs nothing to cross, while this one costs pins, clock skew and board layout. [[Ethernet auto-negotiation]] runs inside the PHY, the analogue side continues into [[Ethernet magnetics and galvanic isolation]], and MDIO is a cousin of [[I2C: the open-drain two-wire bus]].

## Notes

Pin counts: MII 18 signals, RMII 9, GMII 24 or more, RGMII about 12 to 14 (variant RGMII-ID adds the delay inside the PHY). SGMII is 8b/10b at 1.25 Gbaud. MDIO: clock up to 2.5 MHz, data pull-up 1.5 to 10 kohm, 16-bit registers, 5-bit PHY and register addresses, a turnaround where the MAC releases the line for a read. PHY-side termination is 49.9 ohm per line on the TI PHYTER. The interface and MDIO details come from Wikipedia (secondary) plus the TI design guide for the PHY-side details; the IEEE 802.3 clauses (22, 28, 35) were not fetched. Criteria resting on the pin counts and skew figures are marked thin.

## Sources

- [Wikipedia: Media-independent interface and MDIO](sources/embedded-interfaces/wikipedia-media-independent-interface-and-mdio.md)
- [TI SNLA079D: PHYTER Design and Layout Guide](sources/embedded-interfaces/ti-snla079-phyter-design-guide.md)
- [ITU-T X.200](sources/osi-model/itu-t-x200.md)
