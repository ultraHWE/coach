---
subject: high-speed-digital-design
date: 2026-10-12
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: approved, note: "per-item decisions in 2026-10-12-high-speed-digital-design.md"}
---

---
subject: high-speed-digital-design
date: 2026-10-12
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: deferred, note: "see graph-reviews/2026-10-12-high-speed-digital-design.md for the per-item decisions"}
---

# Proposal: high-speed-digital-design (High-speed digital design: signal integrity, PCIe and DDR)

Researcher proposal, 2026-10-12. 22 concepts, 172 proposed links (74 cross-topic), 15 cached sources under `sources/high-speed-digital-design/`. Everything is `confirmed: false`; nothing is used for gating or scheduling until the user approves. No existing file under `concepts/` was modified; links from existing concepts to new ones live only in `inbox/links-high-speed-digital-design.yaml`. Analogies stay in the concept frontmatter (free-text targets with `breaks_where`) and are not repeated in the links file.

## Sources

| file | title | kind |
| --- | --- | --- |
| sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md | TI SPRAAR7J: High-Speed Interface Layout Guidelines | primary (vendor) |
| sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md | TI SPRACU1A: DDR4 Board Design and Layout Guidelines | primary (vendor) |
| sources/high-speed-digital-design/ti-spracp4a-jacinto7-pcie-ac-coupling.md | TI SPRACP4A Jacinto 7 layout guide, PCIe AC-coupling table; TI E2E answer quoting the base-spec range | primary (vendor) plus forum (secondary) |
| sources/high-speed-digital-design/pcie-reference-clock-ti-snaa386-congatec-an45.md | TI SNAA386 PCIe clocking architectures; congatec AN45 PCIe reference clock | primary (vendor) |
| sources/high-speed-digital-design/ibis-cookbook-and-overview.md | IBIS Open Forum: Modeling Cookbook v4; About IBIS (AMI history) | primary (standards body) |
| sources/high-speed-digital-design/tektronix-jitter-primer.md | Tektronix: Understanding and Characterizing Timing Jitter (university mirror) | primary (vendor) |
| sources/high-speed-digital-design/tektronix-eye-diagram-and-scope-bandwidth.md | Tektronix: Anatomy of an Eye Diagram; XYZs of Oscilloscopes ch. 3 | primary (vendor) |
| sources/high-speed-digital-design/bogatin-and-johnson-rise-time-and-guard-traces.md | Bogatin (EDN) rule of thumb 0.35/tr; Johnson (sigcon) Guard Traces | reference authors |
| sources/high-speed-digital-design/archambeault-ieee-emc-return-current.md | Archambeault, IEEE EMC Newsletter: Resistive vs Inductive Return Current Paths | primary (IEEE column, mirrored) |
| sources/high-speed-digital-design/palermo-ecen720-equalization.md | Palermo, Texas A&M ECEN720 lectures 1, 7, 8 (channel, TX FIR, CTLE, DFE) | university lecture notes |
| sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md | Wikipedia bundle: PCI Express, 8b/10b, 64b/66b, clock recovery | secondary |
| sources/high-speed-digital-design/wikipedia-transmission-line-physics.md | Wikipedia bundle: microstrip, skin effect, dielectric loss, TDR | secondary |
| sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md | Altium Resources (crosstalk, termination methods, critical length); Q-Tech QTAN105 clock termination | secondary / vendor note |
| sources/high-speed-digital-design/grl-pcie-link-equalization.md | Granite River Labs: PCIe Dynamic Link Equalization | secondary (test lab) |
| sources/high-speed-digital-design/source-synchronous-timing-bundle.md | Electronic Design (TI GTLP source-synchronous article); Static Timing by Example | secondary |

Could not be fetched (see the last section): ADI MT-094 Microstrip and Stripline Design (timed out on both analog.com hosts), Henry Ott's mixed-signal partitioning article (HTTP 403), Micron TN-40-40 DDR4 Point-to-Point Design Guide (bot wall on the mirror), Intel/Altera AN 528 fibre-weave note (bot wall; only its abstract), Keysight 5989-3206 dual-Dirac jitter paper (login wall; abstract only), In Compliance guard-trace measurements and return-current articles (HTTP 403), Altera's High-Speed Board Layout Guidelines chapter (404), NI's HSDIO transmission-line page (navigation only). The PCI-SIG base and CEM specifications and the JEDEC DDR4 standard are members-only and were not attempted; their numbers are taken from vendor notes that restate them.

## Concepts

| slug | name | kind | layer | is-a | part-of | requires | source confidence | criteria (must_not) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| edge-rate-versus-margin | Edge rate against margin: rise time, not clock rate, sets the problem | principle | black_box | - | - | physical-layer | solid | 4 (2) |
| transmission-line-critical-length | When a trace becomes a transmission line: electrical length and the critical length rule | mechanism | black_box | - | - | edge-rate-versus-margin | solid | 4 (2) |
| characteristic-impedance-and-stackup | Characteristic impedance: what the trace geometry and the dielectric set | definition | black_box | - | - | transmission-line-critical-length | solid | 4 (2) |
| reflections-and-termination-schemes | Reflections and the termination schemes: series, parallel, Thevenin and AC | mechanism | black_box | - | - | characteristic-impedance-and-stackup, termination-as-impedance-matching | solid | 5 (2) |
| return-current-and-reference-plane | The return path: current returns under the signal at high frequency | principle | black_box | - | - | transmission-line-critical-length | solid | 4 (2) |
| return-path-discontinuities | Return-path discontinuities: slots, splits and layer changes | failure_mode | black_box | - | - | return-current-and-reference-plane | solid | 4 (2) |
| crosstalk-and-guard-traces | Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail | failure_mode | black_box | - | - | return-current-and-reference-plane, edge-rate-versus-margin | solid | 5 (2) |
| conductor-and-dielectric-loss | Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency | mechanism | black_box | - | - | edge-rate-versus-margin, characteristic-impedance-and-stackup | solid | 5 (2) |
| equalisation-de-emphasis-ctle-dfe | Equalisation as a black box: de-emphasis, CTLE and DFE | mechanism | black_box | - | - | conductor-and-dielectric-loss, serdes-and-embedded-clock | solid | 5 (2) |
| setup-hold-and-flight-time | Setup, hold and flight time: the common-clock timing budget | mechanism | black_box | - | - | transmission-line-critical-length | solid | 4 (2) |
| source-synchronous-clocking | Source-synchronous clocking: send the clock with the data | principle | black_box | - | - | setup-hold-and-flight-time | solid | 4 (2) |
| skew-and-length-matching | Skew and length matching: why the rules are what they are | trade_off | black_box | - | - | source-synchronous-clocking, transmission-line-critical-length | solid | 4 (2) |
| jitter-random-and-deterministic | Jitter: random, deterministic and total jitter at a BER | definition | black_box | - | - | setup-hold-and-flight-time | solid | 4 (2) |
| eye-diagram-bathtub-and-ber | Eye diagrams, bathtub curves and BER | tool | black_box | - | - | jitter-random-and-deterministic, conductor-and-dielectric-loss | solid | 4 (2) |
| differential-pair-coupling-and-intra-pair-skew | Differential pairs on a board: coupling, differential impedance and intra-pair skew | mechanism | black_box | - | - | differential-signalling, characteristic-impedance-and-stackup | solid | 4 (2) |
| serdes-and-embedded-clock | SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery | mechanism | black_box | - | - | serial-link-clocking-and-framing, source-synchronous-clocking | solid | 5 (2) |
| pcie-lanes-links-and-layers | PCIe: lanes, links and the three-layer stack | protocol | black_box | - | - | serdes-and-embedded-clock, layering-and-abstraction | solid | 5 (2) |
| pcie-link-training-and-generations | PCIe link training, equalisation and the generations | protocol | black_box | - | - | pcie-lanes-links-and-layers, equalisation-de-emphasis-ctle-dfe | solid | 5 (2) |
| pcie-ac-coupling-and-reference-clock | PCIe electrical details: AC-coupling capacitors and the 100 MHz reference clock | component | black_box | - | - | pcie-lanes-links-and-layers, serdes-and-embedded-clock | solid | 5 (2) |
| ddr-fly-by-length-matching-and-odt | DDR board design: fly-by, length matching and on-die termination | mechanism | black_box | - | - | ddr-signalling-and-training, reflections-and-termination-schemes, skew-and-length-matching | solid | 5 (2) |
| ibis-models-and-channel-simulation | Simulating the channel: IBIS models, S-parameter channels and IBIS-AMI | tool | black_box | - | - | reflections-and-termination-schemes | solid | 5 (2) |
| tdr-and-oscilloscope-bandwidth | Measuring the channel: TDR and the oscilloscope bandwidth rule | tool | black_box | - | - | reflections-and-termination-schemes, edge-rate-versus-margin | solid | 4 (2) |

All 22 are `layer: black_box`, `state: unseen`, `subjects: [high-speed-digital-design]`. Criteria sit in the four slots (problem, mechanism, limits, connection), four or five points each plus two `must_not` entries phrased as the wrong belief; each concept has three sample prompts (scenario, what_if, why_not) checked against the quality gate (one idea, answer definable, no key term given away, not yes/no, within the black-box layer, concrete rather than definitional). Criteria that rest on a search-index summary or on practice rather than a fetched page are marked `source_confidence: thin` inside the file and listed in the last section.

### How the subject hangs together

- **Root and principles.** `edge-rate-versus-margin` is the root (the only concept whose `requires` leaves the subject, to `physical-layer`): rise time, not clock rate, sets every problem below. Two further principles, `return-current-and-reference-plane` and `source-synchronous-clocking`, are placed where they are first needed rather than at the root, each with a `requires` edge into the chain that motivates it.
- **The trace as a line.** `transmission-line-critical-length` (requires the root) -> `characteristic-impedance-and-stackup` -> `reflections-and-termination-schemes` (which also requires the interfaces subject's `termination-as-impedance-matching` and shares `maximum-power-transfer` with RF). `return-current-and-reference-plane` hangs off the transmission-line concept; `return-path-discontinuities` is its failure mode and `causes` crosstalk.
- **Noise and loss.** `crosstalk-and-guard-traces` requires the return-path principle and the root; `conductor-and-dielectric-loss` requires the root and the impedance concept and `causes` the need for `equalisation-de-emphasis-ctle-dfe`, which also requires `serdes-and-embedded-clock` because that is where equalisers live.
- **Timing.** `setup-hold-and-flight-time` requires the transmission-line concept (flight time); `source-synchronous-clocking` requires it; `skew-and-length-matching` requires both the principle and the line concept; `jitter-random-and-deterministic` requires the timing budget and shares `noise-adds-in-quadrature` with RF; `eye-diagram-bathtub-and-ber` requires jitter and loss.
- **Differential and serial.** `differential-pair-coupling-and-intra-pair-skew` requires the interfaces subject's `differential-signalling` and the impedance concept; `serdes-and-embedded-clock` requires the interfaces subject's `serial-link-clocking-and-framing` and the source-synchronous principle (as the alternative it supersedes).
- **PCIe.** `pcie-lanes-links-and-layers` requires the SerDes concept and `layering-and-abstraction` (shared with OSI; credit flow control shares `sliding-window-flow-control` with transport); `pcie-link-training-and-generations` requires the lanes concept and equalisation; `pcie-ac-coupling-and-reference-clock` requires the lanes concept and the SerDes concept (DC balance is what makes AC coupling possible).
- **DDR.** `ddr-fly-by-length-matching-and-odt` requires the memory subject's `ddr-signalling-and-training`, the reflections concept and the skew concept.
- **Tools.** `ibis-models-and-channel-simulation` requires the reflections concept; `tdr-and-oscilloscope-bandwidth` requires the reflections concept and the root, and shares `maximum-power-transfer` with RF (a TDR reads the same reflection coefficient a VNA reads as S11).
- The `requires` graph including every confirmed edge in `links.yaml` and every proposed edge is acyclic (checked by the generating script, which walks every concept file's `requires` list plus the proposed ones).

## Links

172 proposed links in `inbox/links-high-speed-digital-design.yaml` (`hs1`-`hs172`). `hs1`-`hs140` mirror the frontmatter of the new files; `hs141`-`hs172` are the reverse direction from existing concepts (neighbour or same_principle only, never requires). The 22 analogies in the concept files have free-text targets and are listed after the table, not in the links file.

| id | from | to | type (principle) | justification |
| --- | --- | --- | --- | --- |
| hs1 | edge-rate-versus-margin | physical-layer | requires | the principle is about how the physical layer's promise (bits become signals and back) degrades as edges get faster; the layer concept frames what is being traded |
| hs2 | edge-rate-versus-margin | transmission-line-critical-length | neighbour | the critical length rule is this principle's first consequence: the faster the edge, the shorter the trace that counts as long |
| hs3 | edge-rate-versus-margin | conductor-and-dielectric-loss | neighbour | loss grows with the edge's frequency content, so the same principle sets how far a given edge can travel |
| hs4 | edge-rate-versus-margin | tdr-and-oscilloscope-bandwidth | neighbour | the oscilloscope bandwidth rule is the measurement face of the same 0.35/tr relation |
| hs5 | edge-rate-versus-margin | i2c-bus-capacitance-speed-limit | neighbour | another speed limit set by the physics of the wire rather than the protocol; there the RC rise time against the bus capacitance, here the edge against the trace |
| hs6 | transmission-line-critical-length | edge-rate-versus-margin | requires | the rule is stated in rise time because the edge's bandwidth, not the clock, decides what counts as long |
| hs7 | transmission-line-critical-length | characteristic-impedance-and-stackup | neighbour | once a trace is a transmission line its characteristic impedance is the number that governs it |
| hs8 | transmission-line-critical-length | reflections-and-termination-schemes | neighbour | reflections are what happens at the ends of a trace that is electrically long |
| hs9 | transmission-line-critical-length | termination-as-impedance-matching | neighbour | the interfaces subject states the same rule for cables (a tenth of the rise time for RS-485 stubs); this concept gives the board version |
| hs10 | transmission-line-critical-length | setup-hold-and-flight-time | neighbour | flight time, the delay along the line, is the term this concept adds to every timing budget |
| hs11 | characteristic-impedance-and-stackup | transmission-line-critical-length | requires | characteristic impedance only has meaning once the trace is treated as a transmission line |
| hs12 | characteristic-impedance-and-stackup | return-current-and-reference-plane | neighbour | the impedance is a property of the trace and its return conductor together, which is why the reference plane is part of the definition |
| hs13 | characteristic-impedance-and-stackup | differential-pair-coupling-and-intra-pair-skew | neighbour | a differential pair adds odd-mode and differential impedance to the single-ended picture |
| hs14 | characteristic-impedance-and-stackup | s-parameters-return-loss-and-vswr | neighbour | the RF subject describes the same quantity through S11 and return loss; a board trace off its target impedance shows up as return loss on a VNA |
| hs15 | characteristic-impedance-and-stackup | tdr-and-oscilloscope-bandwidth | neighbour | the TDR is the instrument that reads the impedance profile along the trace |
| hs16 | reflections-and-termination-schemes | characteristic-impedance-and-stackup | requires | a reflection is defined by the mismatch between the line's impedance and what it meets; the impedance comes first |
| hs17 | reflections-and-termination-schemes | termination-as-impedance-matching | requires | the interfaces subject establishes why a matched resistor absorbs the wave; this concept adds where to put it and the four circuit forms |
| hs18 | reflections-and-termination-schemes | s-parameters-return-loss-and-vswr | neighbour | the reflection coefficient here is S11 in the RF vocabulary; return loss is its logarithmic form |
| hs19 | reflections-and-termination-schemes | tdr-and-oscilloscope-bandwidth | neighbour | a TDR shows each reflection as a step along the trace, which is how a termination choice is checked |
| hs20 | reflections-and-termination-schemes | ddr-fly-by-length-matching-and-odt | neighbour | DDR4 is the live example: on-die termination for data, fly-by with end termination for address, and series termination explicitly forbidden |
| hs21 | reflections-and-termination-schemes | ibis-models-and-channel-simulation | neighbour | the series resistor's value depends on the driver's output impedance, which only an IBIS model or a measurement gives |
| hs22 | reflections-and-termination-schemes | maximum-power-transfer | same_principle (maximum-power-transfer) | the matched termination that absorbs a wave is the same condition as the matched load that takes all the available power; the RF subject states it for power, this one for edges |
| hs23 | return-current-and-reference-plane | transmission-line-critical-length | requires | the return conductor is half of the transmission line; the principle is meaningless for a lumped wire |
| hs24 | return-current-and-reference-plane | characteristic-impedance-and-stackup | neighbour | the characteristic impedance is set by the trace and the plane under it together |
| hs25 | return-current-and-reference-plane | return-path-discontinuities | neighbour | the failure mode is what happens when the return path is interrupted |
| hs26 | return-current-and-reference-plane | crosstalk-and-guard-traces | neighbour | crosstalk is the field that the return current fails to cancel; a close plane is the main crosstalk control |
| hs27 | return-current-and-reference-plane | pcb-and-chip-antennas | neighbour | the RF subject's ground-plane dependence of small antennas is the same physics: the plane is the other half of the circuit |
| hs28 | return-path-discontinuities | return-current-and-reference-plane | requires | a discontinuity is a violation of the return-path principle; it must be understood first |
| hs29 | return-path-discontinuities | crosstalk-and-guard-traces | causes | the detoured return current couples into every trace it passes, which is crosstalk by another route |
| hs30 | return-path-discontinuities | ddr-fly-by-length-matching-and-odt | neighbour | the DDR guide's stitching-via and bypass rules at every reference change are the standard cure |
| hs31 | return-path-discontinuities | differential-pair-coupling-and-intra-pair-skew | neighbour | a differential pair survives a slot better than a single-ended trace because the pair carries part of its own return; the brief states where that stops |
| hs32 | return-path-discontinuities | characteristic-impedance-and-stackup | neighbour | the impedance step at the slot is the local form of the same geometry dependence |
| hs33 | crosstalk-and-guard-traces | return-current-and-reference-plane | requires | crosstalk is the part of the signal's field that the return current does not cancel; the return-path principle explains why plane height is the main lever |
| hs34 | crosstalk-and-guard-traces | edge-rate-versus-margin | requires | coupling is proportional to dV/dt and dI/dt, so the edge rate sets how much crosstalk a given geometry produces |
| hs35 | crosstalk-and-guard-traces | jitter-random-and-deterministic | causes | crosstalk arriving at a victim's edge moves the crossing time; it is the bounded uncorrelated jitter in the jitter taxonomy |
| hs36 | crosstalk-and-guard-traces | differential-pair-coupling-and-intra-pair-skew | neighbour | pair-to-pair spacing (5W in TI's guide) and the pair's own coupling are the same coupling physics applied twice |
| hs37 | crosstalk-and-guard-traces | differential-signalling | neighbour | the interfaces subject's common-mode rejection is why a differential victim survives crosstalk that would corrupt a single-ended one |
| hs38 | crosstalk-and-guard-traces | return-path-discontinuities | neighbour | a return-path detour is a crosstalk route that spacing rules do not see |
| hs39 | crosstalk-and-guard-traces | ddr-fly-by-length-matching-and-odt | neighbour | the DDR guide's extra spacing for clock and strobe nets is this concept applied where a glitch costs most |
| hs40 | conductor-and-dielectric-loss | edge-rate-versus-margin | requires | loss matters because the edge's spectrum reaches into the frequencies where loss is large |
| hs41 | conductor-and-dielectric-loss | characteristic-impedance-and-stackup | requires | attenuation per unit length is defined for a wave on a line of known impedance; the stack-up that sets Z0 also sets the loss |
| hs42 | conductor-and-dielectric-loss | equalisation-de-emphasis-ctle-dfe | causes | frequency-dependent loss smears each bit into its neighbours; equalisation exists to undo that |
| hs43 | conductor-and-dielectric-loss | eye-diagram-bathtub-and-ber | neighbour | loss is the main vertical and horizontal closer of a long channel's eye |
| hs44 | conductor-and-dielectric-loss | jitter-random-and-deterministic | neighbour | the data-dependent jitter in the jitter taxonomy is loss seen in the time domain |
| hs45 | conductor-and-dielectric-loss | differential-pair-coupling-and-intra-pair-skew | neighbour | the fibre-weave effect that skews a pair is the same laminate inhomogeneity that sets the dielectric loss |
| hs46 | conductor-and-dielectric-loss | pcie-link-training-and-generations | neighbour | PCIe generations are defined by how much channel loss the link can equalise, which is why each one changed the encoding or the equaliser |
| hs47 | equalisation-de-emphasis-ctle-dfe | conductor-and-dielectric-loss | requires | an equaliser is the inverse of the channel's loss; the loss must be understood first |
| hs48 | equalisation-de-emphasis-ctle-dfe | serdes-and-embedded-clock | requires | equalisers live inside the SerDes transmitter and receiver and are tuned per link |
| hs49 | equalisation-de-emphasis-ctle-dfe | pcie-link-training-and-generations | neighbour | PCIe from Gen 3 negotiates these equaliser settings per lane during link training |
| hs50 | equalisation-de-emphasis-ctle-dfe | usb-signalling-and-speed-tiers | neighbour | USB 3 and later carry the same de-emphasis and receiver equalisation on their SuperSpeed pairs |
| hs51 | equalisation-de-emphasis-ctle-dfe | ibis-models-and-channel-simulation | neighbour | IBIS-AMI exists because an equaliser cannot be described by I-V tables; it is an algorithm |
| hs52 | equalisation-de-emphasis-ctle-dfe | eye-diagram-bathtub-and-ber | neighbour | the eye after equalisation is what compliance measures; the eye before it may be fully closed |
| hs53 | setup-hold-and-flight-time | transmission-line-critical-length | requires | flight time is the propagation delay along the trace; the budget cannot be written without it |
| hs54 | setup-hold-and-flight-time | source-synchronous-clocking | neighbour | the principle that removes flight time from the setup equation |
| hs55 | setup-hold-and-flight-time | skew-and-length-matching | neighbour | skew between clock and data is the term that length matching controls |
| hs56 | setup-hold-and-flight-time | jitter-random-and-deterministic | neighbour | clock jitter eats the same setup margin as skew does |
| hs57 | setup-hold-and-flight-time | sdram-command-protocol-and-timing | neighbour | the memory subject's tDS and tDH are the setup and hold terms of this budget at the SDRAM pin |
| hs58 | setup-hold-and-flight-time | spi-clock-polarity-and-phase | neighbour | SPI's choice of sampling edge is a setup-and-hold decision: which edge launches and which captures |
| hs59 | source-synchronous-clocking | setup-hold-and-flight-time | requires | the principle is a rewriting of the common-clock setup equation; that equation comes first |
| hs60 | source-synchronous-clocking | ddr-signalling-and-training | neighbour | DDR's per-byte strobe is the principle's best-known instance, with training to absorb what matching cannot |
| hs61 | source-synchronous-clocking | spi-bus | neighbour | SPI is the low-speed instance: the controller drives the clock along with the data, so no flight-time budget is needed |
| hs62 | source-synchronous-clocking | ethernet-mac-phy-split | neighbour | RGMII forwards a clock with its data and needs a deliberate 2 ns delay on it, which is this principle's skew term made explicit |
| hs63 | source-synchronous-clocking | serdes-and-embedded-clock | neighbour | the embedded clock is the next step: not a separate clock wire but a clock recovered from the data |
| hs64 | source-synchronous-clocking | skew-and-length-matching | neighbour | once flight time is gone, the skew between the forwarded clock and its data is the whole budget |
| hs65 | skew-and-length-matching | source-synchronous-clocking | requires | length matching exists to bound the one term the source-synchronous principle leaves, the skew between clock and data |
| hs66 | skew-and-length-matching | transmission-line-critical-length | requires | a matching rule in picoseconds becomes a rule in millimetres only through the propagation delay per unit length |
| hs67 | skew-and-length-matching | differential-pair-coupling-and-intra-pair-skew | neighbour | intra-pair skew is the same budget applied to the two halves of one signal |
| hs68 | skew-and-length-matching | ddr-fly-by-length-matching-and-odt | neighbour | the DDR4 guide's picosecond tables are the worked example of this concept |
| hs69 | skew-and-length-matching | pcie-lanes-links-and-layers | neighbour | PCIe tolerates nanoseconds of lane-to-lane skew because the receiver de-skews lanes in buffers, which is the alternative to matching |
| hs70 | skew-and-length-matching | ddr-signalling-and-training | neighbour | the training steps in the memory subject absorb what matching cannot |
| hs71 | jitter-random-and-deterministic | setup-hold-and-flight-time | requires | jitter is the uncertainty term in the timing budget; the budget must exist before its uncertainty can be discussed |
| hs72 | jitter-random-and-deterministic | eye-diagram-bathtub-and-ber | neighbour | the bathtub curve is jitter plotted against bit error rate |
| hs73 | jitter-random-and-deterministic | serdes-and-embedded-clock | neighbour | a clock-data recovery loop tracks low-frequency jitter and is exposed to the rest, which is why jitter is specified after a filter |
| hs74 | jitter-random-and-deterministic | pcie-ac-coupling-and-reference-clock | neighbour | the reference clock's jitter is a direct input to the link's jitter budget |
| hs75 | jitter-random-and-deterministic | conductor-and-dielectric-loss | neighbour | data-dependent jitter is channel loss seen in the time domain |
| hs76 | jitter-random-and-deterministic | noise-adds-in-quadrature | same_principle (noise-adds-in-quadrature) | random jitter from independent sources adds as the root of the sum of squares, exactly as independent noise powers do; deterministic components add linearly because they are bounded and correlated |
| hs77 | eye-diagram-bathtub-and-ber | jitter-random-and-deterministic | requires | the horizontal closure of the eye and the bathtub curve are jitter; the jitter taxonomy comes first |
| hs78 | eye-diagram-bathtub-and-ber | conductor-and-dielectric-loss | requires | the vertical closure and the data-dependent smearing are channel loss |
| hs79 | eye-diagram-bathtub-and-ber | evm-and-ber | neighbour | EVM is the constellation-domain cousin for modulated radio; BER is the shared vocabulary |
| hs80 | eye-diagram-bathtub-and-ber | equalisation-de-emphasis-ctle-dfe | neighbour | the compliance eye is measured after a reference equaliser, so the eye at the pin can be closed and the link still pass |
| hs81 | eye-diagram-bathtub-and-ber | tdr-and-oscilloscope-bandwidth | neighbour | the oscilloscope that draws the eye must have bandwidth for the edges or it draws its own filtering |
| hs82 | eye-diagram-bathtub-and-ber | pcie-link-training-and-generations | neighbour | PCIe's training target is a BER of 1e-12, the number the bathtub curve is read at |
| hs83 | differential-pair-coupling-and-intra-pair-skew | differential-signalling | requires | why the bit is sent as a difference and why common-mode noise cancels is established there; this concept is the board-level pair |
| hs84 | differential-pair-coupling-and-intra-pair-skew | characteristic-impedance-and-stackup | requires | differential and odd-mode impedance are the single-ended definition extended to two coupled traces |
| hs85 | differential-pair-coupling-and-intra-pair-skew | skew-and-length-matching | neighbour | intra-pair skew is the matching budget applied to one signal's two halves |
| hs86 | differential-pair-coupling-and-intra-pair-skew | crosstalk-and-guard-traces | neighbour | the coupling inside the pair and the coupling to the next pair are the same physics |
| hs87 | differential-pair-coupling-and-intra-pair-skew | usb-signalling-and-speed-tiers | neighbour | USB's 90 ohm pairs and intra-pair skew limits are an instance |
| hs88 | differential-pair-coupling-and-intra-pair-skew | ethernet-magnetics-and-isolation | neighbour | the common-mode choke in the Ethernet magnetics absorbs the common-mode current that intra-pair skew creates |
| hs89 | differential-pair-coupling-and-intra-pair-skew | return-path-discontinuities | neighbour | a coupled pair carries part of its own return and so tolerates a short slot better than a single-ended trace |
| hs90 | serdes-and-embedded-clock | serial-link-clocking-and-framing | requires | the four questions a serial link must answer (when to sample, where a unit starts, who it is for, whether it is corrupt) are established there; the SerDes is the gigabit answer to the first two |
| hs91 | serdes-and-embedded-clock | source-synchronous-clocking | requires | the embedded clock is what replaces the forwarded clock once it can no longer be matched |
| hs92 | serdes-and-embedded-clock | usb-signalling-and-speed-tiers | neighbour | USB 2.0's NRZI with bit stuffing is the same transition guarantee at lower cost; USB 3 moves to 8b/10b and then 128b/132b |
| hs93 | serdes-and-embedded-clock | ethernet-mac-phy-split | neighbour | SGMII and 1000BASE-X carry Ethernet over an 8b/10b SerDes |
| hs94 | serdes-and-embedded-clock | differential-pair-coupling-and-intra-pair-skew | neighbour | every SerDes lane is a differential pair on the board |
| hs95 | serdes-and-embedded-clock | jitter-random-and-deterministic | neighbour | the clock-recovery loop's bandwidth decides which jitter the receiver tracks and which it suffers |
| hs96 | serdes-and-embedded-clock | pcie-ac-coupling-and-reference-clock | neighbour | DC balance in the code is what lets the lane be AC-coupled |
| hs97 | pcie-lanes-links-and-layers | serdes-and-embedded-clock | requires | a PCIe lane is a SerDes lane; the physical layer's coding and clock recovery are that concept |
| hs98 | pcie-lanes-links-and-layers | layering-and-abstraction | requires | the three-layer stack is the layering principle applied to a bus; why each function sits where it does is that principle |
| hs99 | pcie-lanes-links-and-layers | data-link-layer | neighbour | PCIe's data link layer does what the OSI layer does: framing, error detection, hop-by-hop retry |
| hs100 | pcie-lanes-links-and-layers | physical-layer | neighbour | the PCIe physical layer is an instance of the OSI physical layer: lanes, coding, electrical idle |
| hs101 | pcie-lanes-links-and-layers | sequence-numbers-and-acknowledgements | neighbour | PCIe's sequence-numbered TLPs with ACK/NAK are the transport subject's machinery one hop long |
| hs102 | pcie-lanes-links-and-layers | protocol-data-unit | neighbour | a TLP wrapped by the data link layer's sequence number and LCRC is a PDU inside a PDU |
| hs103 | pcie-lanes-links-and-layers | pcie-link-training-and-generations | neighbour | how the link comes up and chooses width and speed |
| hs104 | pcie-lanes-links-and-layers | skew-and-length-matching | neighbour | lane de-skew in the receiver is why lanes need no length matching to each other |
| hs105 | pcie-lanes-links-and-layers | layering-and-abstraction | same_principle (layering-and-abstraction) | the transaction, data link and physical layers each see only their neighbours, so the electrical generations changed five times under an unchanged software model |
| hs106 | pcie-lanes-links-and-layers | sliding-window-flow-control | same_principle (sliding-window-flow-control) | credit-based flow control is a window: the receiver advertises buffer space, the sender stops when credits run out, and credit returns reopen the window |
| hs107 | pcie-link-training-and-generations | pcie-lanes-links-and-layers | requires | training brings up the link described there; width and rate negotiation presuppose lanes and layers |
| hs108 | pcie-link-training-and-generations | equalisation-de-emphasis-ctle-dfe | requires | from 8 GT/s the training's main job is to negotiate equaliser settings; the blocks must be known first |
| hs109 | pcie-link-training-and-generations | ethernet-auto-negotiation | neighbour | Ethernet auto-negotiation is the same job (agree speed and mode from a common lowest rate) by a different mechanism |
| hs110 | pcie-link-training-and-generations | eye-diagram-bathtub-and-ber | neighbour | the training target is a BER of 1e-12, the point the bathtub curve is read at |
| hs111 | pcie-link-training-and-generations | conductor-and-dielectric-loss | neighbour | each generation's rate was made possible by what the equaliser could recover from the loss budget |
| hs112 | pcie-link-training-and-generations | pcie-ac-coupling-and-reference-clock | neighbour | the reference clock architecture and SSC settings must agree before training can succeed |
| hs113 | pcie-ac-coupling-and-reference-clock | pcie-lanes-links-and-layers | requires | the capacitors sit on the lanes and the clock feeds the SerDes of the link described there |
| hs114 | pcie-ac-coupling-and-reference-clock | serdes-and-embedded-clock | requires | AC coupling is only possible because the line code is DC balanced; the clock architectures only make sense against clock recovery |
| hs115 | pcie-ac-coupling-and-reference-clock | ethernet-magnetics-and-isolation | neighbour | Ethernet's transformer does the same DC-decoupling job for a pair by magnetic rather than capacitive means |
| hs116 | pcie-ac-coupling-and-reference-clock | jitter-random-and-deterministic | neighbour | the reference clock's jitter, after the specification's filter, is a direct input to the link's jitter budget |
| hs117 | pcie-ac-coupling-and-reference-clock | spectrum-analyser-measurements | neighbour | spread-spectrum clocking is seen on a spectrum analyser as a 9 dB lower peak smeared over a band |
| hs118 | pcie-ac-coupling-and-reference-clock | pcie-link-training-and-generations | neighbour | a mismatch in clock architecture or SSC between the two ends is a training failure |
| hs119 | ddr-fly-by-length-matching-and-odt | ddr-signalling-and-training | requires | the strobe, the training steps and the interface's reason for being are there; this concept is the board that makes them work |
| hs120 | ddr-fly-by-length-matching-and-odt | reflections-and-termination-schemes | requires | fly-by with end termination, on-die termination and the ban on series resistors are termination choices |
| hs121 | ddr-fly-by-length-matching-and-odt | skew-and-length-matching | requires | the picosecond tables are length matching with its reasoning |
| hs122 | ddr-fly-by-length-matching-and-odt | source-synchronous-clocking | neighbour | the strobe-per-byte is the source-synchronous principle; the board's job is to keep the skew inside what training can absorb |
| hs123 | ddr-fly-by-length-matching-and-odt | return-path-discontinuities | neighbour | the DDR guide's stitching rule at every reference change is the discontinuity cure applied systematically |
| hs124 | ddr-fly-by-length-matching-and-odt | sdram-command-protocol-and-timing | neighbour | the timing parameters the board must leave room for |
| hs125 | ddr-fly-by-length-matching-and-odt | crosstalk-and-guard-traces | neighbour | extra spacing for clock and strobe nets is crosstalk control where a glitch costs a whole burst |
| hs126 | ibis-models-and-channel-simulation | reflections-and-termination-schemes | requires | the first thing a board simulation answers is whether the termination works; the reflection picture is what the model is for |
| hs127 | ibis-models-and-channel-simulation | s-parameters-return-loss-and-vswr | neighbour | a channel is handed to the simulator as S-parameters (a Touchstone file), the RF subject's description of a block by its ports |
| hs128 | ibis-models-and-channel-simulation | vector-network-analyser | neighbour | the measured S-parameters of a channel come from the VNA |
| hs129 | ibis-models-and-channel-simulation | tdr-and-oscilloscope-bandwidth | neighbour | the measured counterpart: TDR checks what IBIS simulation predicted |
| hs130 | ibis-models-and-channel-simulation | eye-diagram-bathtub-and-ber | neighbour | the simulator's output is a predicted eye and bathtub |
| hs131 | ibis-models-and-channel-simulation | equalisation-de-emphasis-ctle-dfe | neighbour | the reason behavioural tables were not enough and an algorithmic model interface was added |
| hs132 | ibis-models-and-channel-simulation | layering-and-abstraction | same_principle (layering-and-abstraction) | a buffer described only by its pin behaviour, with the circuit hidden, is abstraction by interface: it composes with any channel and any simulator |
| hs133 | tdr-and-oscilloscope-bandwidth | reflections-and-termination-schemes | requires | a TDR trace is a record of reflections; the reflection coefficient must be understood first |
| hs134 | tdr-and-oscilloscope-bandwidth | edge-rate-versus-margin | requires | the oscilloscope bandwidth rule is the 0.35 over rise time relation applied to the instrument |
| hs135 | tdr-and-oscilloscope-bandwidth | vector-network-analyser | neighbour | the VNA measures the same reflection in the frequency domain; the two are Fourier pairs |
| hs136 | tdr-and-oscilloscope-bandwidth | s-parameters-return-loss-and-vswr | neighbour | a TDR step is S11 in the time domain; a 10 percent impedance step is a small return loss |
| hs137 | tdr-and-oscilloscope-bandwidth | characteristic-impedance-and-stackup | neighbour | the TDR is how the impedance profile along a trace is read and a stack-up coupon checked |
| hs138 | tdr-and-oscilloscope-bandwidth | ibis-models-and-channel-simulation | neighbour | measurement checks what simulation predicted |
| hs139 | tdr-and-oscilloscope-bandwidth | eye-diagram-bathtub-and-ber | neighbour | the eye is only as honest as the scope's bandwidth and probe |
| hs140 | tdr-and-oscilloscope-bandwidth | maximum-power-transfer | same_principle (maximum-power-transfer) | a TDR reads the same reflection coefficient that the matched-load condition sets to zero; reading reflections to find a mismatch is the principle used as a probe |
| hs141 | physical-layer | edge-rate-versus-margin | neighbour | the high-speed subject's root: how this layer's promise degrades as edges get faster |
| hs142 | i2c-bus-capacitance-speed-limit | edge-rate-versus-margin | neighbour | both are speed limits set by the wire's physics; there the RC rise time, here the edge against the trace |
| hs143 | termination-as-impedance-matching | reflections-and-termination-schemes | neighbour | the board-level version with the reflection coefficient, the four circuit forms and on-die termination |
| hs144 | maximum-power-transfer | reflections-and-termination-schemes | same_principle (maximum-power-transfer) | the matched termination that absorbs an edge is the matched load that takes all the available power |
| hs145 | maximum-power-transfer | tdr-and-oscilloscope-bandwidth | same_principle (maximum-power-transfer) | a TDR reads the reflection coefficient this principle sets to zero; it uses mismatch as a probe |
| hs146 | s-parameters-return-loss-and-vswr | tdr-and-oscilloscope-bandwidth | neighbour | the TDR is S11 in the time domain; the two are Fourier pairs |
| hs147 | s-parameters-return-loss-and-vswr | ibis-models-and-channel-simulation | neighbour | a Touchstone S-parameter file is how a board channel is handed to a signal-integrity simulator |
| hs148 | s-parameters-return-loss-and-vswr | characteristic-impedance-and-stackup | neighbour | a trace off its target impedance is return loss on a VNA; the board subject names the geometry that sets it |
| hs149 | vector-network-analyser | tdr-and-oscilloscope-bandwidth | neighbour | the time-domain instrument for the same reflection; modern VNAs offer a TDR mode |
| hs150 | vector-network-analyser | ibis-models-and-channel-simulation | neighbour | the measured S-parameters that feed channel simulation come from the VNA |
| hs151 | differential-signalling | differential-pair-coupling-and-intra-pair-skew | neighbour | the board-level pair: odd-mode impedance, coupling and the skew that converts signal to common mode |
| hs152 | ethernet-magnetics-and-isolation | pcie-ac-coupling-and-reference-clock | neighbour | the capacitor does for a PCIe lane what the transformer does for an Ethernet pair: passes edges, blocks DC |
| hs153 | ethernet-magnetics-and-isolation | differential-pair-coupling-and-intra-pair-skew | neighbour | the common-mode choke absorbs the common-mode current that intra-pair skew manufactures |
| hs154 | usb-signalling-and-speed-tiers | serdes-and-embedded-clock | neighbour | USB 2.0's NRZI with bit stuffing and USB 3's 8b/10b and 128b/132b are the transition guarantees this concept explains |
| hs155 | usb-signalling-and-speed-tiers | equalisation-de-emphasis-ctle-dfe | neighbour | SuperSpeed pairs carry the same de-emphasis and receiver equalisation |
| hs156 | ethernet-mac-phy-split | source-synchronous-clocking | same_principle (source-synchronous-clocking) | RGMII forwards a clock with its data and needs a 2 ns delay to centre it: the source-synchronous principle with its skew term made explicit |
| hs157 | ethernet-mac-phy-split | serdes-and-embedded-clock | neighbour | SGMII carries the MAC-PHY link over an 8b/10b SerDes lane |
| hs158 | spi-bus | source-synchronous-clocking | same_principle (source-synchronous-clocking) | the controller drives SCK along with the data, so the slave samples against a clock that travelled with the bits; the low-speed instance of the principle |
| hs159 | ddr-signalling-and-training | source-synchronous-clocking | same_principle (source-synchronous-clocking) | the per-byte strobe launched with the data is the principle; training absorbs what matching cannot |
| hs160 | ddr-signalling-and-training | ddr-fly-by-length-matching-and-odt | neighbour | the board side this concept's c5 reserves for the high-speed subject: topology, terminations and the derivation of the matching rules |
| hs161 | sdram-command-protocol-and-timing | setup-hold-and-flight-time | neighbour | tDS and tDH are the setup and hold terms of the board timing budget at the SDRAM pin |
| hs162 | serial-link-clocking-and-framing | serdes-and-embedded-clock | neighbour | the gigabit answer to the first two of the four questions: clock recovered from the data, framing by comma or sync header |
| hs163 | layering-and-abstraction | pcie-lanes-links-and-layers | same_principle (layering-and-abstraction) | the PCIe transaction, data link and physical layers each see only their neighbours; the electrical layer changed five times under one software model |
| hs164 | layering-and-abstraction | ibis-models-and-channel-simulation | same_principle (layering-and-abstraction) | a buffer described only by its pin behaviour so that it composes with any channel is abstraction by interface |
| hs165 | sliding-window-flow-control | pcie-lanes-links-and-layers | same_principle (sliding-window-flow-control) | PCIe's credit-based flow control is a receiver-advertised window applied one hop at a time |
| hs166 | sequence-numbers-and-acknowledgements | pcie-lanes-links-and-layers | neighbour | PCIe's data link layer numbers TLPs and ACKs or NAKs them, the same machinery one hop long |
| hs167 | data-link-layer | pcie-lanes-links-and-layers | neighbour | PCIe's data link layer is an instance: framing, a 32-bit CRC and hop-by-hop retry |
| hs168 | ethernet-auto-negotiation | pcie-link-training-and-generations | neighbour | the same job, agreeing speed and mode from a rate every generation shares, by a different mechanism |
| hs169 | noise-adds-in-quadrature | jitter-random-and-deterministic | same_principle (noise-adds-in-quadrature) | random jitter from independent sources adds as root-sum-square; deterministic jitter adds linearly |
| hs170 | evm-and-ber | eye-diagram-bathtub-and-ber | neighbour | the eye and bathtub are the binary-link cousins of the constellation and EVM; BER is the shared measure |
| hs171 | pcb-and-chip-antennas | return-current-and-reference-plane | neighbour | the ground-plane dependence of a small antenna is the same fact: the plane is the other half of the circuit |
| hs172 | spectrum-analyser-measurements | pcie-ac-coupling-and-reference-clock | neighbour | spread-spectrum clocking shows on the analyser as a peak about 9 dB lower smeared over a band |

### Analogies (frontmatter only)

| concept | analogy | breaks where |
| --- | --- | --- |
| edge-rate-versus-margin | Driving fast on a narrow road: the problem is not the average speed but how sharply you have to steer | the road analogy suggests slowing down is free; in a bus the edge rate is set by the driver silicon, not by the clock, so a slow clock does not buy a slow edge unless the driver is slew-rate limited |
| transmission-line-critical-length | Shouting across a valley: a short valley gives you the echo while you are still speaking the word, a long one gives it back as a separate word | the echo picture hides that on a trace the reflection is a voltage added to the signal at a sampling instant, and that the rule is a continuum (10 percent mismatch at a tenth of a wavelength), not a cliff |
| characteristic-impedance-and-stackup | A hose: the pressure needed to push a given flow depends on the pipe's bore, not on what is at the far end, until the first reflection comes back | a hose has one bore; a trace's impedance depends on a return conductor it does not visibly include, so cutting the plane under the trace changes the 'bore' without touching the trace |
| reflections-and-termination-schemes | A wave on a rope tied to a wall comes back inverted; on a free end it comes back upright; held by a hand that moves with it, it does not come back | the rope shows the sign of the reflection but not the series-termination trick, where a deliberate half-amplitude launch is doubled by the open far end to make the full swing |
| return-current-and-reference-plane | A two-lane road where the returning traffic takes the lane right beside the outgoing one because it is the shortest loop, not the shortest road | traffic chooses by distance; current at high frequency chooses by loop inductance, so the return path can be longer than the direct one and still be preferred |
| return-path-discontinuities | A footbridge removed from a riverside path: everyone walking back has to detour to the next bridge, and the detour crowds every path it passes | walkers detour at the same speed; current detouring round a slot adds inductance that delays and rounds the edge and, at high enough frequency, radiates, which has no walking equivalent |
| crosstalk-and-guard-traces | Two people talking in adjacent phone booths: the thinner the wall and the louder the speaker, the more leaks; a third booth between them helps only if its wall is thick | the booth hides the two directions: coupled noise runs backward to the aggressor's source end and forward with the edge, with different sizes and shapes, and a solid floor (the plane) does more than any wall |
| conductor-and-dielectric-loss | A long corridor that muffles high notes more than low ones: a sharp clap arrives as a dull thud | the corridor muffles by absorption only; a trace also loses high frequencies to the skin effect, which is a conductor phenomenon with a square-root law, and the two add with different slopes |
| equalisation-de-emphasis-ctle-dfe | A hi-fi tone control turned up at the treble end to undo a muffling room | a tone control boosts noise and hiss along with the music, which is exactly the CTLE's weakness; the DFE has no hi-fi equivalent because it uses the already-decided bits, not the waveform, to subtract the blur |
| setup-hold-and-flight-time | Catching a ball thrown on a count: the throw must leave early enough to arrive before 'three' and must not arrive before the catcher's hands are up | the count is heard by both at once; on a board the clock itself takes time to reach each chip, so the two sides are not counting together, which is the skew term the analogy omits |
| source-synchronous-clocking | Posting a letter with the time of posting written inside instead of relying on the receiver's clock | the letter still has to be opened at the right moment: the receiver must place the forwarded clock's edge inside the data's valid window, which is what edge-aligned versus centre-aligned strobes and delay lines are about |
| skew-and-length-matching | Runners in lanes on a curved track start staggered so that equal distances end at the same line | the stagger assumes every runner is equally fast; traces on different layers run at different speeds, so equal length is not equal time, which is the error the stripline-equivalent-length rule corrects |
| jitter-random-and-deterministic | A metronome whose ticks wander: some wander is a slow drift you can follow, some is a nervous twitch you cannot | the metronome analogy has no notion of a bit error rate: the twitch is Gaussian and unbounded, so the question is never 'how big is it' but 'how often does it exceed the window' |
| eye-diagram-bathtub-and-ber | Photographing every car crossing a junction on one long exposure: the clear patch in the middle is where you could safely stand | a photograph shows what happened in a minute; a link must be judged at one error in a trillion bits, which no exposure is long enough to show, so the clear patch has to be extrapolated from the blur's statistics |
| differential-pair-coupling-and-intra-pair-skew | Two rowers in a pair boat: it goes straight only while both strokes land together, and the harder they row the more a small mistiming shows | the boat's mistiming is a steering error; a pair's mistiming converts part of the signal into common mode, which radiates and which the receiver cannot use, and the conversion grows with the edge's bandwidth, not with the swing |
| serdes-and-embedded-clock | Morse code sent without a metronome: the listener keeps time from the dots and dashes themselves, so long silences are forbidden | Morse has no symbol alignment problem; a SerDes must also find where each 10- or 130-bit word starts, which is what comma symbols and sync headers are for |
| pcie-lanes-links-and-layers | A motorway with a variable number of lanes where every lorry is numbered, checked at each junction, and resent if it arrives damaged | junction checks are hop-by-hop, which is PCIe's data link layer, but the motorway has no equivalent of credits: a lorry is never refused entry for lack of a parking space at the far end |
| pcie-link-training-and-generations | Two radio operators who begin on a slow, agreed channel to exchange their capabilities and only then switch to the fastest channel both can manage | radio operators do not retune each other's transmitters; in PCIe each end requests changes to the other's transmitter settings and judges the result on its own received eye |
| pcie-ac-coupling-and-reference-clock | Two musicians who tune to the same tuning fork can play together with no count-in; two with separate forks need to drift-correct constantly | a tuning fork sets pitch, not time; a PCIe reference clock sets both the bit rate and, in common-clock mode, the correlated jitter that both ends share, which is what makes the shared fork easier, and no musician has an elastic buffer |
| ddr-fly-by-length-matching-and-odt | A postal round that visits each house in turn down one street, with the van turning round at the end, instead of a central depot sending a separate van to each house | the round's houses receive the post at different times, which the fly-by chain also does, but the analogy has no equivalent of the end termination that stops the van's wave bouncing back, nor of the levelling that lets each house pretend it was served first |
| ibis-models-and-channel-simulation | A driver's test report that records how a car behaves at every speed without showing the engine drawings | the report is honest only for the roads it was tested on: an IBIS model has no notion of the supply network or of the equaliser's logic, so it is silent exactly where a modern link's behaviour is decided |
| tdr-and-oscilloscope-bandwidth | Tapping a water pipe and listening for the echo to find where it narrows | a pipe echo tells you where; a TDR also tells you how much and which way, from the sign and size of the step, because the reflection coefficient is a signed ratio |

## Cross-topic links

The links below join `high-speed-digital-design` to `osi-model`, `internet-transport`, `embedded-interfaces`, `memory-technologies` and `rf-engineering`. `requires` edges leave the subject only where the dependency is real: the root to `physical-layer`; reflections to the interfaces subject's `termination-as-impedance-matching`; the differential-pair concept to `differential-signalling`; the SerDes concept to `serial-link-clocking-and-framing`; the PCIe stack to `layering-and-abstraction`; the DDR board concept to `ddr-signalling-and-training`. `same_principle` links name their principle: `maximum-power-transfer` (reflections; TDR), `noise-adds-in-quadrature` (random jitter), `layering-and-abstraction` (the PCIe stack), `sliding-window-flow-control` (PCIe credits), `source-synchronous-clocking` (DDR strobes, SPI, RGMII, proposed from the existing side). `neighbour` links tie S-parameters and the VNA to TDR and IBIS, EVM/BER to the eye diagram, Ethernet magnetics to AC coupling and intra-pair skew, auto-negotiation to link training, the transport ACK/sequence machinery to PCIe's data link layer, the memory subject's timing parameters to setup and hold, and the I2C capacitance limit and the antenna ground-plane dependence to the two principles they instantiate.

| id | from | to | type (principle) | justification |
| --- | --- | --- | --- | --- |
| hs1 | edge-rate-versus-margin | physical-layer | requires | the principle is about how the physical layer's promise (bits become signals and back) degrades as edges get faster; the layer concept frames what is being traded |
| hs5 | edge-rate-versus-margin | i2c-bus-capacitance-speed-limit | neighbour | another speed limit set by the physics of the wire rather than the protocol; there the RC rise time against the bus capacitance, here the edge against the trace |
| hs9 | transmission-line-critical-length | termination-as-impedance-matching | neighbour | the interfaces subject states the same rule for cables (a tenth of the rise time for RS-485 stubs); this concept gives the board version |
| hs14 | characteristic-impedance-and-stackup | s-parameters-return-loss-and-vswr | neighbour | the RF subject describes the same quantity through S11 and return loss; a board trace off its target impedance shows up as return loss on a VNA |
| hs17 | reflections-and-termination-schemes | termination-as-impedance-matching | requires | the interfaces subject establishes why a matched resistor absorbs the wave; this concept adds where to put it and the four circuit forms |
| hs18 | reflections-and-termination-schemes | s-parameters-return-loss-and-vswr | neighbour | the reflection coefficient here is S11 in the RF vocabulary; return loss is its logarithmic form |
| hs22 | reflections-and-termination-schemes | maximum-power-transfer | same_principle (maximum-power-transfer) | the matched termination that absorbs a wave is the same condition as the matched load that takes all the available power; the RF subject states it for power, this one for edges |
| hs27 | return-current-and-reference-plane | pcb-and-chip-antennas | neighbour | the RF subject's ground-plane dependence of small antennas is the same physics: the plane is the other half of the circuit |
| hs37 | crosstalk-and-guard-traces | differential-signalling | neighbour | the interfaces subject's common-mode rejection is why a differential victim survives crosstalk that would corrupt a single-ended one |
| hs50 | equalisation-de-emphasis-ctle-dfe | usb-signalling-and-speed-tiers | neighbour | USB 3 and later carry the same de-emphasis and receiver equalisation on their SuperSpeed pairs |
| hs57 | setup-hold-and-flight-time | sdram-command-protocol-and-timing | neighbour | the memory subject's tDS and tDH are the setup and hold terms of this budget at the SDRAM pin |
| hs58 | setup-hold-and-flight-time | spi-clock-polarity-and-phase | neighbour | SPI's choice of sampling edge is a setup-and-hold decision: which edge launches and which captures |
| hs60 | source-synchronous-clocking | ddr-signalling-and-training | neighbour | DDR's per-byte strobe is the principle's best-known instance, with training to absorb what matching cannot |
| hs61 | source-synchronous-clocking | spi-bus | neighbour | SPI is the low-speed instance: the controller drives the clock along with the data, so no flight-time budget is needed |
| hs62 | source-synchronous-clocking | ethernet-mac-phy-split | neighbour | RGMII forwards a clock with its data and needs a deliberate 2 ns delay on it, which is this principle's skew term made explicit |
| hs70 | skew-and-length-matching | ddr-signalling-and-training | neighbour | the training steps in the memory subject absorb what matching cannot |
| hs76 | jitter-random-and-deterministic | noise-adds-in-quadrature | same_principle (noise-adds-in-quadrature) | random jitter from independent sources adds as the root of the sum of squares, exactly as independent noise powers do; deterministic components add linearly because they are bounded and correlated |
| hs79 | eye-diagram-bathtub-and-ber | evm-and-ber | neighbour | EVM is the constellation-domain cousin for modulated radio; BER is the shared vocabulary |
| hs83 | differential-pair-coupling-and-intra-pair-skew | differential-signalling | requires | why the bit is sent as a difference and why common-mode noise cancels is established there; this concept is the board-level pair |
| hs87 | differential-pair-coupling-and-intra-pair-skew | usb-signalling-and-speed-tiers | neighbour | USB's 90 ohm pairs and intra-pair skew limits are an instance |
| hs88 | differential-pair-coupling-and-intra-pair-skew | ethernet-magnetics-and-isolation | neighbour | the common-mode choke in the Ethernet magnetics absorbs the common-mode current that intra-pair skew creates |
| hs90 | serdes-and-embedded-clock | serial-link-clocking-and-framing | requires | the four questions a serial link must answer (when to sample, where a unit starts, who it is for, whether it is corrupt) are established there; the SerDes is the gigabit answer to the first two |
| hs92 | serdes-and-embedded-clock | usb-signalling-and-speed-tiers | neighbour | USB 2.0's NRZI with bit stuffing is the same transition guarantee at lower cost; USB 3 moves to 8b/10b and then 128b/132b |
| hs93 | serdes-and-embedded-clock | ethernet-mac-phy-split | neighbour | SGMII and 1000BASE-X carry Ethernet over an 8b/10b SerDes |
| hs98 | pcie-lanes-links-and-layers | layering-and-abstraction | requires | the three-layer stack is the layering principle applied to a bus; why each function sits where it does is that principle |
| hs99 | pcie-lanes-links-and-layers | data-link-layer | neighbour | PCIe's data link layer does what the OSI layer does: framing, error detection, hop-by-hop retry |
| hs100 | pcie-lanes-links-and-layers | physical-layer | neighbour | the PCIe physical layer is an instance of the OSI physical layer: lanes, coding, electrical idle |
| hs101 | pcie-lanes-links-and-layers | sequence-numbers-and-acknowledgements | neighbour | PCIe's sequence-numbered TLPs with ACK/NAK are the transport subject's machinery one hop long |
| hs102 | pcie-lanes-links-and-layers | protocol-data-unit | neighbour | a TLP wrapped by the data link layer's sequence number and LCRC is a PDU inside a PDU |
| hs105 | pcie-lanes-links-and-layers | layering-and-abstraction | same_principle (layering-and-abstraction) | the transaction, data link and physical layers each see only their neighbours, so the electrical generations changed five times under an unchanged software model |
| hs106 | pcie-lanes-links-and-layers | sliding-window-flow-control | same_principle (sliding-window-flow-control) | credit-based flow control is a window: the receiver advertises buffer space, the sender stops when credits run out, and credit returns reopen the window |
| hs109 | pcie-link-training-and-generations | ethernet-auto-negotiation | neighbour | Ethernet auto-negotiation is the same job (agree speed and mode from a common lowest rate) by a different mechanism |
| hs115 | pcie-ac-coupling-and-reference-clock | ethernet-magnetics-and-isolation | neighbour | Ethernet's transformer does the same DC-decoupling job for a pair by magnetic rather than capacitive means |
| hs117 | pcie-ac-coupling-and-reference-clock | spectrum-analyser-measurements | neighbour | spread-spectrum clocking is seen on a spectrum analyser as a 9 dB lower peak smeared over a band |
| hs119 | ddr-fly-by-length-matching-and-odt | ddr-signalling-and-training | requires | the strobe, the training steps and the interface's reason for being are there; this concept is the board that makes them work |
| hs124 | ddr-fly-by-length-matching-and-odt | sdram-command-protocol-and-timing | neighbour | the timing parameters the board must leave room for |
| hs127 | ibis-models-and-channel-simulation | s-parameters-return-loss-and-vswr | neighbour | a channel is handed to the simulator as S-parameters (a Touchstone file), the RF subject's description of a block by its ports |
| hs128 | ibis-models-and-channel-simulation | vector-network-analyser | neighbour | the measured S-parameters of a channel come from the VNA |
| hs132 | ibis-models-and-channel-simulation | layering-and-abstraction | same_principle (layering-and-abstraction) | a buffer described only by its pin behaviour, with the circuit hidden, is abstraction by interface: it composes with any channel and any simulator |
| hs135 | tdr-and-oscilloscope-bandwidth | vector-network-analyser | neighbour | the VNA measures the same reflection in the frequency domain; the two are Fourier pairs |
| hs136 | tdr-and-oscilloscope-bandwidth | s-parameters-return-loss-and-vswr | neighbour | a TDR step is S11 in the time domain; a 10 percent impedance step is a small return loss |
| hs140 | tdr-and-oscilloscope-bandwidth | maximum-power-transfer | same_principle (maximum-power-transfer) | a TDR reads the same reflection coefficient that the matched-load condition sets to zero; reading reflections to find a mismatch is the principle used as a probe |
| hs141 | physical-layer | edge-rate-versus-margin | neighbour | the high-speed subject's root: how this layer's promise degrades as edges get faster |
| hs142 | i2c-bus-capacitance-speed-limit | edge-rate-versus-margin | neighbour | both are speed limits set by the wire's physics; there the RC rise time, here the edge against the trace |
| hs143 | termination-as-impedance-matching | reflections-and-termination-schemes | neighbour | the board-level version with the reflection coefficient, the four circuit forms and on-die termination |
| hs144 | maximum-power-transfer | reflections-and-termination-schemes | same_principle (maximum-power-transfer) | the matched termination that absorbs an edge is the matched load that takes all the available power |
| hs145 | maximum-power-transfer | tdr-and-oscilloscope-bandwidth | same_principle (maximum-power-transfer) | a TDR reads the reflection coefficient this principle sets to zero; it uses mismatch as a probe |
| hs146 | s-parameters-return-loss-and-vswr | tdr-and-oscilloscope-bandwidth | neighbour | the TDR is S11 in the time domain; the two are Fourier pairs |
| hs147 | s-parameters-return-loss-and-vswr | ibis-models-and-channel-simulation | neighbour | a Touchstone S-parameter file is how a board channel is handed to a signal-integrity simulator |
| hs148 | s-parameters-return-loss-and-vswr | characteristic-impedance-and-stackup | neighbour | a trace off its target impedance is return loss on a VNA; the board subject names the geometry that sets it |
| hs149 | vector-network-analyser | tdr-and-oscilloscope-bandwidth | neighbour | the time-domain instrument for the same reflection; modern VNAs offer a TDR mode |
| hs150 | vector-network-analyser | ibis-models-and-channel-simulation | neighbour | the measured S-parameters that feed channel simulation come from the VNA |
| hs151 | differential-signalling | differential-pair-coupling-and-intra-pair-skew | neighbour | the board-level pair: odd-mode impedance, coupling and the skew that converts signal to common mode |
| hs152 | ethernet-magnetics-and-isolation | pcie-ac-coupling-and-reference-clock | neighbour | the capacitor does for a PCIe lane what the transformer does for an Ethernet pair: passes edges, blocks DC |
| hs153 | ethernet-magnetics-and-isolation | differential-pair-coupling-and-intra-pair-skew | neighbour | the common-mode choke absorbs the common-mode current that intra-pair skew manufactures |
| hs154 | usb-signalling-and-speed-tiers | serdes-and-embedded-clock | neighbour | USB 2.0's NRZI with bit stuffing and USB 3's 8b/10b and 128b/132b are the transition guarantees this concept explains |
| hs155 | usb-signalling-and-speed-tiers | equalisation-de-emphasis-ctle-dfe | neighbour | SuperSpeed pairs carry the same de-emphasis and receiver equalisation |
| hs156 | ethernet-mac-phy-split | source-synchronous-clocking | same_principle (source-synchronous-clocking) | RGMII forwards a clock with its data and needs a 2 ns delay to centre it: the source-synchronous principle with its skew term made explicit |
| hs157 | ethernet-mac-phy-split | serdes-and-embedded-clock | neighbour | SGMII carries the MAC-PHY link over an 8b/10b SerDes lane |
| hs158 | spi-bus | source-synchronous-clocking | same_principle (source-synchronous-clocking) | the controller drives SCK along with the data, so the slave samples against a clock that travelled with the bits; the low-speed instance of the principle |
| hs159 | ddr-signalling-and-training | source-synchronous-clocking | same_principle (source-synchronous-clocking) | the per-byte strobe launched with the data is the principle; training absorbs what matching cannot |
| hs160 | ddr-signalling-and-training | ddr-fly-by-length-matching-and-odt | neighbour | the board side this concept's c5 reserves for the high-speed subject: topology, terminations and the derivation of the matching rules |
| hs161 | sdram-command-protocol-and-timing | setup-hold-and-flight-time | neighbour | tDS and tDH are the setup and hold terms of the board timing budget at the SDRAM pin |
| hs162 | serial-link-clocking-and-framing | serdes-and-embedded-clock | neighbour | the gigabit answer to the first two of the four questions: clock recovered from the data, framing by comma or sync header |
| hs163 | layering-and-abstraction | pcie-lanes-links-and-layers | same_principle (layering-and-abstraction) | the PCIe transaction, data link and physical layers each see only their neighbours; the electrical layer changed five times under one software model |
| hs164 | layering-and-abstraction | ibis-models-and-channel-simulation | same_principle (layering-and-abstraction) | a buffer described only by its pin behaviour so that it composes with any channel is abstraction by interface |
| hs165 | sliding-window-flow-control | pcie-lanes-links-and-layers | same_principle (sliding-window-flow-control) | PCIe's credit-based flow control is a receiver-advertised window applied one hop at a time |
| hs166 | sequence-numbers-and-acknowledgements | pcie-lanes-links-and-layers | neighbour | PCIe's data link layer numbers TLPs and ACKs or NAKs them, the same machinery one hop long |
| hs167 | data-link-layer | pcie-lanes-links-and-layers | neighbour | PCIe's data link layer is an instance: framing, a 32-bit CRC and hop-by-hop retry |
| hs168 | ethernet-auto-negotiation | pcie-link-training-and-generations | neighbour | the same job, agreeing speed and mode from a rate every generation shares, by a different mechanism |
| hs169 | noise-adds-in-quadrature | jitter-random-and-deterministic | same_principle (noise-adds-in-quadrature) | random jitter from independent sources adds as root-sum-square; deterministic jitter adds linearly |
| hs170 | evm-and-ber | eye-diagram-bathtub-and-ber | neighbour | the eye and bathtub are the binary-link cousins of the constellation and EVM; BER is the shared measure |
| hs171 | pcb-and-chip-antennas | return-current-and-reference-plane | neighbour | the ground-plane dependence of a small antenna is the same fact: the plane is the other half of the circuit |
| hs172 | spectrum-analyser-measurements | pcie-ac-coupling-and-reference-clock | neighbour | spread-spectrum clocking shows on the analyser as a peak about 9 dB lower smeared over a band |

## Suggested merges and reclassifications

No existing concept duplicates a new one. Four overlaps were checked:

1. **`reflections-and-termination-schemes` versus `termination-as-impedance-matching` (embedded-interfaces).** No merge: the existing principle explains why a matched resistor absorbs a wave and gives the cable and bus cases (RS-485, CAN, USB, Ethernet); the new concept adds the reflection coefficient, the four circuit forms (series, parallel, Thevenin, AC) and on-die termination. The new one `requires` the old one. If the user prefers one node, the existing concept could absorb the four schemes as two extra criteria, but it is already at five points.
2. **`differential-pair-coupling-and-intra-pair-skew` versus `differential-signalling` (embedded-interfaces).** No merge: the existing principle is common-mode rejection on cables; the new concept is the board-level pair (odd-mode and differential impedance, tight versus loose coupling, fibre-weave skew and mode conversion). `requires` from new to old.
3. **`ddr-fly-by-length-matching-and-odt` versus `ddr-signalling-and-training` (memory-technologies).** Partial overlap: the existing concept's c3 and c4 already name fly-by, write levelling, 40/80 ohm and the training steps. The new concept takes the board side (why fly-by beats a balanced tree, what each termination does electrically, how the ps budgets are derived and why length matching is done in stripline-equivalent length) and leaves the training steps to the existing one. The existing file's c5 explicitly reserves signal integrity for this subject. Suggested edit to the existing concept, if the user wants it: none required; a `neighbour` link in each direction is proposed instead.
4. **`eye-diagram-bathtub-and-ber` versus `evm-and-ber` (rf-engineering).** No merge: EVM is a constellation measure for modulated radio; the eye and bathtub are the binary-link equivalents, and BER is shared vocabulary. Linked as `neighbour` both ways.

Optional intra-subject merges if the user wants fewer, bigger nodes: `return-path-discontinuities` could fold into `return-current-and-reference-plane` as two extra criteria (kept separate because the brief asks for the failure mode and because the principle is already at four points); `pcie-ac-coupling-and-reference-clock` could fold into `pcie-lanes-links-and-layers` (kept separate because the clocking architectures and SSC are a two-minute topic of their own).

No reclassification of existing concepts is proposed. One naming note: the existing `termination-as-impedance-matching` and `differential-signalling` concepts both say in their Notes that a high-speed subject should link rather than duplicate; this proposal does that.

## Criteria notes and what could not be sourced well

- **ADI MT-094** (microstrip and stripline formulas, delay per inch, the transmission-line rule) timed out on both analog.com hosts. `transmission-line-critical-length` c2 and `characteristic-impedance-and-stackup` c2 therefore rest on the Wikipedia microstrip page and on the Intel AN 958 formula and the NI/Micron one-sixth rule as reported by the search index; marked `thin` where the search summary is the only support (the one-sixth rule and the ps/in figures).
- **Termination schemes.** Altera's layout chapter and AN 224 were not reachable. `reflections-and-termination-schemes` c2 and c3 rest on the Altium article, the Q-Tech note and the search index's summary of a termination application note (the 100 mA parallel-termination figure, the Thevenin resistor rule, the AC time-constant rule); corroborated by TI's DDR4 guide for ODT, VTT and the AC-terminated clock. Solid in substance; the per-scheme numbers are marked `thin`.
- **Henry Ott's mixed-signal article** (HTTP 403) is replaced by Archambeault's IEEE EMC newsletter column; the In Compliance frequency-split percentages and the 17 dB slot case are from the search index only (`thin`).
- **Crosstalk physics.** The NEXT-saturates / FEXT-grows-with-length statements and the 3H rule are from the search index's summary of three secondary sites, not a fetched page; the Altium article confirms the Lm/Cm mechanism, the FEXT sign and the stripline result. `crosstalk-and-guard-traces` c2 is marked `thin`. The In Compliance guard-trace measurements (HTTP 403) would have given dB figures; Johnson's article gives the argument without numbers.
- **Loss numbers.** Intel AN 528 (loss tangent values, fibre-weave skew in ps/in, the 1 GHz crossover) was blocked; `conductor-and-dielectric-loss` c3 uses the Wikipedia copper skin-depth figures and the loss-tangent definition, and the FR-4 versus low-loss loss-tangent values (about 0.02 versus 0.002 to 0.004) and the crossover frequency are practice, marked `thin`. Per-generation PCIe insertion-loss budgets (about 22, 28, 36 dB for Gen 3, 4, 5) are from memory and are stated only in a Notes section, not in a criterion.
- **Jitter.** The Keysight dual-Dirac paper was behind a login wall; the TJ(BER) = DJ + 2 Q RJ relation with Q about 7.03 at 1e-12 is cited as `thin` in `jitter-random-and-deterministic` c3. The Tektronix primer carries the decomposition, the bathtub and the 26 percent example.
- **Oscilloscope rise-time error.** The quadrature combination of signal and scope rise times (3.5 ns edge: 41 percent error on a 100 MHz scope, 2 percent on 500 MHz) is from a Siglent note surfaced by the search; `thin` in `tdr-and-oscilloscope-bandwidth` c3.
- **IBIS-AMI.** The cookbook predates AMI; the description of AMI models as vendor-supplied executable equalisation and CDR models run against a Touchstone channel rests on the ibis.org version history plus practice, `thin` in `ibis-models-and-channel-simulation` c4.
- **PCIe AC-coupling range** (75 to 265 nF Gen 1/2, 176 to 265 nF Gen 3) is from TI's SPRACP4A table (175/220/265) and a TI forum answer quoting the base specification (fetch returned 403; quoted via the search index); the specification clause number is unverified. `thin` for the Gen 1/2 lower bound.
- **PCIe LTSSM** rests on the GRL blog (secondary) with the Wikipedia article for the layer structure; the base specification is members-only.
- **Micron TN-40-40** (DDR4 point-to-point) was blocked; the DDR board concept uses TI SPRACU1 and the Micron DDR4 datasheet already cached under `sources/memory-technologies/`.
- **Source-synchronous numbers** come from a trade-press article built around a TI part (secondary); the equations are standard.

## Validation

`coach validate` (`.venv/Scripts/python.exe -m coachkit.cli validate`): all records valid after the final generation (the hook also validated each concept file, the links file, this proposal and the graph review as they were written). `coach graph check`: no cycle; no dangling wikilink and no missing link from any high-speed-digital-design file (the dangling targets it lists belong to the power-electronics-and-protection files being written in parallel, whose remaining concepts had not yet been created at the time of the check). The combined `requires` graph (every existing concept file's `requires` list, confirmed or proposed, plus the 36 proposed `requires` edges here) was walked for cycles by the generating script: none. Every criterion `source` path resolves to a cached file under `sources/high-speed-digital-design/` or, where an existing subject's cached source is reused (TI SLLA272D, TI SNLA187, Beyond Logic, Micron DDR4 datasheet, Keysight AN 1287-1), under that subject's `sources/` directory.
