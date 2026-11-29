---
subject: high-speed-digital-design
date: '2026-10-12'
trigger: add-subject
decisions:
- kind: concept
  what: edge-rate-versus-margin
  decision: approved
  note: 'Edge rate against margin: rise time, not clock rate, sets the problem (principle, solid)'
- kind: concept
  what: transmission-line-critical-length
  decision: approved
  note: 'When a trace becomes a transmission line: electrical length and the critical length rule (mechanism, solid)'
- kind: concept
  what: characteristic-impedance-and-stackup
  decision: approved
  note: 'Characteristic impedance: what the trace geometry and the dielectric set (definition, solid)'
- kind: concept
  what: reflections-and-termination-schemes
  decision: approved
  note: 'Reflections and the termination schemes: series, parallel, Thevenin and AC (mechanism, solid)'
- kind: concept
  what: return-current-and-reference-plane
  decision: approved
  note: 'The return path: current returns under the signal at high frequency (principle, solid)'
- kind: concept
  what: return-path-discontinuities
  decision: approved
  note: 'Return-path discontinuities: slots, splits and layer changes (failure_mode, solid)'
- kind: concept
  what: crosstalk-and-guard-traces
  decision: approved
  note: 'Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail (failure_mode, solid)'
- kind: concept
  what: conductor-and-dielectric-loss
  decision: approved
  note: 'Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency (mechanism, solid)'
- kind: concept
  what: equalisation-de-emphasis-ctle-dfe
  decision: approved
  note: 'Equalisation as a black box: de-emphasis, CTLE and DFE (mechanism, solid)'
- kind: concept
  what: setup-hold-and-flight-time
  decision: approved
  note: 'Setup, hold and flight time: the common-clock timing budget (mechanism, solid)'
- kind: concept
  what: source-synchronous-clocking
  decision: approved
  note: 'Source-synchronous clocking: send the clock with the data (principle, solid)'
- kind: concept
  what: skew-and-length-matching
  decision: approved
  note: 'Skew and length matching: why the rules are what they are (trade_off, solid)'
- kind: concept
  what: jitter-random-and-deterministic
  decision: approved
  note: 'Jitter: random, deterministic and total jitter at a BER (definition, solid)'
- kind: concept
  what: eye-diagram-bathtub-and-ber
  decision: approved
  note: Eye diagrams, bathtub curves and BER (tool, solid)
- kind: concept
  what: differential-pair-coupling-and-intra-pair-skew
  decision: approved
  note: 'Differential pairs on a board: coupling, differential impedance and intra-pair skew (mechanism, solid)'
- kind: concept
  what: serdes-and-embedded-clock
  decision: approved
  note: 'SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery (mechanism, solid)'
- kind: concept
  what: pcie-lanes-links-and-layers
  decision: approved
  note: 'PCIe: lanes, links and the three-layer stack (protocol, solid)'
- kind: concept
  what: pcie-link-training-and-generations
  decision: approved
  note: PCIe link training, equalisation and the generations (protocol, solid)
- kind: concept
  what: pcie-ac-coupling-and-reference-clock
  decision: approved
  note: 'PCIe electrical details: AC-coupling capacitors and the 100 MHz reference clock (component, solid)'
- kind: concept
  what: ddr-fly-by-length-matching-and-odt
  decision: approved
  note: 'DDR board design: fly-by, length matching and on-die termination (mechanism, solid)'
- kind: concept
  what: ibis-models-and-channel-simulation
  decision: approved
  note: 'Simulating the channel: IBIS models, S-parameter channels and IBIS-AMI (tool, solid)'
- kind: concept
  what: tdr-and-oscilloscope-bandwidth
  decision: approved
  note: 'Measuring the channel: TDR and the oscilloscope bandwidth rule (tool, solid)'
- kind: link
  what: hs1
  decision: approved
  note: edge-rate-versus-margin -> physical-layer (requires)
- kind: link
  what: hs2
  decision: approved
  note: edge-rate-versus-margin -> transmission-line-critical-length (neighbour)
- kind: link
  what: hs3
  decision: approved
  note: edge-rate-versus-margin -> conductor-and-dielectric-loss (neighbour)
- kind: link
  what: hs4
  decision: approved
  note: edge-rate-versus-margin -> tdr-and-oscilloscope-bandwidth (neighbour)
- kind: link
  what: hs5
  decision: approved
  note: edge-rate-versus-margin -> i2c-bus-capacitance-speed-limit (neighbour)
- kind: link
  what: hs6
  decision: approved
  note: transmission-line-critical-length -> edge-rate-versus-margin (requires)
- kind: link
  what: hs7
  decision: approved
  note: transmission-line-critical-length -> characteristic-impedance-and-stackup (neighbour)
- kind: link
  what: hs8
  decision: approved
  note: transmission-line-critical-length -> reflections-and-termination-schemes (neighbour)
- kind: link
  what: hs9
  decision: approved
  note: transmission-line-critical-length -> termination-as-impedance-matching (neighbour)
- kind: link
  what: hs10
  decision: approved
  note: transmission-line-critical-length -> setup-hold-and-flight-time (neighbour)
- kind: link
  what: hs11
  decision: approved
  note: characteristic-impedance-and-stackup -> transmission-line-critical-length (requires)
- kind: link
  what: hs12
  decision: approved
  note: characteristic-impedance-and-stackup -> return-current-and-reference-plane (neighbour)
- kind: link
  what: hs13
  decision: approved
  note: characteristic-impedance-and-stackup -> differential-pair-coupling-and-intra-pair-skew (neighbour)
- kind: link
  what: hs14
  decision: approved
  note: characteristic-impedance-and-stackup -> s-parameters-return-loss-and-vswr (neighbour)
- kind: link
  what: hs15
  decision: approved
  note: characteristic-impedance-and-stackup -> tdr-and-oscilloscope-bandwidth (neighbour)
- kind: link
  what: hs16
  decision: approved
  note: reflections-and-termination-schemes -> characteristic-impedance-and-stackup (requires)
- kind: link
  what: hs17
  decision: approved
  note: reflections-and-termination-schemes -> termination-as-impedance-matching (requires)
- kind: link
  what: hs18
  decision: approved
  note: reflections-and-termination-schemes -> s-parameters-return-loss-and-vswr (neighbour)
- kind: link
  what: hs19
  decision: approved
  note: reflections-and-termination-schemes -> tdr-and-oscilloscope-bandwidth (neighbour)
- kind: link
  what: hs20
  decision: approved
  note: reflections-and-termination-schemes -> ddr-fly-by-length-matching-and-odt (neighbour)
- kind: link
  what: hs21
  decision: approved
  note: reflections-and-termination-schemes -> ibis-models-and-channel-simulation (neighbour)
- kind: link
  what: hs22
  decision: approved
  note: reflections-and-termination-schemes -> maximum-power-transfer (same_principle, principle maximum-power-transfer)
- kind: link
  what: hs23
  decision: approved
  note: return-current-and-reference-plane -> transmission-line-critical-length (requires)
- kind: link
  what: hs24
  decision: approved
  note: return-current-and-reference-plane -> characteristic-impedance-and-stackup (neighbour)
- kind: link
  what: hs25
  decision: approved
  note: return-current-and-reference-plane -> return-path-discontinuities (neighbour)
- kind: link
  what: hs26
  decision: approved
  note: return-current-and-reference-plane -> crosstalk-and-guard-traces (neighbour)
- kind: link
  what: hs27
  decision: approved
  note: return-current-and-reference-plane -> pcb-and-chip-antennas (neighbour)
- kind: link
  what: hs28
  decision: approved
  note: return-path-discontinuities -> return-current-and-reference-plane (requires)
- kind: link
  what: hs29
  decision: approved
  note: return-path-discontinuities -> crosstalk-and-guard-traces (causes)
- kind: link
  what: hs30
  decision: approved
  note: return-path-discontinuities -> ddr-fly-by-length-matching-and-odt (neighbour)
- kind: link
  what: hs31
  decision: approved
  note: return-path-discontinuities -> differential-pair-coupling-and-intra-pair-skew (neighbour)
- kind: link
  what: hs32
  decision: approved
  note: return-path-discontinuities -> characteristic-impedance-and-stackup (neighbour)
- kind: link
  what: hs33
  decision: approved
  note: crosstalk-and-guard-traces -> return-current-and-reference-plane (requires)
- kind: link
  what: hs34
  decision: approved
  note: crosstalk-and-guard-traces -> edge-rate-versus-margin (requires)
- kind: link
  what: hs35
  decision: approved
  note: crosstalk-and-guard-traces -> jitter-random-and-deterministic (causes)
- kind: link
  what: hs36
  decision: approved
  note: crosstalk-and-guard-traces -> differential-pair-coupling-and-intra-pair-skew (neighbour)
- kind: link
  what: hs37
  decision: approved
  note: crosstalk-and-guard-traces -> differential-signalling (neighbour)
- kind: link
  what: hs38
  decision: approved
  note: crosstalk-and-guard-traces -> return-path-discontinuities (neighbour)
- kind: link
  what: hs39
  decision: approved
  note: crosstalk-and-guard-traces -> ddr-fly-by-length-matching-and-odt (neighbour)
- kind: link
  what: hs40
  decision: approved
  note: conductor-and-dielectric-loss -> edge-rate-versus-margin (requires)
- kind: link
  what: hs41
  decision: approved
  note: conductor-and-dielectric-loss -> characteristic-impedance-and-stackup (requires)
- kind: link
  what: hs42
  decision: approved
  note: conductor-and-dielectric-loss -> equalisation-de-emphasis-ctle-dfe (causes)
- kind: link
  what: hs43
  decision: approved
  note: conductor-and-dielectric-loss -> eye-diagram-bathtub-and-ber (neighbour)
- kind: link
  what: hs44
  decision: approved
  note: conductor-and-dielectric-loss -> jitter-random-and-deterministic (neighbour)
- kind: link
  what: hs45
  decision: approved
  note: conductor-and-dielectric-loss -> differential-pair-coupling-and-intra-pair-skew (neighbour)
- kind: link
  what: hs46
  decision: approved
  note: conductor-and-dielectric-loss -> pcie-link-training-and-generations (neighbour)
- kind: link
  what: hs47
  decision: approved
  note: equalisation-de-emphasis-ctle-dfe -> conductor-and-dielectric-loss (requires)
- kind: link
  what: hs48
  decision: approved
  note: equalisation-de-emphasis-ctle-dfe -> serdes-and-embedded-clock (requires)
- kind: link
  what: hs49
  decision: approved
  note: equalisation-de-emphasis-ctle-dfe -> pcie-link-training-and-generations (neighbour)
- kind: link
  what: hs50
  decision: approved
  note: equalisation-de-emphasis-ctle-dfe -> usb-signalling-and-speed-tiers (neighbour)
- kind: link
  what: hs51
  decision: approved
  note: equalisation-de-emphasis-ctle-dfe -> ibis-models-and-channel-simulation (neighbour)
- kind: link
  what: hs52
  decision: approved
  note: equalisation-de-emphasis-ctle-dfe -> eye-diagram-bathtub-and-ber (neighbour)
- kind: link
  what: hs53
  decision: approved
  note: setup-hold-and-flight-time -> transmission-line-critical-length (requires)
- kind: link
  what: hs54
  decision: approved
  note: setup-hold-and-flight-time -> source-synchronous-clocking (neighbour)
- kind: link
  what: hs55
  decision: approved
  note: setup-hold-and-flight-time -> skew-and-length-matching (neighbour)
- kind: link
  what: hs56
  decision: approved
  note: setup-hold-and-flight-time -> jitter-random-and-deterministic (neighbour)
- kind: link
  what: hs57
  decision: approved
  note: setup-hold-and-flight-time -> sdram-command-protocol-and-timing (neighbour)
- kind: link
  what: hs58
  decision: approved
  note: setup-hold-and-flight-time -> spi-clock-polarity-and-phase (neighbour)
- kind: link
  what: hs59
  decision: approved
  note: source-synchronous-clocking -> setup-hold-and-flight-time (requires)
- kind: link
  what: hs60
  decision: approved
  note: source-synchronous-clocking -> ddr-signalling-and-training (neighbour)
- kind: link
  what: hs61
  decision: approved
  note: source-synchronous-clocking -> spi-bus (neighbour)
- kind: link
  what: hs62
  decision: approved
  note: source-synchronous-clocking -> ethernet-mac-phy-split (neighbour)
- kind: link
  what: hs63
  decision: approved
  note: source-synchronous-clocking -> serdes-and-embedded-clock (neighbour)
- kind: link
  what: hs64
  decision: approved
  note: source-synchronous-clocking -> skew-and-length-matching (neighbour)
- kind: link
  what: hs65
  decision: approved
  note: skew-and-length-matching -> source-synchronous-clocking (requires)
- kind: link
  what: hs66
  decision: approved
  note: skew-and-length-matching -> transmission-line-critical-length (requires)
- kind: link
  what: hs67
  decision: approved
  note: skew-and-length-matching -> differential-pair-coupling-and-intra-pair-skew (neighbour)
- kind: link
  what: hs68
  decision: approved
  note: skew-and-length-matching -> ddr-fly-by-length-matching-and-odt (neighbour)
- kind: link
  what: hs69
  decision: approved
  note: skew-and-length-matching -> pcie-lanes-links-and-layers (neighbour)
- kind: link
  what: hs70
  decision: approved
  note: skew-and-length-matching -> ddr-signalling-and-training (neighbour)
- kind: link
  what: hs71
  decision: approved
  note: jitter-random-and-deterministic -> setup-hold-and-flight-time (requires)
- kind: link
  what: hs72
  decision: approved
  note: jitter-random-and-deterministic -> eye-diagram-bathtub-and-ber (neighbour)
- kind: link
  what: hs73
  decision: approved
  note: jitter-random-and-deterministic -> serdes-and-embedded-clock (neighbour)
- kind: link
  what: hs74
  decision: approved
  note: jitter-random-and-deterministic -> pcie-ac-coupling-and-reference-clock (neighbour)
- kind: link
  what: hs75
  decision: approved
  note: jitter-random-and-deterministic -> conductor-and-dielectric-loss (neighbour)
- kind: link
  what: hs76
  decision: approved
  note: jitter-random-and-deterministic -> noise-adds-in-quadrature (same_principle, principle noise-adds-in-quadrature)
- kind: link
  what: hs77
  decision: approved
  note: eye-diagram-bathtub-and-ber -> jitter-random-and-deterministic (requires)
- kind: link
  what: hs78
  decision: approved
  note: eye-diagram-bathtub-and-ber -> conductor-and-dielectric-loss (requires)
- kind: link
  what: hs79
  decision: approved
  note: eye-diagram-bathtub-and-ber -> evm-and-ber (neighbour)
- kind: link
  what: hs80
  decision: approved
  note: eye-diagram-bathtub-and-ber -> equalisation-de-emphasis-ctle-dfe (neighbour)
- kind: link
  what: hs81
  decision: approved
  note: eye-diagram-bathtub-and-ber -> tdr-and-oscilloscope-bandwidth (neighbour)
- kind: link
  what: hs82
  decision: approved
  note: eye-diagram-bathtub-and-ber -> pcie-link-training-and-generations (neighbour)
- kind: link
  what: hs83
  decision: approved
  note: differential-pair-coupling-and-intra-pair-skew -> differential-signalling (requires)
- kind: link
  what: hs84
  decision: approved
  note: differential-pair-coupling-and-intra-pair-skew -> characteristic-impedance-and-stackup (requires)
- kind: link
  what: hs85
  decision: approved
  note: differential-pair-coupling-and-intra-pair-skew -> skew-and-length-matching (neighbour)
- kind: link
  what: hs86
  decision: approved
  note: differential-pair-coupling-and-intra-pair-skew -> crosstalk-and-guard-traces (neighbour)
- kind: link
  what: hs87
  decision: approved
  note: differential-pair-coupling-and-intra-pair-skew -> usb-signalling-and-speed-tiers (neighbour)
- kind: link
  what: hs88
  decision: approved
  note: differential-pair-coupling-and-intra-pair-skew -> ethernet-magnetics-and-isolation (neighbour)
- kind: link
  what: hs89
  decision: approved
  note: differential-pair-coupling-and-intra-pair-skew -> return-path-discontinuities (neighbour)
- kind: link
  what: hs90
  decision: approved
  note: serdes-and-embedded-clock -> serial-link-clocking-and-framing (requires)
- kind: link
  what: hs91
  decision: approved
  note: serdes-and-embedded-clock -> source-synchronous-clocking (requires)
- kind: link
  what: hs92
  decision: approved
  note: serdes-and-embedded-clock -> usb-signalling-and-speed-tiers (neighbour)
- kind: link
  what: hs93
  decision: approved
  note: serdes-and-embedded-clock -> ethernet-mac-phy-split (neighbour)
- kind: link
  what: hs94
  decision: approved
  note: serdes-and-embedded-clock -> differential-pair-coupling-and-intra-pair-skew (neighbour)
- kind: link
  what: hs95
  decision: approved
  note: serdes-and-embedded-clock -> jitter-random-and-deterministic (neighbour)
- kind: link
  what: hs96
  decision: approved
  note: serdes-and-embedded-clock -> pcie-ac-coupling-and-reference-clock (neighbour)
- kind: link
  what: hs97
  decision: approved
  note: pcie-lanes-links-and-layers -> serdes-and-embedded-clock (requires)
- kind: link
  what: hs98
  decision: approved
  note: pcie-lanes-links-and-layers -> layering-and-abstraction (requires)
- kind: link
  what: hs99
  decision: approved
  note: pcie-lanes-links-and-layers -> data-link-layer (neighbour)
- kind: link
  what: hs100
  decision: approved
  note: pcie-lanes-links-and-layers -> physical-layer (neighbour)
- kind: link
  what: hs101
  decision: approved
  note: pcie-lanes-links-and-layers -> sequence-numbers-and-acknowledgements (neighbour)
- kind: link
  what: hs102
  decision: approved
  note: pcie-lanes-links-and-layers -> protocol-data-unit (neighbour)
- kind: link
  what: hs103
  decision: approved
  note: pcie-lanes-links-and-layers -> pcie-link-training-and-generations (neighbour)
- kind: link
  what: hs104
  decision: approved
  note: pcie-lanes-links-and-layers -> skew-and-length-matching (neighbour)
- kind: link
  what: hs105
  decision: approved
  note: pcie-lanes-links-and-layers -> layering-and-abstraction (same_principle, principle layering-and-abstraction)
- kind: link
  what: hs106
  decision: approved
  note: pcie-lanes-links-and-layers -> sliding-window-flow-control (same_principle, principle sliding-window-flow-control)
- kind: link
  what: hs107
  decision: approved
  note: pcie-link-training-and-generations -> pcie-lanes-links-and-layers (requires)
- kind: link
  what: hs108
  decision: approved
  note: pcie-link-training-and-generations -> equalisation-de-emphasis-ctle-dfe (requires)
- kind: link
  what: hs109
  decision: approved
  note: pcie-link-training-and-generations -> ethernet-auto-negotiation (neighbour)
- kind: link
  what: hs110
  decision: approved
  note: pcie-link-training-and-generations -> eye-diagram-bathtub-and-ber (neighbour)
- kind: link
  what: hs111
  decision: approved
  note: pcie-link-training-and-generations -> conductor-and-dielectric-loss (neighbour)
- kind: link
  what: hs112
  decision: approved
  note: pcie-link-training-and-generations -> pcie-ac-coupling-and-reference-clock (neighbour)
- kind: link
  what: hs113
  decision: approved
  note: pcie-ac-coupling-and-reference-clock -> pcie-lanes-links-and-layers (requires)
- kind: link
  what: hs114
  decision: approved
  note: pcie-ac-coupling-and-reference-clock -> serdes-and-embedded-clock (requires)
- kind: link
  what: hs115
  decision: approved
  note: pcie-ac-coupling-and-reference-clock -> ethernet-magnetics-and-isolation (neighbour)
- kind: link
  what: hs116
  decision: approved
  note: pcie-ac-coupling-and-reference-clock -> jitter-random-and-deterministic (neighbour)
- kind: link
  what: hs117
  decision: approved
  note: pcie-ac-coupling-and-reference-clock -> spectrum-analyser-measurements (neighbour)
- kind: link
  what: hs118
  decision: approved
  note: pcie-ac-coupling-and-reference-clock -> pcie-link-training-and-generations (neighbour)
- kind: link
  what: hs119
  decision: approved
  note: ddr-fly-by-length-matching-and-odt -> ddr-signalling-and-training (requires)
- kind: link
  what: hs120
  decision: approved
  note: ddr-fly-by-length-matching-and-odt -> reflections-and-termination-schemes (requires)
- kind: link
  what: hs121
  decision: approved
  note: ddr-fly-by-length-matching-and-odt -> skew-and-length-matching (requires)
- kind: link
  what: hs122
  decision: approved
  note: ddr-fly-by-length-matching-and-odt -> source-synchronous-clocking (neighbour)
- kind: link
  what: hs123
  decision: approved
  note: ddr-fly-by-length-matching-and-odt -> return-path-discontinuities (neighbour)
- kind: link
  what: hs124
  decision: approved
  note: ddr-fly-by-length-matching-and-odt -> sdram-command-protocol-and-timing (neighbour)
- kind: link
  what: hs125
  decision: approved
  note: ddr-fly-by-length-matching-and-odt -> crosstalk-and-guard-traces (neighbour)
- kind: link
  what: hs126
  decision: approved
  note: ibis-models-and-channel-simulation -> reflections-and-termination-schemes (requires)
- kind: link
  what: hs127
  decision: approved
  note: ibis-models-and-channel-simulation -> s-parameters-return-loss-and-vswr (neighbour)
- kind: link
  what: hs128
  decision: approved
  note: ibis-models-and-channel-simulation -> vector-network-analyser (neighbour)
- kind: link
  what: hs129
  decision: approved
  note: ibis-models-and-channel-simulation -> tdr-and-oscilloscope-bandwidth (neighbour)
- kind: link
  what: hs130
  decision: approved
  note: ibis-models-and-channel-simulation -> eye-diagram-bathtub-and-ber (neighbour)
- kind: link
  what: hs131
  decision: approved
  note: ibis-models-and-channel-simulation -> equalisation-de-emphasis-ctle-dfe (neighbour)
- kind: link
  what: hs132
  decision: approved
  note: ibis-models-and-channel-simulation -> layering-and-abstraction (same_principle, principle layering-and-abstraction)
- kind: link
  what: hs133
  decision: approved
  note: tdr-and-oscilloscope-bandwidth -> reflections-and-termination-schemes (requires)
- kind: link
  what: hs134
  decision: approved
  note: tdr-and-oscilloscope-bandwidth -> edge-rate-versus-margin (requires)
- kind: link
  what: hs135
  decision: approved
  note: tdr-and-oscilloscope-bandwidth -> vector-network-analyser (neighbour)
- kind: link
  what: hs136
  decision: approved
  note: tdr-and-oscilloscope-bandwidth -> s-parameters-return-loss-and-vswr (neighbour)
- kind: link
  what: hs137
  decision: approved
  note: tdr-and-oscilloscope-bandwidth -> characteristic-impedance-and-stackup (neighbour)
- kind: link
  what: hs138
  decision: approved
  note: tdr-and-oscilloscope-bandwidth -> ibis-models-and-channel-simulation (neighbour)
- kind: link
  what: hs139
  decision: approved
  note: tdr-and-oscilloscope-bandwidth -> eye-diagram-bathtub-and-ber (neighbour)
- kind: link
  what: hs140
  decision: approved
  note: tdr-and-oscilloscope-bandwidth -> maximum-power-transfer (same_principle, principle maximum-power-transfer)
- kind: link
  what: hs141
  decision: approved
  note: physical-layer -> edge-rate-versus-margin (neighbour)
- kind: link
  what: hs142
  decision: approved
  note: i2c-bus-capacitance-speed-limit -> edge-rate-versus-margin (neighbour)
- kind: link
  what: hs143
  decision: approved
  note: termination-as-impedance-matching -> reflections-and-termination-schemes (neighbour)
- kind: link
  what: hs144
  decision: approved
  note: maximum-power-transfer -> reflections-and-termination-schemes (same_principle, principle maximum-power-transfer)
- kind: link
  what: hs145
  decision: approved
  note: maximum-power-transfer -> tdr-and-oscilloscope-bandwidth (same_principle, principle maximum-power-transfer)
- kind: link
  what: hs146
  decision: approved
  note: s-parameters-return-loss-and-vswr -> tdr-and-oscilloscope-bandwidth (neighbour)
- kind: link
  what: hs147
  decision: approved
  note: s-parameters-return-loss-and-vswr -> ibis-models-and-channel-simulation (neighbour)
- kind: link
  what: hs148
  decision: approved
  note: s-parameters-return-loss-and-vswr -> characteristic-impedance-and-stackup (neighbour)
- kind: link
  what: hs149
  decision: approved
  note: vector-network-analyser -> tdr-and-oscilloscope-bandwidth (neighbour)
- kind: link
  what: hs150
  decision: approved
  note: vector-network-analyser -> ibis-models-and-channel-simulation (neighbour)
- kind: link
  what: hs151
  decision: approved
  note: differential-signalling -> differential-pair-coupling-and-intra-pair-skew (neighbour)
- kind: link
  what: hs152
  decision: approved
  note: ethernet-magnetics-and-isolation -> pcie-ac-coupling-and-reference-clock (neighbour)
- kind: link
  what: hs153
  decision: approved
  note: ethernet-magnetics-and-isolation -> differential-pair-coupling-and-intra-pair-skew (neighbour)
- kind: link
  what: hs154
  decision: approved
  note: usb-signalling-and-speed-tiers -> serdes-and-embedded-clock (neighbour)
- kind: link
  what: hs155
  decision: approved
  note: usb-signalling-and-speed-tiers -> equalisation-de-emphasis-ctle-dfe (neighbour)
- kind: link
  what: hs156
  decision: approved
  note: ethernet-mac-phy-split -> source-synchronous-clocking (same_principle, principle source-synchronous-clocking)
- kind: link
  what: hs157
  decision: approved
  note: ethernet-mac-phy-split -> serdes-and-embedded-clock (neighbour)
- kind: link
  what: hs158
  decision: approved
  note: spi-bus -> source-synchronous-clocking (same_principle, principle source-synchronous-clocking)
- kind: link
  what: hs159
  decision: approved
  note: ddr-signalling-and-training -> source-synchronous-clocking (same_principle, principle source-synchronous-clocking)
- kind: link
  what: hs160
  decision: approved
  note: ddr-signalling-and-training -> ddr-fly-by-length-matching-and-odt (neighbour)
- kind: link
  what: hs161
  decision: approved
  note: sdram-command-protocol-and-timing -> setup-hold-and-flight-time (neighbour)
- kind: link
  what: hs162
  decision: approved
  note: serial-link-clocking-and-framing -> serdes-and-embedded-clock (neighbour)
- kind: link
  what: hs163
  decision: approved
  note: layering-and-abstraction -> pcie-lanes-links-and-layers (same_principle, principle layering-and-abstraction)
- kind: link
  what: hs164
  decision: approved
  note: layering-and-abstraction -> ibis-models-and-channel-simulation (same_principle, principle layering-and-abstraction)
- kind: link
  what: hs165
  decision: approved
  note: sliding-window-flow-control -> pcie-lanes-links-and-layers (same_principle, principle sliding-window-flow-control)
- kind: link
  what: hs166
  decision: approved
  note: sequence-numbers-and-acknowledgements -> pcie-lanes-links-and-layers (neighbour)
- kind: link
  what: hs167
  decision: approved
  note: data-link-layer -> pcie-lanes-links-and-layers (neighbour)
- kind: link
  what: hs168
  decision: approved
  note: ethernet-auto-negotiation -> pcie-link-training-and-generations (neighbour)
- kind: link
  what: hs169
  decision: approved
  note: noise-adds-in-quadrature -> jitter-random-and-deterministic (same_principle, principle noise-adds-in-quadrature)
- kind: link
  what: hs170
  decision: approved
  note: evm-and-ber -> eye-diagram-bathtub-and-ber (neighbour)
- kind: link
  what: hs171
  decision: approved
  note: pcb-and-chip-antennas -> return-current-and-reference-plane (neighbour)
- kind: link
  what: hs172
  decision: approved
  note: spectrum-analyser-measurements -> pcie-ac-coupling-and-reference-clock (neighbour)
- kind: merge
  what: reflections-and-termination-schemes vs termination-as-impedance-matching
  decision: rejected
  note: no merge proposed; new requires old; optional fold of the four schemes into the existing concept if the user wants
    one node kept as the researcher recommended; blanket approval 2026-10-12
- kind: merge
  what: differential-pair-coupling-and-intra-pair-skew vs differential-signalling
  decision: rejected
  note: no merge proposed; new requires old kept as the researcher recommended; blanket approval 2026-10-12
- kind: merge
  what: ddr-fly-by-length-matching-and-odt vs ddr-signalling-and-training
  decision: rejected
  note: no merge proposed; board side here, training steps there; neighbour both ways kept as the researcher recommended;
    blanket approval 2026-10-12
- kind: merge
  what: eye-diagram-bathtub-and-ber vs evm-and-ber
  decision: rejected
  note: no merge proposed; neighbour both ways kept as the researcher recommended; blanket approval 2026-10-12
- kind: merge
  what: return-path-discontinuities into return-current-and-reference-plane
  decision: rejected
  note: optional intra-subject fold; kept separate as the brief's failure mode kept as the researcher recommended; blanket
    approval 2026-10-12
- kind: merge
  what: pcie-ac-coupling-and-reference-clock into pcie-lanes-links-and-layers
  decision: rejected
  note: optional intra-subject fold; kept separate kept as the researcher recommended; blanket approval 2026-10-12
added:
- characteristic-impedance-and-stackup
- conductor-and-dielectric-loss
- crosstalk-and-guard-traces
- ddr-fly-by-length-matching-and-odt
- differential-pair-coupling-and-intra-pair-skew
- edge-rate-versus-margin
- equalisation-de-emphasis-ctle-dfe
- eye-diagram-bathtub-and-ber
- ibis-models-and-channel-simulation
- jitter-random-and-deterministic
- pcie-ac-coupling-and-reference-clock
- pcie-lanes-links-and-layers
- pcie-link-training-and-generations
- reflections-and-termination-schemes
- return-current-and-reference-plane
- return-path-discontinuities
- serdes-and-embedded-clock
- setup-hold-and-flight-time
- skew-and-length-matching
- source-synchronous-clocking
- tdr-and-oscilloscope-bandwidth
- transmission-line-critical-length
merged: []
relinked:
- l730
- l731
- l732
- l733
- l734
- l735
- l736
- l737
- l738
- l739
- l740
- l741
- l742
- l743
- l744
- l745
- l746
- l747
- l748
- l749
- l750
- l751
- l752
- l753
- l754
- l755
- l756
- l757
- l758
- l759
- l760
- l761
- l762
- l763
- l764
- l765
- l766
- l767
- l768
- l769
- l770
- l771
- l772
- l773
- l774
- l775
- l776
- l777
- l778
- l779
- l780
- l781
- l782
- l783
- l784
- l785
- l786
- l787
- l788
- l789
- l790
- l791
- l792
- l793
- l794
- l795
- l796
- l797
- l798
- l799
- l800
- l801
- l802
- l803
- l804
- l805
- l806
- l807
- l808
- l809
- l810
- l811
- l812
- l813
- l814
- l815
- l816
- l817
- l818
- l819
- l820
- l821
- l822
- l823
- l824
- l825
- l826
- l827
- l828
- l829
- l830
- l831
- l832
- l833
- l834
- l835
- l836
- l837
- l838
- l839
- l840
- l841
- l842
- l843
- l844
- l845
- l846
- l847
- l848
- l849
- l850
- l851
- l852
- l853
- l854
- l855
- l856
- l857
- l858
- l859
- l860
- l861
- l862
- l863
- l864
- l865
- l866
- l867
- l868
- l869
- l870
- l871
- l872
- l873
- l874
- l875
- l876
- l877
- l878
- l879
- l880
- l881
- l882
- l883
- l884
- l885
- l886
- l887
- l888
- l889
- l890
- l891
- l892
- l893
- l894
- l895
- l896
- l897
- l898
- l899
- l900
- l901
moved: []
cross_topic_links:
- l730
- l734
- l738
- l743
- l746
- l747
- l751
- l756
- l766
- l779
- l786
- l787
- l789
- l790
- l791
- l799
- l805
- l808
- l812
- l816
- l817
- l819
- l821
- l822
- l827
- l828
- l829
- l830
- l831
- l834
- l835
- l838
- l844
- l846
- l848
- l853
- l856
- l857
- l861
- l864
- l865
- l869
- l870
- l871
- l872
- l873
- l874
- l875
- l876
- l877
- l878
- l879
- l880
- l881
- l882
- l883
- l884
- l885
- l886
- l887
- l888
- l889
- l890
- l891
- l892
- l893
- l894
- l895
- l896
- l897
- l898
- l899
- l900
- l901
---

# Graph review: high-speed-digital-design (2026-10-12, trigger add-subject)

Researcher proposal for a new subject; every item is `deferred` until the user decides. Full tables are in `inbox/proposal-high-speed-digital-design.md`; this file holds one line per decision for the agent to flip.

## Concepts (22)

- **edge-rate-versus-margin** (principle, solid): Edge rate against margin: rise time, not clock rate, sets the problem. Requires: physical-layer. Decision: _deferred_.
- **transmission-line-critical-length** (mechanism, solid): When a trace becomes a transmission line: electrical length and the critical length rule. Requires: edge-rate-versus-margin. Decision: _deferred_.
- **characteristic-impedance-and-stackup** (definition, solid): Characteristic impedance: what the trace geometry and the dielectric set. Requires: transmission-line-critical-length. Decision: _deferred_.
- **reflections-and-termination-schemes** (mechanism, solid): Reflections and the termination schemes: series, parallel, Thevenin and AC. Requires: characteristic-impedance-and-stackup, termination-as-impedance-matching. Decision: _deferred_.
- **return-current-and-reference-plane** (principle, solid): The return path: current returns under the signal at high frequency. Requires: transmission-line-critical-length. Decision: _deferred_.
- **return-path-discontinuities** (failure_mode, solid): Return-path discontinuities: slots, splits and layer changes. Requires: return-current-and-reference-plane. Decision: _deferred_.
- **crosstalk-and-guard-traces** (failure_mode, solid): Crosstalk: near-end and far-end coupling, spacing rules and why guard traces often fail. Requires: return-current-and-reference-plane, edge-rate-versus-margin. Decision: _deferred_.
- **conductor-and-dielectric-loss** (mechanism, solid): Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency. Requires: edge-rate-versus-margin, characteristic-impedance-and-stackup. Decision: _deferred_.
- **equalisation-de-emphasis-ctle-dfe** (mechanism, solid): Equalisation as a black box: de-emphasis, CTLE and DFE. Requires: conductor-and-dielectric-loss, serdes-and-embedded-clock. Decision: _deferred_.
- **setup-hold-and-flight-time** (mechanism, solid): Setup, hold and flight time: the common-clock timing budget. Requires: transmission-line-critical-length. Decision: _deferred_.
- **source-synchronous-clocking** (principle, solid): Source-synchronous clocking: send the clock with the data. Requires: setup-hold-and-flight-time. Decision: _deferred_.
- **skew-and-length-matching** (trade_off, solid): Skew and length matching: why the rules are what they are. Requires: source-synchronous-clocking, transmission-line-critical-length. Decision: _deferred_.
- **jitter-random-and-deterministic** (definition, solid): Jitter: random, deterministic and total jitter at a BER. Requires: setup-hold-and-flight-time. Decision: _deferred_.
- **eye-diagram-bathtub-and-ber** (tool, solid): Eye diagrams, bathtub curves and BER. Requires: jitter-random-and-deterministic, conductor-and-dielectric-loss. Decision: _deferred_.
- **differential-pair-coupling-and-intra-pair-skew** (mechanism, solid): Differential pairs on a board: coupling, differential impedance and intra-pair skew. Requires: differential-signalling, characteristic-impedance-and-stackup. Decision: _deferred_.
- **serdes-and-embedded-clock** (mechanism, solid): SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery. Requires: serial-link-clocking-and-framing, source-synchronous-clocking. Decision: _deferred_.
- **pcie-lanes-links-and-layers** (protocol, solid): PCIe: lanes, links and the three-layer stack. Requires: serdes-and-embedded-clock, layering-and-abstraction. Decision: _deferred_.
- **pcie-link-training-and-generations** (protocol, solid): PCIe link training, equalisation and the generations. Requires: pcie-lanes-links-and-layers, equalisation-de-emphasis-ctle-dfe. Decision: _deferred_.
- **pcie-ac-coupling-and-reference-clock** (component, solid): PCIe electrical details: AC-coupling capacitors and the 100 MHz reference clock. Requires: pcie-lanes-links-and-layers, serdes-and-embedded-clock. Decision: _deferred_.
- **ddr-fly-by-length-matching-and-odt** (mechanism, solid): DDR board design: fly-by, length matching and on-die termination. Requires: ddr-signalling-and-training, reflections-and-termination-schemes, skew-and-length-matching. Decision: _deferred_.
- **ibis-models-and-channel-simulation** (tool, solid): Simulating the channel: IBIS models, S-parameter channels and IBIS-AMI. Requires: reflections-and-termination-schemes. Decision: _deferred_.
- **tdr-and-oscilloscope-bandwidth** (tool, solid): Measuring the channel: TDR and the oscilloscope bandwidth rule. Requires: reflections-and-termination-schemes, edge-rate-versus-margin. Decision: _deferred_.

## Links (172; 74 cross-topic)

- `hs1`-`hs140`: frontmatter links of the new concepts (requires, part_of, is_a, causes, neighbour, same_principle). Decision per link: _deferred_; the agent may approve them as a block with the concept they belong to.
- `hs141`-`hs172`: reverse links from existing concepts to the new ones (neighbour or same_principle only). Each is listed below with its justification. Decision per link: _deferred_.

- `hs141` physical-layer -> edge-rate-versus-margin (neighbour): the high-speed subject's root: how this layer's promise degrades as edges get faster. Decision: _deferred_.
- `hs142` i2c-bus-capacitance-speed-limit -> edge-rate-versus-margin (neighbour): both are speed limits set by the wire's physics; there the RC rise time, here the edge against the trace. Decision: _deferred_.
- `hs143` termination-as-impedance-matching -> reflections-and-termination-schemes (neighbour): the board-level version with the reflection coefficient, the four circuit forms and on-die termination. Decision: _deferred_.
- `hs144` maximum-power-transfer -> reflections-and-termination-schemes (same_principle, principle maximum-power-transfer): the matched termination that absorbs an edge is the matched load that takes all the available power. Decision: _deferred_.
- `hs145` maximum-power-transfer -> tdr-and-oscilloscope-bandwidth (same_principle, principle maximum-power-transfer): a TDR reads the reflection coefficient this principle sets to zero; it uses mismatch as a probe. Decision: _deferred_.
- `hs146` s-parameters-return-loss-and-vswr -> tdr-and-oscilloscope-bandwidth (neighbour): the TDR is S11 in the time domain; the two are Fourier pairs. Decision: _deferred_.
- `hs147` s-parameters-return-loss-and-vswr -> ibis-models-and-channel-simulation (neighbour): a Touchstone S-parameter file is how a board channel is handed to a signal-integrity simulator. Decision: _deferred_.
- `hs148` s-parameters-return-loss-and-vswr -> characteristic-impedance-and-stackup (neighbour): a trace off its target impedance is return loss on a VNA; the board subject names the geometry that sets it. Decision: _deferred_.
- `hs149` vector-network-analyser -> tdr-and-oscilloscope-bandwidth (neighbour): the time-domain instrument for the same reflection; modern VNAs offer a TDR mode. Decision: _deferred_.
- `hs150` vector-network-analyser -> ibis-models-and-channel-simulation (neighbour): the measured S-parameters that feed channel simulation come from the VNA. Decision: _deferred_.
- `hs151` differential-signalling -> differential-pair-coupling-and-intra-pair-skew (neighbour): the board-level pair: odd-mode impedance, coupling and the skew that converts signal to common mode. Decision: _deferred_.
- `hs152` ethernet-magnetics-and-isolation -> pcie-ac-coupling-and-reference-clock (neighbour): the capacitor does for a PCIe lane what the transformer does for an Ethernet pair: passes edges, blocks DC. Decision: _deferred_.
- `hs153` ethernet-magnetics-and-isolation -> differential-pair-coupling-and-intra-pair-skew (neighbour): the common-mode choke absorbs the common-mode current that intra-pair skew manufactures. Decision: _deferred_.
- `hs154` usb-signalling-and-speed-tiers -> serdes-and-embedded-clock (neighbour): USB 2.0's NRZI with bit stuffing and USB 3's 8b/10b and 128b/132b are the transition guarantees this concept explains. Decision: _deferred_.
- `hs155` usb-signalling-and-speed-tiers -> equalisation-de-emphasis-ctle-dfe (neighbour): SuperSpeed pairs carry the same de-emphasis and receiver equalisation. Decision: _deferred_.
- `hs156` ethernet-mac-phy-split -> source-synchronous-clocking (same_principle, principle source-synchronous-clocking): RGMII forwards a clock with its data and needs a 2 ns delay to centre it: the source-synchronous principle with its skew term made explicit. Decision: _deferred_.
- `hs157` ethernet-mac-phy-split -> serdes-and-embedded-clock (neighbour): SGMII carries the MAC-PHY link over an 8b/10b SerDes lane. Decision: _deferred_.
- `hs158` spi-bus -> source-synchronous-clocking (same_principle, principle source-synchronous-clocking): the controller drives SCK along with the data, so the slave samples against a clock that travelled with the bits; the low-speed instance of the principle. Decision: _deferred_.
- `hs159` ddr-signalling-and-training -> source-synchronous-clocking (same_principle, principle source-synchronous-clocking): the per-byte strobe launched with the data is the principle; training absorbs what matching cannot. Decision: _deferred_.
- `hs160` ddr-signalling-and-training -> ddr-fly-by-length-matching-and-odt (neighbour): the board side this concept's c5 reserves for the high-speed subject: topology, terminations and the derivation of the matching rules. Decision: _deferred_.
- `hs161` sdram-command-protocol-and-timing -> setup-hold-and-flight-time (neighbour): tDS and tDH are the setup and hold terms of the board timing budget at the SDRAM pin. Decision: _deferred_.
- `hs162` serial-link-clocking-and-framing -> serdes-and-embedded-clock (neighbour): the gigabit answer to the first two of the four questions: clock recovered from the data, framing by comma or sync header. Decision: _deferred_.
- `hs163` layering-and-abstraction -> pcie-lanes-links-and-layers (same_principle, principle layering-and-abstraction): the PCIe transaction, data link and physical layers each see only their neighbours; the electrical layer changed five times under one software model. Decision: _deferred_.
- `hs164` layering-and-abstraction -> ibis-models-and-channel-simulation (same_principle, principle layering-and-abstraction): a buffer described only by its pin behaviour so that it composes with any channel is abstraction by interface. Decision: _deferred_.
- `hs165` sliding-window-flow-control -> pcie-lanes-links-and-layers (same_principle, principle sliding-window-flow-control): PCIe's credit-based flow control is a receiver-advertised window applied one hop at a time. Decision: _deferred_.
- `hs166` sequence-numbers-and-acknowledgements -> pcie-lanes-links-and-layers (neighbour): PCIe's data link layer numbers TLPs and ACKs or NAKs them, the same machinery one hop long. Decision: _deferred_.
- `hs167` data-link-layer -> pcie-lanes-links-and-layers (neighbour): PCIe's data link layer is an instance: framing, a 32-bit CRC and hop-by-hop retry. Decision: _deferred_.
- `hs168` ethernet-auto-negotiation -> pcie-link-training-and-generations (neighbour): the same job, agreeing speed and mode from a rate every generation shares, by a different mechanism. Decision: _deferred_.
- `hs169` noise-adds-in-quadrature -> jitter-random-and-deterministic (same_principle, principle noise-adds-in-quadrature): random jitter from independent sources adds as root-sum-square; deterministic jitter adds linearly. Decision: _deferred_.
- `hs170` evm-and-ber -> eye-diagram-bathtub-and-ber (neighbour): the eye and bathtub are the binary-link cousins of the constellation and EVM; BER is the shared measure. Decision: _deferred_.
- `hs171` pcb-and-chip-antennas -> return-current-and-reference-plane (neighbour): the ground-plane dependence of a small antenna is the same fact: the plane is the other half of the circuit. Decision: _deferred_.
- `hs172` spectrum-analyser-measurements -> pcie-ac-coupling-and-reference-clock (neighbour): spread-spectrum clocking shows on the analyser as a peak about 9 dB lower smeared over a band. Decision: _deferred_.

## Cross-topic same-principle links

- `hs22` reflections-and-termination-schemes -> maximum-power-transfer (principle maximum-power-transfer): the matched termination that absorbs a wave is the same condition as the matched load that takes all the available power; the RF subject states it for power, this one for edges. Decision: _deferred_.
- `hs76` jitter-random-and-deterministic -> noise-adds-in-quadrature (principle noise-adds-in-quadrature): random jitter from independent sources adds as the root of the sum of squares, exactly as independent noise powers do; deterministic components add linearly because they are bounded and correlated. Decision: _deferred_.
- `hs105` pcie-lanes-links-and-layers -> layering-and-abstraction (principle layering-and-abstraction): the transaction, data link and physical layers each see only their neighbours, so the electrical generations changed five times under an unchanged software model. Decision: _deferred_.
- `hs106` pcie-lanes-links-and-layers -> sliding-window-flow-control (principle sliding-window-flow-control): credit-based flow control is a window: the receiver advertises buffer space, the sender stops when credits run out, and credit returns reopen the window. Decision: _deferred_.
- `hs132` ibis-models-and-channel-simulation -> layering-and-abstraction (principle layering-and-abstraction): a buffer described only by its pin behaviour, with the circuit hidden, is abstraction by interface: it composes with any channel and any simulator. Decision: _deferred_.
- `hs140` tdr-and-oscilloscope-bandwidth -> maximum-power-transfer (principle maximum-power-transfer): a TDR reads the same reflection coefficient that the matched-load condition sets to zero; reading reflections to find a mismatch is the principle used as a probe. Decision: _deferred_.
- `hs144` maximum-power-transfer -> reflections-and-termination-schemes (principle maximum-power-transfer): the matched termination that absorbs an edge is the matched load that takes all the available power. Decision: _deferred_.
- `hs145` maximum-power-transfer -> tdr-and-oscilloscope-bandwidth (principle maximum-power-transfer): a TDR reads the reflection coefficient this principle sets to zero; it uses mismatch as a probe. Decision: _deferred_.
- `hs156` ethernet-mac-phy-split -> source-synchronous-clocking (principle source-synchronous-clocking): RGMII forwards a clock with its data and needs a 2 ns delay to centre it: the source-synchronous principle with its skew term made explicit. Decision: _deferred_.
- `hs158` spi-bus -> source-synchronous-clocking (principle source-synchronous-clocking): the controller drives SCK along with the data, so the slave samples against a clock that travelled with the bits; the low-speed instance of the principle. Decision: _deferred_.
- `hs159` ddr-signalling-and-training -> source-synchronous-clocking (principle source-synchronous-clocking): the per-byte strobe launched with the data is the principle; training absorbs what matching cannot. Decision: _deferred_.
- `hs163` layering-and-abstraction -> pcie-lanes-links-and-layers (principle layering-and-abstraction): the PCIe transaction, data link and physical layers each see only their neighbours; the electrical layer changed five times under one software model. Decision: _deferred_.
- `hs164` layering-and-abstraction -> ibis-models-and-channel-simulation (principle layering-and-abstraction): a buffer described only by its pin behaviour so that it composes with any channel is abstraction by interface. Decision: _deferred_.
- `hs165` sliding-window-flow-control -> pcie-lanes-links-and-layers (principle sliding-window-flow-control): PCIe's credit-based flow control is a receiver-advertised window applied one hop at a time. Decision: _deferred_.
- `hs169` noise-adds-in-quadrature -> jitter-random-and-deterministic (principle noise-adds-in-quadrature): random jitter from independent sources adds as root-sum-square; deterministic jitter adds linearly. Decision: _deferred_.

## Merges, moves and orphans

No existing concept duplicates a new one. Four overlaps were checked:

1. **`reflections-and-termination-schemes` versus `termination-as-impedance-matching` (embedded-interfaces).** No merge: the existing principle explains why a matched resistor absorbs a wave and gives the cable and bus cases (RS-485, CAN, USB, Ethernet); the new concept adds the reflection coefficient, the four circuit forms (series, parallel, Thevenin, AC) and on-die termination. The new one `requires` the old one. If the user prefers one node, the existing concept could absorb the four schemes as two extra criteria, but it is already at five points.
2. **`differential-pair-coupling-and-intra-pair-skew` versus `differential-signalling` (embedded-interfaces).** No merge: the existing principle is common-mode rejection on cables; the new concept is the board-level pair (odd-mode and differential impedance, tight versus loose coupling, fibre-weave skew and mode conversion). `requires` from new to old.
3. **`ddr-fly-by-length-matching-and-odt` versus `ddr-signalling-and-training` (memory-technologies).** Partial overlap: the existing concept's c3 and c4 already name fly-by, write levelling, 40/80 ohm and the training steps. The new concept takes the board side (why fly-by beats a balanced tree, what each termination does electrically, how the ps budgets are derived and why length matching is done in stripline-equivalent length) and leaves the training steps to the existing one. The existing file's c5 explicitly reserves signal integrity for this subject. Suggested edit to the existing concept, if the user wants it: none required; a `neighbour` link in each direction is proposed instead.
4. **`eye-diagram-bathtub-and-ber` versus `evm-and-ber` (rf-engineering).** No merge: EVM is a constellation measure for modulated radio; the eye and bathtub are the binary-link equivalents, and BER is shared vocabulary. Linked as `neighbour` both ways.

Optional intra-subject merges if the user wants fewer, bigger nodes: `return-path-discontinuities` could fold into `return-current-and-reference-plane` as two extra criteria (kept separate because the brief asks for the failure mode and because the principle is already at four points); `pcie-ac-coupling-and-reference-clock` could fold into `pcie-lanes-links-and-layers` (kept separate because the clocking architectures and SSC are a two-minute topic of their own).

No reclassification of existing concepts is proposed. One naming note: the existing `termination-as-impedance-matching` and `differential-signalling` concepts both say in their Notes that a high-speed subject should link rather than duplicate; this proposal does that.

No orphan is created: every new concept has at least one `requires` or `part_of` that resolves to a file, and every new concept is the target of at least one link from another new or existing concept. No existing concept is proposed for a move in the classification tree.

## Decisions (2026-10-12)

Applied under the user's blanket approval: every concept and every non-analogy link confirmed; merges and moves kept as the researcher recommended; analogy links kept as text in the concept files.
