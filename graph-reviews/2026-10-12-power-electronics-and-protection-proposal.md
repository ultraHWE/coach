---
subject: power-electronics-and-protection
date: 2026-10-12
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: approved, note: "per-item decisions in 2026-10-12-power-electronics-and-protection.md"}
---

---
subject: power-electronics-and-protection
date: '2026-10-12'
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: deferred, note: "per-item decisions in graph-reviews/2026-10-12-power-electronics-and-protection.md"}
---

# Proposal: power-electronics-and-protection (Power electronics and protection: supplies, surge and ESD, load dump, EMC, battery charging)

Researcher proposal, 2026-10-12. 26 concepts, 210 proposed links (176 from the new concepts' frontmatter, 34 in the other direction from existing concepts; 67 of them cross-topic with `osi-model`, `internet-transport`, `memory-technologies`, `embedded-interfaces` or `rf-engineering`), 29 cached source files under `sources/power-electronics-and-protection/`. Everything is `confirmed: false`; nothing is used for gating or scheduling until the user approves. No existing file under `concepts/` was modified; links from existing concepts to new ones live only in `inbox/links-power-electronics-and-protection.yaml`. Analogies stay in the concept frontmatter with `breaks_where` and are not in the links file, as asked. Two existing cached sources are also cited (`sources/rf-engineering/wikipedia-matching-and-smith-chart.md`, `sources/embedded-interfaces/ti-snla187-lvds-owners-manual.md`).

## Sources

| file | title |
| --- | --- |
| sources/power-electronics-and-protection/ti-slva079-ldo-terms.md | TI SLVA079: Understanding the Terms and Definitions of LDO Voltage Regulators (vendor application report, primary) |
| sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md | TI SLVA477C and SLVA372D: Basic Calculation of a Buck / Boost Converter's Power Stage (vendor, primary) |
| sources/power-electronics-and-protection/ti-slva057-buck-power-stages.md | TI SLVA057: Understanding Buck Power Stages in Switchmode Power Supplies (vendor, primary) |
| sources/power-electronics-and-protection/ti-slva662-compensators.md | TI SLVA662: Demystifying Type II and Type III Compensators (vendor, primary) |
| sources/power-electronics-and-protection/wikipedia-converters-and-stability-bundle.md | Wikipedia bundle: Phase margin; Flyback converter; Saturation (magnetic) (secondary) |
| sources/power-electronics-and-protection/coilcraft-doc1287-inductor-specifications.md | Coilcraft Doc 1287: An Introduction to Inductor Specifications (manufacturer, primary) |
| sources/power-electronics-and-protection/ti-slyy063-isolation.md | TI SLYY063: High-voltage reinforced isolation: definitions and test methodologies (vendor white paper) |
| sources/power-electronics-and-protection/ti-slva670-inrush.md | TI SLVA670A: Managing Inrush Current (vendor, primary) |
| sources/power-electronics-and-protection/ti-slva139-reverse-polarity.md | TI SLVA139: Reverse Current/Battery Protection Circuits (vendor, 2003, dated for parts not principle) |
| sources/power-electronics-and-protection/ti-slvae37-surge-diode-selection.md | TI SLVAE37: How to select a Surge Diode (vendor, primary) |
| sources/power-electronics-and-protection/st-an4275-iec61000-4-5-overview.md | STMicroelectronics AN4275: IEC 61000-4-5 standard overview (vendor summary of the paywalled standard) |
| sources/power-electronics-and-protection/wikipedia-emc-immunity-bundle.md | Wikipedia bundle: IEC 61000-4-5, -4-2, -4-4; Electromagnetic shielding (secondary) |
| sources/power-electronics-and-protection/ti-esd-protection-guides.md | TI SSZB130E System-Level ESD Protection Guide and SLVA680A ESD Protection Layout Guide (vendor, primary) |
| sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md | IACS UR E10 Rev.6: Test Specification for Type Approval (classification societies, primary; defers to IEC 60945) |
| sources/power-electronics-and-protection/iec60945-and-imo-a694.md | IMO Resolution A.694(17) full text and the VDE preview of IEC 60945 ed. 3 (primary) |
| sources/power-electronics-and-protection/mccsemi-iso16750-2-load-dump.md | MCC Semi: Understanding ISO 16750-2 Load Dump Pulses and TVS Diode Calculation (vendor summary) |
| sources/power-electronics-and-protection/mps-cold-crank-to-load-dump-primer.md | MPS: From Cold Crank to Load Dump: A Primer on Automotive Transients (vendor webinar and article) |
| sources/power-electronics-and-protection/wikipedia-protection-bundle.md | Wikipedia bundle: TVS diode; Fuse (electrical); Load dump (secondary) |
| sources/power-electronics-and-protection/littelfuse-fuseology-design-guide.md | Littelfuse Fuseology Design Guide (manufacturer, primary) |
| sources/power-electronics-and-protection/ti-snva489-conducted-emi.md | TI SNVA489C (AN-2162): Simple Success With Conducted EMI From DC-DC Converters (vendor, primary) |
| sources/power-electronics-and-protection/ti-slyy202-emi-isolated-dcdc.md | TI SLYY202: Fundamentals of EMI Requirements for an Isolated DC/DC Converter (vendor white paper; CISPR 32 tables) |
| sources/power-electronics-and-protection/cispr-32-11-25-summaries.md | Test-lab and glossary summaries of CISPR 32, CISPR 11 and CISPR 25 (secondary) |
| sources/power-electronics-and-protection/ti-snva021-layout-guidelines.md | TI SNVA021C (AN-1149): Layout Guidelines for Switching Power Supplies (vendor, primary) |
| sources/power-electronics-and-protection/ti-spra953-thermal-metrics.md | TI SPRA953D: Semiconductor and IC Package Thermal Metrics (vendor, primary) |
| sources/power-electronics-and-protection/batteryuniversity-charging-bundle.md | Battery University bundle: BU-409, BU-410, BU-403, BU-205 (reputable secondary) |
| sources/power-electronics-and-protection/ti-bq24075-charger-power-path.md | TI BQ2407x datasheet: 1-cell linear chargers with power path (vendor datasheet, primary) |
| sources/power-electronics-and-protection/ti-slua450-impedance-track.md | TI SLUA450A: Theory and Implementation of Impedance Track fuel gauging (vendor, primary) |
| sources/power-electronics-and-protection/ti-bq2970-cell-protector.md | TI BQ297xx datasheet: single-cell voltage and current protector (vendor datasheet, primary) |
| sources/power-electronics-and-protection/wikipedia-battery-management-system.md | Wikipedia: Battery management system (secondary) |

Twenty-nine files (several are bundles of two to four pages) rather than the suggested eight to fifteen: the subject spans six areas (regulators, EMC, immunity standards, front-end protection, automotive and marine, batteries) and each needed at least one primary or vendor document; the standards themselves (IEC 61000-4-x, IEC 60945, ISO 16750-2, CISPR) are paywalled, so each is covered by a vendor overview plus a second source that agrees. Pages that could not be fetched are listed under "What could not be sourced well".

## Concepts

| slug | name | kind | layer | is-a | part-of | requires | source confidence | criteria (must_not) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| power-loss-and-energy-conservation | Where the lost power goes: energy conservation in power conversion | principle | black_box | - | - | maximum-power-transfer | solid | 5 (2) |
| thermal-resistance-and-junction-temperature | Thermal resistance and junction temperature as the limit | mechanism | black_box | - | - | power-loss-and-energy-conservation | solid | 5 (2) |
| linear-regulator-and-ldo | The linear regulator and the LDO: dropout, dissipation and PSRR | component | black_box | - | - | thermal-resistance-and-junction-temperature, power-loss-and-energy-conservation | solid | 5 (2) |
| buck-converter | The buck converter: inductor, switch, duty cycle and conduction modes | mechanism | black_box | - | - | power-loss-and-energy-conservation | solid | 5 (2) |
| boost-and-buck-boost-converters | The boost and the buck-boost: charging the inductor first | mechanism | black_box | - | - | buck-converter | solid | 5 (2) |
| switching-vs-linear-regulation | Switching versus linear regulation: efficiency against ripple, noise and complexity | trade_off | black_box | - | - | linear-regulator-and-ldo, buck-converter | solid | 5 (2) |
| feedback-control-stability | Feedback control stability: phase margin and compensation | principle | black_box | - | - | linear-regulator-and-ldo, buck-converter | solid | 5 (2) |
| inductor-saturation | Inductor saturation | failure_mode | black_box | - | - | buck-converter | solid | 5 (2) |
| flyback-and-isolated-supplies | The flyback and isolated supplies: why isolate and how a transformer does it | component | black_box | - | - | boost-and-buck-boost-converters | solid | 5 (2) |
| loop-area-principle | The loop-area principle: every current returns | principle | black_box | - | - | physical-layer | solid | 5 (2) |
| common-mode-and-differential-mode-noise | Common-mode and differential-mode noise and the input filter | mechanism | black_box | - | - | loop-area-principle, buck-converter | solid | 5 (2) |
| conducted-and-radiated-emissions-limits | Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes | definition | black_box | - | - | common-mode-and-differential-mode-noise, loop-area-principle | solid | 5 (2) |
| grounding-and-shielding | Grounding and shielding | design_pattern | black_box | - | - | loop-area-principle, common-mode-and-differential-mode-noise | solid | 5 (2) |
| tvs-diode-clamping | The TVS diode: breakdown, clamping voltage and peak pulse power | component | black_box | - | - | power-loss-and-energy-conservation | solid | 5 (2) |
| surge-immunity-iec-61000-4-5 | Surge immunity per IEC 61000-4-5: the combination wave | mechanism | black_box | - | - | tvs-diode-clamping | solid | 5 (2) |
| esd-immunity-iec-61000-4-2 | ESD immunity per IEC 61000-4-2: contact and air discharge | mechanism | black_box | - | - | tvs-diode-clamping, loop-area-principle | solid | 5 (2) |
| eft-burst-iec-61000-4-4 | Electrical fast transients per IEC 61000-4-4 | definition | black_box | - | - | surge-immunity-iec-61000-4-5 | solid | 4 (2) |
| reverse-polarity-protection | Reverse-polarity protection: diode versus ideal-diode MOSFET | trade_off | black_box | - | - | power-loss-and-energy-conservation | solid | 4 (2) |
| input-protection-front-end | The input protection front end as a system: fuse, reverse polarity, clamp and inrush | design_pattern | black_box | - | - | reverse-polarity-protection, tvs-diode-clamping, surge-immunity-iec-61000-4-5 | solid | 5 (2) |
| protection-robustness-vs-voltage-drop | Protection robustness against voltage drop | trade_off | black_box | - | - | input-protection-front-end, reverse-polarity-protection | solid | 4 (2) |
| automotive-load-dump-and-cold-crank | Automotive transients: load dump and cold crank | failure_mode | black_box | - | - | tvs-diode-clamping, input-protection-front-end | thin | 5 (2) |
| iec-60945-maritime-equipment | IEC 60945: what maritime equipment must survive beyond the generic standard | definition | black_box | - | - | conducted-and-radiated-emissions-limits, surge-immunity-iec-61000-4-5, esd-immunity-iec-61000-4-2 | solid | 5 (2) |
| li-ion-cc-cv-charging | Li-ion CC/CV charging and why other chemistries differ | mechanism | black_box | - | - | linear-regulator-and-ldo | solid | 5 (2) |
| charger-ic-and-power-path-management | Charger ICs and power-path management | component | black_box | - | - | li-ion-cc-cv-charging, thermal-resistance-and-junction-temperature | solid | 4 (2) |
| fuel-gauging | Fuel gauging as a black box | mechanism | black_box | - | - | li-ion-cc-cv-charging | solid | 4 (2) |
| cell-protection-and-balancing | Cell protection and balancing in packs | mechanism | black_box | - | - | li-ion-cc-cv-charging | solid | 5 (2) |

Coverage against the brief: the four principles asked for are separate `principle` or `trade_off` nodes (`power-loss-and-energy-conservation`, `feedback-control-stability`, `loop-area-principle`, `protection-robustness-vs-voltage-drop`), each linked by `same_principle` to the existing concepts that share them (the RF power amplifier, maximum power transfer, AGC, congestion control, differential signalling, TCP versus UDP); the switching-regulator control loop is folded into the feedback principle as its instance rather than duplicated; the LDO's ESR stability lives in the LDO concept's limits slot and points to the principle; inrush limiting and fuse coordination are folded into the front-end system concept; the LISN and immunity-versus-emissions are inside the emissions concept; common-mode versus differential-mode noise and the input filter are one node; lead-acid and LiFePO4 charging are the limits slot of the CC/CV concept; cold crank shares the automotive node with load dump. Every criterion carries a slot, axes, a source path and a confidence flag; every concept has at most five points and at most two `must_not` entries (the wrong belief in quotes) and three sample prompts (scenario, what_if, why_not) drafted against the quality gate (one idea, no key term given away, not yes/no, within the black-box layer).

Numbers carried in the criteria, with their source: LDO dropout 350 mV at 1 A, 2 to 3.65 V dropout region, PSRR weak at 100 kHz to 1 MHz, CSR window 0.2 to 9 ohm, 285 C/W SOT-23, 73.3 / 82.5 percent efficiency (SLVA079); D = VOUT / (VIN x eta), ripple 20 to 40 percent, 90 / 80 percent efficiency estimates, COUT = dIL / (8 fS dV), boost ISW = dIL / 2 + IOUT / (1 - D) (SLVA477/372); filter cutoff 500 Hz to 5 kHz against 100 to 500 kHz switching, IO(crit) = dIL / 2, 5 to 10 percent of load, deadtime (SLVA057); 45 to 60 degrees phase margin, -20 dB/decade, Type II 90 and Type III 180 degrees (SLVA662); ferrite 0.2 to 0.5 T, Isat at 10/20/30 percent drop (Coilcraft, Wikipedia); flyback 50 to 100 W, RHP zero, slope compensation above 50 percent (Wikipedia); VISO 5700 Vrms, VIOTM 8000 Vpk, 1.6 and 1.875 x VIORM, 37.5 years (SLYY063); inrush 6.88 A and 960 mV for 100 uF, 121 us for 22 uF at 600 mA (SLVA670); 1.8 V to 1.2 V alkaline, 51 to 85 milliohm FETs (SLVA139), -14 V for 60 s, 2 to 3 A diode limit (MPS); VCLAMP = VBR + I x RDYN, 59.8 / 63.4 / 54.2 / 39 V, 4000 W derating to 2000 W, 936 against 1543 W (SLVAE37); 1.2/50 and 8/20 us, 2 / 12 / 42 ohm, 500 V to 4 kV classes, 24 / 84 / 500 A at 1 kV (ST AN4275); 150 pF / 330 ohm, 0.8 ns, 30 A, 2/4/6/8 kV contact and 2/4/8/15 kV air, 4 x 10^10 A/s, 0.25 nH = 10 V, 16 A TLP, 0.13 to 10 pF (TI ESD guides, Wikipedia); EFT 5/50 ns, 5 or 100 kHz, 15 ms bursts every 300 ms, 2 kV / 1 kV, 5 min per polarity; surge 1 kV / 0.5 kV, 5 per polarity; ESD 6 kV contact / 8 kV air, 10 per polarity; marine supply +6/-10 percent, +/-20 percent 1.5 s, +30/-25 percent battery, 3 x 30 s interruptions; 55 / 70 C dry heat, 95 percent damp heat, -25 C cold, 0.7 g vibration, 4 x 7-day salt mist; conducted emissions from 10 kHz, 96 to 50 / 60 to 50 / 50 dBuV; radiated to 2 GHz, 24 dBuV/m at 156 to 165 MHz; 3 V rms raised to 10 V at 2 to 25 MHz spot frequencies; 10 V/m (IACS UR E10); CISPR 32 Class B 66 to 56 / 56 / 60 dBuV quasi-peak, average 10 dB lower, Class A 79 / 73, radiated 30 / 37 and 40 / 47 dBuV/m at 10 m, above 1 GHz 50 / 70 dBuV/m at 3 m; CISPR 25 class 1 to 5 about 42 to 18 dBuV/m; 70 kHz switching to stay below 150 kHz (SLYY202, summaries); LISN 50 uH / 50 ohm, Lf 1 to 10 uH, Cd >= 4 CIN, ESR about sqrt(Lf / CIN), 40 dB attenuation examples (AN-2162); 15 mil per ampere, one via per 200 mA (AN-1149); theta-JA 70 to 95 percent through the board, 1s versus 2s2p 50 percent, altitude 1.2 at 8350 ft, psi-JT 0.5 to 2 C/W against theta-JC 4 to 15 C/W (SPRA953D); fuse derating 25 percent, 75 percent loading, pulse I2t under 20 percent of melting I2t, 135 and 200 percent overload points, 10 kA interrupting (Littelfuse), 2x rating in 1 s / 0.1 s / tens of seconds, 80 percent at 100 C (Wikipedia); load dump 101 / 202 V unsuppressed, 35 V test B, 10 ms rise, 400 ms, 0.5 to 4 ohm, 16.5 A, 577.5 W, 88 ms equivalent width, 6.6 kW class, over 10 J (MCC Semi, MPS, Wikipedia); cold crank 3 V at 15 ms, 6 V to 1 s, 2 Hz, 2.8 V design target, 60 percent less battery power at -18 C (MPS); Li-ion 4.20 V +/-50 mV, 0.5 to 1 C, termination at 3 to 5 percent (10 percent default), 0 to 45 C, no charge below 0 C, 4.10 V gives 80 to 90 percent; lead acid 2.30 to 2.45 V, float 2.25 to 2.27 V, -3 mV/C, 12 to 16 h; LiFePO4 3.65 V, 3.2 V nominal, 270 C, 2000 cycles (Battery University); VLOWV 3.0 V, VIN-DPM 4.5 V, DPPM 30 to 180 mV, supplement at VBAT - 40 mV, timers 1800 / 18000 s, 125 C and 20,000 h, OVP 6.6 V (BQ2407x); 30 min relaxation, 4 uV/s, 5 h cap, Qmax = Q / (DOD2 - DOD1), 10 to 40 C, 3737 to 3800 mV exclusion, 37 / 90 percent, C/20, 15-point resistance table (SLUA450); OVP 3.85 to 4.60 V in 50 mV steps, 1 to 1.25 s, UVP 2.0 to 2.8 V, OCC -45 to -150 mV, OCD 90 to 200 mV, SCD 0.3 to 0.6 V in 250 us (BQ297xx); 255 BMS nodes (Wikipedia).

## Links

All in `inbox/links-power-electronics-and-protection.yaml` with `confirmed: false`. Two sections: from the new concepts' frontmatter; from existing concepts to new ones (neighbour or same_principle only). Analogy targets are not in the links file.

### From the new concepts

| from | to | type | justification |
| --- | --- | --- | --- |
| power-loss-and-energy-conservation | maximum-power-transfer | requires | its 'maximum power is not maximum efficiency' result is the first accounting of where power goes between a source and a load, and it states why a supply is designed for near-zero source impedance |
| power-loss-and-energy-conservation | thermal-resistance-and-junction-temperature | neighbour | the lost watts become junction temperature through the thermal resistance |
| power-loss-and-energy-conservation | linear-regulator-and-ldo | neighbour | the LDO's (Vi - Vo) x Io is the simplest instance of the accounting |
| power-loss-and-energy-conservation | switching-vs-linear-regulation | neighbour | the trade-off is the accounting applied to the choice of regulator |
| power-loss-and-energy-conservation | tvs-diode-clamping | neighbour | a TVS stores the surge's joules as heat, which is the transient form of the same accounting |
| power-loss-and-energy-conservation | power-amplifier-linearity-and-efficiency | same_principle | a class A stage dissipates most of its supply power at all times; the PA's efficiency figure is the same accounting at radio frequency (principle: power-loss-and-energy-conservation) |
| thermal-resistance-and-junction-temperature | power-loss-and-energy-conservation | requires | the watts that heat the junction must be counted before TJ = TA + R x P means anything |
| thermal-resistance-and-junction-temperature | linear-regulator-and-ldo | neighbour | PD(max) = (TJmax - TA) / R_thetaJA is the LDO's real current limit |
| thermal-resistance-and-junction-temperature | charger-ic-and-power-path-management | neighbour | a linear charger's thermal regulation folds current back at the junction limit |
| thermal-resistance-and-junction-temperature | inductor-saturation | neighbour | heat lowers a ferrite's saturation flux and raises DCR, moving the knee down |
| thermal-resistance-and-junction-temperature | tvs-diode-clamping | neighbour | TVS pulse-power ratings derate with temperature, roughly halving at 85 C |
| thermal-resistance-and-junction-temperature | iec-60945-maritime-equipment | neighbour | the 55 or 70 C dry-heat condition is the ambient every marine derating is done at |
| linear-regulator-and-ldo | thermal-resistance-and-junction-temperature | requires | an LDO is sized by its dissipation limit PD(max) = (TJmax - TA) / R_thetaJA |
| linear-regulator-and-ldo | power-loss-and-energy-conservation | requires | its efficiency bound Vo / Vi and its dissipation (Vi - Vo) x Io are the energy accounting |
| linear-regulator-and-ldo | switching-vs-linear-regulation | neighbour | the trade-off in which the LDO is one of the two options |
| linear-regulator-and-ldo | buck-converter | neighbour | the alternative it is weighed against |
| linear-regulator-and-ldo | feedback-control-stability | neighbour | the ESR window ('tunnel of death') is the simplest loop-stability case |
| linear-regulator-and-ldo | charger-ic-and-power-path-management | neighbour | a linear charger is an LDO with a current limit and the cell as its load |
| linear-regulator-and-ldo | lna-noise-figure-cascade-and-sensitivity | neighbour | LDO noise and PSRR are why it feeds the clean rails of a receiver front end |
| buck-converter | power-loss-and-energy-conservation | requires | why switching is efficient and where its residual losses go is the accounting |
| buck-converter | common-mode-and-differential-mode-noise | causes | the buck's pulsating input current is the origin of conducted differential-mode noise |
| buck-converter | boost-and-buck-boost-converters | neighbour | the same three parts rearranged for stepping up |
| buck-converter | linear-regulator-and-ldo | neighbour | the alternative it is weighed against |
| buck-converter | switching-vs-linear-regulation | neighbour | the trade-off in which the buck is one of the two options |
| buck-converter | inductor-saturation | neighbour | the buck's peak current IOUT + dIL / 2 is what Isat is measured against |
| buck-converter | feedback-control-stability | neighbour | the buck power stage is the standard plant the loop is compensated around |
| boost-and-buck-boost-converters | buck-converter | requires | inductor, duty cycle, volt-second balance and conduction modes are taken from the buck |
| boost-and-buck-boost-converters | flyback-and-isolated-supplies | neighbour | the flyback is a buck-boost with its inductor split into a transformer |
| boost-and-buck-boost-converters | inductor-saturation | neighbour | the boost inductor carries IOUT / (1 - D), so saturation strikes it first |
| boost-and-buck-boost-converters | reverse-polarity-protection | neighbour | a series diode's drop costs a cell-fed boost its efficiency and headroom |
| boost-and-buck-boost-converters | automotive-load-dump-and-cold-crank | neighbour | cold crank is what forces a buck-boost onto a 12 V rail |
| boost-and-buck-boost-converters | feedback-control-stability | neighbour | the right-half-plane zero of boost-derived stages limits loop bandwidth |
| switching-vs-linear-regulation | linear-regulator-and-ldo | requires | one side of the trade must be known first |
| switching-vs-linear-regulation | buck-converter | requires | the other side of the trade must be known first |
| switching-vs-linear-regulation | power-loss-and-energy-conservation | neighbour | the trade is decided by counting the watts |
| switching-vs-linear-regulation | thermal-resistance-and-junction-temperature | neighbour | the linear option's budget is the package's thermal limit |
| switching-vs-linear-regulation | common-mode-and-differential-mode-noise | neighbour | the noise and filter are the switcher's tax |
| switching-vs-linear-regulation | charger-ic-and-power-path-management | neighbour | the linear charger is the trade decided for linear on purpose, with thermal foldback as the price |
| switching-vs-linear-regulation | power-amplifier-linearity-and-efficiency | same_principle | class A linear versus switching PA classes is the same trade of fidelity against efficiency (principle: power-loss-and-energy-conservation) |
| feedback-control-stability | linear-regulator-and-ldo | requires | the simplest regulator loop, whose ESR window shows the stability problem |
| feedback-control-stability | buck-converter | requires | the standard plant, with its LC double pole, that the compensator shapes |
| feedback-control-stability | common-mode-and-differential-mode-noise | neighbour | an undamped input filter interacts with the converter's negative input impedance and eats margin |
| feedback-control-stability | flyback-and-isolated-supplies | neighbour | the optocoupler adds a pole and the RHP zero forces a low crossover |
| feedback-control-stability | boost-and-buck-boost-converters | neighbour | their right-half-plane zero in continuous conduction limits bandwidth |
| feedback-control-stability | receiver-dynamic-range-ip3-and-agc | same_principle | an AGC loop with delay and high gain hunts for the same reason a regulator rings (principle: feedback-control-stability) |
| feedback-control-stability | congestion-control-slow-start-aimd | same_principle | the congestion window is a delayed feedback loop that oscillates if its correction is too strong (principle: feedback-control-stability) |
| inductor-saturation | buck-converter | requires | the peak current it is measured against and the ripple that grows past the knee come from the buck |
| inductor-saturation | boost-and-buck-boost-converters | neighbour | their inductors carry the scaled-up input current, so they saturate first |
| inductor-saturation | flyback-and-isolated-supplies | neighbour | the flyback stores all its energy in a gapped core for exactly this reason |
| inductor-saturation | thermal-resistance-and-junction-temperature | neighbour | temperature moves the saturation knee |
| inductor-saturation | ethernet-magnetics-and-isolation | neighbour | the same B-H physics makes the Ethernet transformer saturate on DC through its windings |
| flyback-and-isolated-supplies | boost-and-buck-boost-converters | requires | the flyback is the buck-boost topology with its inductor split into a transformer |
| flyback-and-isolated-supplies | ethernet-magnetics-and-isolation | neighbour | the same transformer idea used for signals at 1500 Vrms |
| flyback-and-isolated-supplies | common-mode-and-differential-mode-noise | neighbour | its interwinding capacitance is the source of common-mode emissions |
| flyback-and-isolated-supplies | feedback-control-stability | neighbour | its optocoupler feedback adds a pole to the loop |
| flyback-and-isolated-supplies | inductor-saturation | neighbour | its gapped core is the answer to storing energy without saturating |
| flyback-and-isolated-supplies | grounding-and-shielding | neighbour | the ground loops isolation breaks are the subject of grounding |
| loop-area-principle | physical-layer | requires | it is a statement about how a signal's current returns on a medium, the physical layer's domain |
| loop-area-principle | grounding-and-shielding | neighbour | grounding is the loop-area rule applied to the whole board and enclosure |
| loop-area-principle | common-mode-and-differential-mode-noise | neighbour | the common-mode path exists because the return current has somewhere else to go |
| loop-area-principle | esd-immunity-iec-61000-4-2 | neighbour | the ESD discharge path is the principle's most violent instance (0.25 nH = 10 V) |
| loop-area-principle | buck-converter | neighbour | the buck's hot loop is the first place the rule is applied |
| loop-area-principle | pcb-and-chip-antennas | neighbour | the antenna's dependence on its ground plane is the same physics seen from the radiator's side |
| loop-area-principle | differential-signalling | same_principle | equal and opposite currents in adjacent wires cancel each other's field; twisting keeps the loop small and the coupling equal (principle: loop-area-principle) |
| common-mode-and-differential-mode-noise | loop-area-principle | requires | the common-mode path and its return are a loop-area question |
| common-mode-and-differential-mode-noise | buck-converter | requires | the pulsating input current that produces the differential-mode ripple |
| common-mode-and-differential-mode-noise | conducted-and-radiated-emissions-limits | neighbour | the limits the filtered noise must meet |
| common-mode-and-differential-mode-noise | grounding-and-shielding | neighbour | the common-mode current returns through the ground and chassis |
| common-mode-and-differential-mode-noise | flyback-and-isolated-supplies | neighbour | the isolated converter's interwinding capacitance is the common-mode source |
| common-mode-and-differential-mode-noise | feedback-control-stability | neighbour | the input filter must be damped so it does not destabilise the converter |
| common-mode-and-differential-mode-noise | ethernet-magnetics-and-isolation | neighbour | the common-mode choke is the same device as in the Ethernet magnetics |
| common-mode-and-differential-mode-noise | differential-signalling | same_principle | separating what is common to both wires from what differs between them, applied to currents instead of voltages (principle: differential-signalling) |
| conducted-and-radiated-emissions-limits | common-mode-and-differential-mode-noise | requires | the conducted measurement sees exactly these two modes |
| conducted-and-radiated-emissions-limits | loop-area-principle | requires | the radiated measurement sees the loops |
| conducted-and-radiated-emissions-limits | conducted-vs-radiated-testing | neighbour | the same conducted/radiated split from the transmitter's side |
| conducted-and-radiated-emissions-limits | harmonics-and-spurious-emissions | neighbour | the transmitter's version of the emissions problem |
| conducted-and-radiated-emissions-limits | spectrum-analyser-measurements | neighbour | the instrument behind the LISN and the antenna |
| conducted-and-radiated-emissions-limits | iec-60945-maritime-equipment | neighbour | the product-family standard that sits above the generic limits for ships |
| conducted-and-radiated-emissions-limits | grounding-and-shielding | neighbour | the remedy for the radiated half |
| grounding-and-shielding | loop-area-principle | requires | grounding is the loop-area rule applied at system scale |
| grounding-and-shielding | common-mode-and-differential-mode-noise | requires | the common-mode current is what the grounding scheme must give a path to |
| grounding-and-shielding | esd-immunity-iec-61000-4-2 | neighbour | the ESD ground shift is grounding's hardest test |
| grounding-and-shielding | conducted-and-radiated-emissions-limits | neighbour | shielding and grounding are the radiated remedy |
| grounding-and-shielding | flyback-and-isolated-supplies | neighbour | isolation breaks the ground loops that grounding cannot |
| grounding-and-shielding | ethernet-magnetics-and-isolation | neighbour | the shielded RJ45 and Bob Smith termination are grounding at a port |
| grounding-and-shielding | iec-60945-maritime-equipment | neighbour | the earthing and compass-safe-distance rules are marine grounding requirements |
| grounding-and-shielding | conducted-vs-radiated-testing | neighbour | the shielded room of the chamber is the same physics scaled up |
| tvs-diode-clamping | power-loss-and-energy-conservation | requires | the joules stored as heat decide the device's size and rating |
| tvs-diode-clamping | surge-immunity-iec-61000-4-5 | neighbour | the clamp that the surge test is sized around |
| tvs-diode-clamping | esd-immunity-iec-61000-4-2 | neighbour | the clamp at the connector in the ESD path |
| tvs-diode-clamping | automotive-load-dump-and-cold-crank | neighbour | the kilowatt-class clamp for the load-dump pulse |
| tvs-diode-clamping | input-protection-front-end | neighbour | one stage of the front end |
| tvs-diode-clamping | thermal-resistance-and-junction-temperature | neighbour | the pulse-power rating derates with temperature |
| tvs-diode-clamping | can-bus | neighbour | CAN lines need 24 V working-voltage clamps because of possible battery miswiring |
| surge-immunity-iec-61000-4-5 | tvs-diode-clamping | requires | the clamp's current rating, clamp voltage and waveform are what the test exercises |
| surge-immunity-iec-61000-4-5 | esd-immunity-iec-61000-4-2 | neighbour | nanoseconds and little energy against microseconds and much energy |
| surge-immunity-iec-61000-4-5 | eft-burst-iec-61000-4-4 | neighbour | the repetitive low-energy neighbour where filtering, not clamping, decides |
| surge-immunity-iec-61000-4-5 | automotive-load-dump-and-cold-crank | neighbour | the same clamping problem a thousand times longer |
| surge-immunity-iec-61000-4-5 | input-protection-front-end | neighbour | the front end is sized by the surge case |
| surge-immunity-iec-61000-4-5 | iec-60945-maritime-equipment | neighbour | the marine standard sets its levels (1 kV line-earth, 0.5 kV line-line) |
| surge-immunity-iec-61000-4-5 | power-over-ethernet | neighbour | the 42 ohm signal-line coupling is what PoE port protection is sized for |
| esd-immunity-iec-61000-4-2 | tvs-diode-clamping | requires | the clamp at the connector is what diverts the strike |
| esd-immunity-iec-61000-4-2 | loop-area-principle | requires | the inductance of the discharge path sets the voltage the IC sees |
| esd-immunity-iec-61000-4-2 | surge-immunity-iec-61000-4-5 | neighbour | the energy-dominated neighbour |
| esd-immunity-iec-61000-4-2 | eft-burst-iec-61000-4-4 | neighbour | the repetitive upset-only neighbour |
| esd-immunity-iec-61000-4-2 | grounding-and-shielding | neighbour | the ground-shift half of ESD failures is a grounding problem |
| esd-immunity-iec-61000-4-2 | usb-signalling-and-speed-tiers | neighbour | USB connectors are the typical entry point and set the capacitance budget |
| esd-immunity-iec-61000-4-2 | can-bus | neighbour | CAN lines need bus-specific ESD parts with a 24 V working voltage |
| esd-immunity-iec-61000-4-2 | antenna-as-transducer | neighbour | the antenna is a low-impedance entry for ESD and needs sub-picofarad protection |
| esd-immunity-iec-61000-4-2 | end-to-end-vs-hop-by-hop | same_principle | a check at each part's pins cannot protect the assembled product; only protection at the system boundary can (principle: end-to-end-vs-hop-by-hop) |
| eft-burst-iec-61000-4-4 | surge-immunity-iec-61000-4-5 | requires | it is defined by contrast with the surge test's waveform and energy |
| eft-burst-iec-61000-4-4 | esd-immunity-iec-61000-4-2 | neighbour | the single-event nanosecond neighbour |
| eft-burst-iec-61000-4-4 | common-mode-and-differential-mode-noise | neighbour | the coupling clamp injects the bursts in common mode |
| eft-burst-iec-61000-4-4 | iec-60945-maritime-equipment | neighbour | the marine standard sets its levels (2 kV power, 1 kV signal) |
| eft-burst-iec-61000-4-4 | grounding-and-shielding | neighbour | its cure is grounding and filtering, not clamping |
| reverse-polarity-protection | power-loss-and-energy-conservation | requires | the diode's drop and dissipation are priced by the accounting |
| reverse-polarity-protection | input-protection-front-end | neighbour | one stage of the front end |
| reverse-polarity-protection | protection-robustness-vs-voltage-drop | neighbour | the clearest instance of the trade |
| reverse-polarity-protection | tvs-diode-clamping | neighbour | lines that may see reverse plug-in need a bidirectional TVS |
| reverse-polarity-protection | boost-and-buck-boost-converters | neighbour | the diode's cost is largest in front of a cell-fed boost |
| reverse-polarity-protection | iec-60945-maritime-equipment | neighbour | IMO A.694(17) writes the reversal requirement into the marine standard |
| input-protection-front-end | reverse-polarity-protection | requires | a stage of the front end |
| input-protection-front-end | tvs-diode-clamping | requires | a stage of the front end |
| input-protection-front-end | surge-immunity-iec-61000-4-5 | requires | the sizing case that fixes the order and ratings of the stages |
| input-protection-front-end | automotive-load-dump-and-cold-crank | neighbour | its harshest variant |
| input-protection-front-end | protection-robustness-vs-voltage-drop | neighbour | its running cost |
| input-protection-front-end | iec-60945-maritime-equipment | neighbour | the supply band and reversal requirement are its design inputs |
| input-protection-front-end | common-mode-and-differential-mode-noise | neighbour | the EMI filter is one of its stages |
| input-protection-front-end | thermal-resistance-and-junction-temperature | neighbour | its fuse and clamp are derated by temperature |
| input-protection-front-end | power-over-ethernet | neighbour | PoE port protection is the same pattern on a data connector |
| protection-robustness-vs-voltage-drop | input-protection-front-end | requires | the stages whose running cost is being traded |
| protection-robustness-vs-voltage-drop | reverse-polarity-protection | requires | the diode-versus-MOSFET choice is the trade in its purest form |
| protection-robustness-vs-voltage-drop | power-loss-and-energy-conservation | neighbour | the accounting that prices the drop |
| protection-robustness-vs-voltage-drop | tvs-diode-clamping | neighbour | the shunt side of the trade |
| protection-robustness-vs-voltage-drop | linear-regulator-and-ldo | neighbour | the headroom the series elements consume is the LDO's dropout |
| protection-robustness-vs-voltage-drop | automotive-load-dump-and-cold-crank | neighbour | where clamp-versus-series is decided in anger |
| protection-robustness-vs-voltage-drop | tcp-vs-udp-choice | neighbour | the same shape: a continuous overhead paid for a rare guarantee |
| automotive-load-dump-and-cold-crank | tvs-diode-clamping | requires | the load-dump clamp is a TVS sized by energy |
| automotive-load-dump-and-cold-crank | input-protection-front-end | requires | it is the front end's harshest specification |
| automotive-load-dump-and-cold-crank | surge-immunity-iec-61000-4-5 | neighbour | the same clamping problem a thousand times shorter |
| automotive-load-dump-and-cold-crank | protection-robustness-vs-voltage-drop | neighbour | clamp versus series surge stopper is this trade |
| automotive-load-dump-and-cold-crank | boost-and-buck-boost-converters | neighbour | cold crank forces a buck-boost onto the 12 V rail |
| automotive-load-dump-and-cold-crank | can-bus | neighbour | the 24 V working-voltage CAN parts exist because a bus line can be shorted to the battery |
| automotive-load-dump-and-cold-crank | iec-60945-maritime-equipment | neighbour | the ship's battery-fed +30 / -25 percent supply band is the marine cousin |
| iec-60945-maritime-equipment | conducted-and-radiated-emissions-limits | requires | it parameterises the emissions tests for ships |
| iec-60945-maritime-equipment | surge-immunity-iec-61000-4-5 | requires | it parameterises the surge test for ships |
| iec-60945-maritime-equipment | esd-immunity-iec-61000-4-2 | requires | it parameterises the ESD test for ships |
| iec-60945-maritime-equipment | eft-burst-iec-61000-4-4 | neighbour | the fourth immunity test it parameterises |
| iec-60945-maritime-equipment | input-protection-front-end | neighbour | its supply band and reversal requirement are the front end's inputs |
| iec-60945-maritime-equipment | thermal-resistance-and-junction-temperature | neighbour | its 70 C console case drives thermal derating |
| iec-60945-maritime-equipment | grounding-and-shielding | neighbour | its earthing and compass rules are grounding requirements |
| iec-60945-maritime-equipment | conducted-vs-radiated-testing | neighbour | its 3 m radiated test is the chamber measurement |
| iec-60945-maritime-equipment | lna-noise-figure-cascade-and-sensitivity | neighbour | the VHF notch and HF spot frequencies protect receiver sensitivity on board |
| li-ion-cc-cv-charging | linear-regulator-and-ldo | requires | a CC/CV charger is a regulator with a current loop and a voltage loop; the linear ones are LDOs with the cell as load |
| li-ion-cc-cv-charging | charger-ic-and-power-path-management | neighbour | the part that implements the profile |
| li-ion-cc-cv-charging | cell-protection-and-balancing | neighbour | the protector's trip sits just above the 4.20 V ceiling |
| li-ion-cc-cv-charging | fuel-gauging | neighbour | the gauge depends on the chemistry's curve and the charger's termination |
| li-ion-cc-cv-charging | thermal-resistance-and-junction-temperature | neighbour | a linear charger's (VIN - VBAT) x ICHG is bounded by the junction limit |
| li-ion-cc-cv-charging | charge-storage-and-leakage | same_principle | a cell self-discharges like a leaky store, which is why floats, top-ups and balancing exist (principle: charge-storage-and-leakage) |
| charger-ic-and-power-path-management | li-ion-cc-cv-charging | requires | the profile the IC implements |
| charger-ic-and-power-path-management | thermal-resistance-and-junction-temperature | requires | its thermal foldback exists because of the linear dissipation |
| charger-ic-and-power-path-management | cell-protection-and-balancing | neighbour | the independent last line inside the pack, deliberately not a charger function |
| charger-ic-and-power-path-management | fuel-gauging | neighbour | the gauge needs the charger's termination to define 'full' |
| charger-ic-and-power-path-management | usb-c-cc-pins-and-power-delivery | neighbour | the input the charger may draw is negotiated over the CC pins |
| charger-ic-and-power-path-management | linear-regulator-and-ldo | neighbour | a linear charger is an LDO with a current limit |
| charger-ic-and-power-path-management | input-protection-front-end | neighbour | the adapter connector in front of it is a front end |
| fuel-gauging | li-ion-cc-cv-charging | requires | the chemistry's curve and the charger's termination define what 'full' means |
| fuel-gauging | charger-ic-and-power-path-management | neighbour | the other pack function sharing the same taps |
| fuel-gauging | cell-protection-and-balancing | neighbour | the other pack function sharing the same taps |
| fuel-gauging | retransmission-timeout | neighbour | both learn a parameter from noisy observations with smoothing and guards |
| fuel-gauging | charge-storage-and-leakage | same_principle | the self-discharge the coulomb counter cannot see is the leaky store (principle: charge-storage-and-leakage) |
| cell-protection-and-balancing | li-ion-cc-cv-charging | requires | the ceiling it guards is the CC/CV voltage |
| cell-protection-and-balancing | charger-ic-and-power-path-management | neighbour | the charger it is deliberately independent of |
| cell-protection-and-balancing | fuel-gauging | neighbour | the other pack function sharing the same taps |
| cell-protection-and-balancing | thermal-resistance-and-junction-temperature | neighbour | its FETs and bleed resistors are thermally limited |
| cell-protection-and-balancing | input-protection-front-end | neighbour | contactor precharge is the inrush problem seen from the battery's side |

### From existing concepts to the new ones

| from | to | type | justification |
| --- | --- | --- | --- |
| differential-signalling | loop-area-principle | same_principle | twisting a pair keeps the loop small and the coupling equal; the pair's field cancellation is the loop-area rule (principle: loop-area-principle) |
| differential-signalling | common-mode-and-differential-mode-noise | same_principle | the common/differential split of supply-line currents is the same decomposition as the receiver's (principle: differential-signalling) |
| termination-as-impedance-matching | loop-area-principle | neighbour | the return path under a terminated trace is where the loop-area rule and the transmission-line rule meet |
| physical-layer | loop-area-principle | neighbour | how a signal's current returns on the medium is a physical-layer question |
| ethernet-magnetics-and-isolation | flyback-and-isolated-supplies | neighbour | the same transformer isolation idea applied to power instead of signals |
| ethernet-magnetics-and-isolation | common-mode-and-differential-mode-noise | neighbour | the Ethernet common-mode choke is the same device as in a supply's input filter |
| ethernet-magnetics-and-isolation | inductor-saturation | neighbour | DC through the windings saturates the Ethernet transformer by the same B-H physics |
| power-over-ethernet | surge-immunity-iec-61000-4-5 | neighbour | PoE port protection is sized for the 42 ohm signal-line surge coupling |
| power-over-ethernet | input-protection-front-end | neighbour | a PoE port's protection is the front-end pattern on a data connector |
| usb-c-cc-pins-and-power-delivery | charger-ic-and-power-path-management | neighbour | the negotiated source capability is what the charger's input current limit must follow |
| usb-signalling-and-speed-tiers | esd-immunity-iec-61000-4-2 | neighbour | USB connectors are the typical ESD entry point and set the capacitance budget of the clamp |
| can-bus | tvs-diode-clamping | neighbour | CAN lines carry 24 V working-voltage clamps because of possible battery miswiring |
| can-bus | esd-immunity-iec-61000-4-2 | neighbour | CAN lines need bus-specific system-level ESD protection |
| can-bus | automotive-load-dump-and-cold-crank | neighbour | the bus-side consequence of the automotive supply's transients |
| rs232-and-rs485 | surge-immunity-iec-61000-4-5 | neighbour | long RS-485 links are the classic 42 ohm signal-line surge case |
| maximum-power-transfer | power-loss-and-energy-conservation | same_principle | its 50 percent efficiency at the match is the first instance of counting where the power goes (principle: power-loss-and-energy-conservation) |
| power-amplifier-linearity-and-efficiency | power-loss-and-energy-conservation | same_principle | the PA's efficiency is the same accounting at radio frequency (principle: power-loss-and-energy-conservation) |
| power-amplifier-linearity-and-efficiency | switching-vs-linear-regulation | same_principle | class A versus switching PA classes is the same fidelity-against-efficiency trade (principle: power-loss-and-energy-conservation) |
| conducted-vs-radiated-testing | conducted-and-radiated-emissions-limits | neighbour | the same conducted/radiated split from the regulator's side |
| conducted-vs-radiated-testing | grounding-and-shielding | neighbour | the chamber's shielded room is the same physics as a product's shield |
| conducted-vs-radiated-testing | iec-60945-maritime-equipment | neighbour | the marine 3 m radiated test is a chamber measurement |
| harmonics-and-spurious-emissions | conducted-and-radiated-emissions-limits | neighbour | the transmitter's emissions problem meets the supply's in the same test |
| spectrum-analyser-measurements | conducted-and-radiated-emissions-limits | neighbour | the instrument behind the LISN and the antenna |
| receiver-dynamic-range-ip3-and-agc | feedback-control-stability | same_principle | an AGC loop hunts for the same reason a regulator rings (principle: feedback-control-stability) |
| congestion-control-slow-start-aimd | feedback-control-stability | same_principle | the congestion window is a delayed feedback loop that oscillates if the correction is too strong (principle: feedback-control-stability) |
| charge-storage-and-leakage | li-ion-cc-cv-charging | same_principle | a cell self-discharges like a leaky store (principle: charge-storage-and-leakage) |
| charge-storage-and-leakage | fuel-gauging | same_principle | the self-discharge the coulomb counter cannot see is the leaky store (principle: charge-storage-and-leakage) |
| end-to-end-vs-hop-by-hop | esd-immunity-iec-61000-4-2 | same_principle | protection at the system boundary, not at each part, is the hardware form of the end-to-end argument (principle: end-to-end-vs-hop-by-hop) |
| lna-noise-figure-cascade-and-sensitivity | linear-regulator-and-ldo | neighbour | the receiver's clean rail is why LDO noise and PSRR matter |
| lna-noise-figure-cascade-and-sensitivity | iec-60945-maritime-equipment | neighbour | the VHF notch and HF spot frequencies protect on-board receiver sensitivity |
| pcb-and-chip-antennas | loop-area-principle | neighbour | the antenna's ground-plane dependence is the loop-area physics from the radiator's side |
| antenna-as-transducer | esd-immunity-iec-61000-4-2 | neighbour | the antenna is a low-impedance entry for ESD and needs sub-picofarad protection |
| retransmission-timeout | fuel-gauging | neighbour | both learn a parameter from noisy observations with smoothing and guards |
| tcp-vs-udp-choice | protection-robustness-vs-voltage-drop | neighbour | the same shape of trade: a continuous overhead for a rare guarantee |

## Cross-topic links

67 proposed links join this subject to another. The ones that carry a shared principle are: `power-loss-and-energy-conservation` with `maximum-power-transfer` and `power-amplifier-linearity-and-efficiency` (rf-engineering); `feedback-control-stability` with `receiver-dynamic-range-ip3-and-agc` (rf-engineering) and `congestion-control-slow-start-aimd` (internet-transport); `loop-area-principle` and `common-mode-and-differential-mode-noise` with `differential-signalling` (embedded-interfaces); `esd-immunity-iec-61000-4-2` with `end-to-end-vs-hop-by-hop` (osi-model); `li-ion-cc-cv-charging` and `fuel-gauging` with `charge-storage-and-leakage` (memory-technologies). The dependency links into other subjects are `loop-area-principle` requires `physical-layer` (osi-model) and `power-loss-and-energy-conservation` requires `maximum-power-transfer` (rf-engineering, itself unconfirmed at the time of writing, so the user may prefer to drop that `requires` and keep only the `same_principle`). The remaining cross-topic links are neighbours: Ethernet magnetics (transformer, common-mode choke, saturation), Power over Ethernet (port protection), USB-C power delivery (charger input), USB and CAN (ESD and clamps), RS-485 (signal-line surge), the RF test and emission concepts (chamber, spurs, spectrum analyser, LNA sensitivity, antennas), and TCP versus UDP (the shape of the robustness trade).

| from | to | type | justification |
| --- | --- | --- | --- |
| power-loss-and-energy-conservation | maximum-power-transfer | requires | its 'maximum power is not maximum efficiency' result is the first accounting of where power goes between a source and a load, and it states why a supply is designed for near-zero source impedance |
| power-loss-and-energy-conservation | power-amplifier-linearity-and-efficiency | same_principle | a class A stage dissipates most of its supply power at all times; the PA's efficiency figure is the same accounting at radio frequency (principle: power-loss-and-energy-conservation) |
| linear-regulator-and-ldo | lna-noise-figure-cascade-and-sensitivity | neighbour | LDO noise and PSRR are why it feeds the clean rails of a receiver front end |
| switching-vs-linear-regulation | power-amplifier-linearity-and-efficiency | same_principle | class A linear versus switching PA classes is the same trade of fidelity against efficiency (principle: power-loss-and-energy-conservation) |
| feedback-control-stability | receiver-dynamic-range-ip3-and-agc | same_principle | an AGC loop with delay and high gain hunts for the same reason a regulator rings (principle: feedback-control-stability) |
| feedback-control-stability | congestion-control-slow-start-aimd | same_principle | the congestion window is a delayed feedback loop that oscillates if its correction is too strong (principle: feedback-control-stability) |
| inductor-saturation | ethernet-magnetics-and-isolation | neighbour | the same B-H physics makes the Ethernet transformer saturate on DC through its windings |
| flyback-and-isolated-supplies | ethernet-magnetics-and-isolation | neighbour | the same transformer idea used for signals at 1500 Vrms |
| loop-area-principle | physical-layer | requires | it is a statement about how a signal's current returns on a medium, the physical layer's domain |
| loop-area-principle | pcb-and-chip-antennas | neighbour | the antenna's dependence on its ground plane is the same physics seen from the radiator's side |
| loop-area-principle | differential-signalling | same_principle | equal and opposite currents in adjacent wires cancel each other's field; twisting keeps the loop small and the coupling equal (principle: loop-area-principle) |
| common-mode-and-differential-mode-noise | ethernet-magnetics-and-isolation | neighbour | the common-mode choke is the same device as in the Ethernet magnetics |
| common-mode-and-differential-mode-noise | differential-signalling | same_principle | separating what is common to both wires from what differs between them, applied to currents instead of voltages (principle: differential-signalling) |
| conducted-and-radiated-emissions-limits | conducted-vs-radiated-testing | neighbour | the same conducted/radiated split from the transmitter's side |
| conducted-and-radiated-emissions-limits | harmonics-and-spurious-emissions | neighbour | the transmitter's version of the emissions problem |
| conducted-and-radiated-emissions-limits | spectrum-analyser-measurements | neighbour | the instrument behind the LISN and the antenna |
| grounding-and-shielding | ethernet-magnetics-and-isolation | neighbour | the shielded RJ45 and Bob Smith termination are grounding at a port |
| grounding-and-shielding | conducted-vs-radiated-testing | neighbour | the shielded room of the chamber is the same physics scaled up |
| tvs-diode-clamping | can-bus | neighbour | CAN lines need 24 V working-voltage clamps because of possible battery miswiring |
| surge-immunity-iec-61000-4-5 | power-over-ethernet | neighbour | the 42 ohm signal-line coupling is what PoE port protection is sized for |
| esd-immunity-iec-61000-4-2 | usb-signalling-and-speed-tiers | neighbour | USB connectors are the typical entry point and set the capacitance budget |
| esd-immunity-iec-61000-4-2 | can-bus | neighbour | CAN lines need bus-specific ESD parts with a 24 V working voltage |
| esd-immunity-iec-61000-4-2 | antenna-as-transducer | neighbour | the antenna is a low-impedance entry for ESD and needs sub-picofarad protection |
| esd-immunity-iec-61000-4-2 | end-to-end-vs-hop-by-hop | same_principle | a check at each part's pins cannot protect the assembled product; only protection at the system boundary can (principle: end-to-end-vs-hop-by-hop) |
| input-protection-front-end | power-over-ethernet | neighbour | PoE port protection is the same pattern on a data connector |
| protection-robustness-vs-voltage-drop | tcp-vs-udp-choice | neighbour | the same shape: a continuous overhead paid for a rare guarantee |
| automotive-load-dump-and-cold-crank | can-bus | neighbour | the 24 V working-voltage CAN parts exist because a bus line can be shorted to the battery |
| iec-60945-maritime-equipment | conducted-vs-radiated-testing | neighbour | its 3 m radiated test is the chamber measurement |
| iec-60945-maritime-equipment | lna-noise-figure-cascade-and-sensitivity | neighbour | the VHF notch and HF spot frequencies protect receiver sensitivity on board |
| li-ion-cc-cv-charging | charge-storage-and-leakage | same_principle | a cell self-discharges like a leaky store, which is why floats, top-ups and balancing exist (principle: charge-storage-and-leakage) |
| charger-ic-and-power-path-management | usb-c-cc-pins-and-power-delivery | neighbour | the input the charger may draw is negotiated over the CC pins |
| fuel-gauging | retransmission-timeout | neighbour | both learn a parameter from noisy observations with smoothing and guards |
| fuel-gauging | charge-storage-and-leakage | same_principle | the self-discharge the coulomb counter cannot see is the leaky store (principle: charge-storage-and-leakage) |
| differential-signalling | loop-area-principle | same_principle | twisting a pair keeps the loop small and the coupling equal; the pair's field cancellation is the loop-area rule (principle: loop-area-principle) |
| differential-signalling | common-mode-and-differential-mode-noise | same_principle | the common/differential split of supply-line currents is the same decomposition as the receiver's (principle: differential-signalling) |
| termination-as-impedance-matching | loop-area-principle | neighbour | the return path under a terminated trace is where the loop-area rule and the transmission-line rule meet |
| physical-layer | loop-area-principle | neighbour | how a signal's current returns on the medium is a physical-layer question |
| ethernet-magnetics-and-isolation | flyback-and-isolated-supplies | neighbour | the same transformer isolation idea applied to power instead of signals |
| ethernet-magnetics-and-isolation | common-mode-and-differential-mode-noise | neighbour | the Ethernet common-mode choke is the same device as in a supply's input filter |
| ethernet-magnetics-and-isolation | inductor-saturation | neighbour | DC through the windings saturates the Ethernet transformer by the same B-H physics |
| power-over-ethernet | surge-immunity-iec-61000-4-5 | neighbour | PoE port protection is sized for the 42 ohm signal-line surge coupling |
| power-over-ethernet | input-protection-front-end | neighbour | a PoE port's protection is the front-end pattern on a data connector |
| usb-c-cc-pins-and-power-delivery | charger-ic-and-power-path-management | neighbour | the negotiated source capability is what the charger's input current limit must follow |
| usb-signalling-and-speed-tiers | esd-immunity-iec-61000-4-2 | neighbour | USB connectors are the typical ESD entry point and set the capacitance budget of the clamp |
| can-bus | tvs-diode-clamping | neighbour | CAN lines carry 24 V working-voltage clamps because of possible battery miswiring |
| can-bus | esd-immunity-iec-61000-4-2 | neighbour | CAN lines need bus-specific system-level ESD protection |
| can-bus | automotive-load-dump-and-cold-crank | neighbour | the bus-side consequence of the automotive supply's transients |
| rs232-and-rs485 | surge-immunity-iec-61000-4-5 | neighbour | long RS-485 links are the classic 42 ohm signal-line surge case |
| maximum-power-transfer | power-loss-and-energy-conservation | same_principle | its 50 percent efficiency at the match is the first instance of counting where the power goes (principle: power-loss-and-energy-conservation) |
| power-amplifier-linearity-and-efficiency | power-loss-and-energy-conservation | same_principle | the PA's efficiency is the same accounting at radio frequency (principle: power-loss-and-energy-conservation) |
| power-amplifier-linearity-and-efficiency | switching-vs-linear-regulation | same_principle | class A versus switching PA classes is the same fidelity-against-efficiency trade (principle: power-loss-and-energy-conservation) |
| conducted-vs-radiated-testing | conducted-and-radiated-emissions-limits | neighbour | the same conducted/radiated split from the regulator's side |
| conducted-vs-radiated-testing | grounding-and-shielding | neighbour | the chamber's shielded room is the same physics as a product's shield |
| conducted-vs-radiated-testing | iec-60945-maritime-equipment | neighbour | the marine 3 m radiated test is a chamber measurement |
| harmonics-and-spurious-emissions | conducted-and-radiated-emissions-limits | neighbour | the transmitter's emissions problem meets the supply's in the same test |
| spectrum-analyser-measurements | conducted-and-radiated-emissions-limits | neighbour | the instrument behind the LISN and the antenna |
| receiver-dynamic-range-ip3-and-agc | feedback-control-stability | same_principle | an AGC loop hunts for the same reason a regulator rings (principle: feedback-control-stability) |
| congestion-control-slow-start-aimd | feedback-control-stability | same_principle | the congestion window is a delayed feedback loop that oscillates if the correction is too strong (principle: feedback-control-stability) |
| charge-storage-and-leakage | li-ion-cc-cv-charging | same_principle | a cell self-discharges like a leaky store (principle: charge-storage-and-leakage) |
| charge-storage-and-leakage | fuel-gauging | same_principle | the self-discharge the coulomb counter cannot see is the leaky store (principle: charge-storage-and-leakage) |
| end-to-end-vs-hop-by-hop | esd-immunity-iec-61000-4-2 | same_principle | protection at the system boundary, not at each part, is the hardware form of the end-to-end argument (principle: end-to-end-vs-hop-by-hop) |
| lna-noise-figure-cascade-and-sensitivity | linear-regulator-and-ldo | neighbour | the receiver's clean rail is why LDO noise and PSRR matter |
| lna-noise-figure-cascade-and-sensitivity | iec-60945-maritime-equipment | neighbour | the VHF notch and HF spot frequencies protect on-board receiver sensitivity |
| pcb-and-chip-antennas | loop-area-principle | neighbour | the antenna's ground-plane dependence is the loop-area physics from the radiator's side |
| antenna-as-transducer | esd-immunity-iec-61000-4-2 | neighbour | the antenna is a low-impedance entry for ESD and needs sub-picofarad protection |
| retransmission-timeout | fuel-gauging | neighbour | both learn a parameter from noisy observations with smoothing and guards |
| tcp-vs-udp-choice | protection-robustness-vs-voltage-drop | neighbour | the same shape of trade: a continuous overhead for a rare guarantee |

## What could not be sourced well

- The standards themselves are paywalled: IEC 61000-4-2, -4-4, -4-5, IEC 60945, ISO 16750-2, ISO 7637-2, CISPR 32/11/25, IEC 60939. Each is covered by a vendor or classification-society summary plus a second agreeing source; the IEC 60945 numbers are the IACS UR E10 harmonised table (which defers to IEC 60945 for navigation and radio equipment), so the user should check the current edition before relying on an individual value. The VDE previews gave only the structure and scope text.
- Analog Devices pages (load-dump protection for 24 V, "Staying Well Grounded", active cell balancing) timed out on every attempt (WebFetch and curl); Henry Ott's grounding tech-tip returned 404; Coilcraft's DC-DC inductor page returned 403; Wikipedia has no CISPR 32 page. Grounding is therefore sourced from the TI layout and ESD notes; balancing from Wikipedia and BU-205 (marked thin); load dump from MCC Semi, MPS and Wikipedia (marked thin as a whole).
- X and Y safety capacitors and the common-mode choke's winding arrangement (criterion c3 of `common-mode-and-differential-mode-noise`) are stated from general knowledge and the TI common-mode-path description; the Wikipedia line-filter page carries no circuit detail. Marked thin.
- The IEC 61000-4-2 current values at 30 ns and 60 ns (16 A and 8 A at 8 kV) are not in any cached source; only the 30 A first peak is.
- NTC inrush limiters, hot-swap controllers, series "surge stopper" devices, JEITA charging guidelines and non-TI fuel-gauge algorithms are not covered by the cached sources and are mentioned only in passing.

## Suggested merges and reclassifications

No merge of existing concepts is proposed. Six questions are logged in the graph review for the user: whether the loop-area principle should remain a separate node from the return-path idea already inside `differential-signalling` and `termination-as-impedance-matching` (recommended: keep it, as the shared parent); whether `common-mode-and-differential-mode-noise` should instead be a criterion of `differential-signalling` (recommended: no); whether a `feedback loops` parent should be created above `feedback-control-stability`, AGC and congestion control (recommended: not yet); whether `power-loss-and-energy-conservation` and `maximum-power-transfer` are distinct (recommended: yes); whether `conducted-and-radiated-emissions-limits` duplicates `conducted-vs-radiated-testing` (recommended: no, measurement environment versus limit tables); and whether a `galvanic isolation` principle should be created above `flyback-and-isolated-supplies` and `ethernet-magnetics-and-isolation` (recommended: only if a third isolated interface is added).
