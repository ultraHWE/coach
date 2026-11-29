---
subject: rf-engineering
date: '2026-10-12'
trigger: add-subject
decisions:
- kind: concept
  what: transceiver-signal-chain
  decision: approved
  note: The transmit and receive chains (component, solid)
- kind: concept
  what: maximum-power-transfer
  decision: approved
  note: Maximum power transfer and the matched termination (principle, solid)
- kind: concept
  what: noise-adds-in-quadrature
  decision: approved
  note: Independent noise adds in quadrature (principle, solid)
- kind: concept
  what: bandwidth-efficiency-trade-off
  decision: approved
  note: The bandwidth-versus-efficiency trade-off (principle, solid)
- kind: concept
  what: antenna-as-transducer
  decision: approved
  note: 'The antenna as a transducer: radiation resistance, gain and polarisation (component, solid)'
- kind: concept
  what: dipole-and-monopole
  decision: approved
  note: The half-wave dipole and the quarter-wave monopole (component, solid)
- kind: concept
  what: pcb-and-chip-antennas
  decision: approved
  note: PCB and chip antennas and their ground-plane dependence (component, solid)
- kind: concept
  what: s-parameters-return-loss-and-vswr
  decision: approved
  note: S-parameters, return loss and VSWR (definition, solid)
- kind: concept
  what: smith-chart
  decision: approved
  note: The Smith chart (tool, solid)
- kind: concept
  what: matching-networks
  decision: approved
  note: 'Matching networks: L and pi sections and why they are narrow-band (mechanism, solid)'
- kind: concept
  what: mixers-and-frequency-conversion
  decision: approved
  note: Mixers and frequency conversion (mechanism, solid)
- kind: concept
  what: power-amplifier-linearity-and-efficiency
  decision: approved
  note: 'The power amplifier: linearity against efficiency (trade_off, solid)'
- kind: concept
  what: harmonics-and-spurious-emissions
  decision: approved
  note: Harmonics and spurious emissions (failure_mode, solid)
- kind: concept
  what: duplexers-and-rf-switches
  decision: approved
  note: Duplexers and RF switches (component, thin)
- kind: concept
  what: lna-noise-figure-cascade-and-sensitivity
  decision: approved
  note: The LNA, the noise-figure cascade and receiver sensitivity (mechanism, solid)
- kind: concept
  what: receiver-dynamic-range-ip3-and-agc
  decision: approved
  note: 'Receiver dynamic range: IP3, blocking and AGC (trade_off, solid)'
- kind: concept
  what: image-rejection-and-selectivity
  decision: approved
  note: Image rejection and selectivity (mechanism, solid)
- kind: concept
  what: link-budget
  decision: approved
  note: 'The link budget: path loss, EIRP and fade margin (mechanism, solid)'
- kind: concept
  what: vector-network-analyser
  decision: approved
  note: The vector network analyser (tool, solid)
- kind: concept
  what: spectrum-analyser-measurements
  decision: approved
  note: 'The spectrum analyser: occupied bandwidth, spurs and ACLR (tool, solid)'
- kind: concept
  what: evm-and-ber
  decision: approved
  note: EVM and BER as quality measures (definition, solid)
- kind: concept
  what: conducted-vs-radiated-testing
  decision: approved
  note: Conducted versus radiated testing and the anechoic chamber (trade_off, solid)
- kind: link
  what: rf1 transceiver-signal-chain requires physical-layer
  decision: approved
  note: cross-topic
- kind: link
  what: rf2 transceiver-signal-chain neighbour physical-layer
  decision: approved
  note: cross-topic
- kind: link
  what: rf3 transceiver-signal-chain neighbour mixers-and-frequency-conversion
  decision: approved
  note: within subject
- kind: link
  what: rf4 transceiver-signal-chain neighbour lna-noise-figure-cascade-and-sensitivity
  decision: approved
  note: within subject
- kind: link
  what: rf5 transceiver-signal-chain neighbour duplexers-and-rf-switches
  decision: approved
  note: within subject
- kind: link
  what: rf6 transceiver-signal-chain same_principle layering-and-abstraction
  decision: approved
  note: cross-topic
- kind: link
  what: rf7 maximum-power-transfer part_of transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf8 maximum-power-transfer neighbour s-parameters-return-loss-and-vswr
  decision: approved
  note: within subject
- kind: link
  what: rf9 maximum-power-transfer neighbour matching-networks
  decision: approved
  note: within subject
- kind: link
  what: rf10 noise-adds-in-quadrature part_of transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf11 noise-adds-in-quadrature neighbour lna-noise-figure-cascade-and-sensitivity
  decision: approved
  note: within subject
- kind: link
  what: rf12 noise-adds-in-quadrature neighbour evm-and-ber
  decision: approved
  note: within subject
- kind: link
  what: rf13 bandwidth-efficiency-trade-off part_of transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf14 bandwidth-efficiency-trade-off neighbour pcb-and-chip-antennas
  decision: approved
  note: within subject
- kind: link
  what: rf15 bandwidth-efficiency-trade-off neighbour matching-networks
  decision: approved
  note: within subject
- kind: link
  what: rf16 antenna-as-transducer requires maximum-power-transfer
  decision: approved
  note: within subject
- kind: link
  what: rf17 antenna-as-transducer requires bandwidth-efficiency-trade-off
  decision: approved
  note: within subject
- kind: link
  what: rf18 antenna-as-transducer part_of transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf19 antenna-as-transducer neighbour dipole-and-monopole
  decision: approved
  note: within subject
- kind: link
  what: rf20 antenna-as-transducer neighbour link-budget
  decision: approved
  note: within subject
- kind: link
  what: rf21 dipole-and-monopole requires antenna-as-transducer
  decision: approved
  note: within subject
- kind: link
  what: rf22 dipole-and-monopole is_a antenna-as-transducer
  decision: approved
  note: within subject
- kind: link
  what: rf23 dipole-and-monopole neighbour pcb-and-chip-antennas
  decision: approved
  note: within subject
- kind: link
  what: rf24 dipole-and-monopole neighbour matching-networks
  decision: approved
  note: within subject
- kind: link
  what: rf25 pcb-and-chip-antennas requires dipole-and-monopole
  decision: approved
  note: within subject
- kind: link
  what: rf26 pcb-and-chip-antennas requires bandwidth-efficiency-trade-off
  decision: approved
  note: within subject
- kind: link
  what: rf27 pcb-and-chip-antennas is_a antenna-as-transducer
  decision: approved
  note: within subject
- kind: link
  what: rf28 pcb-and-chip-antennas neighbour matching-networks
  decision: approved
  note: within subject
- kind: link
  what: rf29 pcb-and-chip-antennas neighbour vector-network-analyser
  decision: approved
  note: within subject
- kind: link
  what: rf30 pcb-and-chip-antennas neighbour conducted-vs-radiated-testing
  decision: approved
  note: within subject
- kind: link
  what: rf31 s-parameters-return-loss-and-vswr requires maximum-power-transfer
  decision: approved
  note: within subject
- kind: link
  what: rf32 s-parameters-return-loss-and-vswr part_of transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf33 s-parameters-return-loss-and-vswr neighbour smith-chart
  decision: approved
  note: within subject
- kind: link
  what: rf34 s-parameters-return-loss-and-vswr neighbour vector-network-analyser
  decision: approved
  note: within subject
- kind: link
  what: rf35 s-parameters-return-loss-and-vswr neighbour matching-networks
  decision: approved
  note: within subject
- kind: link
  what: rf36 s-parameters-return-loss-and-vswr same_principle layering-and-abstraction
  decision: approved
  note: cross-topic
- kind: link
  what: rf37 smith-chart requires s-parameters-return-loss-and-vswr
  decision: approved
  note: within subject
- kind: link
  what: rf38 smith-chart neighbour matching-networks
  decision: approved
  note: within subject
- kind: link
  what: rf39 smith-chart neighbour vector-network-analyser
  decision: approved
  note: within subject
- kind: link
  what: rf40 matching-networks requires s-parameters-return-loss-and-vswr
  decision: approved
  note: within subject
- kind: link
  what: rf41 matching-networks requires maximum-power-transfer
  decision: approved
  note: within subject
- kind: link
  what: rf42 matching-networks requires bandwidth-efficiency-trade-off
  decision: approved
  note: within subject
- kind: link
  what: rf43 matching-networks neighbour smith-chart
  decision: approved
  note: within subject
- kind: link
  what: rf44 matching-networks neighbour pcb-and-chip-antennas
  decision: approved
  note: within subject
- kind: link
  what: rf45 matching-networks neighbour vector-network-analyser
  decision: approved
  note: within subject
- kind: link
  what: rf46 mixers-and-frequency-conversion requires transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf47 mixers-and-frequency-conversion part_of transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf48 mixers-and-frequency-conversion causes image-rejection-and-selectivity
  decision: approved
  note: within subject
- kind: link
  what: rf49 mixers-and-frequency-conversion neighbour image-rejection-and-selectivity
  decision: approved
  note: within subject
- kind: link
  what: rf50 mixers-and-frequency-conversion neighbour harmonics-and-spurious-emissions
  decision: approved
  note: within subject
- kind: link
  what: rf51 mixers-and-frequency-conversion neighbour spectrum-analyser-measurements
  decision: approved
  note: within subject
- kind: link
  what: rf52 power-amplifier-linearity-and-efficiency requires transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf53 power-amplifier-linearity-and-efficiency part_of transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf54 power-amplifier-linearity-and-efficiency causes harmonics-and-spurious-emissions
  decision: approved
  note: within subject
- kind: link
  what: rf55 power-amplifier-linearity-and-efficiency neighbour evm-and-ber
  decision: approved
  note: within subject
- kind: link
  what: rf56 power-amplifier-linearity-and-efficiency neighbour receiver-dynamic-range-ip3-and-agc
  decision: approved
  note: within subject
- kind: link
  what: rf57 harmonics-and-spurious-emissions requires power-amplifier-linearity-and-efficiency
  decision: approved
  note: within subject
- kind: link
  what: rf58 harmonics-and-spurious-emissions requires mixers-and-frequency-conversion
  decision: approved
  note: within subject
- kind: link
  what: rf59 harmonics-and-spurious-emissions part_of transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf60 harmonics-and-spurious-emissions neighbour spectrum-analyser-measurements
  decision: approved
  note: within subject
- kind: link
  what: rf61 harmonics-and-spurious-emissions neighbour link-budget
  decision: approved
  note: within subject
- kind: link
  what: rf62 harmonics-and-spurious-emissions neighbour conducted-vs-radiated-testing
  decision: approved
  note: within subject
- kind: link
  what: rf63 duplexers-and-rf-switches requires transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf64 duplexers-and-rf-switches requires lna-noise-figure-cascade-and-sensitivity
  decision: approved
  note: within subject
- kind: link
  what: rf65 duplexers-and-rf-switches part_of transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf66 duplexers-and-rf-switches neighbour receiver-dynamic-range-ip3-and-agc
  decision: approved
  note: within subject
- kind: link
  what: rf67 duplexers-and-rf-switches neighbour harmonics-and-spurious-emissions
  decision: approved
  note: within subject
- kind: link
  what: rf68 duplexers-and-rf-switches same_principle multiplexing-across-layers
  decision: approved
  note: cross-topic
- kind: link
  what: rf69 lna-noise-figure-cascade-and-sensitivity requires noise-adds-in-quadrature
  decision: approved
  note: within subject
- kind: link
  what: rf70 lna-noise-figure-cascade-and-sensitivity requires transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf71 lna-noise-figure-cascade-and-sensitivity part_of transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf72 lna-noise-figure-cascade-and-sensitivity neighbour receiver-dynamic-range-ip3-and-agc
  decision: approved
  note: within subject
- kind: link
  what: rf73 lna-noise-figure-cascade-and-sensitivity neighbour duplexers-and-rf-switches
  decision: approved
  note: within subject
- kind: link
  what: rf74 lna-noise-figure-cascade-and-sensitivity neighbour link-budget
  decision: approved
  note: within subject
- kind: link
  what: rf75 receiver-dynamic-range-ip3-and-agc requires lna-noise-figure-cascade-and-sensitivity
  decision: approved
  note: within subject
- kind: link
  what: rf76 receiver-dynamic-range-ip3-and-agc requires power-amplifier-linearity-and-efficiency
  decision: approved
  note: within subject
- kind: link
  what: rf77 receiver-dynamic-range-ip3-and-agc part_of transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf78 receiver-dynamic-range-ip3-and-agc neighbour image-rejection-and-selectivity
  decision: approved
  note: within subject
- kind: link
  what: rf79 receiver-dynamic-range-ip3-and-agc neighbour duplexers-and-rf-switches
  decision: approved
  note: within subject
- kind: link
  what: rf80 receiver-dynamic-range-ip3-and-agc neighbour congestion-control-slow-start-aimd
  decision: approved
  note: cross-topic
- kind: link
  what: rf81 image-rejection-and-selectivity requires mixers-and-frequency-conversion
  decision: approved
  note: within subject
- kind: link
  what: rf82 image-rejection-and-selectivity part_of transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf83 image-rejection-and-selectivity neighbour receiver-dynamic-range-ip3-and-agc
  decision: approved
  note: within subject
- kind: link
  what: rf84 image-rejection-and-selectivity neighbour lna-noise-figure-cascade-and-sensitivity
  decision: approved
  note: within subject
- kind: link
  what: rf85 image-rejection-and-selectivity neighbour spectrum-analyser-measurements
  decision: approved
  note: within subject
- kind: link
  what: rf86 link-budget requires antenna-as-transducer
  decision: approved
  note: within subject
- kind: link
  what: rf87 link-budget requires lna-noise-figure-cascade-and-sensitivity
  decision: approved
  note: within subject
- kind: link
  what: rf88 link-budget part_of transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf89 link-budget neighbour harmonics-and-spurious-emissions
  decision: approved
  note: within subject
- kind: link
  what: rf90 link-budget neighbour conducted-vs-radiated-testing
  decision: approved
  note: within subject
- kind: link
  what: rf91 link-budget neighbour physical-layer
  decision: approved
  note: cross-topic
- kind: link
  what: rf92 vector-network-analyser requires s-parameters-return-loss-and-vswr
  decision: approved
  note: within subject
- kind: link
  what: rf93 vector-network-analyser neighbour smith-chart
  decision: approved
  note: within subject
- kind: link
  what: rf94 vector-network-analyser neighbour matching-networks
  decision: approved
  note: within subject
- kind: link
  what: rf95 vector-network-analyser neighbour spectrum-analyser-measurements
  decision: approved
  note: within subject
- kind: link
  what: rf96 vector-network-analyser neighbour pcb-and-chip-antennas
  decision: approved
  note: within subject
- kind: link
  what: rf97 spectrum-analyser-measurements requires mixers-and-frequency-conversion
  decision: approved
  note: within subject
- kind: link
  what: rf98 spectrum-analyser-measurements requires harmonics-and-spurious-emissions
  decision: approved
  note: within subject
- kind: link
  what: rf99 spectrum-analyser-measurements neighbour vector-network-analyser
  decision: approved
  note: within subject
- kind: link
  what: rf100 spectrum-analyser-measurements neighbour evm-and-ber
  decision: approved
  note: within subject
- kind: link
  what: rf101 spectrum-analyser-measurements neighbour image-rejection-and-selectivity
  decision: approved
  note: within subject
- kind: link
  what: rf102 evm-and-ber requires power-amplifier-linearity-and-efficiency
  decision: approved
  note: within subject
- kind: link
  what: rf103 evm-and-ber requires lna-noise-figure-cascade-and-sensitivity
  decision: approved
  note: within subject
- kind: link
  what: rf104 evm-and-ber part_of transceiver-signal-chain
  decision: approved
  note: within subject
- kind: link
  what: rf105 evm-and-ber neighbour spectrum-analyser-measurements
  decision: approved
  note: within subject
- kind: link
  what: rf106 evm-and-ber neighbour noise-adds-in-quadrature
  decision: approved
  note: within subject
- kind: link
  what: rf107 evm-and-ber neighbour physical-layer
  decision: approved
  note: cross-topic
- kind: link
  what: rf108 evm-and-ber neighbour data-link-layer
  decision: approved
  note: cross-topic
- kind: link
  what: rf109 evm-and-ber neighbour transport-checksum
  decision: approved
  note: cross-topic
- kind: link
  what: rf110 conducted-vs-radiated-testing requires antenna-as-transducer
  decision: approved
  note: within subject
- kind: link
  what: rf111 conducted-vs-radiated-testing requires link-budget
  decision: approved
  note: within subject
- kind: link
  what: rf112 conducted-vs-radiated-testing requires spectrum-analyser-measurements
  decision: approved
  note: within subject
- kind: link
  what: rf113 conducted-vs-radiated-testing neighbour pcb-and-chip-antennas
  decision: approved
  note: within subject
- kind: link
  what: rf114 conducted-vs-radiated-testing neighbour harmonics-and-spurious-emissions
  decision: approved
  note: within subject
- kind: link
  what: rf115 conducted-vs-radiated-testing neighbour vector-network-analyser
  decision: approved
  note: within subject
- kind: link
  what: rf116 conducted-vs-radiated-testing same_principle end-to-end-vs-hop-by-hop
  decision: approved
  note: cross-topic
- kind: link
  what: rf117 physical-layer neighbour transceiver-signal-chain
  decision: approved
  note: cross-topic
- kind: link
  what: rf118 physical-layer neighbour evm-and-ber
  decision: approved
  note: cross-topic
- kind: link
  what: rf119 physical-layer neighbour link-budget
  decision: approved
  note: cross-topic
- kind: link
  what: rf120 data-link-layer neighbour evm-and-ber
  decision: approved
  note: cross-topic
- kind: link
  what: rf121 transport-checksum neighbour evm-and-ber
  decision: approved
  note: cross-topic
- kind: link
  what: rf122 layering-and-abstraction same_principle s-parameters-return-loss-and-vswr
  decision: approved
  note: cross-topic
- kind: link
  what: rf123 end-to-end-vs-hop-by-hop same_principle conducted-vs-radiated-testing
  decision: approved
  note: cross-topic
- kind: link
  what: rf124 multiplexing-across-layers same_principle duplexers-and-rf-switches
  decision: approved
  note: cross-topic
- kind: link
  what: rf125 congestion-control-slow-start-aimd neighbour receiver-dynamic-range-ip3-and-agc
  decision: approved
  note: cross-topic
- kind: merge
  what: smith-chart into s-parameters-return-loss-and-vswr (optional)
  decision: rejected
  note: researcher recommends keeping separate kept as the researcher recommended; blanket approval 2026-10-12
- kind: merge
  what: dipole-and-monopole into antenna-as-transducer (optional)
  decision: rejected
  note: researcher recommends keeping separate kept as the researcher recommended; blanket approval 2026-10-12
- kind: criteria
  what: receiver-dynamic-range-ip3-and-agc c2 (cascaded IP3 formula, thin)
  decision: approved
  note: confirm against a vendor cascade note or Pozar before use in a question
- kind: criteria
  what: spectrum-analyser-measurements c2 (ACLR figures, thin)
  decision: approved
  note: confirm UE ACLR against TS 36.101 6.6.2.3
- kind: criteria
  what: image-rejection-and-selectivity c3 (direct conversion, thin)
  decision: approved
  note: add a source on zero-IF and low-IF receivers or drop the clause
- kind: orphan
  what: 'none: every new concept has at least one requires or part_of that resolves'
  decision: approved
  note: informational
added:
- antenna-as-transducer
- bandwidth-efficiency-trade-off
- conducted-vs-radiated-testing
- dipole-and-monopole
- duplexers-and-rf-switches
- evm-and-ber
- harmonics-and-spurious-emissions
- image-rejection-and-selectivity
- link-budget
- lna-noise-figure-cascade-and-sensitivity
- matching-networks
- maximum-power-transfer
- mixers-and-frequency-conversion
- noise-adds-in-quadrature
- pcb-and-chip-antennas
- power-amplifier-linearity-and-efficiency
- receiver-dynamic-range-ip3-and-agc
- s-parameters-return-loss-and-vswr
- smith-chart
- spectrum-analyser-measurements
- transceiver-signal-chain
- vector-network-analyser
merged: []
relinked:
- l446
- l447
- l448
- l449
- l450
- l451
- l452
- l453
- l454
- l455
- l456
- l457
- l458
- l459
- l460
- l461
- l462
- l463
- l464
- l465
- l466
- l467
- l468
- l469
- l470
- l471
- l472
- l473
- l474
- l475
- l476
- l477
- l478
- l479
- l480
- l481
- l482
- l483
- l484
- l485
- l486
- l487
- l488
- l489
- l490
- l491
- l492
- l493
- l494
- l495
- l496
- l497
- l498
- l499
- l500
- l501
- l502
- l503
- l504
- l505
- l506
- l507
- l508
- l509
- l510
- l511
- l512
- l513
- l514
- l515
- l516
- l517
- l518
- l519
- l520
- l521
- l522
- l523
- l524
- l525
- l526
- l527
- l528
- l529
- l530
- l531
- l532
- l533
- l534
- l535
- l536
- l537
- l538
- l539
- l540
- l541
- l542
- l543
- l544
- l545
- l546
- l547
- l548
- l549
- l550
- l551
- l552
- l553
- l554
- l555
- l556
- l557
- l558
- l559
- l560
- l561
- l562
- l563
- l564
- l565
- l566
- l567
- l568
- l569
- l570
moved: []
cross_topic_links:
- l446
- l447
- l451
- l481
- l513
- l525
- l536
- l552
- l553
- l554
- l561
- l562
- l563
- l564
- l565
- l566
- l567
- l568
- l569
- l570
---

# Graph review: rf-engineering (2026-10-12, trigger: add-subject)

Researcher's re-check of the whole graph after proposing the subject. 22 new concepts, 125 proposed links of which 20 join this subject to `osi-model` or `internet-transport`, 2 optional merges, 3 criteria notes. Every decision above is `deferred` until the user decides; the agent then flips the frontmatter entries and fills `added`, `merged`, `relinked`, `moved` and `cross_topic_links`. Full tables are in `inbox/proposal-rf-engineering.md`. At the time of the review the workspace held 102 concepts (80 confirmed); other subjects were being added in parallel and were not reviewed here.

## Duplicates and merges

### evm-and-ber + physical-layer (c3: the unreliable bit stream)

No merge recommended. The existing criterion says the physical layer's service may alter, lose or create bits; the new concept explains where the error rate comes from (EVM, noise, compression) and how it is measured. The two are linked as `neighbour` in both directions (rf107, rf118).

Decision: ______

### conducted-vs-radiated-testing + end-to-end-vs-hop-by-hop

No merge recommended. The OSI principle decides where a function belongs; the new trade-off decides how a product is tested. The shared logic (a per-block check cannot prove the whole) is recorded as `same_principle` in both directions (rf116, rf123).

Decision: ______

### smith-chart into s-parameters-return-loss-and-vswr (optional)

Keep separate (researcher's recommendation). The chart has its own misconceptions and its own prompts; merging would exceed five points. If the user prefers fewer nodes, the chart's c2 and c3 become two criteria of the S-parameter concept and `vector-network-analyser` loses one neighbour.

Decision: ______

### dipole-and-monopole into antenna-as-transducer (optional)

Keep separate (researcher's recommendation). The image-theory argument and the ground-plane dependence are the prerequisite of the PCB and chip antenna concept, and the transducer concept is already at five points.

Decision: ______

## Concepts proposed

- **transceiver-signal-chain** (The transmit and receive chains; component; solid): part of -; requires physical-layer. Decision: ______
- **maximum-power-transfer** (Maximum power transfer and the matched termination; principle; solid): part of transceiver-signal-chain; requires -. Decision: ______
- **noise-adds-in-quadrature** (Independent noise adds in quadrature; principle; solid): part of transceiver-signal-chain; requires -. Decision: ______
- **bandwidth-efficiency-trade-off** (The bandwidth-versus-efficiency trade-off; principle; solid): part of transceiver-signal-chain; requires -. Decision: ______
- **antenna-as-transducer** (The antenna as a transducer: radiation resistance, gain and polarisation; component; solid): part of transceiver-signal-chain; requires maximum-power-transfer, bandwidth-efficiency-trade-off. Decision: ______
- **dipole-and-monopole** (The half-wave dipole and the quarter-wave monopole; component; solid): part of -; requires antenna-as-transducer. Decision: ______
- **pcb-and-chip-antennas** (PCB and chip antennas and their ground-plane dependence; component; solid): part of -; requires dipole-and-monopole, bandwidth-efficiency-trade-off. Decision: ______
- **s-parameters-return-loss-and-vswr** (S-parameters, return loss and VSWR; definition; solid): part of transceiver-signal-chain; requires maximum-power-transfer. Decision: ______
- **smith-chart** (The Smith chart; tool; solid): part of -; requires s-parameters-return-loss-and-vswr. Decision: ______
- **matching-networks** (Matching networks: L and pi sections and why they are narrow-band; mechanism; solid): part of -; requires s-parameters-return-loss-and-vswr, maximum-power-transfer, bandwidth-efficiency-trade-off. Decision: ______
- **mixers-and-frequency-conversion** (Mixers and frequency conversion; mechanism; solid): part of transceiver-signal-chain; requires transceiver-signal-chain. Decision: ______
- **power-amplifier-linearity-and-efficiency** (The power amplifier: linearity against efficiency; trade_off; solid): part of transceiver-signal-chain; requires transceiver-signal-chain. Decision: ______
- **harmonics-and-spurious-emissions** (Harmonics and spurious emissions; failure_mode; solid): part of transceiver-signal-chain; requires power-amplifier-linearity-and-efficiency, mixers-and-frequency-conversion. Decision: ______
- **duplexers-and-rf-switches** (Duplexers and RF switches; component; thin): part of transceiver-signal-chain; requires transceiver-signal-chain, lna-noise-figure-cascade-and-sensitivity. Decision: ______
- **lna-noise-figure-cascade-and-sensitivity** (The LNA, the noise-figure cascade and receiver sensitivity; mechanism; solid): part of transceiver-signal-chain; requires noise-adds-in-quadrature, transceiver-signal-chain. Decision: ______
- **receiver-dynamic-range-ip3-and-agc** (Receiver dynamic range: IP3, blocking and AGC; trade_off; solid): part of transceiver-signal-chain; requires lna-noise-figure-cascade-and-sensitivity, power-amplifier-linearity-and-efficiency. Decision: ______
- **image-rejection-and-selectivity** (Image rejection and selectivity; mechanism; solid): part of transceiver-signal-chain; requires mixers-and-frequency-conversion. Decision: ______
- **link-budget** (The link budget: path loss, EIRP and fade margin; mechanism; solid): part of transceiver-signal-chain; requires antenna-as-transducer, lna-noise-figure-cascade-and-sensitivity. Decision: ______
- **vector-network-analyser** (The vector network analyser; tool; solid): part of -; requires s-parameters-return-loss-and-vswr. Decision: ______
- **spectrum-analyser-measurements** (The spectrum analyser: occupied bandwidth, spurs and ACLR; tool; solid): part of -; requires mixers-and-frequency-conversion, harmonics-and-spurious-emissions. Decision: ______
- **evm-and-ber** (EVM and BER as quality measures; definition; solid): part of transceiver-signal-chain; requires power-amplifier-linearity-and-efficiency, lna-noise-figure-cascade-and-sensitivity. Decision: ______
- **conducted-vs-radiated-testing** (Conducted versus radiated testing and the anechoic chamber; trade_off; solid): part of -; requires antenna-as-transducer, link-budget, spectrum-analyser-measurements. Decision: ______

## Links in both directions

The new files carry 116 frontmatter links (`rf1`-`rf116`). The other direction, from existing concepts to new ones, is proposed as `rf117`-`rf125` without touching the existing files; if approved, the agent adds the corresponding wikilinks to the existing frontmatter (`neighbour` or `same_principle`; never `requires`, which would risk a cycle). Decision on the 9 reverse links as a block or individually: ______

## Cross-topic links

20 links join the subjects. Principles named: `layering-and-abstraction`, `multiplexing-across-layers`, `end-to-end-vs-hop-by-hop`.

| id | from | to | type (principle) | justification | decision |
| --- | --- | --- | --- | --- | --- |
| rf1 | transceiver-signal-chain | physical-layer | requires | the chain is the radio implementation of the physical layer's promise: bits in, signals on the medium, bits out with an error rate; the layer concept is the frame the chain fits into | ______ |
| rf2 | transceiver-signal-chain | physical-layer | neighbour | the chain is what the physical layer's 'transceiver and medium' is in a radio; the two are easily conflated | ______ |
| rf6 | transceiver-signal-chain | layering-and-abstraction | same_principle (layering-and-abstraction) | a common 50 ohm interface lets each block be designed and measured alone, the same reason a layer is specified by its interface | ______ |
| rf36 | s-parameters-return-loss-and-vswr | layering-and-abstraction | same_principle (layering-and-abstraction) | a block described completely by its port behaviour can be cascaded and designed alone; this is abstraction by interface | ______ |
| rf68 | duplexers-and-rf-switches | multiplexing-across-layers | same_principle (multiplexing-across-layers) | one antenna carrying two flows told apart by frequency or time is one lower resource carrying several upper connections | ______ |
| rf80 | receiver-dynamic-range-ip3-and-agc | congestion-control-slow-start-aimd | neighbour | both are closed loops adapting a quantity to a measured condition with a rate-of-reaction trade-off (too fast follows the signal, too slow allows overload) | ______ |
| rf91 | link-budget | physical-layer | neighbour | the budget is where the physical layer's error rate comes from | ______ |
| rf107 | evm-and-ber | physical-layer | neighbour | BER is the error rate the physical layer hands upward | ______ |
| rf108 | evm-and-ber | data-link-layer | neighbour | the nonzero BER is the reason framing and checks exist in the layer above | ______ |
| rf109 | evm-and-ber | transport-checksum | neighbour | the residual errors after the physical layer are what the end-to-end check catches | ______ |
| rf116 | conducted-vs-radiated-testing | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | a check at each block's port cannot prove the assembled product; only a measurement of the whole can | ______ |
| rf117 | physical-layer | transceiver-signal-chain | neighbour | the radio transceiver chain is what this layer's transceiver and medium are in a radio | ______ |
| rf118 | physical-layer | evm-and-ber | neighbour | the bit error rate this layer reports upward is measured as BER and caused by EVM | ______ |
| rf119 | physical-layer | link-budget | neighbour | the link budget is where this layer's error rate and transmission-rate quality parameters come from on a radio link | ______ |
| rf120 | data-link-layer | evm-and-ber | neighbour | the nonzero BER of a radio link is the concrete reason this layer frames and checks | ______ |
| rf121 | transport-checksum | evm-and-ber | neighbour | residual bit errors after the physical layer's BER are part of what the end-to-end check must catch | ______ |
| rf122 | layering-and-abstraction | s-parameters-return-loss-and-vswr | same_principle (layering-and-abstraction) | describing a hardware block only by its port behaviour so blocks compose is this principle applied to RF hardware | ______ |
| rf123 | end-to-end-vs-hop-by-hop | conducted-vs-radiated-testing | same_principle (end-to-end-vs-hop-by-hop) | conducted tests check each block at its port (hop by hop); only the radiated test of the whole product proves compliance (end to end) | ______ |
| rf124 | multiplexing-across-layers | duplexers-and-rf-switches | same_principle (multiplexing-across-layers) | a duplexer or switch is one antenna carrying two flows separated by a key (frequency or time) | ______ |
| rf125 | congestion-control-slow-start-aimd | receiver-dynamic-range-ip3-and-agc | neighbour | AGC is another closed loop adapting to a measured level with an attack/decay trade-off | ______ |

## Classification tree

All new concepts attach under the root `transceiver-signal-chain` by `part_of`, or hang off it through `requires` (the matching group through `s-parameters-return-loss-and-vswr`, the instruments through the quantities they measure). No existing concept should move.

## Orphans

None among the new concepts: each has at least one `requires` or `part_of` that resolves to a file. No existing concept becomes an orphan.

## Criteria notes

- `receiver-dynamic-range-ip3-and-agc` c2: the cascaded-IP3 formula is from general knowledge (thin). Decision: ______
- `spectrum-analyser-measurements` c2: the normative UE ACLR (30 dB) is from memory; the fetched TR gives 33 dB (thin). Decision: ______
- `image-rejection-and-selectivity` c3: direct-conversion and low-IF receivers are unsourced (thin). Decision: ______

## Decisions (2026-10-12)

Applied under the user's blanket approval: every concept and every non-analogy link confirmed; merges and moves kept as the researcher recommended; analogy links kept as text in the concept files.
