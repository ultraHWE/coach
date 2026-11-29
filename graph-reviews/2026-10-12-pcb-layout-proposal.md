---
subject: pcb-layout
date: 2026-10-12
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: approved, note: "per-item decisions in 2026-10-12-pcb-layout.md"}
---

---
subject: pcb-layout
date: 2026-10-12
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: deferred, note: "see graph-reviews/2026-10-12-pcb-layout.md for the per-item decisions"}
---

# Proposal: pcb-layout (PCB layout: stack-up, return paths, decoupling and manufacturability)

Researcher proposal, 2026-10-12. 20 concepts, 162 proposed links (101 cross-topic), 15 cached sources under `sources/pcb-layout/` plus three sources reused from other subjects by path. Everything is `confirmed: false`; nothing is used for gating or scheduling until the user approves. No existing file under `concepts/` was modified; links from existing concepts to new ones live only in `inbox/links-pcb-layout.yaml`. Analogies stay in the concept frontmatter (free-text targets with `breaks_where`) and are not repeated in the links file.

## Sources

| file | title | kind |
| --- | --- | --- |
| sources/pcb-layout/ti-slyt499-mixed-signal-grounding.md | TI SLYT499: Grounding in mixed-signal systems demystified, Part 1 | primary (vendor) |
| sources/pcb-layout/ti-sprabv2-bga-decoupling.md | TI SPRABV2: BGA decoupling (PDN bands, one value, via sharing, plane capacitance, ferrites) | primary (vendor) |
| sources/pcb-layout/hubing-power-bus-decoupling.md | Hubing, PCB Decoupling slides (2006); Fan et al. IEEE EMC 2000; Kwak et al. IEEE EMC 2008 | primary (academic) |
| sources/pcb-layout/learnemc-connection-inductance-and-myths.md | LearnEMC: connection inductance; EMC design myths; Shim and Hubing 20-H abstract | reference author |
| sources/pcb-layout/nxp-an10897-esd-emc-layout.md | NXP AN10897: A guide to designing for ESD and EMC | primary (vendor) |
| sources/pcb-layout/ti-powerpad-thermal-vias.md | TI SLMA002H, SLOA120, THS3091 PowerPAD layout | primary (vendor) |
| sources/pcb-layout/ti-guard-rings-opa928-lmc6035.md | TI OPA928 and LMC6035 datasheet guarding sections | primary (vendor) |
| sources/pcb-layout/axotron-decoupling-layout-inductance.md | Axotron: measured inductance of decoupling layouts | secondary (measured data) |
| sources/pcb-layout/johnson-bends-and-adc-grounding.md | Howard Johnson: Big Bad Bend; ADC Grounding | reference author |
| sources/pcb-layout/altium-fab-classes-current-and-stackup.md | Altium: IPC-6012 classes; IPC-2221 current; prepreg vs core; specifying impedance | secondary |
| sources/pcb-layout/sierra-ipc-2152-trace-current.md | Sierra Circuits: IPC-2152 trace sizing | secondary |
| sources/pcb-layout/jlcpcb-capabilities-stackups-thermal-relief.md | JLCPCB: capabilities; stack-up patterns; thermal reliefs | secondary (fab) |
| sources/pcb-layout/hdi-microvias-altium-atlas.md | Altium HDI white paper; Atlas PCB HDI guide | secondary |
| sources/pcb-layout/assembly-test-and-panelisation-bundle.md | Nexlogic DFT; Electronics Notes ICT; Advanced PCB fiducials; VSE panelisation | secondary |
| sources/pcb-layout/pcdandf-balancing-stackups.md | PCD&F: Balancing stackups and circuitry | secondary (trade press) |
| (reused) sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md | TI SPRAAR7J High-Speed Interface Layout Guidelines | primary (vendor) |
| (reused) sources/power-electronics-and-protection/ti-snva021-layout-guidelines.md | TI AN-1149 switching-supply layout | primary (vendor) |
| (reused) sources/power-electronics-and-protection/ti-esd-protection-guides.md | TI ESD layout guide | primary (vendor) |

Could not be fetched: Analog Devices MT-031 (grounding data converters) and MT-101 (decoupling techniques) timed out on every analog.com host including the CDN mirror; Henry Ott's stack-up and split-plane tech tips (HTTP 403); Hubing's "PCB EMC Design Guidelines: A Brief Annotated List" (bot wall on Scholars' Mine); the full text of Shim and Hubing's 20-H paper (repository placeholder, abstract only); the IPC APEX via-stub paper on electronics.org (TLS failure); Clemson's cvel.clemson.edu tutorial pages (DNS failure); the Bryant "Grounding ADCs" lecture mirror (HTML wall). IPC-2152, IPC-2221, IPC-2226, IPC-6012, IPC-7093 and IPC-7351 are paid and were not attempted; their numbers are taken from vendor and fabricator restatements that agree with each other.

## Concepts

| slug | name | kind | layer | is-a | part-of | requires | confidence | criteria (must_not) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| field-containment-principle | Keep the energy where it belongs: fields, currents and the return conductor | principle | black_box | - | - | physical-layer | solid | 4 (2) |
| laminate-core-prepreg-and-dielectric | Core, prepreg and the dielectric constant: what the laminate sets and why symmetry matters | mechanism | black_box | - | - | characteristic-impedance-and-stackup | solid | 4 (2) |
| pcb-stack-up-selection | The stack-up: layer count, layer order and which plane each signal sees | trade_off | black_box | - | - | laminate-core-prepreg-and-dielectric, characteristic-impedance-and-stackup, return-current-and-reference-plane | solid | 4 (2) |
| hdi-and-microvias | HDI and microvias as a black box: when pitch forces sequential lamination | component | black_box | - | - | pcb-stack-up-selection, via-design-anti-pads-and-stubs | thin | 4 (2) |
| ground-plane-stitching-and-layer-changes | The solid ground plane and stitching: giving every return current a path home | design_pattern | black_box | - | - | return-current-and-reference-plane, field-containment-principle | solid | 4 (2) |
| decoupling-capacitor-impedance-and-connection-inductance | What a decoupling capacitor supplies and why its connection inductance sets its bandwidth | mechanism | black_box | - | - | loop-area-principle, edge-rate-versus-margin | conflicting | 4 (2) |
| decoupling-placement-and-mounting | Decoupling placement and mounting: via-first, short loops and when location matters | design_pattern | black_box | - | - | decoupling-capacitor-impedance-and-connection-inductance, pcb-stack-up-selection | solid | 4 (2) |
| pdn-hierarchy-bulk-local-and-plane-capacitance | The PDN hierarchy: bulk, local and plane capacitance against a target impedance | trade_off | black_box | - | - | decoupling-capacitor-impedance-and-connection-inductance | solid | 4 (2) |
| placement-by-function | Placement before routing: partition by function and keep noisy and sensitive apart | design_pattern | black_box | - | - | field-containment-principle, loop-area-principle | solid | 4 (2) |
| io-entry-point-and-cable-as-antenna | The connector and its cable as the antenna: filter and clamp at the entry point | failure_mode | black_box | - | - | placement-by-function, esd-immunity-iec-61000-4-2, common-mode-and-differential-mode-noise | solid | 4 (2) |
| copper-current-capacity-ipc-2152 | Copper width, vias and current: IPC-2152 and why the inner layer needs more | mechanism | black_box | - | - | thermal-resistance-and-junction-temperature | solid | 4 (2) |
| power-plane-islands-and-thermal-reliefs | Power copper: plane islands, via arrays, voltage drop and thermal relief against thermal performance | trade_off | black_box | - | - | copper-current-capacity-ipc-2152, pcb-stack-up-selection | solid | 4 (2) |
| routing-rules-and-their-reasons | Routing rules and their reasons: width, spacing, impedance, pairs, matching and the bend myth | design_pattern | black_box | - | - | characteristic-impedance-and-stackup, crosstalk-and-guard-traces, differential-pair-coupling-and-intra-pair-skew, skew-and-length-matching, ground-plane-stitching-and-layer-changes | solid | 4 (2) |
| via-design-anti-pads-and-stubs | Via design: the barrel, the anti-pad, the stub and back-drilling | mechanism | black_box | - | - | characteristic-impedance-and-stackup, pcb-stack-up-selection | solid | 4 (2) |
| mixed-signal-grounding | Mixed-signal grounding: one plane, partitioned, with AGND and DGND joined at the converter | trade_off | black_box | - | - | ground-plane-stitching-and-layer-changes, placement-by-function | solid | 4 (2) |
| guard-rings-and-leakage | Guard rings: diverting leakage from high-impedance nodes | mechanism | black_box | - | - | mixed-signal-grounding | solid | 4 (2) |
| thermal-vias-and-copper-pours | Thermal layout: thermal vias, copper pours and the dissipation path into the board | mechanism | black_box | - | - | thermal-resistance-and-junction-temperature | solid | 4 (2) |
| emc-driven-layout-edges-and-20h | EMC-driven layout: loop area, board edges and the 20-H rule | design_pattern | black_box | - | - | loop-area-principle, field-containment-principle, conducted-and-radiated-emissions-limits | conflicting | 4 (2) |
| dfm-rules-tolerances-and-fab-documentation | Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say | definition | black_box | - | - | pcb-stack-up-selection, via-design-anti-pads-and-stubs | solid | 4 (2) |
| assembly-and-test-dfa-dft | Design for assembly and test: spacing, fiducials, panelisation and test points | design_pattern | black_box | - | - | dfm-rules-tolerances-and-fab-documentation | thin | 4 (2) |

Coverage against the brief: stack-up (pcb-stack-up-selection, laminate-core-prepreg-and-dielectric, hdi-and-microvias); return paths and the ground plane (ground-plane-stitching-and-layer-changes, linked same_principle to the high-speed return-path concept); decoupling (three concepts: mechanism, placement, hierarchy); placement (placement-by-function, io-entry-point-and-cable-as-antenna); power delivery (copper-current-capacity-ipc-2152, power-plane-islands-and-thermal-reliefs); routing rules (routing-rules-and-their-reasons, via-design-anti-pads-and-stubs; the right-angle myth is a must_not inside routing rules rather than its own concept); mixed-signal (mixed-signal-grounding, guard-rings-and-leakage); thermal (thermal-vias-and-copper-pours); EMC (emc-driven-layout-edges-and-20h, io-entry-point); manufacturability (dfm-rules-tolerances-and-fab-documentation, assembly-and-test-dfa-dft); principles (field-containment-principle new; loop-area and impedance control reused from the power and high-speed subjects rather than duplicated).

Two concepts are marked `conflicting` and say why in their bodies: the decoupling mechanism (NXP's 0.1 uF plus 0.01 uF in parallel against TI's and Hubing's one-value advice) and EMC-driven layout (NXP still recommends the 20-H pull-back; Shim and Hubing measured slightly higher radiation with it). Two are `thin` because the standards behind them are paid: HDI (IPC-2226) and assembly/test (IPC-7351 and assembler practice).

## Links

162 proposed links in `inbox/links-pcb-layout.yaml` (ids pl001-pl162): 129 from the new concepts' frontmatter (39 requires, 81 neighbour, 9 same_principle; no part_of, is_a or causes were needed) and 33 from existing concepts back to new ones (30 neighbour, 3 same_principle). Every same_principle link names its principle: loop-area-principle (ground plane, decoupling placement, mixed-signal grounding, EMC layout, and the high-speed return-path concept), field-containment-principle (the new principle, linked both ways with loop-area-principle and differential-signalling), thermal-resistance-and-junction-temperature (copper current, thermal vias).

| from | to | type | principle |
| --- | --- | --- | --- |
| ground-plane-stitching-and-layer-changes | return-current-and-reference-plane | same_principle | loop-area-principle |
| ground-plane-stitching-and-layer-changes | loop-area-principle | same_principle | loop-area-principle |
| decoupling-placement-and-mounting | loop-area-principle | same_principle | loop-area-principle |
| mixed-signal-grounding | loop-area-principle | same_principle | loop-area-principle |
| emc-driven-layout-edges-and-20h | loop-area-principle | same_principle | loop-area-principle |
| field-containment-principle | loop-area-principle | same_principle | field-containment-principle |
| field-containment-principle | differential-signalling | same_principle | field-containment-principle |
| copper-current-capacity-ipc-2152 | thermal-resistance-and-junction-temperature | same_principle | thermal-resistance-and-junction-temperature |
| thermal-vias-and-copper-pours | thermal-resistance-and-junction-temperature | same_principle | thermal-resistance-and-junction-temperature |
| return-current-and-reference-plane | ground-plane-stitching-and-layer-changes | same_principle (reverse) | loop-area-principle |
| loop-area-principle | field-containment-principle | same_principle (reverse) | field-containment-principle |
| differential-signalling | field-containment-principle | same_principle (reverse) | field-containment-principle |

The requires edges (all 39) were checked by hand against the confirmed graph: every new concept's requires chain ends in existing confirmed concepts (physical-layer, characteristic-impedance-and-stackup, return-current-and-reference-plane, loop-area-principle, edge-rate-versus-margin, thermal-resistance-and-junction-temperature, esd-immunity-iec-61000-4-2, common-mode-and-differential-mode-noise, conducted-and-radiated-emissions-limits, crosstalk-and-guard-traces, differential-pair-coupling-and-intra-pair-skew, skew-and-length-matching), no existing concept requires a new one, and the internal order is field-containment-principle -> ground-plane-stitching -> mixed-signal-grounding -> guard-rings; laminate -> stack-up -> via-design -> hdi, dfm -> assembly; decoupling mechanism -> placement and hierarchy; placement-by-function -> io-entry-point and mixed-signal-grounding; copper current -> power copper. No cycle.

## Cross-topic links

101 of the 162 links join pcb-layout to another subject (counted by script over `inbox/links-pcb-layout.yaml`).

- high-speed-digital-design (32): return-current-and-reference-plane (requires from stack-up and ground plane; same_principle both ways), return-path-discontinuities, characteristic-impedance-and-stackup (requires from laminate, stack-up, routing rules, via design), crosstalk-and-guard-traces, differential-pair-coupling-and-intra-pair-skew, skew-and-length-matching, ddr-fly-by-length-matching-and-odt, edge-rate-versus-margin, conductor-and-dielectric-loss, reflections-and-termination-schemes, tdr-and-oscilloscope-bandwidth.
- power-electronics-and-protection (45): loop-area-principle (requires from decoupling, placement, EMC layout; same_principle from five concepts), common-mode-and-differential-mode-noise, conducted-and-radiated-emissions-limits, grounding-and-shielding, thermal-resistance-and-junction-temperature, esd-immunity-iec-61000-4-2, input-protection-front-end, buck-converter, linear-regulator-and-ldo, power-loss-and-energy-conservation, feedback-control-stability.
- embedded-interfaces (6): termination-as-impedance-matching, differential-signalling, ethernet-magnetics-and-isolation, power-over-ethernet.
- rf-engineering (6): pcb-and-chip-antennas, conducted-vs-radiated-testing.
- embedded-compute-platforms (11): system-on-module, power-sequencing-failures, adc-basics, debug-and-bring-up.
- osi-model (1): physical-layer (requires from the field-containment principle, as loop-area-principle already does).

## Merges and reclassifications suggested

1. field-containment-principle and loop-area-principle are two statements of one physics (field side and current side). I propose keeping both for now, linked same_principle both ways, and merging them into one cross-subject principle if the user finds the distinction does not survive teaching. If merged, the survivor should be loop-area-principle (confirmed, already linked from five subjects) with the field-side criteria folded in.
2. ground-plane-stitching-and-layer-changes overlaps return-path-discontinuities (high-speed) on the layer-change rule. They are kept separate because one is the pattern and the other the failure mode, and the high-speed file carries the physics while this one carries the numbers (200 mil stitching distance, bridge rule, fence spacing, grid spacing). If the user prefers one node, fold the layout numbers into return-path-discontinuities and drop this one.
3. No existing concept needs renaming or moving. The existing loop-area-principle's body note ("A high-speed-design subject, if added, should link here rather than duplicate the return-path idea") is honoured: no return-path duplicate was created.
4. Reclassification to consider later: routing-rules-and-their-reasons is a design_pattern that mostly aggregates existing high-speed concepts; if the user finds it redundant after a few sessions it could become a Compare-mode recurring_pattern instead.

## Orphan check

All 20 new concepts have at least one requires that resolves, and every new concept has at least one proposed link in each direction (forward from its frontmatter; backward from either an existing concept or another new concept). No new concept would be an orphan once its links are confirmed.
