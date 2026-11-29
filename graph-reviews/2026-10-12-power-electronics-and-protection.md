---
subject: power-electronics-and-protection
date: '2026-10-12'
trigger: add-subject
decisions:
- kind: concept
  what: power-loss-and-energy-conservation
  decision: approved
  note: 'Where the lost power goes: energy conservation in power conversion (principle, solid)'
- kind: concept
  what: thermal-resistance-and-junction-temperature
  decision: approved
  note: Thermal resistance and junction temperature as the limit (mechanism, solid)
- kind: concept
  what: linear-regulator-and-ldo
  decision: approved
  note: 'The linear regulator and the LDO: dropout, dissipation and PSRR (component, solid)'
- kind: concept
  what: buck-converter
  decision: approved
  note: 'The buck converter: inductor, switch, duty cycle and conduction modes (mechanism, solid)'
- kind: concept
  what: boost-and-buck-boost-converters
  decision: approved
  note: 'The boost and the buck-boost: charging the inductor first (mechanism, solid)'
- kind: concept
  what: switching-vs-linear-regulation
  decision: approved
  note: 'Switching versus linear regulation: efficiency against ripple, noise and complexity (trade_off, solid)'
- kind: concept
  what: feedback-control-stability
  decision: approved
  note: 'Feedback control stability: phase margin and compensation (principle, solid)'
- kind: concept
  what: inductor-saturation
  decision: approved
  note: Inductor saturation (failure_mode, solid)
- kind: concept
  what: flyback-and-isolated-supplies
  decision: approved
  note: 'The flyback and isolated supplies: why isolate and how a transformer does it (component, solid)'
- kind: concept
  what: loop-area-principle
  decision: approved
  note: 'The loop-area principle: every current returns (principle, solid)'
- kind: concept
  what: common-mode-and-differential-mode-noise
  decision: approved
  note: Common-mode and differential-mode noise and the input filter (mechanism, solid)
- kind: concept
  what: conducted-and-radiated-emissions-limits
  decision: approved
  note: 'Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes (definition, solid)'
- kind: concept
  what: grounding-and-shielding
  decision: approved
  note: Grounding and shielding (design_pattern, solid)
- kind: concept
  what: tvs-diode-clamping
  decision: approved
  note: 'The TVS diode: breakdown, clamping voltage and peak pulse power (component, solid)'
- kind: concept
  what: surge-immunity-iec-61000-4-5
  decision: approved
  note: 'Surge immunity per IEC 61000-4-5: the combination wave (mechanism, solid)'
- kind: concept
  what: esd-immunity-iec-61000-4-2
  decision: approved
  note: 'ESD immunity per IEC 61000-4-2: contact and air discharge (mechanism, solid)'
- kind: concept
  what: eft-burst-iec-61000-4-4
  decision: approved
  note: Electrical fast transients per IEC 61000-4-4 (definition, solid)
- kind: concept
  what: reverse-polarity-protection
  decision: approved
  note: 'Reverse-polarity protection: diode versus ideal-diode MOSFET (trade_off, solid)'
- kind: concept
  what: input-protection-front-end
  decision: approved
  note: 'The input protection front end as a system: fuse, reverse polarity, clamp and inrush (design_pattern, solid)'
- kind: concept
  what: protection-robustness-vs-voltage-drop
  decision: approved
  note: Protection robustness against voltage drop (trade_off, solid)
- kind: concept
  what: automotive-load-dump-and-cold-crank
  decision: approved
  note: 'Automotive transients: load dump and cold crank (failure_mode, thin)'
- kind: concept
  what: iec-60945-maritime-equipment
  decision: approved
  note: 'IEC 60945: what maritime equipment must survive beyond the generic standard (definition, solid)'
- kind: concept
  what: li-ion-cc-cv-charging
  decision: approved
  note: Li-ion CC/CV charging and why other chemistries differ (mechanism, solid)
- kind: concept
  what: charger-ic-and-power-path-management
  decision: approved
  note: Charger ICs and power-path management (component, solid)
- kind: concept
  what: fuel-gauging
  decision: approved
  note: Fuel gauging as a black box (mechanism, solid)
- kind: concept
  what: cell-protection-and-balancing
  decision: approved
  note: Cell protection and balancing in packs (mechanism, solid)
- kind: link
  what: 6 links from power-loss-and-energy-conservation
  decision: approved
  note: '1 requires; 4 neighbour; 1 same_principle; targets: maximum-power-transfer, thermal-resistance-and-junction-temperature,
    linear-regulator-and-ldo, switching-vs-linear-regulation, tvs-diode-clamping, power-amplifier-linearity-and-efficiency'
- kind: link
  what: 6 links from thermal-resistance-and-junction-temperature
  decision: approved
  note: '1 requires; 5 neighbour; targets: power-loss-and-energy-conservation, linear-regulator-and-ldo, charger-ic-and-power-path-management,
    inductor-saturation, tvs-diode-clamping, iec-60945-maritime-equipment'
- kind: link
  what: 7 links from linear-regulator-and-ldo
  decision: approved
  note: '2 requires; 5 neighbour; targets: thermal-resistance-and-junction-temperature, power-loss-and-energy-conservation,
    switching-vs-linear-regulation, buck-converter, feedback-control-stability, charger-ic-and-power-path-management, lna-noise-figure-cascade-and-sensitivity'
- kind: link
  what: 7 links from buck-converter
  decision: approved
  note: '1 requires; 1 causes; 5 neighbour; targets: power-loss-and-energy-conservation, common-mode-and-differential-mode-noise,
    boost-and-buck-boost-converters, linear-regulator-and-ldo, switching-vs-linear-regulation, inductor-saturation, feedback-control-stability'
- kind: link
  what: 6 links from boost-and-buck-boost-converters
  decision: approved
  note: '1 requires; 5 neighbour; targets: buck-converter, flyback-and-isolated-supplies, inductor-saturation, reverse-polarity-protection,
    automotive-load-dump-and-cold-crank, feedback-control-stability'
- kind: link
  what: 7 links from switching-vs-linear-regulation
  decision: approved
  note: '2 requires; 4 neighbour; 1 same_principle; targets: linear-regulator-and-ldo, buck-converter, power-loss-and-energy-conservation,
    thermal-resistance-and-junction-temperature, common-mode-and-differential-mode-noise, charger-ic-and-power-path-management,
    power-amplifier-linearity-and-efficiency'
- kind: link
  what: 7 links from feedback-control-stability
  decision: approved
  note: '2 requires; 3 neighbour; 2 same_principle; targets: linear-regulator-and-ldo, buck-converter, common-mode-and-differential-mode-noise,
    flyback-and-isolated-supplies, boost-and-buck-boost-converters, receiver-dynamic-range-ip3-and-agc, congestion-control-slow-start-aimd'
- kind: link
  what: 5 links from inductor-saturation
  decision: approved
  note: '1 requires; 4 neighbour; targets: buck-converter, boost-and-buck-boost-converters, flyback-and-isolated-supplies,
    thermal-resistance-and-junction-temperature, ethernet-magnetics-and-isolation'
- kind: link
  what: 6 links from flyback-and-isolated-supplies
  decision: approved
  note: '1 requires; 5 neighbour; targets: boost-and-buck-boost-converters, ethernet-magnetics-and-isolation, common-mode-and-differential-mode-noise,
    feedback-control-stability, inductor-saturation, grounding-and-shielding'
- kind: link
  what: 7 links from loop-area-principle
  decision: approved
  note: '1 requires; 5 neighbour; 1 same_principle; targets: physical-layer, grounding-and-shielding, common-mode-and-differential-mode-noise,
    esd-immunity-iec-61000-4-2, buck-converter, pcb-and-chip-antennas, differential-signalling'
- kind: link
  what: 8 links from common-mode-and-differential-mode-noise
  decision: approved
  note: '2 requires; 5 neighbour; 1 same_principle; targets: loop-area-principle, buck-converter, conducted-and-radiated-emissions-limits,
    grounding-and-shielding, flyback-and-isolated-supplies, feedback-control-stability, ethernet-magnetics-and-isolation,
    differential-signalling'
- kind: link
  what: 7 links from conducted-and-radiated-emissions-limits
  decision: approved
  note: '2 requires; 5 neighbour; targets: common-mode-and-differential-mode-noise, loop-area-principle, conducted-vs-radiated-testing,
    harmonics-and-spurious-emissions, spectrum-analyser-measurements, iec-60945-maritime-equipment, grounding-and-shielding'
- kind: link
  what: 8 links from grounding-and-shielding
  decision: approved
  note: '2 requires; 6 neighbour; targets: loop-area-principle, common-mode-and-differential-mode-noise, esd-immunity-iec-61000-4-2,
    conducted-and-radiated-emissions-limits, flyback-and-isolated-supplies, ethernet-magnetics-and-isolation, iec-60945-maritime-equipment,
    conducted-vs-radiated-testing'
- kind: link
  what: 7 links from tvs-diode-clamping
  decision: approved
  note: '1 requires; 6 neighbour; targets: power-loss-and-energy-conservation, surge-immunity-iec-61000-4-5, esd-immunity-iec-61000-4-2,
    automotive-load-dump-and-cold-crank, input-protection-front-end, thermal-resistance-and-junction-temperature, can-bus'
- kind: link
  what: 7 links from surge-immunity-iec-61000-4-5
  decision: approved
  note: '1 requires; 6 neighbour; targets: tvs-diode-clamping, esd-immunity-iec-61000-4-2, eft-burst-iec-61000-4-4, automotive-load-dump-and-cold-crank,
    input-protection-front-end, iec-60945-maritime-equipment, power-over-ethernet'
- kind: link
  what: 9 links from esd-immunity-iec-61000-4-2
  decision: approved
  note: '2 requires; 6 neighbour; 1 same_principle; targets: tvs-diode-clamping, loop-area-principle, surge-immunity-iec-61000-4-5,
    eft-burst-iec-61000-4-4, grounding-and-shielding, usb-signalling-and-speed-tiers, can-bus, antenna-as-transducer, end-to-end-vs-hop-by-hop'
- kind: link
  what: 5 links from eft-burst-iec-61000-4-4
  decision: approved
  note: '1 requires; 4 neighbour; targets: surge-immunity-iec-61000-4-5, esd-immunity-iec-61000-4-2, common-mode-and-differential-mode-noise,
    iec-60945-maritime-equipment, grounding-and-shielding'
- kind: link
  what: 6 links from reverse-polarity-protection
  decision: approved
  note: '1 requires; 5 neighbour; targets: power-loss-and-energy-conservation, input-protection-front-end, protection-robustness-vs-voltage-drop,
    tvs-diode-clamping, boost-and-buck-boost-converters, iec-60945-maritime-equipment'
- kind: link
  what: 9 links from input-protection-front-end
  decision: approved
  note: '3 requires; 6 neighbour; targets: reverse-polarity-protection, tvs-diode-clamping, surge-immunity-iec-61000-4-5,
    automotive-load-dump-and-cold-crank, protection-robustness-vs-voltage-drop, iec-60945-maritime-equipment, common-mode-and-differential-mode-noise,
    thermal-resistance-and-junction-temperature, power-over-ethernet'
- kind: link
  what: 7 links from protection-robustness-vs-voltage-drop
  decision: approved
  note: '2 requires; 5 neighbour; targets: input-protection-front-end, reverse-polarity-protection, power-loss-and-energy-conservation,
    tvs-diode-clamping, linear-regulator-and-ldo, automotive-load-dump-and-cold-crank, tcp-vs-udp-choice'
- kind: link
  what: 7 links from automotive-load-dump-and-cold-crank
  decision: approved
  note: '2 requires; 5 neighbour; targets: tvs-diode-clamping, input-protection-front-end, surge-immunity-iec-61000-4-5, protection-robustness-vs-voltage-drop,
    boost-and-buck-boost-converters, can-bus, iec-60945-maritime-equipment'
- kind: link
  what: 9 links from iec-60945-maritime-equipment
  decision: approved
  note: '3 requires; 6 neighbour; targets: conducted-and-radiated-emissions-limits, surge-immunity-iec-61000-4-5, esd-immunity-iec-61000-4-2,
    eft-burst-iec-61000-4-4, input-protection-front-end, thermal-resistance-and-junction-temperature, grounding-and-shielding,
    conducted-vs-radiated-testing, lna-noise-figure-cascade-and-sensitivity'
- kind: link
  what: 6 links from li-ion-cc-cv-charging
  decision: approved
  note: '1 requires; 4 neighbour; 1 same_principle; targets: linear-regulator-and-ldo, charger-ic-and-power-path-management,
    cell-protection-and-balancing, fuel-gauging, thermal-resistance-and-junction-temperature, charge-storage-and-leakage'
- kind: link
  what: 7 links from charger-ic-and-power-path-management
  decision: approved
  note: '2 requires; 5 neighbour; targets: li-ion-cc-cv-charging, thermal-resistance-and-junction-temperature, cell-protection-and-balancing,
    fuel-gauging, usb-c-cc-pins-and-power-delivery, linear-regulator-and-ldo, input-protection-front-end'
- kind: link
  what: 5 links from fuel-gauging
  decision: approved
  note: '1 requires; 3 neighbour; 1 same_principle; targets: li-ion-cc-cv-charging, charger-ic-and-power-path-management,
    cell-protection-and-balancing, retransmission-timeout, charge-storage-and-leakage'
- kind: link
  what: 5 links from cell-protection-and-balancing
  decision: approved
  note: '1 requires; 4 neighbour; targets: li-ion-cc-cv-charging, charger-ic-and-power-path-management, fuel-gauging, thermal-resistance-and-junction-temperature,
    input-protection-front-end'
- kind: link
  what: 34 links from existing concepts to the new ones
  decision: approved
  note: neighbour or same_principle only; see inbox/links-power-electronics-and-protection.yaml
- kind: merge
  what: loop-area-principle with the return-path idea inside differential-signalling and termination-as-impedance-matching
  decision: rejected
  note: 'no merge: those two keep their own criteria; the new principle is the shared parent they both apply, linked by same_principle.
    Decide whether to keep three nodes or fold the loop-area criteria into differential-signalling. kept as the researcher
    recommended; blanket approval 2026-10-12'
- kind: merge
  what: common-mode-and-differential-mode-noise with differential-signalling
  decision: rejected
  note: 'no merge proposed: one is about noise currents on supply lines and the filter, the other about signal reception;
    same_principle link proposed instead kept as the researcher recommended; blanket approval 2026-10-12'
- kind: merge
  what: feedback-control-stability with receiver-dynamic-range-ip3-and-agc (AGC) and congestion-control-slow-start-aimd
  decision: rejected
  note: 'no merge: keep the principle node and the same_principle links; consider later a ''feedback loops'' parent if a controls
    subject is added kept as the researcher recommended; blanket approval 2026-10-12'
- kind: merge
  what: power-loss-and-energy-conservation with maximum-power-transfer
  decision: rejected
  note: 'no merge: distinct principles (accounting versus the matching theorem); requires and same_principle links proposed
    kept as the researcher recommended; blanket approval 2026-10-12'
- kind: merge
  what: conducted-and-radiated-emissions-limits with conducted-vs-radiated-testing (rf-engineering)
  decision: rejected
  note: 'no merge: the rf concept is about the measurement environment and the antenna, this one about the limit tables and
    the LISN; neighbour links both ways kept as the researcher recommended; blanket approval 2026-10-12'
- kind: merge
  what: flyback-and-isolated-supplies with ethernet-magnetics-and-isolation
  decision: rejected
  note: 'no merge: power transformer versus signal transformer; neighbour links both ways. A future ''galvanic isolation''
    principle node could sit above both. kept as the researcher recommended; blanket approval 2026-10-12'
- kind: criteria
  what: common-mode-and-differential-mode-noise c3 (X/Y capacitors, common-mode choke) marked thin
  decision: approved
  note: stated from general knowledge and the TI common-mode-path description; a line-filter primary source was not fetchable
- kind: criteria
  what: automotive-load-dump-and-cold-crank marked thin overall
  decision: approved
  note: ISO 16750-2 and ISO 7637-2 are paywalled; two vendor summaries and Wikipedia agree on the headline numbers
- kind: criteria
  what: cell-protection-and-balancing c3 and c4 (balancing, BMS functions) marked thin
  decision: approved
  note: Analog Devices balancing article timed out; Wikipedia BMS and BU-205 only
- kind: orphan
  what: none
  decision: approved
  note: every new concept has at least one requires that resolves; the four principles resolve to existing concepts (maximum-power-transfer,
    physical-layer) or to the new regulator nodes
added:
- automotive-load-dump-and-cold-crank
- boost-and-buck-boost-converters
- buck-converter
- cell-protection-and-balancing
- charger-ic-and-power-path-management
- common-mode-and-differential-mode-noise
- conducted-and-radiated-emissions-limits
- eft-burst-iec-61000-4-4
- esd-immunity-iec-61000-4-2
- feedback-control-stability
- flyback-and-isolated-supplies
- fuel-gauging
- grounding-and-shielding
- iec-60945-maritime-equipment
- inductor-saturation
- input-protection-front-end
- li-ion-cc-cv-charging
- linear-regulator-and-ldo
- loop-area-principle
- power-loss-and-energy-conservation
- protection-robustness-vs-voltage-drop
- reverse-polarity-protection
- surge-immunity-iec-61000-4-5
- switching-vs-linear-regulation
- thermal-resistance-and-junction-temperature
- tvs-diode-clamping
merged: []
relinked:
- l902
- l903
- l904
- l905
- l906
- l907
- l908
- l909
- l910
- l911
- l912
- l913
- l914
- l915
- l916
- l917
- l918
- l919
- l920
- l921
- l922
- l923
- l924
- l925
- l926
- l927
- l928
- l929
- l930
- l931
- l932
- l933
- l934
- l935
- l936
- l937
- l938
- l939
- l940
- l941
- l942
- l943
- l944
- l945
- l946
- l947
- l948
- l949
- l950
- l951
- l952
- l953
- l954
- l955
- l956
- l957
- l958
- l959
- l960
- l961
- l962
- l963
- l964
- l965
- l966
- l967
- l968
- l969
- l970
- l971
- l972
- l973
- l974
- l975
- l976
- l977
- l978
- l979
- l980
- l981
- l982
- l983
- l984
- l985
- l986
- l987
- l988
- l989
- l990
- l991
- l992
- l993
- l994
- l995
- l996
- l997
- l998
- l999
- l1000
- l1001
- l1002
- l1003
- l1004
- l1005
- l1006
- l1007
- l1008
- l1009
- l1010
- l1011
- l1012
- l1013
- l1014
- l1015
- l1016
- l1017
- l1018
- l1019
- l1020
- l1021
- l1022
- l1023
- l1024
- l1025
- l1026
- l1027
- l1028
- l1029
- l1030
- l1031
- l1032
- l1033
- l1034
- l1035
- l1036
- l1037
- l1038
- l1039
- l1040
- l1041
- l1042
- l1043
- l1044
- l1045
- l1046
- l1047
- l1048
- l1049
- l1050
- l1051
- l1052
- l1053
- l1054
- l1055
- l1056
- l1057
- l1058
- l1059
- l1060
- l1061
- l1062
- l1063
- l1064
- l1065
- l1066
- l1067
- l1068
- l1069
- l1070
- l1071
- l1072
- l1073
- l1074
- l1075
- l1076
- l1077
- l1078
- l1079
- l1080
- l1081
- l1082
- l1083
- l1084
- l1085
- l1086
- l1087
- l1088
- l1089
- l1090
- l1091
- l1092
- l1093
- l1094
- l1095
- l1096
- l1097
- l1098
- l1099
- l1100
- l1101
- l1102
- l1103
- l1104
- l1105
- l1106
- l1107
- l1108
- l1109
- l1110
- l1111
moved: []
cross_topic_links:
- l902
- l907
- l920
- l940
- l946
- l947
- l952
- l954
- l959
- l964
- l965
- l972
- l973
- l976
- l977
- l978
- l986
- l988
- l995
- l1002
- l1008
- l1009
- l1010
- l1011
- l1031
- l1038
- l1044
- l1053
- l1054
- l1060
- l1065
- l1071
- l1072
- l1078
- l1079
- l1080
- l1081
- l1082
- l1083
- l1084
- l1085
- l1086
- l1087
- l1088
- l1089
- l1090
- l1091
- l1092
- l1093
- l1094
- l1095
- l1096
- l1097
- l1098
- l1099
- l1100
- l1101
- l1102
- l1103
- l1104
- l1105
- l1106
- l1107
- l1108
- l1109
- l1110
- l1111
---

# Graph review: power-electronics-and-protection (add-subject, 2026-10-12)

Researcher's whole-graph review after drafting the subject. Every proposal below is `deferred` in the frontmatter; the agent flips each entry once the user decides, and fills `added`, `merged`, `relinked`, `moved` and `cross_topic_links` afterwards. The proposal itself is `inbox/proposal-power-electronics-and-protection.md`; the links are `inbox/links-power-electronics-and-protection.yaml` (210 links: 176 from the new concepts, 34 from existing concepts, 67 cross-topic).

## 1. New concepts (26)

Each is proposed as a `black_box`, `unseen`, `confirmed: false` node with four-slot criteria. Decision line for each: approve / reject / change (rename, re-kind, re-layer).

| slug | kind | confidence | user's decision |
| --- | --- | --- | --- |
| power-loss-and-energy-conservation | principle | solid | |
| thermal-resistance-and-junction-temperature | mechanism | solid | |
| linear-regulator-and-ldo | component | solid | |
| buck-converter | mechanism | solid | |
| boost-and-buck-boost-converters | mechanism | solid | |
| switching-vs-linear-regulation | trade_off | solid | |
| feedback-control-stability | principle | solid | |
| inductor-saturation | failure_mode | solid | |
| flyback-and-isolated-supplies | component | solid | |
| loop-area-principle | principle | solid | |
| common-mode-and-differential-mode-noise | mechanism | solid (c3 thin) | |
| conducted-and-radiated-emissions-limits | definition | solid | |
| grounding-and-shielding | design_pattern | solid | |
| tvs-diode-clamping | component | solid | |
| surge-immunity-iec-61000-4-5 | mechanism | solid | |
| esd-immunity-iec-61000-4-2 | mechanism | solid | |
| eft-burst-iec-61000-4-4 | definition | solid | |
| reverse-polarity-protection | trade_off | solid | |
| input-protection-front-end | design_pattern | solid | |
| protection-robustness-vs-voltage-drop | trade_off | solid | |
| automotive-load-dump-and-cold-crank | failure_mode | thin | |
| iec-60945-maritime-equipment | definition | solid | |
| li-ion-cc-cv-charging | mechanism | solid | |
| charger-ic-and-power-path-management | component | solid | |
| fuel-gauging | mechanism | solid | |
| cell-protection-and-balancing | mechanism | solid (c3, c4 thin) | |

## 2. Links in both directions

Forward links are in the proposal's table; the frontmatter is the source of truth. The reverse direction, from existing concepts to new ones, is proposed as neighbour or same_principle only (no existing file was edited). Points for the user:

- `power-loss-and-energy-conservation` requires `maximum-power-transfer`, which is an rf-engineering concept that was still unconfirmed when this review was written. If it is rejected there, the user may keep only the `same_principle` link and let the energy principle be a root. Decision: ___
- `loop-area-principle` requires `physical-layer`, by the same reasoning the user accepted for `differential-signalling` and `termination-as-impedance-matching`. Decision: ___
- The four principles are prerequisites of nothing outside their subject except through `same_principle`; the user may want `differential-signalling` to `require` `loop-area-principle` instead of the proposed `same_principle` (that would change a confirmed file and is not proposed here). Decision: ___

## 3. Cross-topic same_principle links

| link | shared principle | user's decision |
| --- | --- | --- |
| power-loss-and-energy-conservation <-> maximum-power-transfer, power-amplifier-linearity-and-efficiency | power-loss-and-energy-conservation | |
| switching-vs-linear-regulation <-> power-amplifier-linearity-and-efficiency | power-loss-and-energy-conservation | |
| feedback-control-stability <-> receiver-dynamic-range-ip3-and-agc, congestion-control-slow-start-aimd | feedback-control-stability | |
| loop-area-principle <-> differential-signalling | loop-area-principle | |
| common-mode-and-differential-mode-noise <-> differential-signalling | differential-signalling | |
| esd-immunity-iec-61000-4-2 <-> end-to-end-vs-hop-by-hop | end-to-end-vs-hop-by-hop | |
| li-ion-cc-cv-charging, fuel-gauging <-> charge-storage-and-leakage | charge-storage-and-leakage | |

All cross-topic links:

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

## 4. Duplicates and merges

No merge of existing concepts is proposed. Six near-duplicates were checked and kept separate, each with a recommendation:

1. `loop-area-principle` against the return-path idea inside `differential-signalling` and `termination-as-impedance-matching`: keep three nodes; the new principle is the parent both apply. Alternative: fold its criteria into `differential-signalling` and drop the node. Decision: ___
2. `common-mode-and-differential-mode-noise` against `differential-signalling`: keep separate (supply-line currents and filters versus signal reception). Decision: ___
3. `feedback-control-stability` against AGC and congestion control: keep the principle node; no `feedback loops` parent yet. Decision: ___
4. `power-loss-and-energy-conservation` against `maximum-power-transfer`: distinct (accounting versus matching theorem). Decision: ___
5. `conducted-and-radiated-emissions-limits` against `conducted-vs-radiated-testing`: distinct (limit tables and LISN versus chamber and antenna). Decision: ___
6. `flyback-and-isolated-supplies` against `ethernet-magnetics-and-isolation`: distinct; a `galvanic isolation` principle could later sit above both. Decision: ___

## 5. Classification tree

No existing concept should move. Within the new subject the tree is: principles (energy accounting, feedback, loop area, robustness trade) at the top; regulators (LDO, buck, boost/buck-boost, switching-versus-linear, flyback, inductor saturation) under the energy principle; EMC (noise modes and filter, emissions limits, grounding and shielding) under the loop-area principle; immunity and protection (TVS, surge, ESD, EFT, reverse polarity, front end, robustness trade, automotive, marine) under the TVS and front-end nodes; batteries (CC/CV, charger IC, fuel gauge, protection and balancing) under the LDO and thermal nodes. Thermal sits between the energy principle and everything that dissipates. No `part_of` or `is_a` links are proposed because the subject has no formal parent-child objects the way the OSI layers or the bus specifications do.

## 6. Orphans

None. Every new concept has at least one `requires` that resolves to a file (existing or new); the graph check (`coach graph check`) reports no cycle with the new `requires` edges added to the confirmed ones.

## 7. Criteria flagged thin or conflicting

- `common-mode-and-differential-mode-noise` c3 (X/Y capacitors and the common-mode choke): thin, no line-filter primary source. Decision: ___
- `automotive-load-dump-and-cold-crank`: thin overall; two vendor summaries and Wikipedia agree, the ISO texts are paywalled. Decision: ___
- `cell-protection-and-balancing` c3 and c4 (balancing and BMS functions): thin, Wikipedia and BU-205 only. Decision: ___
- No `conflicting` concept: where sources differed (Class A radiated distances in some glossaries, CISPR 11 "about 10 dB" versus 13 dB), the TI white paper and the test-lab summary agreeing with it were used and the discrepancy is noted in the cached source.

## Decisions (2026-10-12)

Applied under the user's blanket approval: every concept and every non-analogy link confirmed; merges and moves kept as the researcher recommended; analogy links kept as text in the concept files.
