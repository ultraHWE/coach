---
subject: embedded-interfaces
date: 2026-10-12
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: approved, note: "per-item decisions in 2026-10-12-embedded-interfaces.md"}
---

# Proposal: embedded-interfaces (Embedded interfaces: SPI, I2C, I3C, UART, CAN, USB and Ethernet)

Researcher proposal, 2026-10-12. 24 concepts, 157 proposed links (127 from the new concepts' frontmatter, 18 in the other direction from existing concepts, 12 analogy targets; 44 cross-topic with `osi-model` or `internet-transport`), 19 cached sources under `sources/embedded-interfaces/`. Everything is `confirmed: false`; nothing is used for gating or scheduling until the user approves. No existing file under `concepts/` was modified; links from existing concepts to new ones live only in `inbox/links-embedded-interfaces.yaml`. Two existing cached sources are also cited (`sources/osi-model/itu-t-x200.md`, `sources/osi-model/cnp3-reference-models.md`).

## Sources

| file | title |
| --- | --- |
| sources/embedded-interfaces/nxp-um10204-i2c-spec.md | NXP UM10204: I2C-bus specification and user manual, Rev. 7.0 (2021), primary |
| sources/embedded-interfaces/ti-slva704-i2c.md | TI SLVA704: Understanding the I2C Bus (vendor application note) |
| sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md | NXP TIP-1109: MIPI I3C training (vendor slides; the MIPI spec itself is members-only) |
| sources/embedded-interfaces/nxp-an991-spi.md | Motorola/NXP AN991: Using the Serial Peripheral Interface (origin application note, primary) |
| sources/embedded-interfaces/wikipedia-spi.md | Wikipedia: Serial Peripheral Interface (secondary; limitations, daisy chain, no formal standard) |
| sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md | Maxim AN2141: Determining Clock Accuracy Requirements for UART Communications (vendor application note) |
| sources/embedded-interfaces/ti-slla272-rs485-design-guide.md | TI SLLA272D: The RS-485 Design Guide (vendor application note) |
| sources/embedded-interfaces/ti-sloa101-can-introduction.md | TI SLOA101B: Introduction to the Controller Area Network (vendor application note) |
| sources/embedded-interfaces/kvaser-can-fd-tutorial.md | Kvaser: CAN FD Protocol Tutorial (reputable secondary) |
| sources/embedded-interfaces/kvaser-can-error-handling.md | Kvaser: CAN Error Handling (reputable secondary) |
| sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md | Beyond Logic: USB in a NutShell, chapters 2, 3, 5, 6 (well-known secondary reference) |
| sources/embedded-interfaces/microchip-an1003-usb-enumeration.md | Microchip AN1003 enumeration sequence, archived copy on Microsoft Learn (secondary reproduction of a vendor note) |
| sources/embedded-interfaces/ti-slyy109-usb-type-c-primer.md | TI SLYY109: A primer on USB Type-C and USB Power Delivery (vendor white paper) |
| sources/embedded-interfaces/ti-snla187-lvds-owners-manual.md | TI SNLA187: LVDS Owners Manual (vendor reference; differential signalling and termination) |
| sources/embedded-interfaces/wikipedia-media-independent-interface-and-mdio.md | Wikipedia: Media-independent interface, with the companion MDIO page (secondary) |
| sources/embedded-interfaces/unh-iol-clause28-auto-negotiation.md | UNH InterOperability Laboratory: Clause 28 Auto-Negotiation (test-lab note) |
| sources/embedded-interfaces/wikipedia-autonegotiation.md | Wikipedia: Autonegotiation (secondary; gigabit priorities, duplex mismatch) |
| sources/embedded-interfaces/ti-snla079-phyter-design-guide.md | TI SNLA079D (AN-1469): PHYTER Design and Layout Guide (vendor; magnetics, isolation, Bob Smith, MDIO pull-ups) |
| sources/embedded-interfaces/wikipedia-power-over-ethernet.md | Wikipedia: Power over Ethernet (secondary) |

Nineteen sources rather than the suggested eight to fifteen: seven interfaces each needed at least one primary or vendor document, and Ethernet needed four. Pages that could not be fetched are listed under "What could not be sourced well".

## Concepts

| slug | name | kind | layer | is-a | part-of | requires | source confidence | criteria (must_not) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| serial-link-clocking-and-framing | Clocking, framing and addressing on serial links | principle | black_box | - | - | physical-layer, data-link-layer | solid | 5 (2) |
| differential-signalling | Differential signalling and common-mode rejection | principle | black_box | - | - | physical-layer | solid | 5 (2) |
| bus-arbitration-as-distributed-priority | Arbitration as distributed priority | principle | black_box | - | - | clocking-framing-and-addressing-on-serial-links | solid | 5 (2) |
| termination-as-impedance-matching | Termination as impedance matching | principle | black_box | - | - | physical-layer | solid | 5 (2) |
| spi-bus | SPI: the four-wire synchronous bus | interface | black_box | - | - | clocking-framing-and-addressing-on-serial-links | solid | 5 (2) |
| spi-clock-polarity-and-phase | SPI clock polarity and phase (CPOL and CPHA) | mechanism | black_box | - | spi-the-four-wire-synchronous-bus | spi-the-four-wire-synchronous-bus | solid | 5 (2) |
| spi-chip-select-scaling-and-daisy-chaining | SPI chip select, device count and daisy chaining | trade_off | black_box | - | spi-the-four-wire-synchronous-bus | spi-the-four-wire-synchronous-bus | solid | 5 (2) |
| i2c-bus | I2C: the open-drain two-wire bus | interface | black_box | - | - | clocking-framing-and-addressing-on-serial-links | solid | 5 (2) |
| i2c-clock-stretching-and-arbitration | I2C clock stretching and multi-controller arbitration | mechanism | black_box | - | i2c-the-open-drain-two-wire-bus | i2c-the-open-drain-two-wire-bus | solid | 5 (2) |
| i2c-bus-capacitance-speed-limit | I2C bus capacitance as the speed limit | trade_off | black_box | - | i2c-the-open-drain-two-wire-bus | i2c-the-open-drain-two-wire-bus | solid | 5 (2) |
| i2c-stuck-bus | I2C stuck bus | failure_mode | black_box | - | - | i2c-the-open-drain-two-wire-bus | solid | 5 (2) |
| i3c-over-i2c | I3C: what it changes over I2C and why | interface | black_box | - | - | i2c-the-open-drain-two-wire-bus, i2c-bus-capacitance-as-the-speed-limit | thin | 5 (2) |
| uart | UART: asynchronous framing on an agreed baud rate | interface | black_box | - | - | clocking-framing-and-addressing-on-serial-links | solid | 5 (2) |
| rs232-and-rs485 | RS-232 and RS-485: electrical layers under the UART | interface | black_box | - | - | uart-asynchronous-framing-on-an-agreed-baud-rate, differential-signalling-and-common-mode-rejection | solid | 5 (2) |
| can-bus | CAN: differential bus with dominant and recessive arbitration | protocol | black_box | - | - | clocking-framing-and-addressing-on-serial-links, differential-signalling-and-common-mode-rejection, arbitration-as-distributed-priority | solid | 5 (2) |
| can-error-confinement | CAN error detection and error confinement | mechanism | black_box | - | can-differential-bus-with-dominant-and-recessive-arbitration | can-differential-bus-with-dominant-and-recessive-arbitration | solid | 5 (2) |
| can-fd | CAN FD: switching the bit rate after arbitration | trade_off | black_box | - | - | can-differential-bus-with-dominant-and-recessive-arbitration | solid | 5 (2) |
| usb-host-device-and-enumeration | USB host and device roles, enumeration and descriptors | protocol | black_box | - | - | clocking-framing-and-addressing-on-serial-links | solid | 5 (2) |
| usb-signalling-and-speed-tiers | USB signalling and speed tiers | interface | black_box | - | - | differential-signalling-and-common-mode-rejection | solid | 5 (2) |
| usb-c-cc-pins-and-power-delivery | USB-C orientation, the CC pins and power delivery | mechanism | black_box | - | - | usb-host-and-device-roles-enumeration-and-descriptors | solid | 5 (2) |
| ethernet-mac-phy-split | Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO) | component | black_box | - | - | data-link-layer, physical-layer, mac-and-llc-sublayers | solid | 5 (2) |
| ethernet-auto-negotiation | Ethernet auto-negotiation | mechanism | black_box | - | - | ethernet-mac-and-phy-split-mii-rgmii-sgmii-and-mdio | solid | 5 (2) |
| ethernet-magnetics-and-isolation | Ethernet magnetics and galvanic isolation | component | black_box | - | - | ethernet-mac-and-phy-split-mii-rgmii-sgmii-and-mdio, differential-signalling-and-common-mode-rejection | solid | 5 (2) |
| power-over-ethernet | Power over Ethernet | mechanism | black_box | - | - | ethernet-magnetics-and-galvanic-isolation | thin | 5 (2) |

Coverage against the brief: the serial-interface framing (clocking, start/stop and framing, addressing, flow control, error detection) is one shared `principle` node, `serial-link-clocking-and-framing`, that every interface requires and that links to the OSI physical and data link layers and to the protocol data unit; the three cross-subject principles asked for (differential signalling, arbitration as distributed priority, termination as impedance matching) are separate `principle` nodes; SPI, I2C, I3C, UART, CAN, USB and Ethernet each have an interface or protocol node plus the mechanisms, trade-offs and failure modes the brief lists. Every criterion carries a slot, axes, a source path and a confidence flag; every concept has at most five points and at most two `must_not` entries (the wrong belief in quotes) and three sample prompts (scenario, what_if, why_not) drafted against the quality gate (one idea, no key term given away, not yes/no, within the black-box layer).

Numbers carried in the criteria, with their source: I2C speed grades, 400 pF and the 1000/300/120 ns rise times, 0.8473 RC, 3 mA and 20 mA sink, 1.7 kohm, nine clock pulses (UM10204); I3C 12.5 MHz, 45 ns, 50 ns, 48-bit ID (NXP TIP-1109); UART 16x, 152 counts, 3.3 and 2 percent (Maxim AN2141); RS-485 1.5 V, 200 mV, -7 to +12 V, 120 ohm, 32 UL, 1200 m, stub rule (TI SLLA272); CAN 2.5/3.5/1.5 V, 1 Mbit/s at 40 m, 30 nodes, 0.3 m stubs, 15-bit CRC (TI SLOA101), TEC +8 / REC +1, 127, 255 (Kvaser), CAN FD 64 bytes, 17/21-bit CRC, up to 8 Mbit/s (Kvaser); USB 1.5 kohm / 15 kohm, 90 ohm, 100 mA / 500 mA, 500 uA, 3 ms, 10 ms, clock tolerances (Beyond Logic), 5 and 10 Gbit/s (TI SLYY109); USB-C Rp/Rd/Ra, 1.5 A / 3 A, 20 V 5 A, 650 ms (TI SLYY109); MII/RMII/GMII/RGMII/SGMII pin counts and the 1.5 to 2 ns RGMII skew, MDC 2.5 MHz, 32 PHYs (Wikipedia); auto-negotiation 62.5 us, 125 us, 16 ms, three bursts (UNH-IOL); magnetics 1500 Vrms, 75 ohm, 1000 pF 2 kV, 49.9 ohm, -1/-16/-30 dB (TI SNLA079D); PoE 2.7 to 10.1 V, 19 to 26.5 kohm, 44 to 57 V, class table, 12.5 ohm, 350 to 960 mA (Wikipedia).

## Links

All in `inbox/links-embedded-interfaces.yaml` with `confirmed: false`. Sections: from the new concepts' frontmatter; from existing concepts to new ones (neighbour or same_principle only); analogy targets.

| from | to | type | justification |
| --- | --- | --- | --- |
| serial-link-clocking-and-framing | physical-layer | requires | the signalling rules (levels, edges, termination) that the framing rides on are the physical layer's |
| serial-link-clocking-and-framing | data-link-layer | requires | framing, addressing, acknowledgement and error check are the data link layer's functions made concrete |
| serial-link-clocking-and-framing | protocol-data-unit | neighbour | every frame here is a PDU whose control information (address, length, CRC) wraps the payload |
| serial-link-clocking-and-framing | sliding-window-flow-control | neighbour | clock stretching, NAK and RTS/CTS are the one-hop relatives of end-to-end flow control |
| serial-link-clocking-and-framing | mac-and-llc-sublayers | neighbour | bus arbitration on shared wires is what the MAC sublayer calls medium access |
| serial-link-clocking-and-framing | sliding-window-flow-control | same_principle | both are the receiver pacing the sender; the difference is scope (one link versus the whole path) (principle: sliding-window-flow-control) |
| differential-signalling | physical-layer | requires | it is a way of putting bits on a medium, the physical layer's job |
| differential-signalling | termination-as-impedance-matching | neighbour | the long pairs that need noise immunity are the same lines that need matching |
| differential-signalling | rs232-and-rs485 | neighbour | RS-485 is the textbook application, with the 200 mV threshold and -7 V to +12 V common-mode range |
| differential-signalling | can-bus | neighbour | CAN's robustness in vehicles is this principle on a 120 ohm twisted pair |
| differential-signalling | usb-signalling-and-speed-tiers | neighbour | USB's D+ and D- pair applies it with an embedded clock |
| bus-arbitration-as-distributed-priority | serial-link-clocking-and-framing | requires | the compared bits must be aligned to a shared start condition before arbitration can mean anything |
| bus-arbitration-as-distributed-priority | mac-and-llc-sublayers | neighbour | it is the medium-access function the MAC sublayer describes, done by the wire instead of a protocol |
| bus-arbitration-as-distributed-priority | i2c-clock-stretching-and-arbitration | neighbour | the I2C wired-AND instance |
| bus-arbitration-as-distributed-priority | can-bus | neighbour | the CAN dominant/recessive instance, where the identifier is the priority code |
| termination-as-impedance-matching | physical-layer | requires | it is a rule about how a medium carries an edge, the physical layer's domain |
| termination-as-impedance-matching | differential-signalling | neighbour | differential pairs are the lines most often terminated; the two are taught together |
| termination-as-impedance-matching | rs232-and-rs485 | neighbour | RS-485 supplies the 120 ohm at both ends rule and the stub-length formula |
| termination-as-impedance-matching | can-bus | neighbour | ISO 11898 requires 120 ohm at both ends and forbids termination on a node |
| termination-as-impedance-matching | ethernet-magnetics-and-isolation | neighbour | Ethernet terminates the 100 ohm pair at the PHY and the centre taps with the 75 ohm Bob Smith network |
| spi-bus | serial-link-clocking-and-framing | requires | SPI is the synchronous, select-line answer to the four questions in the framing concept |
| spi-bus | i2c-bus | neighbour | the two board-level buses are chosen against each other (pins versus speed) |
| spi-bus | uart | neighbour | the synchronous and asynchronous answers to clocking, side by side |
| spi-bus | spi-clock-polarity-and-phase | neighbour | the first configuration gotcha of the bus |
| spi-bus | spi-chip-select-scaling-and-daisy-chaining | neighbour | the pin-budget consequence of the bus's addressing choice |
| spi-clock-polarity-and-phase | spi-bus | requires | the modes are meaningless without the shift-register exchange they parameterise |
| spi-clock-polarity-and-phase | spi-bus | part_of | a configuration aspect of the bus, not a separate interface |
| spi-clock-polarity-and-phase | spi-chip-select-scaling-and-daisy-chaining | neighbour | CPHA = 0 uses the select edge as part of clocking, so chains and shared selects must respect it |
| spi-chip-select-scaling-and-daisy-chaining | spi-bus | requires | the trade-off exists because the bus addresses by select line |
| spi-chip-select-scaling-and-daisy-chaining | spi-bus | part_of | the multi-device topology of the bus |
| spi-chip-select-scaling-and-daisy-chaining | i2c-bus | neighbour | I2C answers the same addressing question with a 7-bit address on the wire instead of a pin |
| spi-chip-select-scaling-and-daisy-chaining | spi-clock-polarity-and-phase | neighbour | a mixed-mode bus forces the master to reconfigure between devices, which bears on topology choice |
| spi-chip-select-scaling-and-daisy-chaining | i3c-over-i2c | neighbour | I3C removes the per-device select and interrupt wires that make SPI scale badly |
| i2c-bus | serial-link-clocking-and-framing | requires | I2C is the synchronous, in-frame-address answer to the framing concept's questions |
| i2c-bus | spi-bus | neighbour | chosen against each other for board-level peripherals |
| i2c-bus | i3c-over-i2c | neighbour | its successor, which keeps the framing and changes the drive |
| i2c-bus | i2c-clock-stretching-and-arbitration | neighbour | the two mechanisms the open-drain wire enables |
| i2c-bus | i2c-bus-capacitance-speed-limit | neighbour | the price of the open-drain wire |
| i2c-bus | i2c-stuck-bus | neighbour | the failure the wired-AND makes possible |
| i2c-bus | layer-addressing | neighbour | the 7-bit target address is a link-local address in the OSI sense, unique only on this bus |
| i2c-clock-stretching-and-arbitration | i2c-bus | requires | both mechanisms are consequences of the open-drain SDA and SCL |
| i2c-clock-stretching-and-arbitration | i2c-bus | part_of | sections 3.1.7 to 3.1.9 of the bus specification |
| i2c-clock-stretching-and-arbitration | i2c-stuck-bus | neighbour | a target that stretches forever is one route into a stuck bus |
| i2c-clock-stretching-and-arbitration | bus-arbitration-as-distributed-priority | neighbour | the general principle this instance illustrates |
| i2c-clock-stretching-and-arbitration | sliding-window-flow-control | neighbour | clock stretching is hardware flow control; the transport concept is its end-to-end form |
| i2c-clock-stretching-and-arbitration | bus-arbitration-as-distributed-priority | same_principle | bit-by-bit comparison on an overridable wire; the first to send the losing level drops out undamaged (principle: bus-arbitration-as-distributed-priority) |
| i2c-clock-stretching-and-arbitration | sliding-window-flow-control | same_principle | the receiver paces the sender, by holding the clock low here and by the advertised window there (principle: sliding-window-flow-control) |
| i2c-bus-capacitance-speed-limit | i2c-bus | requires | the limit is the RC rise of the open-drain line the bus is built on |
| i2c-bus-capacitance-speed-limit | i2c-bus | part_of | section 7.1 and Table 10 of the bus specification |
| i2c-bus-capacitance-speed-limit | i3c-over-i2c | neighbour | I3C's push-pull drive after addressing is the direct attack on this limit |
| i2c-bus-capacitance-speed-limit | i2c-stuck-bus | neighbour | a too-weak pull-up is a common misdiagnosis of a stuck bus, and vice versa |
| i2c-stuck-bus | i2c-bus | requires | the failure exists because one device holding a wired-AND line low silences all others |
| i2c-stuck-bus | i2c-clock-stretching-and-arbitration | neighbour | a stuck SCL is often a stretch that never ended |
| i2c-stuck-bus | i2c-bus-capacitance-speed-limit | neighbour | the two faults are confused in the field; idle levels separate them |
| i2c-stuck-bus | i3c-over-i2c | neighbour | I3C forbids clock stretching and drives SCL push-pull precisely so this hang cannot occur |
| i3c-over-i2c | i2c-bus | requires | I3C inherits I2C's two wires, framing and the open-drain address phase |
| i3c-over-i2c | i2c-bus-capacitance-speed-limit | requires | the reason for push-pull drive cannot be understood without the RC limit it removes |
| i3c-over-i2c | i2c-stuck-bus | neighbour | the hang I3C designs away |
| i3c-over-i2c | i2c-clock-stretching-and-arbitration | neighbour | I3C keeps the arbitration and forbids the stretching |
| i3c-over-i2c | spi-chip-select-scaling-and-daisy-chaining | neighbour | the per-device wires I3C removes are the ones SPI cannot avoid |
| i3c-over-i2c | bus-arbitration-as-distributed-priority | same_principle | dynamic address assignment and in-band interrupts both arbitrate bit by bit on the open-drain line (principle: bus-arbitration-as-distributed-priority) |
| uart | serial-link-clocking-and-framing | requires | UART is the asynchronous answer to the clocking question |
| uart | spi-bus | neighbour | the opposite clocking choice on a board |
| uart | rs232-and-rs485 | neighbour | the electrical layers the UART's logic levels ride on |
| uart | i2c-bus | neighbour | contrast of point-to-point without addresses against a shared addressed bus |
| rs232-and-rs485 | uart | requires | both are physical layers for the UART frame; the frame comes first |
| rs232-and-rs485 | differential-signalling | requires | RS-485's reach and noise immunity are this principle with the standard's numbers |
| rs232-and-rs485 | termination-as-impedance-matching | neighbour | the 120 ohm at both ends rule, stub limit and failsafe bias all live here |
| rs232-and-rs485 | can-bus | neighbour | the same 120 ohm twisted pair; CAN adds dominant/recessive so the bus arbitrates itself |
| rs232-and-rs485 | ethernet-magnetics-and-isolation | neighbour | both face ground-potential differences on remote links; Ethernet answers with a transformer |
| rs232-and-rs485 | differential-signalling | same_principle | the receiver responds to the difference, so noise coupled equally into both wires cancels (principle: differential-signalling) |
| can-bus | serial-link-clocking-and-framing | requires | CAN's start-of-frame, identifier, CRC and acknowledge are the framing concept's questions answered |
| can-bus | differential-signalling | requires | the dominant/recessive levels are a differential pair on CANH and CANL |
| can-bus | bus-arbitration-as-distributed-priority | requires | the bus's defining feature is the principle; CAN cannot be explained without it |
| can-bus | rs232-and-rs485 | neighbour | nearest relative at the electrical layer |
| can-bus | termination-as-impedance-matching | neighbour | 120 ohm at both ends, never on a node |
| can-bus | can-error-confinement | neighbour | the robustness half of the protocol |
| can-bus | can-fd | neighbour | the extension that relaxes the speed limit where arbitration no longer needs it |
| can-bus | i2c-clock-stretching-and-arbitration | same_principle | dominant-overrides-recessive and wired-AND are the same trick in two technologies (principle: bus-arbitration-as-distributed-priority) |
| can-error-confinement | can-bus | requires | the checks and counters act on the frame and bit rules of the bus |
| can-error-confinement | can-bus | part_of | the error-handling clauses of the protocol |
| can-error-confinement | transport-checksum | neighbour | a hop-level check every receiver verifies, against a check only the end host verifies |
| can-error-confinement | end-to-end-vs-hop-by-hop | neighbour | CAN's acknowledge and error flag are the clearest hop-by-hop example in this subject |
| can-error-confinement | can-fd | neighbour | CAN FD revises the CRC because longer frames exposed a weakness |
| can-error-confinement | end-to-end-vs-hop-by-hop | same_principle | error detection and acknowledgement placed on every hop, with the reasons that choice costs and buys (principle: end-to-end-vs-hop-by-hop) |
| can-fd | can-bus | requires | FD keeps the physical layer and arbitration unchanged and changes only what follows |
| can-fd | can-error-confinement | neighbour | the CRC changes |
| can-fd | bus-arbitration-as-distributed-priority | neighbour | FD is the consequence of seeing exactly which part of the frame the propagation rule binds |
| usb-host-device-and-enumeration | serial-link-clocking-and-framing | requires | token, data and handshake packets with address, endpoint and CRC are the framing concept applied |
| usb-host-device-and-enumeration | usb-signalling-and-speed-tiers | neighbour | the electrical layer the protocol sits on; the pull-up scheme is what lets enumeration begin |
| usb-host-device-and-enumeration | usb-c-cc-pins-and-power-delivery | neighbour | the connector-level negotiation that happens before enumeration |
| usb-host-device-and-enumeration | layer-addressing | neighbour | address assignment at attach is a run-time form of per-layer addressing |
| usb-host-device-and-enumeration | service-protocol-interface | neighbour | the descriptor set is the device's published service contract |
| usb-host-device-and-enumeration | layering-and-abstraction | same_principle | class drivers over descriptors hide the device behind a declared interface (principle: layering-and-abstraction) |
| usb-host-device-and-enumeration | sliding-window-flow-control | same_principle | NAK is the receiver pacing the sender, one transaction at a time (principle: sliding-window-flow-control) |
| usb-signalling-and-speed-tiers | differential-signalling | requires | D+ and D- are a differential pair; the J/K/SE0 states are built on it |
| usb-signalling-and-speed-tiers | usb-host-device-and-enumeration | neighbour | the protocol that runs over it |
| usb-signalling-and-speed-tiers | usb-c-cc-pins-and-power-delivery | neighbour | the SuperSpeed pairs are why the reversible connector needs a multiplexer |
| usb-signalling-and-speed-tiers | termination-as-impedance-matching | neighbour | the 90 ohm differential line of USB 2.0 |
| usb-signalling-and-speed-tiers | uart | neighbour | embedded clock with bit stuffing against a pre-agreed baud rate; the two ways to live without a clock wire |
| usb-c-cc-pins-and-power-delivery | usb-host-device-and-enumeration | requires | the host/device and source/sink roles the CC pins negotiate are defined by the USB model |
| usb-c-cc-pins-and-power-delivery | usb-signalling-and-speed-tiers | neighbour | orientation steers the multiplexer for the SuperSpeed pairs |
| usb-c-cc-pins-and-power-delivery | power-over-ethernet | neighbour | both detect and classify a load before applying power |
| usb-c-cc-pins-and-power-delivery | ethernet-auto-negotiation | neighbour | a capability exchange that resolves to the best common operating point before data flows |
| ethernet-mac-phy-split | data-link-layer | requires | the MAC is the data link layer's medium-access half in silicon |
| ethernet-mac-phy-split | physical-layer | requires | the PHY is the physical layer in silicon |
| ethernet-mac-phy-split | mac-and-llc-sublayers | requires | the MAC chip implements the MAC sublayer; the split follows the IEEE 802 sublayering |
| ethernet-mac-phy-split | service-protocol-interface | neighbour | the MII is an interface between two layers in the exact OSI sense, cast in pins |
| ethernet-mac-phy-split | service-access-point | neighbour | the MDIO register set is the management access point into the PHY |
| ethernet-mac-phy-split | ethernet-auto-negotiation | neighbour | runs inside the PHY and is read out over MDIO |
| ethernet-mac-phy-split | ethernet-magnetics-and-isolation | neighbour | the PHY's analogue front end continues into the magnetics |
| ethernet-mac-phy-split | i2c-bus | neighbour | MDIO is a two-wire open-drain management bus with a pull-up, a cousin of I2C |
| ethernet-mac-phy-split | layering-and-abstraction | same_principle | any MAC with any PHY is the layering principle enforced by a pin-level interface (principle: layering-and-abstraction) |
| ethernet-auto-negotiation | ethernet-mac-phy-split | requires | it is a PHY function; the MAC only reads the result over MDIO |
| ethernet-auto-negotiation | tcp-three-way-handshake | neighbour | parameter agreement before data, one layer apart; the handshake negotiates options the way the PHYs negotiate modes |
| ethernet-auto-negotiation | usb-c-cc-pins-and-power-delivery | neighbour | the same capability-advertise-and-resolve shape at a connector |
| ethernet-auto-negotiation | ethernet-magnetics-and-isolation | neighbour | the link pulses travel through the same transformer as data |
| ethernet-magnetics-and-isolation | ethernet-mac-phy-split | requires | the magnetics are the PHY's cable-side front end; the PHY comes first |
| ethernet-magnetics-and-isolation | differential-signalling | requires | the transformer passes the differential signal and blocks common mode; the choke rejects common-mode current |
| ethernet-magnetics-and-isolation | termination-as-impedance-matching | neighbour | the 100 ohm pair termination and the 75 ohm centre-tap network |
| ethernet-magnetics-and-isolation | power-over-ethernet | neighbour | PoE is injected and extracted through the centre taps |
| ethernet-magnetics-and-isolation | rs232-and-rs485 | neighbour | the same ground-potential problem, answered with isolation here and with common-mode range there |
| ethernet-magnetics-and-isolation | differential-signalling | same_principle | the choke rejects common-mode current exactly as the receiver rejects common-mode voltage (principle: differential-signalling) |
| power-over-ethernet | ethernet-magnetics-and-isolation | requires | phantom feeding exists only because of the transformer centre taps and the differential receiver |
| power-over-ethernet | usb-c-cc-pins-and-power-delivery | neighbour | the other negotiated-power connector in the subject |
| power-over-ethernet | ethernet-auto-negotiation | neighbour | LLDP classification rides on a link auto-negotiation has already brought up |
| power-over-ethernet | usb-c-cc-pins-and-power-delivery | same_principle | detect a compliant load, classify its need, and only then apply power; no voltage on an unknown cable (principle: usb-c-cc-pins-and-power-delivery) |
| data-link-layer | serial-link-clocking-and-framing | neighbour | the serial interfaces are the concrete data links a hardware engineer meets; the framing concept indexes them |
| physical-layer | differential-signalling | neighbour | the physical-layer technique behind every long-reach interface in the embedded subject |
| physical-layer | ethernet-mac-phy-split | neighbour | the PHY chip is this layer made into a part number |
| mac-and-llc-sublayers | ethernet-mac-phy-split | neighbour | the MAC chip and the MII are the sublayer split realised in silicon |
| mac-and-llc-sublayers | bus-arbitration-as-distributed-priority | neighbour | medium access done by wire logic rather than by a MAC protocol such as CSMA/CD |
| sliding-window-flow-control | i2c-clock-stretching-and-arbitration | same_principle | the hardware, one-hop form of receiver-paced sending (principle: sliding-window-flow-control) |
| sliding-window-flow-control | serial-link-clocking-and-framing | same_principle | link-level flow control (stretching, NAK, handshake wires) is the same idea at one hop (principle: sliding-window-flow-control) |
| layering-and-abstraction | ethernet-mac-phy-split | same_principle | the MII is the principle enforced by a pin-level interface between two chips (principle: layering-and-abstraction) |
| layering-and-abstraction | usb-host-device-and-enumeration | same_principle | descriptors and class drivers hide device internals behind a declared interface (principle: layering-and-abstraction) |
| layer-addressing | i2c-bus | neighbour | a 7-bit bus address is the smallest link-local address the user will meet |
| layer-addressing | usb-host-device-and-enumeration | neighbour | an address assigned at attach by the host, unique only on that bus |
| protocol-data-unit | serial-link-clocking-and-framing | neighbour | I2C, CAN and USB frames are PDUs whose control information the user can point at on a scope |
| tcp-three-way-handshake | ethernet-auto-negotiation | neighbour | agreement of parameters before data, two layers apart |
| end-to-end-vs-hop-by-hop | can-error-confinement | same_principle | CAN's per-hop acknowledge and bus-wide error flag are the hop-by-hop choice with its reasons visible (principle: end-to-end-vs-hop-by-hop) |
| transport-checksum | can-error-confinement | neighbour | a check verified only at the ends against one verified by every receiver on the wire |
| service-protocol-interface | ethernet-mac-phy-split | neighbour | the MII is a concrete interface between layer entities |
| service-access-point | ethernet-mac-phy-split | neighbour | the MDIO register map is a management access point into the PHY |
| service-protocol-interface | usb-host-device-and-enumeration | neighbour | the descriptor set is a published service; the control pipe is the interface to it |
| serial-link-clocking-and-framing | dictating-a-telephone-number-to-someone-who-writes-it-down | analogy | both sides must agree pace, know where a number starts, and confirm it arrived (breaks where: a human listener re-synchronises on every spoken digit and asks to repeat; a receiver gets one chance per bit at a sampling instant it must work out for itself) |
| differential-signalling | weighing-a-parcel-on-a-ship-by-comparing-it-with-a-known-mass-on-the-same-deck | analogy | the ship's motion is identical for both pans, which is the common-mode idea (breaks where: a balance has no bandwidth limit, whereas a receiver only rejects common-mode noise within its common-mode range and frequency) |
| bus-arbitration-as-distributed-priority | a-meeting-where-everyone-starts-talking-and-whoever-is-saying-the-lowest-number-keeps-going | analogy | no chair, and the lowest number wins (breaks where: people notice they lost only after a word or two; a bus node notices within the same bit, and no part of the winner's message is damaged) |
| termination-as-impedance-matching | a-wave-running-down-a-rope-whose-far-end-is-tied-to-a-wall-versus-held-by-a-hand-that-moves-with-it | analogy | the matched hand absorbs the wave; the wall sends it back (breaks where: a rope reflects energy visibly; on a bus the reflection arrives as a false logic level at a sampling instant, and it only matters when the rope is long compared with the wave) |
| spi-bus | two-people-passing-beads-along-a-string-one-bead-per-tick-of-a-metronome | analogy | one bit per clock, nothing else (breaks where: the beads move both ways at once on SPI, and the metronome belongs to one side only) |
| spi-chip-select-scaling-and-daisy-chaining | a-bucket-brigade-versus-calling-each-person-by-name | analogy | chain versus individual select (breaks where: in a bucket brigade every bucket really reaches the end; in an SPI daisy chain the master must clock the whole chain's worth of bits to reach the last device, and every device must support pass-through) |
| i2c-bus | a-party-line-telephone-where-anyone-can-pull-the-line-down-but-only-a-spring-pulls-it-up | analogy | the wired-AND in one picture (breaks where: on a party line talkers interrupt each other; on I2C a controller addresses one target and the ninth clock asks it to confirm) |
| i2c-bus-capacitance-speed-limit | filling-a-bucket-through-a-narrow-tap-and-emptying-it-with-a-trapdoor | analogy | slow rise through the pull-up, fast fall through the transistor (breaks where: a bucket's fill time is linear in volume; an RC rise is exponential, which is why the spec defines rise time between 30 and 70 percent and the constant 0.8473 appears) |
| uart | two-drummers-who-agree-a-tempo-beforehand-and-restart-the-count-on-every-downbeat | analogy | pre-agreed rate, resynchronised per frame (breaks where: drummers hear each other continuously and correct; a UART receiver gets one edge per frame and must trust its own clock for the next nine or ten bits) |
| can-error-confinement | a-chorus-where-anyone-who-hears-a-wrong-note-shouts-stop-and-a-singer-who-keeps-causing-stops-is-asked-to-mime | analogy | bus-wide rejection and self-demotion of the faulty node (breaks where: a chorus has a conductor; on CAN every node keeps its own count and demotes itself, and the shout (the error flag) is itself a deliberate rule violation that everyone recognises) |
| usb-host-device-and-enumeration | a-hotel-reception-that-gives-each-arriving-guest-a-room-number-and-reads-their-booking-before-handing-over-a-key | analogy | address assignment and descriptor reading before configuration (breaks where: a guest can speak first; a USB device never can, it only answers the host's polls, and its booking (the descriptors) is read in a fixed order starting with the one line that says how long its answers may be) |
| ethernet-auto-negotiation | two-travellers-listing-the-languages-they-speak-and-settling-on-the-best-one-both-know | analogy | capability exchange and a shared priority order (breaks where: travellers can switch language mid-conversation; link partners must settle before any frame is sent, and a partner who says nothing is assumed to speak only the oldest dialect, half duplex) |

## Cross-topic links

44 links join this subject to `osi-model` or `internet-transport` (none of the other subjects being added in parallel had concept files with resolvable names at the time of writing; the three principle nodes are the intended attachment points for a high-speed-design subject).

- **To the OSI layers.** `serial-link-clocking-and-framing`, `differential-signalling`, `termination-as-impedance-matching` and `ethernet-mac-phy-split` require `physical-layer`; `serial-link-clocking-and-framing` and `ethernet-mac-phy-split` require `data-link-layer`; `ethernet-mac-phy-split` requires `mac-and-llc-sublayers` and is same_principle with `layering-and-abstraction`; `bus-arbitration-as-distributed-priority` is a neighbour of `mac-and-llc-sublayers` (medium access by wire logic). The reverse neighbour links from `physical-layer`, `data-link-layer` and `mac-and-llc-sublayers` give the OSI nodes concrete hardware examples.
- **To the protocol data unit and addressing.** `serial-link-clocking-and-framing` is a neighbour of `protocol-data-unit`; `i2c-bus` and `usb-host-device-and-enumeration` are neighbours of `layer-addressing` (link-local bus addresses, run-time address assignment).
- **To the transport concepts (flow control).** `serial-link-clocking-and-framing`, `i2c-clock-stretching-and-arbitration` and `usb-host-device-and-enumeration` are same_principle with `sliding-window-flow-control` (principle `sliding-window-flow-control`, following the precedent in `links.yaml` where that slug already serves as a principle): clock stretching, NAK and handshake wires are receiver-paced sending at one hop.
- **To end-to-end versus hop-by-hop and the transport checksum.** `can-error-confinement` is same_principle with `end-to-end-vs-hop-by-hop` and a neighbour of `transport-checksum` (every CAN receiver verifies and acknowledges on the wire; the transport checksum is verified only at the ends).
- **To service, protocol and interface.** `ethernet-mac-phy-split` is a neighbour of `service-protocol-interface` and `service-access-point` (the MII is a pin-level interface between layer entities, MDIO its management access point); `usb-host-device-and-enumeration` is a neighbour of `service-protocol-interface` and same_principle with `layering-and-abstraction` (descriptors and class drivers).
- **To the TCP handshake.** `ethernet-auto-negotiation` is a neighbour of `tcp-three-way-handshake` (parameter agreement before data, two layers apart).

Inside the subject, the cross-interface same_principle links are: `i2c-clock-stretching-and-arbitration`, `i3c-over-i2c` and `can-bus` to `bus-arbitration-as-distributed-priority`; `rs232-and-rs485` and `ethernet-magnetics-and-isolation` to `differential-signalling`; `power-over-ethernet` to `usb-c-cc-pins-and-power-delivery` (detect, classify, then power).

## What could not be sourced well

- **I3C** (`i3c-over-i2c`, confidence thin): the MIPI I3C specification is members-only; the only cached source is NXP's training deck (the TI SCPA066 overview was fetched but adds nothing). The deck gives 12.5 MHz, a 45 ns high period and the 50 ns spike-filter condition; the exact SDR data rate is quoted both as "up to 11 Mbps" and "typical 10.6 Mbps at 12 MHz" in the same deck, so the concept says "about 10 to 11".
- **Power over Ethernet** (`power-over-ethernet`, thin): the IEEE 802.3af/at/bt text and vendor PoE controller notes were not cached (the TI TPS2376-H datasheet page and an Electronic Design article were found but not fetched); the class table rests on Wikipedia alone.
- **MII, RGMII and SGMII** (`ethernet-mac-phy-split`, criteria c2 to c4 thin): the Wikipedia page is the only source for the pin counts and the 1.5 to 2 ns RGMII skew; the Renesas RGMII guide and the ST MDIO technical note timed out; sources disagree on RGMII's pin count (12 versus 14, depending on whether clocks and control are counted), which the concept states as a range.
- **Ethernet magnetics**: the TI PHYTER guide supplies the 1500 Vrms hi-pot figure, Bob Smith values and layout rules; the Abracon/TTI LAN-transformer paper returned 403 and the Wuerth design deck exceeded the fetch size limit; the IEEE 802.3 isolation clause itself was not read.
- **USB 3.x electrical layer** (`usb-signalling-and-speed-tiers`, c4 and m2 thin): the SuperSpeed tiers come from the TI Type-C primer's overview only; Beyond Logic covers USB 2.0.
- **USB enumeration**: the Microchip AN1003 original was not fetched; the cached text is an archived verbatim copy on Microsoft Learn.
- **SPI**: the Analog Devices SPI and UART articles timed out three times; the NXP S12 SPI block guide was 404. AN991 (the 68HC05 origin note) covers the signals, CPOL/CPHA and independent selects; daisy chaining and the "no formal standard, no maximum speed" statements rest on Wikipedia (marked thin).
- **UART point-to-point** (`uart` c4, thin): no cached source says in so many words that a bare UART joins exactly two devices; it is inferred from AN2141 and the RS-485 guide's one-driver-enabled rule.
- **RS-232** (`rs232-and-rs485` c2, thin): only the background section of Maxim AN2141 (inversion, level shifting, the 4 percent slew rule) was available; the EIA/TIA-232-F text was not fetched.
- **CAN bus-off recovery** (128 occurrences of 11 recessive bits in ISO 11898-1) is not in either cached CAN source and is therefore not in the criteria.

## Suggested merges and reclassifications

No duplicate of an existing concept was found; every new node was checked against the 42 confirmed concepts by name and by idea. Optional consolidations for the user to consider:

1. `differential-signalling` and `termination-as-impedance-matching` could be one node ("signal integrity basics") if the user prefers fewer principle nodes; they are kept apart because a high-speed-design subject would want to attach to each separately, and each is explainable in two to three minutes on its own.
2. `usb-signalling-and-speed-tiers` could be folded into `usb-host-device-and-enumeration` if three USB nodes are too many; the split keeps the electrical layer (pull-ups, J/K/SE0, tiers) out of the protocol node, mirroring the PHY/MAC split used for Ethernet.
3. `spi-clock-polarity-and-phase` could be folded into `spi-bus` as a mechanism criterion; it is kept separate because the mode question is the single most common SPI interview and field fault.
4. Reclassification suggestion for existing nodes (no file changed): `end-to-end-vs-hop-by-hop` and `data-link-layer` would benefit from CAN's per-hop acknowledge as a worked example; the proposed same_principle and neighbour links carry that without editing the files.
5. The analogy entries (section 3 of the links file) are free-text targets, not concept files. For the previous subject the user chose to keep analogies as text in the concept files and not as links; the same decision can be applied here in one go.

## Validation

`coach validate`: all records valid. `coach graph check`: no cycle in the confirmed `requires` graph; no dangling link from any embedded-interfaces file (the dangling entries the check reports belong to another subject's unconfirmed files). The proposed `requires` edges were checked by hand and by script against the confirmed ones: every new concept requires only existing confirmed concepts or earlier new concepts in the order serial-link framing, principles, interface node, then its mechanisms, trade-offs and failure modes; no existing concept requires a new one, so no cycle can form on approval.
