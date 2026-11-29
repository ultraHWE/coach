---
subject: embedded-interfaces
date: '2026-10-12'
trigger: add-subject
decisions:
- kind: concept
  what: serial-link-clocking-and-framing
  decision: approved
  note: Clocking, framing and addressing on serial links (principle, solid)
- kind: concept
  what: differential-signalling
  decision: approved
  note: Differential signalling and common-mode rejection (principle, solid)
- kind: concept
  what: bus-arbitration-as-distributed-priority
  decision: approved
  note: Arbitration as distributed priority (principle, solid)
- kind: concept
  what: termination-as-impedance-matching
  decision: approved
  note: Termination as impedance matching (principle, solid)
- kind: concept
  what: spi-bus
  decision: approved
  note: 'SPI: the four-wire synchronous bus (interface, solid)'
- kind: concept
  what: spi-clock-polarity-and-phase
  decision: approved
  note: SPI clock polarity and phase (CPOL and CPHA) (mechanism, solid)
- kind: concept
  what: spi-chip-select-scaling-and-daisy-chaining
  decision: approved
  note: SPI chip select, device count and daisy chaining (trade_off, solid)
- kind: concept
  what: i2c-bus
  decision: approved
  note: 'I2C: the open-drain two-wire bus (interface, solid)'
- kind: concept
  what: i2c-clock-stretching-and-arbitration
  decision: approved
  note: I2C clock stretching and multi-controller arbitration (mechanism, solid)
- kind: concept
  what: i2c-bus-capacitance-speed-limit
  decision: approved
  note: I2C bus capacitance as the speed limit (trade_off, solid)
- kind: concept
  what: i2c-stuck-bus
  decision: approved
  note: I2C stuck bus (failure_mode, solid)
- kind: concept
  what: i3c-over-i2c
  decision: approved
  note: 'I3C: what it changes over I2C and why (interface, thin)'
- kind: concept
  what: uart
  decision: approved
  note: 'UART: asynchronous framing on an agreed baud rate (interface, solid)'
- kind: concept
  what: rs232-and-rs485
  decision: approved
  note: 'RS-232 and RS-485: electrical layers under the UART (interface, solid)'
- kind: concept
  what: can-bus
  decision: approved
  note: 'CAN: differential bus with dominant and recessive arbitration (protocol, solid)'
- kind: concept
  what: can-error-confinement
  decision: approved
  note: CAN error detection and error confinement (mechanism, solid)
- kind: concept
  what: can-fd
  decision: approved
  note: 'CAN FD: switching the bit rate after arbitration (trade_off, solid)'
- kind: concept
  what: usb-host-device-and-enumeration
  decision: approved
  note: USB host and device roles, enumeration and descriptors (protocol, solid)
- kind: concept
  what: usb-signalling-and-speed-tiers
  decision: approved
  note: USB signalling and speed tiers (interface, solid)
- kind: concept
  what: usb-c-cc-pins-and-power-delivery
  decision: approved
  note: USB-C orientation, the CC pins and power delivery (mechanism, solid)
- kind: concept
  what: ethernet-mac-phy-split
  decision: approved
  note: Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO) (component, solid)
- kind: concept
  what: ethernet-auto-negotiation
  decision: approved
  note: Ethernet auto-negotiation (mechanism, solid)
- kind: concept
  what: ethernet-magnetics-and-isolation
  decision: approved
  note: Ethernet magnetics and galvanic isolation (component, solid)
- kind: concept
  what: power-over-ethernet
  decision: approved
  note: Power over Ethernet (mechanism, thin)
- kind: link
  what: 6 links from serial-link-clocking-and-framing
  decision: approved
  note: '2 requires, 3 neighbour, 1 same_principle; targets: physical-layer, data-link-layer, protocol-data-unit, sliding-window-flow-control,
    mac-and-llc-sublayers, sliding-window-flow-control'
- kind: link
  what: 5 links from differential-signalling
  decision: approved
  note: '1 requires, 4 neighbour; targets: physical-layer, termination-as-impedance-matching, rs232-and-rs485, can-bus, usb-signalling-and-speed-tiers'
- kind: link
  what: 4 links from bus-arbitration-as-distributed-priority
  decision: approved
  note: '1 requires, 3 neighbour; targets: serial-link-clocking-and-framing, mac-and-llc-sublayers, i2c-clock-stretching-and-arbitration,
    can-bus'
- kind: link
  what: 5 links from termination-as-impedance-matching
  decision: approved
  note: '1 requires, 4 neighbour; targets: physical-layer, differential-signalling, rs232-and-rs485, can-bus, ethernet-magnetics-and-isolation'
- kind: link
  what: 5 links from spi-bus
  decision: approved
  note: '1 requires, 4 neighbour; targets: serial-link-clocking-and-framing, i2c-bus, uart, spi-clock-polarity-and-phase,
    spi-chip-select-scaling-and-daisy-chaining'
- kind: link
  what: 3 links from spi-clock-polarity-and-phase
  decision: approved
  note: '1 requires, 1 part_of, 1 neighbour; targets: spi-bus, spi-bus, spi-chip-select-scaling-and-daisy-chaining'
- kind: link
  what: 5 links from spi-chip-select-scaling-and-daisy-chaining
  decision: approved
  note: '1 requires, 1 part_of, 3 neighbour; targets: spi-bus, spi-bus, i2c-bus, spi-clock-polarity-and-phase, i3c-over-i2c'
- kind: link
  what: 7 links from i2c-bus
  decision: approved
  note: '1 requires, 6 neighbour; targets: serial-link-clocking-and-framing, spi-bus, i3c-over-i2c, i2c-clock-stretching-and-arbitration,
    i2c-bus-capacitance-speed-limit, i2c-stuck-bus, layer-addressing'
- kind: link
  what: 7 links from i2c-clock-stretching-and-arbitration
  decision: approved
  note: '1 requires, 1 part_of, 3 neighbour, 2 same_principle; targets: i2c-bus, i2c-bus, i2c-stuck-bus, bus-arbitration-as-distributed-priority,
    sliding-window-flow-control, bus-arbitration-as-distributed-priority, sliding-window-flow-control'
- kind: link
  what: 4 links from i2c-bus-capacitance-speed-limit
  decision: approved
  note: '1 requires, 1 part_of, 2 neighbour; targets: i2c-bus, i2c-bus, i3c-over-i2c, i2c-stuck-bus'
- kind: link
  what: 4 links from i2c-stuck-bus
  decision: approved
  note: '1 requires, 3 neighbour; targets: i2c-bus, i2c-clock-stretching-and-arbitration, i2c-bus-capacitance-speed-limit,
    i3c-over-i2c'
- kind: link
  what: 6 links from i3c-over-i2c
  decision: approved
  note: '2 requires, 3 neighbour, 1 same_principle; targets: i2c-bus, i2c-bus-capacitance-speed-limit, i2c-stuck-bus, i2c-clock-stretching-and-arbitration,
    spi-chip-select-scaling-and-daisy-chaining, bus-arbitration-as-distributed-priority'
- kind: link
  what: 4 links from uart
  decision: approved
  note: '1 requires, 3 neighbour; targets: serial-link-clocking-and-framing, spi-bus, rs232-and-rs485, i2c-bus'
- kind: link
  what: 6 links from rs232-and-rs485
  decision: approved
  note: '2 requires, 3 neighbour, 1 same_principle; targets: uart, differential-signalling, termination-as-impedance-matching,
    can-bus, ethernet-magnetics-and-isolation, differential-signalling'
- kind: link
  what: 8 links from can-bus
  decision: approved
  note: '3 requires, 4 neighbour, 1 same_principle; targets: serial-link-clocking-and-framing, differential-signalling, bus-arbitration-as-distributed-priority,
    rs232-and-rs485, termination-as-impedance-matching, can-error-confinement, can-fd, i2c-clock-stretching-and-arbitration'
- kind: link
  what: 6 links from can-error-confinement
  decision: approved
  note: '1 requires, 1 part_of, 3 neighbour, 1 same_principle; targets: can-bus, can-bus, transport-checksum, end-to-end-vs-hop-by-hop,
    can-fd, end-to-end-vs-hop-by-hop'
- kind: link
  what: 3 links from can-fd
  decision: approved
  note: '1 requires, 2 neighbour; targets: can-bus, can-error-confinement, bus-arbitration-as-distributed-priority'
- kind: link
  what: 7 links from usb-host-device-and-enumeration
  decision: approved
  note: '1 requires, 4 neighbour, 2 same_principle; targets: serial-link-clocking-and-framing, usb-signalling-and-speed-tiers,
    usb-c-cc-pins-and-power-delivery, layer-addressing, service-protocol-interface, layering-and-abstraction, sliding-window-flow-control'
- kind: link
  what: 5 links from usb-signalling-and-speed-tiers
  decision: approved
  note: '1 requires, 4 neighbour; targets: differential-signalling, usb-host-device-and-enumeration, usb-c-cc-pins-and-power-delivery,
    termination-as-impedance-matching, uart'
- kind: link
  what: 4 links from usb-c-cc-pins-and-power-delivery
  decision: approved
  note: '1 requires, 3 neighbour; targets: usb-host-device-and-enumeration, usb-signalling-and-speed-tiers, power-over-ethernet,
    ethernet-auto-negotiation'
- kind: link
  what: 9 links from ethernet-mac-phy-split
  decision: approved
  note: '3 requires, 5 neighbour, 1 same_principle; targets: data-link-layer, physical-layer, mac-and-llc-sublayers, service-protocol-interface,
    service-access-point, ethernet-auto-negotiation, ethernet-magnetics-and-isolation, i2c-bus, layering-and-abstraction'
- kind: link
  what: 4 links from ethernet-auto-negotiation
  decision: approved
  note: '1 requires, 3 neighbour; targets: ethernet-mac-phy-split, tcp-three-way-handshake, usb-c-cc-pins-and-power-delivery,
    ethernet-magnetics-and-isolation'
- kind: link
  what: 6 links from ethernet-magnetics-and-isolation
  decision: approved
  note: '2 requires, 3 neighbour, 1 same_principle; targets: ethernet-mac-phy-split, differential-signalling, termination-as-impedance-matching,
    power-over-ethernet, rs232-and-rs485, differential-signalling'
- kind: link
  what: 4 links from power-over-ethernet
  decision: approved
  note: '1 requires, 2 neighbour, 1 same_principle; targets: ethernet-magnetics-and-isolation, usb-c-cc-pins-and-power-delivery,
    ethernet-auto-negotiation, usb-c-cc-pins-and-power-delivery'
- kind: link
  what: 18 links from existing concepts to new ones (neighbour or same_principle only)
  decision: approved
  note: data-link-layer neighbour serial-link-clocking-and-framing; physical-layer neighbour differential-signalling; physical-layer
    neighbour ethernet-mac-phy-split; mac-and-llc-sublayers neighbour ethernet-mac-phy-split; mac-and-llc-sublayers neighbour
    bus-arbitration-as-distributed-priority; sliding-window-flow-control same_principle i2c-clock-stretching-and-arbitration;
    sliding-window-flow-control same_principle serial-link-clocking-and-framing; layering-and-abstraction same_principle ethernet-mac-phy-split;
    layering-and-abstraction same_principle usb-host-device-and-enumeration; layer-addressing neighbour i2c-bus; layer-addressing
    neighbour usb-host-device-and-enumeration; protocol-data-unit neighbour serial-link-clocking-and-framing; tcp-three-way-handshake
    neighbour ethernet-auto-negotiation; end-to-end-vs-hop-by-hop same_principle can-error-confinement; transport-checksum
    neighbour can-error-confinement; service-protocol-interface neighbour ethernet-mac-phy-split; service-access-point neighbour
    ethernet-mac-phy-split; service-protocol-interface neighbour usb-host-device-and-enumeration
- kind: link
  what: 12 analogy links to free-text targets
  decision: rejected
  note: analogies stay as text in the concept file
- kind: merge
  what: 'optional: differential-signalling + termination-as-impedance-matching'
  decision: rejected
  note: kept separate so a high-speed-design subject can attach to each; merge only if fewer principle nodes are wanted kept
    as the researcher recommended; blanket approval 2026-10-12
- kind: merge
  what: 'optional: usb-signalling-and-speed-tiers into usb-host-device-and-enumeration'
  decision: rejected
  note: kept separate to mirror the Ethernet PHY/MAC split kept as the researcher recommended; blanket approval 2026-10-12
- kind: merge
  what: 'optional: spi-clock-polarity-and-phase into spi-bus'
  decision: rejected
  note: kept separate because the mode question is the commonest SPI fault and interview item kept as the researcher recommended;
    blanket approval 2026-10-12
- kind: criteria
  what: thin-confidence criteria in i3c-over-i2c, power-over-ethernet, ethernet-mac-phy-split, usb-signalling-and-speed-tiers,
    uart c4, rs232-and-rs485 c2
  decision: approved
  note: see the proposal section "What could not be sourced well"; the user may want the MIPI, IEEE 802.3bt and 802.3 clause
    22/35 texts fetched before confirming
- kind: orphan
  what: none
  decision: approved
  note: every new concept has at least one requires or part_of that resolves to a file, and at least two neighbours
- kind: move
  what: none proposed
  decision: rejected
  note: no existing concept needs to move; CAN per-hop acknowledgement is attached to end-to-end-vs-hop-by-hop by link, not
    by editing the file kept as the researcher recommended; blanket approval 2026-10-12
added:
- bus-arbitration-as-distributed-priority
- can-bus
- can-error-confinement
- can-fd
- differential-signalling
- ethernet-auto-negotiation
- ethernet-mac-phy-split
- ethernet-magnetics-and-isolation
- i2c-bus-capacitance-speed-limit
- i2c-bus
- i2c-clock-stretching-and-arbitration
- i2c-stuck-bus
- i3c-over-i2c
- power-over-ethernet
- rs232-and-rs485
- serial-link-clocking-and-framing
- spi-bus
- spi-chip-select-scaling-and-daisy-chaining
- spi-clock-polarity-and-phase
- termination-as-impedance-matching
- uart
- usb-c-cc-pins-and-power-delivery
- usb-host-device-and-enumeration
- usb-signalling-and-speed-tiers
merged: []
relinked:
- l301
- l302
- l303
- l304
- l305
- l306
- l307
- l308
- l309
- l310
- l311
- l312
- l313
- l314
- l315
- l316
- l317
- l318
- l319
- l320
- l321
- l322
- l323
- l324
- l325
- l326
- l327
- l328
- l329
- l330
- l331
- l332
- l333
- l334
- l335
- l336
- l337
- l338
- l339
- l340
- l341
- l342
- l343
- l344
- l345
- l346
- l347
- l348
- l349
- l350
- l351
- l352
- l353
- l354
- l355
- l356
- l357
- l358
- l359
- l360
- l361
- l362
- l363
- l364
- l365
- l366
- l367
- l368
- l369
- l370
- l371
- l372
- l373
- l374
- l375
- l376
- l377
- l378
- l379
- l380
- l381
- l382
- l383
- l384
- l385
- l386
- l387
- l388
- l389
- l390
- l391
- l392
- l393
- l394
- l395
- l396
- l397
- l398
- l399
- l400
- l401
- l402
- l403
- l404
- l405
- l406
- l407
- l408
- l409
- l410
- l411
- l412
- l413
- l414
- l415
- l416
- l417
- l418
- l419
- l420
- l421
- l422
- l423
- l424
- l425
- l426
- l427
- l428
- l429
- l430
- l431
- l432
- l433
- l434
- l435
- l436
- l437
- l438
- l439
- l440
- l441
- l442
- l443
- l444
- l445
moved: []
cross_topic_links:
- l301
- l302
- l303
- l304
- l305
- l306
- l307
- l313
- l316
- l340
- l345
- l347
- l382
- l383
- l385
- l392
- l393
- l394
- l395
- l405
- l406
- l407
- l408
- l409
- l413
- l415
- l428
- l429
- l430
- l431
- l432
- l433
- l434
- l435
- l436
- l437
- l438
- l439
- l440
- l441
- l442
- l443
- l444
- l445
---

# Graph review: embedded-interfaces (add-subject), 2026-10-12

Researcher review after proposing the subject. 24 concepts, 157 links (44 cross-topic), 19 sources; full tables in `inbox/proposal-embedded-interfaces.md`. Every decision below is `deferred` until the user decides; the agent flips them and fills `added`, `merged`, `relinked`, `moved` and `cross_topic_links` afterwards.

## 1. Duplicates to merge

None found against the 42 confirmed concepts. The new `serial-link-clocking-and-framing` overlaps the *mechanism* criterion of the existing `data-link-layer` (framing and error detection as a pair) but is a different node: the OSI concept is about why the layer exists in the model, this one is the index of how seven real interfaces answer the four questions, and it requires the OSI node rather than duplicating it. Three optional consolidations inside the new subject are listed in the proposal (differential signalling with termination; USB signalling into USB enumeration; SPI modes into SPI); each is kept separate for a stated reason. User decision: ____

## 2. Links in both directions

Every new concept links to its prerequisites and neighbours in its frontmatter (139 links). Eighteen links are proposed in the other direction, from existing concepts to new ones, so that the OSI and transport nodes gain hardware examples: `data-link-layer`, `physical-layer` (x2), `mac-and-llc-sublayers` (x2), `layer-addressing` (x2), `protocol-data-unit`, `tcp-three-way-handshake`, `transport-checksum`, `service-protocol-interface` (x2), `service-access-point` as neighbours; `sliding-window-flow-control` (x2), `layering-and-abstraction` (x2), `end-to-end-vs-hop-by-hop` as same_principle. None is a `requires`, so no existing concept would be gated on an unconfirmed node. User decision: ____

## 3. Cross-topic same_principle links

- `serial-link-clocking-and-framing`, `i2c-clock-stretching-and-arbitration`, `usb-host-device-and-enumeration` <-> `sliding-window-flow-control` (principle `sliding-window-flow-control`): receiver-paced sending at one hop versus end to end.
- `can-error-confinement` <-> `end-to-end-vs-hop-by-hop` (principle `end-to-end-vs-hop-by-hop`): per-hop acknowledge and error flag.
- `ethernet-mac-phy-split`, `usb-host-device-and-enumeration` <-> `layering-and-abstraction` (principle `layering-and-abstraction`): the MII as a pin-level layer interface; descriptors and class drivers.
- Within the subject: `bus-arbitration-as-distributed-priority` (I2C, I3C, CAN), `differential-signalling` (RS-485, Ethernet magnetics), `usb-c-cc-pins-and-power-delivery` (PoE).

The three principle nodes are also the intended attachment points for a high-speed-design subject if one is added. User decision: ____

## 4. Concepts that should move in the classification tree

None. `part_of` is used only inside the subject (SPI modes and select scaling under `spi-bus`; stretching/arbitration and the capacitance limit under `i2c-bus`; error confinement under `can-bus`). The new principles have no parent on purpose; if the user wants a parent node ("Embedded interfaces" as a subject root, as `osi-reference-model` is for its subject), one can be added later. User decision: ____

## 5. Orphans

None among the new concepts once any of their links are confirmed; each has one or more `requires` that resolve and at least two neighbours. The existing orphan check is unaffected. User decision: ____

## 6. Criteria with thin or conflicting sources

`i3c-over-i2c` and `power-over-ethernet` are thin overall; `ethernet-mac-phy-split` c2 to c4, `usb-signalling-and-speed-tiers` c4 and m2, `uart` c4, `rs232-and-rs485` c2, `spi-bus` c4, `spi-chip-select-scaling-and-daisy-chaining` c3 and c4, `i2c-stuck-bus` c4 are thin points inside solid concepts. No concept is marked `conflicting`; the one disagreement found (RGMII pin count 12 versus 14 between sources) is stated as a range in the concept body. The user may want the MIPI I3C, IEEE 802.3bt and 802.3 clause 22/35 texts fetched before confirming those nodes. User decision: ____

## 7. Analogy targets

Twelve analogies are in the concept files with their breaking points and, as the brief asked, as entries in the links inbox with slugified free-text targets. For the previous subject the user rejected such entries and kept analogies as text; the same choice can be applied here in one decision. User decision: ____

## Decisions (2026-10-12)

Applied under the user's blanket approval: every concept and every non-analogy link confirmed; merges and moves kept as the researcher recommended; analogy links kept as text in the concept files.
