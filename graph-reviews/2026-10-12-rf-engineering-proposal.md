---
subject: rf-engineering
date: 2026-10-12
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: approved, note: "per-item decisions in 2026-10-12-rf-engineering.md"}
---

---
subject: rf-engineering
date: 2026-10-12
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: deferred, note: "see graph-reviews/2026-10-12-rf-engineering.md for the per-item decisions"}
---

# Proposal: rf-engineering (RF engineering: antennas and the transmit and receive chains)

Researcher proposal, 2026-10-12. 22 concepts, 125 proposed links (20 cross-topic with `osi-model` and `internet-transport`), 15 cached sources under `sources/rf-engineering/`. Everything is `confirmed: false`; nothing is used for gating or scheduling until the user approves. No existing file under `concepts/` was modified; links from existing concepts to new ones live only in `inbox/links-rf-engineering.yaml`.

## Sources

| file | title | kind |
| --- | --- | --- |
| sources/rf-engineering/ti-swra161b-antenna-selection-guide.md | TI AN058 (SWRA161B): Antenna Selection Guide | primary (vendor) |
| sources/rf-engineering/ti-swra117d-2p4ghz-pcb-antenna.md | TI AN043 (SWRA117D): Small Size 2.4 GHz PCB Antenna | primary (vendor) |
| sources/rf-engineering/ti-slva043b-noise-analysis.md | TI SLVA043B: Noise Analysis in Operational Amplifier Circuits | primary (vendor) |
| sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md | Keysight/HP AN 1287-1: Understanding the Fundamental Principles of Vector Network Analysis | primary (vendor; 1997 edition from the HP Memory Project archive) |
| sources/rf-engineering/keysight-an150-spectrum-analysis-basics.md | Agilent/Keysight AN 150: Spectrum Analysis Basics | primary (vendor; 2004-06 edition from a university mirror) |
| sources/rf-engineering/rs-1ma304-antenna-measurement.md | Rohde & Schwarz 1MA304: ATS1000, far field versus near field | primary (vendor) |
| sources/rf-engineering/litepoint-evm.md | LitePoint: EVM, why it matters and how it is measured (IEEE 802.11 limits) | secondary (test vendor quoting IEEE 802.11) |
| sources/rf-engineering/fcc-part-15-247-209.md | 47 CFR 15.247 and 15.209 (via Cornell LII) | primary (regulation) |
| sources/rf-engineering/3gpp-tr36942-aclr.md | 3GPP TR 36.942 clause 8.1 (via iTecSpec mirror) | primary text, secondary host |
| sources/rf-engineering/marki-noise-figure-sensitivity.md | Marki Microwave: Noise figure and receiver sensitivity guide | secondary (vendor article) |
| sources/rf-engineering/microwaves101-noise-figure.md | Microwaves101: Noise figure | secondary |
| sources/rf-engineering/wikipedia-antenna-fundamentals.md | Wikipedia bundle: dipole, radiation resistance, Chu-Harrington, near/far field, ERP | secondary |
| sources/rf-engineering/wikipedia-matching-and-smith-chart.md | Wikipedia bundle: Smith chart, maximum power transfer, impedance matching | secondary |
| sources/rf-engineering/wikipedia-receiver-fundamentals.md | Wikipedia bundle: Friis noise, Johnson noise, IP3, SFDR, superheterodyne, mixer, AGC | secondary |
| sources/rf-engineering/wikipedia-transmitter-and-link.md | Wikipedia bundle: FSPL, link budget, PA classes, gain compression, EVM, duplexer, anechoic chamber | secondary |

Could not be fetched (see the last section): ITU-R P.525 (rejected the request), ADI tutorials MT-080 and MT-049 and the Analog Dialogue RF signal-chain articles (analog.com timed out repeatedly), Keysight AN 57-1 on noise figure (only a landing excerpt), Qorvo's input-linearity article (rate-limited), ETSI EN 300 328, TS 36.101, IEEE Std 149 and the CTIA OTA test plan (not attempted after the above).

## Concepts

| slug | name | kind | layer | is-a | part-of | requires | source confidence | criteria (must_not) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| transceiver-signal-chain | The transmit and receive chains | component | black_box | - | - | physical-layer | solid | 4 (2) |
| maximum-power-transfer | Maximum power transfer and the matched termination | principle | black_box | - | transceiver-signal-chain | - | solid | 4 (2) |
| noise-adds-in-quadrature | Independent noise adds in quadrature | principle | black_box | - | transceiver-signal-chain | - | solid | 4 (2) |
| bandwidth-efficiency-trade-off | The bandwidth-versus-efficiency trade-off | principle | black_box | - | transceiver-signal-chain | - | solid | 4 (2) |
| antenna-as-transducer | The antenna as a transducer: radiation resistance, gain and polarisation | component | black_box | - | transceiver-signal-chain | maximum-power-transfer, bandwidth-efficiency-trade-off | solid | 4 (2) |
| dipole-and-monopole | The half-wave dipole and the quarter-wave monopole | component | black_box | antenna-as-transducer | - | antenna-as-transducer | solid | 4 (2) |
| pcb-and-chip-antennas | PCB and chip antennas and their ground-plane dependence | component | black_box | antenna-as-transducer | - | dipole-and-monopole, bandwidth-efficiency-trade-off | solid | 4 (2) |
| s-parameters-return-loss-and-vswr | S-parameters, return loss and VSWR | definition | black_box | - | transceiver-signal-chain | maximum-power-transfer | solid | 4 (2) |
| smith-chart | The Smith chart | tool | black_box | - | - | s-parameters-return-loss-and-vswr | solid | 4 (2) |
| matching-networks | Matching networks: L and pi sections and why they are narrow-band | mechanism | black_box | - | - | s-parameters-return-loss-and-vswr, maximum-power-transfer, bandwidth-efficiency-trade-off | solid | 4 (2) |
| mixers-and-frequency-conversion | Mixers and frequency conversion | mechanism | black_box | - | transceiver-signal-chain | transceiver-signal-chain | solid | 4 (2) |
| power-amplifier-linearity-and-efficiency | The power amplifier: linearity against efficiency | trade_off | black_box | - | transceiver-signal-chain | transceiver-signal-chain | solid | 4 (2) |
| harmonics-and-spurious-emissions | Harmonics and spurious emissions | failure_mode | black_box | - | transceiver-signal-chain | power-amplifier-linearity-and-efficiency, mixers-and-frequency-conversion | solid | 4 (2) |
| duplexers-and-rf-switches | Duplexers and RF switches | component | black_box | - | transceiver-signal-chain | transceiver-signal-chain, lna-noise-figure-cascade-and-sensitivity | thin | 4 (2) |
| lna-noise-figure-cascade-and-sensitivity | The LNA, the noise-figure cascade and receiver sensitivity | mechanism | black_box | - | transceiver-signal-chain | noise-adds-in-quadrature, transceiver-signal-chain | solid | 4 (2) |
| receiver-dynamic-range-ip3-and-agc | Receiver dynamic range: IP3, blocking and AGC | trade_off | black_box | - | transceiver-signal-chain | lna-noise-figure-cascade-and-sensitivity, power-amplifier-linearity-and-efficiency | solid | 4 (2) |
| image-rejection-and-selectivity | Image rejection and selectivity | mechanism | black_box | - | transceiver-signal-chain | mixers-and-frequency-conversion | solid | 4 (2) |
| link-budget | The link budget: path loss, EIRP and fade margin | mechanism | black_box | - | transceiver-signal-chain | antenna-as-transducer, lna-noise-figure-cascade-and-sensitivity | solid | 4 (2) |
| vector-network-analyser | The vector network analyser | tool | black_box | - | - | s-parameters-return-loss-and-vswr | solid | 4 (2) |
| spectrum-analyser-measurements | The spectrum analyser: occupied bandwidth, spurs and ACLR | tool | black_box | - | - | mixers-and-frequency-conversion, harmonics-and-spurious-emissions | solid | 4 (2) |
| evm-and-ber | EVM and BER as quality measures | definition | black_box | - | transceiver-signal-chain | power-amplifier-linearity-and-efficiency, lna-noise-figure-cascade-and-sensitivity | solid | 4 (2) |
| conducted-vs-radiated-testing | Conducted versus radiated testing and the anechoic chamber | trade_off | black_box | - | - | antenna-as-transducer, link-budget, spectrum-analyser-measurements | solid | 4 (2) |

All 22 are `layer: black_box`, `state: unseen`, `subjects: [rf-engineering]`. Criteria sit in the four slots (problem, mechanism, limits, connection), four or five points each plus two `must_not` entries phrased as the wrong belief in quotes; each concept has three sample prompts (scenario, what_if, why_not) checked against the quality gate (one idea, answer definable, no key term given away, not yes/no, within the black-box layer). Individual criteria that rest on general knowledge rather than a fetched source are marked `source_confidence: thin` inside the file and listed in the last section.

### How the subject hangs together

- **Root and principles.** `transceiver-signal-chain` is the subject's root (the only concept with a cross-topic `requires`, to `physical-layer`). The three shared principles (`maximum-power-transfer`, `noise-adds-in-quadrature`, `bandwidth-efficiency-trade-off`) are `part_of` the root with no `requires`, following the convention of the OSI subject, and are required by the concepts that instantiate them.
- **Antenna group.** `antenna-as-transducer` (part of the root; requires the two antenna-relevant principles) -> `dipole-and-monopole` -> `pcb-and-chip-antennas`; the trade-off principle is required by both small-antenna concepts.
- **Matching group.** `s-parameters-return-loss-and-vswr` requires the power-transfer principle; `smith-chart` and `vector-network-analyser` require S-parameters; `matching-networks` requires S-parameters, the principle and the trade-off.
- **Transmit chain.** `mixers-and-frequency-conversion` and `power-amplifier-linearity-and-efficiency` require the root; `harmonics-and-spurious-emissions` (failure mode) requires both; `duplexers-and-rf-switches` requires the root and the LNA concept.
- **Receive chain.** `lna-noise-figure-cascade-and-sensitivity` requires the quadrature principle and the root; `receiver-dynamic-range-ip3-and-agc` requires the LNA and the PA (shared P1dB/IP3 vocabulary); `image-rejection-and-selectivity` requires the mixer.
- **Link and test.** `link-budget` requires the antenna and the LNA; `spectrum-analyser-measurements` requires the mixer and the harmonics concept; `evm-and-ber` requires the PA and the LNA; `conducted-vs-radiated-testing` requires the antenna, the budget and the analyser.
- The `requires` graph including every confirmed edge in `links.yaml` and every proposed edge is acyclic (checked by script, see the end of this document).

## Links

125 proposed links in `inbox/links-rf-engineering.yaml` (`rf1`-`rf125`). `rf1`-`rf116` mirror the frontmatter of the new files; `rf117`-`rf125` are the reverse direction from existing concepts (neighbour or same_principle only, never requires). The 22 analogies in the concept files have free-text targets (not concept slugs) and so cannot be expressed in the links file; they are listed after the table.

| id | from | to | type (principle) | justification |
| --- | --- | --- | --- | --- |
| rf1 | transceiver-signal-chain | physical-layer | requires | the chain is the radio implementation of the physical layer's promise: bits in, signals on the medium, bits out with an error rate; the layer concept is the frame the chain fits into |
| rf2 | transceiver-signal-chain | physical-layer | neighbour | the chain is what the physical layer's 'transceiver and medium' is in a radio; the two are easily conflated |
| rf3 | transceiver-signal-chain | mixers-and-frequency-conversion | neighbour | the frequency-translating block of the chain |
| rf4 | transceiver-signal-chain | lna-noise-figure-cascade-and-sensitivity | neighbour | the first active block of the receive side; its placement is the chain's defining order rule |
| rf5 | transceiver-signal-chain | duplexers-and-rf-switches | neighbour | the block where the two chains meet at the antenna |
| rf6 | transceiver-signal-chain | layering-and-abstraction | same_principle (layering-and-abstraction) | a common 50 ohm interface lets each block be designed and measured alone, the same reason a layer is specified by its interface |
| rf7 | maximum-power-transfer | transceiver-signal-chain | part_of | a principle of the subject, attached to its root as the OSI principles are attached to the reference model |
| rf8 | maximum-power-transfer | s-parameters-return-loss-and-vswr | neighbour | S11, return loss and VSWR are the measurable faces of the match condition |
| rf9 | maximum-power-transfer | matching-networks | neighbour | the network is the device that realises the conjugate match |
| rf10 | noise-adds-in-quadrature | transceiver-signal-chain | part_of | a principle of the subject, attached to its root |
| rf11 | noise-adds-in-quadrature | lna-noise-figure-cascade-and-sensitivity | neighbour | the Friis cascade is this rule applied stage by stage |
| rf12 | noise-adds-in-quadrature | evm-and-ber | neighbour | the error vector is the root-sum-square of independent impairments |
| rf13 | bandwidth-efficiency-trade-off | transceiver-signal-chain | part_of | a principle of the subject, attached to its root |
| rf14 | bandwidth-efficiency-trade-off | pcb-and-chip-antennas | neighbour | the electrically small antenna is the trade-off's most visible instance |
| rf15 | bandwidth-efficiency-trade-off | matching-networks | neighbour | the L-section's Q fixed by the impedance ratio is the trade-off in a matching network |
| rf16 | antenna-as-transducer | maximum-power-transfer | requires | why the feedpoint impedance matters at all is the match condition; efficiency is a power-division argument |
| rf17 | antenna-as-transducer | bandwidth-efficiency-trade-off | requires | the size-versus-bandwidth-versus-efficiency behaviour of small antennas is this principle |
| rf18 | antenna-as-transducer | transceiver-signal-chain | part_of | the antenna is the last block of the transmit chain and the first of the receive chain |
| rf19 | antenna-as-transducer | dipole-and-monopole | neighbour | the concrete shapes that realise the abstract transducer |
| rf20 | antenna-as-transducer | link-budget | neighbour | antenna gain and aperture are the antenna's terms in the budget |
| rf21 | dipole-and-monopole | antenna-as-transducer | requires | radiation resistance, gain and pattern must be understood before the 73 ohm and 36 ohm figures mean anything |
| rf22 | dipole-and-monopole | antenna-as-transducer | is_a | the dipole and monopole are the canonical instances of the antenna |
| rf23 | dipole-and-monopole | pcb-and-chip-antennas | neighbour | every compact antenna is a folded or shortened monopole |
| rf24 | dipole-and-monopole | matching-networks | neighbour | the feedpoint impedance of the element is what the network transforms |
| rf25 | pcb-and-chip-antennas | dipole-and-monopole | requires | they are derived monopoles whose ground plane is the other half of the radiator |
| rf26 | pcb-and-chip-antennas | bandwidth-efficiency-trade-off | requires | their narrowness and loss follow from the Chu limit on electrically small antennas |
| rf27 | pcb-and-chip-antennas | antenna-as-transducer | is_a | PCB and chip antennas are antennas |
| rf28 | pcb-and-chip-antennas | matching-networks | neighbour | the in-situ pi network at the feed is how their detuning is corrected |
| rf29 | pcb-and-chip-antennas | vector-network-analyser | neighbour | the instrument that shows their resonance shift with ground plane and enclosure |
| rf30 | pcb-and-chip-antennas | conducted-vs-radiated-testing | neighbour | their real figure of merit, efficiency and TRP, only comes from a radiated test |
| rf31 | s-parameters-return-loss-and-vswr | maximum-power-transfer | requires | S11 is the measurable face of the match condition; the reflection coefficient formula comes from it |
| rf32 | s-parameters-return-loss-and-vswr | transceiver-signal-chain | part_of | the common vocabulary by which every block of the chain is specified |
| rf33 | s-parameters-return-loss-and-vswr | smith-chart | neighbour | the chart is the display of S11 |
| rf34 | s-parameters-return-loss-and-vswr | vector-network-analyser | neighbour | the instrument that measures them |
| rf35 | s-parameters-return-loss-and-vswr | matching-networks | neighbour | the match is judged by S11 and VSWR |
| rf36 | s-parameters-return-loss-and-vswr | layering-and-abstraction | same_principle (layering-and-abstraction) | a block described completely by its port behaviour can be cascaded and designed alone; this is abstraction by interface |
| rf37 | smith-chart | s-parameters-return-loss-and-vswr | requires | the chart is the reflection-coefficient plane; S11 must be understood first |
| rf38 | smith-chart | matching-networks | neighbour | the working surface on which matching networks are designed as moves to the centre |
| rf39 | smith-chart | vector-network-analyser | neighbour | the analyser's standard display format for S11 |
| rf40 | matching-networks | s-parameters-return-loss-and-vswr | requires | the success criterion of a match is its S11, return loss and VSWR |
| rf41 | matching-networks | maximum-power-transfer | requires | the goal of the network is the conjugate match |
| rf42 | matching-networks | bandwidth-efficiency-trade-off | requires | the L-section's fixed Q and the single-frequency nature of a reactive match are this trade-off |
| rf43 | matching-networks | smith-chart | neighbour | the chart is where the network is designed |
| rf44 | matching-networks | pcb-and-chip-antennas | neighbour | the antenna that most needs an in-situ network |
| rf45 | matching-networks | vector-network-analyser | neighbour | the instrument used to tune the network in place |
| rf46 | mixers-and-frequency-conversion | transceiver-signal-chain | requires | why translation is needed is explained by the chain's division of labour |
| rf47 | mixers-and-frequency-conversion | transceiver-signal-chain | part_of | the frequency-translating block of both chains |
| rf48 | mixers-and-frequency-conversion | image-rejection-and-selectivity | causes | the mixer folds the image onto the IF; image rejection exists because of it |
| rf49 | mixers-and-frequency-conversion | image-rejection-and-selectivity | neighbour | the problem the mixer creates and its cure sit side by side |
| rf50 | mixers-and-frequency-conversion | harmonics-and-spurious-emissions | neighbour | mixer products and LO leakage are one source of spurs |
| rf51 | mixers-and-frequency-conversion | spectrum-analyser-measurements | neighbour | the analyser's front end is a swept mixer with the same image and feedthrough responses |
| rf52 | power-amplifier-linearity-and-efficiency | transceiver-signal-chain | requires | its position last, after the filters, is a chain-level decision |
| rf53 | power-amplifier-linearity-and-efficiency | transceiver-signal-chain | part_of | the last active block of the transmit chain |
| rf54 | power-amplifier-linearity-and-efficiency | harmonics-and-spurious-emissions | causes | PA compression and intermodulation are the main source of harmonics and regrowth |
| rf55 | power-amplifier-linearity-and-efficiency | evm-and-ber | neighbour | PA compression is a leading EVM impairment |
| rf56 | power-amplifier-linearity-and-efficiency | receiver-dynamic-range-ip3-and-agc | neighbour | P1dB and IP3 describe both the PA and the receiver's ceiling |
| rf57 | harmonics-and-spurious-emissions | power-amplifier-linearity-and-efficiency | requires | the PA's nonlinearity is the main cause |
| rf58 | harmonics-and-spurious-emissions | mixers-and-frequency-conversion | requires | mixer products and LO leakage are the other cause |
| rf59 | harmonics-and-spurious-emissions | transceiver-signal-chain | part_of | a failure mode of the transmit chain |
| rf60 | harmonics-and-spurious-emissions | spectrum-analyser-measurements | neighbour | the instrument that measures spurs and ACLR |
| rf61 | harmonics-and-spurious-emissions | link-budget | neighbour | the same regulation caps EIRP and emissions |
| rf62 | harmonics-and-spurious-emissions | conducted-vs-radiated-testing | neighbour | board-radiated harmonics are a reason radiated tests exist |
| rf63 | duplexers-and-rf-switches | transceiver-signal-chain | requires | the need to share one antenna between two chains is a chain-level fact |
| rf64 | duplexers-and-rf-switches | lna-noise-figure-cascade-and-sensitivity | requires | the duplexer's loss is the first term of the noise cascade; its isolation protects the LNA |
| rf65 | duplexers-and-rf-switches | transceiver-signal-chain | part_of | the block where transmit and receive share the antenna |
| rf66 | duplexers-and-rf-switches | receiver-dynamic-range-ip3-and-agc | neighbour | isolation decides how much transmit power reaches the receiver's nonlinear stages |
| rf67 | duplexers-and-rf-switches | harmonics-and-spurious-emissions | neighbour | a switch's own distortion adds spurs; a duplexer filters them |
| rf68 | duplexers-and-rf-switches | multiplexing-across-layers | same_principle (multiplexing-across-layers) | one antenna carrying two flows told apart by frequency or time is one lower resource carrying several upper connections |
| rf69 | lna-noise-figure-cascade-and-sensitivity | noise-adds-in-quadrature | requires | the Friis cascade is the quadrature rule applied stage by stage |
| rf70 | lna-noise-figure-cascade-and-sensitivity | transceiver-signal-chain | requires | the LNA's placement is defined relative to the rest of the chain |
| rf71 | lna-noise-figure-cascade-and-sensitivity | transceiver-signal-chain | part_of | the first active block of the receive chain |
| rf72 | lna-noise-figure-cascade-and-sensitivity | receiver-dynamic-range-ip3-and-agc | neighbour | the floor and the ceiling of the same gain decision |
| rf73 | lna-noise-figure-cascade-and-sensitivity | duplexers-and-rf-switches | neighbour | the loss ahead of the LNA that adds dB for dB |
| rf74 | lna-noise-figure-cascade-and-sensitivity | link-budget | neighbour | sensitivity is the receive-end anchor of the budget |
| rf75 | receiver-dynamic-range-ip3-and-agc | lna-noise-figure-cascade-and-sensitivity | requires | the noise floor is one end of the range; the gain decision is shared |
| rf76 | receiver-dynamic-range-ip3-and-agc | power-amplifier-linearity-and-efficiency | requires | P1dB and IP3 are defined there and reused for the receiver's ceiling |
| rf77 | receiver-dynamic-range-ip3-and-agc | transceiver-signal-chain | part_of | the receive chain's large-signal behaviour |
| rf78 | receiver-dynamic-range-ip3-and-agc | image-rejection-and-selectivity | neighbour | filters decide how much blocker reaches the nonlinear stages |
| rf79 | receiver-dynamic-range-ip3-and-agc | duplexers-and-rf-switches | neighbour | isolation decides how much of the transmitter reaches them |
| rf80 | receiver-dynamic-range-ip3-and-agc | congestion-control-slow-start-aimd | neighbour | both are closed loops adapting a quantity to a measured condition with a rate-of-reaction trade-off (too fast follows the signal, too slow allows overload) |
| rf81 | image-rejection-and-selectivity | mixers-and-frequency-conversion | requires | the image exists because the mixer folds two frequencies onto one IF |
| rf82 | image-rejection-and-selectivity | transceiver-signal-chain | part_of | the receive chain's filtering arrangement |
| rf83 | image-rejection-and-selectivity | receiver-dynamic-range-ip3-and-agc | neighbour | the preselect filter limits the blockers that reach the nonlinear stages |
| rf84 | image-rejection-and-selectivity | lna-noise-figure-cascade-and-sensitivity | neighbour | the preselect filter's loss is a front-end noise term |
| rf85 | image-rejection-and-selectivity | spectrum-analyser-measurements | neighbour | the analyser solves the same image problem by placing its IF above the tuning range |
| rf86 | link-budget | antenna-as-transducer | requires | antenna gain and aperture are the budget's antenna terms |
| rf87 | link-budget | lna-noise-figure-cascade-and-sensitivity | requires | sensitivity is the figure the received power is compared against |
| rf88 | link-budget | transceiver-signal-chain | part_of | the end-to-end accounting of the two chains and the path |
| rf89 | link-budget | harmonics-and-spurious-emissions | neighbour | the same regulation caps EIRP and out-of-band emissions |
| rf90 | link-budget | conducted-vs-radiated-testing | neighbour | EIRP and TRP are what the radiated test measures |
| rf91 | link-budget | physical-layer | neighbour | the budget is where the physical layer's error rate comes from |
| rf92 | vector-network-analyser | s-parameters-return-loss-and-vswr | requires | the instrument measures S-parameters; the quantities come first |
| rf93 | vector-network-analyser | smith-chart | neighbour | its display format for reflection |
| rf94 | vector-network-analyser | matching-networks | neighbour | how matching networks are tuned in place |
| rf95 | vector-network-analyser | spectrum-analyser-measurements | neighbour | the complementary instrument: known stimulus versus unknown signal |
| rf96 | vector-network-analyser | pcb-and-chip-antennas | neighbour | the antenna whose measurement the probe itself disturbs |
| rf97 | spectrum-analyser-measurements | mixers-and-frequency-conversion | requires | the analyser is a swept superheterodyne; its mixer behaviour explains its image and feedthrough responses |
| rf98 | spectrum-analyser-measurements | harmonics-and-spurious-emissions | requires | the emissions it is used to measure must be understood to read it |
| rf99 | spectrum-analyser-measurements | vector-network-analyser | neighbour | the complementary instrument |
| rf100 | spectrum-analyser-measurements | evm-and-ber | neighbour | the demodulating measurement is the analyser's extension |
| rf101 | spectrum-analyser-measurements | image-rejection-and-selectivity | neighbour | the analyser's IF placement is the image-rejection argument applied to an instrument |
| rf102 | evm-and-ber | power-amplifier-linearity-and-efficiency | requires | PA compression is the dominant transmitter impairment |
| rf103 | evm-and-ber | lna-noise-figure-cascade-and-sensitivity | requires | receiver noise figure sets the receive-side error vector |
| rf104 | evm-and-ber | transceiver-signal-chain | part_of | the quality figure of the whole chain |
| rf105 | evm-and-ber | spectrum-analyser-measurements | neighbour | the power measurement that EVM extends by demodulating |
| rf106 | evm-and-ber | noise-adds-in-quadrature | neighbour | impairments add in quadrature, including the tester's own floor |
| rf107 | evm-and-ber | physical-layer | neighbour | BER is the error rate the physical layer hands upward |
| rf108 | evm-and-ber | data-link-layer | neighbour | the nonzero BER is the reason framing and checks exist in the layer above |
| rf109 | evm-and-ber | transport-checksum | neighbour | the residual errors after the physical layer are what the end-to-end check catches |
| rf110 | conducted-vs-radiated-testing | antenna-as-transducer | requires | gain, efficiency and pattern are what the radiated test measures |
| rf111 | conducted-vs-radiated-testing | link-budget | requires | EIRP and TRP are the budget's radiated quantities |
| rf112 | conducted-vs-radiated-testing | spectrum-analyser-measurements | requires | the conducted instrument whose readings the radiated test must reconcile with |
| rf113 | conducted-vs-radiated-testing | pcb-and-chip-antennas | neighbour | the antenna type with the largest conducted-to-radiated gap |
| rf114 | conducted-vs-radiated-testing | harmonics-and-spurious-emissions | neighbour | board-radiated harmonics pass conducted and fail radiated |
| rf115 | conducted-vs-radiated-testing | vector-network-analyser | neighbour | the other conducted instrument |
| rf116 | conducted-vs-radiated-testing | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | a check at each block's port cannot prove the assembled product; only a measurement of the whole can |
| rf117 | physical-layer | transceiver-signal-chain | neighbour | the radio transceiver chain is what this layer's transceiver and medium are in a radio |
| rf118 | physical-layer | evm-and-ber | neighbour | the bit error rate this layer reports upward is measured as BER and caused by EVM |
| rf119 | physical-layer | link-budget | neighbour | the link budget is where this layer's error rate and transmission-rate quality parameters come from on a radio link |
| rf120 | data-link-layer | evm-and-ber | neighbour | the nonzero BER of a radio link is the concrete reason this layer frames and checks |
| rf121 | transport-checksum | evm-and-ber | neighbour | residual bit errors after the physical layer's BER are part of what the end-to-end check must catch |
| rf122 | layering-and-abstraction | s-parameters-return-loss-and-vswr | same_principle (layering-and-abstraction) | describing a hardware block only by its port behaviour so blocks compose is this principle applied to RF hardware |
| rf123 | end-to-end-vs-hop-by-hop | conducted-vs-radiated-testing | same_principle (end-to-end-vs-hop-by-hop) | conducted tests check each block at its port (hop by hop); only the radiated test of the whole product proves compliance (end to end) |
| rf124 | multiplexing-across-layers | duplexers-and-rf-switches | same_principle (multiplexing-across-layers) | a duplexer or switch is one antenna carrying two flows separated by a key (frequency or time) |
| rf125 | congestion-control-slow-start-aimd | receiver-dynamic-range-ip3-and-agc | neighbour | AGC is another closed loop adapting to a measured level with an attack/decay trade-off |

### Analogies (frontmatter only)

| concept | target | breaks where |
| --- | --- | --- |
| transceiver-signal-chain | A water-supply chain of pump, pipes, valves and a sprinkler head | water does not reflect at a mismatched joint and the pump does not add noise; the RF chain's two defining problems have no counterpart in plumbing |
| maximum-power-transfer | A rope wave hitting a heavier or lighter rope | the rope picture shows reflection at a mismatch but not the conjugate part: a reactive source needs the opposite reactance, not merely the same resistance |
| noise-adds-in-quadrature | Random walks: N steps of unit length travel about sqrt(N), not N | the random-walk picture assumes equal steps; in a real chain one source is usually ten times the others, and the point of the principle is that the small ones then vanish |
| bandwidth-efficiency-trade-off | A bell: a heavy, low-loss bell rings long and pure at one pitch; a damped one answers many pitches but weakly | a bell's damping only wastes energy, whereas an antenna's resistance can be either useful radiation or loss, and only the loss part buys bandwidth for nothing |
| antenna-as-transducer | A loudspeaker cone turning current into sound pressure | a loudspeaker radiates roughly the same in all directions and polarisation has no counterpart; an antenna's pattern and polarisation are half of its specification |
| dipole-and-monopole | A tuning fork and its reflection in a mirror | a mirror image of a fork does not help it sound; the monopole's image current really does radiate, because the ground plane carries real return current |
| pcb-and-chip-antennas | A guitar string whose body is the soundboard: the same string sounds different on every guitar | a soundboard only colours the tone; the ground plane is half the radiator, so changing it can silence the antenna, not merely alter it |
| s-parameters-return-loss-and-vswr | Light at a pane of glass: part reflects, part transmits, measured without touching the glass | glass does not have a phase that depends on how far you stand from it; S-parameters carry phase, and the reference plane must be stated |
| smith-chart | A map projection that fits the whole infinite impedance plane onto one disc | a map's distances mean something; on the chart radial distance is reflection magnitude, and equal steps in impedance are not equal steps on the page |
| matching-networks | A gearbox between an engine and the wheels | a gearbox transforms at every speed; a reactive match transforms correctly at one frequency and drifts away on either side, which is the whole point of the concept |
| mixers-and-frequency-conversion | Two gears meshing to change speed: the output turns at the sum or difference of the inputs | gears give one output ratio; a mixer gives both the sum and the difference at once, plus the harmonics, and something must choose among them |
| power-amplifier-linearity-and-efficiency | A car engine: idling at full throttle for instant response wastes fuel; a lean, pulsed engine is efficient but rough | an engine's roughness stays in the car; a PA's roughness is radiated as spectrum into neighbouring channels, which is why regulators care |
| harmonics-and-spurious-emissions | A loud party: the music is allowed, the overtones leaking through the wall into the neighbours' flats are not | a neighbour hears the leak only when it is loud; a radio receiver on the harmonic frequency is designed to hear microvolts, so leakage that is tiny next to the carrier is still a problem |
| duplexers-and-rf-switches | A single-track railway: a duplexer is two tracks that share a station by using different platforms; a switch is a signal box that lets trains run one way at a time | a train that is not on your platform does you no harm; a transmitter leaking into a receiver at even one millionth of its power can deafen it, so isolation is the whole specification |
| lna-noise-figure-cascade-and-sensitivity | A photocopy of a photocopy: the first copy's smudges are enlarged by every later copy, so the first machine must be the clean one | a copier does not amplify; the real point is that the first stage's gain shrinks every later stage's contribution, which a chain of copiers cannot show |
| receiver-dynamic-range-ip3-and-agc | The eye's iris: it opens in the dark and closes in glare so the retina is neither starved nor saturated | the iris reacts to the total light; an AGC that reacts to the total power lets a strong neighbour on another channel turn the gain down and bury the wanted weak signal |
| image-rejection-and-selectivity | A sieve with two mesh sizes: a coarse one at the top keeps out the rocks, a fine one below sorts the grains | a sieve cannot be fooled into passing a rock as a grain; a mixer folds the image onto the wanted frequency, so the coarse filter must act before the folding, not merely before the fine one |
| link-budget | A household budget: income at the transmitter, fixed outgoings on the path, savings as margin | a budget's outgoings are known; fading is statistical, so the margin is an insurance premium against a distribution, not a fixed bill |
| vector-network-analyser | Sonar: send a known ping, listen for the echo and the pass-through, and infer the object from both | sonar images an unknown object; a VNA assumes a linear device at a known reference plane and gives nonsense for a mixer or a compressed amplifier |
| spectrum-analyser-measurements | A radio receiver whose dial is turned by a motor while a pen records how loud each station is | a receiver is meant to be deaf to everything but its channel; an analyser must be honest about its own hearing, its noise floor and its own distortion, before it can speak about the signal |
| evm-and-ber | Archery: EVM is how far the arrows land from the centre of each ring; BER is how many land in the wrong ring | an archer's scatter is the archer's alone; the constellation's scatter is the sum of the transmitter, the channel and the receiver, and the measurement must say which |
| conducted-vs-radiated-testing | Testing a car engine on a dynamometer versus driving the finished car on the road | a road test can be done anywhere; the radio's road is free space, which does not exist in a lab, so the chamber has to manufacture it and even then only beyond the far-field distance |

## Cross-topic links

20 links join `rf-engineering` to the existing subjects. The `same_principle` links name their principle: `layering-and-abstraction` (the 50 ohm block interface; S-parameters as description by port behaviour), `multiplexing-across-layers` (one antenna shared by two flows), `end-to-end-vs-hop-by-hop` (conducted per-block checks versus the radiated test of the whole). The `requires` edge from the root to `physical-layer` is the only cross-topic prerequisite: the chain is the radio instance of the physical layer's promise. `neighbour` links tie BER to the physical layer's error-rate parameter, to the data link layer's reason for framing and to the transport checksum's end-to-end role, and AGC to congestion control as a second closed loop with a rate-of-reaction trade-off.

| id | from | to | type (principle) | justification |
| --- | --- | --- | --- | --- |
| rf1 | transceiver-signal-chain | physical-layer | requires | the chain is the radio implementation of the physical layer's promise: bits in, signals on the medium, bits out with an error rate; the layer concept is the frame the chain fits into |
| rf2 | transceiver-signal-chain | physical-layer | neighbour | the chain is what the physical layer's 'transceiver and medium' is in a radio; the two are easily conflated |
| rf6 | transceiver-signal-chain | layering-and-abstraction | same_principle (layering-and-abstraction) | a common 50 ohm interface lets each block be designed and measured alone, the same reason a layer is specified by its interface |
| rf36 | s-parameters-return-loss-and-vswr | layering-and-abstraction | same_principle (layering-and-abstraction) | a block described completely by its port behaviour can be cascaded and designed alone; this is abstraction by interface |
| rf68 | duplexers-and-rf-switches | multiplexing-across-layers | same_principle (multiplexing-across-layers) | one antenna carrying two flows told apart by frequency or time is one lower resource carrying several upper connections |
| rf80 | receiver-dynamic-range-ip3-and-agc | congestion-control-slow-start-aimd | neighbour | both are closed loops adapting a quantity to a measured condition with a rate-of-reaction trade-off (too fast follows the signal, too slow allows overload) |
| rf91 | link-budget | physical-layer | neighbour | the budget is where the physical layer's error rate comes from |
| rf107 | evm-and-ber | physical-layer | neighbour | BER is the error rate the physical layer hands upward |
| rf108 | evm-and-ber | data-link-layer | neighbour | the nonzero BER is the reason framing and checks exist in the layer above |
| rf109 | evm-and-ber | transport-checksum | neighbour | the residual errors after the physical layer are what the end-to-end check catches |
| rf116 | conducted-vs-radiated-testing | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | a check at each block's port cannot prove the assembled product; only a measurement of the whole can |
| rf117 | physical-layer | transceiver-signal-chain | neighbour | the radio transceiver chain is what this layer's transceiver and medium are in a radio |
| rf118 | physical-layer | evm-and-ber | neighbour | the bit error rate this layer reports upward is measured as BER and caused by EVM |
| rf119 | physical-layer | link-budget | neighbour | the link budget is where this layer's error rate and transmission-rate quality parameters come from on a radio link |
| rf120 | data-link-layer | evm-and-ber | neighbour | the nonzero BER of a radio link is the concrete reason this layer frames and checks |
| rf121 | transport-checksum | evm-and-ber | neighbour | residual bit errors after the physical layer's BER are part of what the end-to-end check must catch |
| rf122 | layering-and-abstraction | s-parameters-return-loss-and-vswr | same_principle (layering-and-abstraction) | describing a hardware block only by its port behaviour so blocks compose is this principle applied to RF hardware |
| rf123 | end-to-end-vs-hop-by-hop | conducted-vs-radiated-testing | same_principle (end-to-end-vs-hop-by-hop) | conducted tests check each block at its port (hop by hop); only the radiated test of the whole product proves compliance (end to end) |
| rf124 | multiplexing-across-layers | duplexers-and-rf-switches | same_principle (multiplexing-across-layers) | a duplexer or switch is one antenna carrying two flows separated by a key (frequency or time) |
| rf125 | congestion-control-slow-start-aimd | receiver-dynamic-range-ip3-and-agc | neighbour | AGC is another closed loop adapting to a measured level with an attack/decay trade-off |

## Suggested merges and reclassifications

No existing concept duplicates a new one; the existing graph has no RF or analogue hardware nodes. Two overlaps were checked and rejected, and two optional intra-subject merges are offered if the user wants fewer, bigger nodes:

1. **`evm-and-ber` versus `physical-layer` c3 (the raw bit stream with an error rate).** No merge: the existing criterion states that the service is unreliable; the new concept explains where the error rate comes from and how it is measured. Linked as `neighbour` in both directions.
2. **`conducted-vs-radiated-testing` versus `end-to-end-vs-hop-by-hop`.** No merge: the OSI principle is about where a function belongs in a stack; the new concept is a test-strategy trade-off that happens to share its logic. Linked as `same_principle`.
3. **Optional: fold `smith-chart` into `s-parameters-return-loss-and-vswr`.** The chart is a display of S11 and could become two criteria of the S-parameter concept. Kept separate because the brief names it as a tool to be understood as a black box and because its own misconceptions (chart versus frequency plot; series versus shunt moves) would push the merged concept past five points.
4. **Optional: fold `dipole-and-monopole` into `antenna-as-transducer`.** Kept separate because the image-theory argument and the ground-plane dependence are what the PCB and chip antenna concept requires, and the transducer concept is already at five points.

No reclassification of existing concepts is proposed.

## Criteria notes and what could not be sourced well

- **ITU-R P.525** (free-space attenuation) rejected every fetch, so the free-space formula in `link-budget` rests on the Wikipedia pages and TI's Friis section. Solid in substance; the primary citation is missing.
- **Keysight AN 57-1** (noise figure) was only reachable as a landing excerpt; the HP-archive scan has no text layer. `lna-noise-figure-cascade-and-sensitivity` therefore cites Wikipedia's Friis derivation corroborated by two vendor pages (Marki, Microwaves101). Solid.
- **Cascaded IP3** (1/IIP3 = 1/IIP3_1 + G1/IIP3_2 + ...): stated in `receiver-dynamic-range-ip3-and-agc` c2 from general knowledge; the Qorvo article that writes it out was rate-limited. Marked `thin`.
- **Direct-conversion and low-IF receivers** in `image-rejection-and-selectivity` c3: general knowledge plus the EVM note's mention of image rejection ratio. Marked `thin`.
- **ACLR numbers** in `spectrum-analyser-measurements` c2: the normative UE figure (30 dB, TS 36.101) is from memory; the fetched TR 36.942 gives 33 dB (UE) and 45 dB (BS) in its study clauses. Marked `thin`. The 99 percent occupied-bandwidth convention (ITU-R SM.328) is practice, not a fetched figure.
- **Duplexers** rest on one secondary source oriented to two-way radio and radar; handset SAW/BAW duplexers and vendor numbers were not fetched. Whole concept marked `thin`.
- **EVM versus SNR** (EVM about 1/sqrt(SNR)) in `evm-and-ber` c2 and the **10 to 30 dB fade margin** range in `link-budget` c3 are engineering practice rather than fetched figures.
- **Bode-Fano limit** is named in the notes of two concepts but not used in criteria, for lack of a fetched source.
- **ADI tutorials MT-080 and MT-049** (mixers; op-amp noise summation) timed out on every attempt; TI SLVA043B and the Wikipedia mixer page cover the same ground.
- Rounding differences (5.14 versus 5.15 dBi for the monopole; 2.14 versus 2.15 dBi for the dipole) are noted in `dipole-and-monopole` and are not treated as a conflict.

## Validation

`coach validate`: all records valid after each batch of files. `coach graph check`: no cycle; no dangling wikilink from the new files. The combined `requires` graph (confirmed `links.yaml` edges plus every concept file's `requires`, confirmed or not) was checked for cycles by the generating script: none.
