---
subject: pcb-layout
date: 2026-10-12
trigger: add-subject
decisions:
- kind: concept
  what: field-containment-principle
  decision: approved
  note: 'Keep the energy where it belongs: fields, currents and the return conductor (principle, solid)'
- kind: concept
  what: laminate-core-prepreg-and-dielectric
  decision: approved
  note: Core, prepreg and the dielectric constant (mechanism, solid)
- kind: concept
  what: pcb-stack-up-selection
  decision: approved
  note: 'The stack-up: layer count, layer order and which plane each signal sees (trade_off, solid)'
- kind: concept
  what: hdi-and-microvias
  decision: approved
  note: 'HDI and microvias as a black box (component, thin: IPC-2226 is paid)'
- kind: concept
  what: ground-plane-stitching-and-layer-changes
  decision: approved
  note: The solid ground plane and stitching (design_pattern, solid)
- kind: concept
  what: decoupling-capacitor-impedance-and-connection-inductance
  decision: approved
  note: 'What a decoupling capacitor supplies and why its connection inductance sets its bandwidth (mechanism, conflicting:
    NXP two-value advice against TI/Hubing one-value)'
- kind: concept
  what: decoupling-placement-and-mounting
  decision: approved
  note: Decoupling placement and mounting (design_pattern, solid)
- kind: concept
  what: pdn-hierarchy-bulk-local-and-plane-capacitance
  decision: approved
  note: The PDN hierarchy (trade_off, solid)
- kind: concept
  what: placement-by-function
  decision: approved
  note: Placement before routing (design_pattern, solid)
- kind: concept
  what: io-entry-point-and-cable-as-antenna
  decision: approved
  note: The connector and its cable as the antenna (failure_mode, solid)
- kind: concept
  what: copper-current-capacity-ipc-2152
  decision: approved
  note: Copper width, vias and current (mechanism, solid)
- kind: concept
  what: power-plane-islands-and-thermal-reliefs
  decision: approved
  note: 'Power copper: islands, via arrays, voltage drop and thermal relief (trade_off, solid)'
- kind: concept
  what: routing-rules-and-their-reasons
  decision: approved
  note: Routing rules and their reasons (design_pattern, solid)
- kind: concept
  what: via-design-anti-pads-and-stubs
  decision: approved
  note: 'Via design: barrel, anti-pad, stub and back-drilling (mechanism, solid)'
- kind: concept
  what: mixed-signal-grounding
  decision: approved
  note: Mixed-signal grounding (trade_off, solid)
- kind: concept
  what: guard-rings-and-leakage
  decision: approved
  note: 'Guard rings: diverting leakage from high-impedance nodes (mechanism, solid)'
- kind: concept
  what: thermal-vias-and-copper-pours
  decision: approved
  note: 'Thermal layout: thermal vias, copper pours and the dissipation path (mechanism, solid)'
- kind: concept
  what: emc-driven-layout-edges-and-20h
  decision: approved
  note: 'EMC-driven layout: loop area, board edges and the 20-H rule (design_pattern, conflicting: NXP recommends 20-H, Shim
    and Hubing measured it worse)'
- kind: concept
  what: dfm-rules-tolerances-and-fab-documentation
  decision: approved
  note: Design for manufacturing (definition, solid)
- kind: concept
  what: assembly-and-test-dfa-dft
  decision: approved
  note: 'Design for assembly and test (design_pattern, thin: IPC-7351 is paid)'
- kind: link
  what: 'pl001-pl129: forward links from the 20 new concepts (39 requires, 9 same_principle, 81 neighbour)'
  decision: approved
  note: inbox/links-pcb-layout.yaml; each carries a justification; same_principle entries name the principle; 101 of the 162
    links are cross-topic
- kind: link
  what: 'pl130-pl162: reverse links from existing concepts to new ones (3 same_principle, 30 neighbour)'
  decision: approved
  note: no existing concept file was edited; these are proposals only
- kind: merge
  what: field-containment-principle into loop-area-principle
  decision: rejected
  note: two statements of one physics; keep both linked same_principle unless the distinction fails in teaching kept as the
    researcher recommended; blanket approval 2026-10-12
- kind: merge
  what: ground-plane-stitching-and-layer-changes into return-path-discontinuities
  decision: rejected
  note: pattern against failure mode; this file holds the layout numbers; fold in if one node is preferred kept as the researcher
    recommended; blanket approval 2026-10-12
- kind: move
  what: routing-rules-and-their-reasons from design_pattern to recurring_pattern (Compare mode)
  decision: rejected
  note: only if it proves redundant with the high-speed concepts it aggregates kept as the researcher recommended; blanket
    approval 2026-10-12
- kind: orphan
  what: none among the new concepts
  decision: approved
  note: every new concept has a resolving requires and links in both directions
added:
- assembly-and-test-dfa-dft
- copper-current-capacity-ipc-2152
- decoupling-capacitor-impedance-and-connection-inductance
- decoupling-placement-and-mounting
- dfm-rules-tolerances-and-fab-documentation
- emc-driven-layout-edges-and-20h
- field-containment-principle
- ground-plane-stitching-and-layer-changes
- guard-rings-and-leakage
- hdi-and-microvias
- io-entry-point-and-cable-as-antenna
- laminate-core-prepreg-and-dielectric
- mixed-signal-grounding
- pcb-stack-up-selection
- pdn-hierarchy-bulk-local-and-plane-capacitance
- placement-by-function
- power-plane-islands-and-thermal-reliefs
- routing-rules-and-their-reasons
- thermal-vias-and-copper-pours
- via-design-anti-pads-and-stubs
merged: []
relinked:
- l1112
- l1113
- l1114
- l1115
- l1116
- l1117
- l1118
- l1119
- l1120
- l1121
- l1122
- l1123
- l1124
- l1125
- l1126
- l1127
- l1128
- l1129
- l1130
- l1131
- l1132
- l1133
- l1134
- l1135
- l1136
- l1137
- l1138
- l1139
- l1140
- l1141
- l1142
- l1143
- l1144
- l1145
- l1146
- l1147
- l1148
- l1149
- l1150
- l1151
- l1152
- l1153
- l1154
- l1155
- l1156
- l1157
- l1158
- l1159
- l1160
- l1161
- l1162
- l1163
- l1164
- l1165
- l1166
- l1167
- l1168
- l1169
- l1170
- l1171
- l1172
- l1173
- l1174
- l1175
- l1176
- l1177
- l1178
- l1179
- l1180
- l1181
- l1182
- l1183
- l1184
- l1185
- l1186
- l1187
- l1188
- l1189
- l1190
- l1191
- l1192
- l1193
- l1194
- l1195
- l1196
- l1197
- l1198
- l1199
- l1200
- l1201
- l1202
- l1203
- l1204
- l1205
- l1206
- l1207
- l1208
- l1209
- l1210
- l1211
- l1212
- l1213
- l1214
- l1215
- l1216
- l1217
- l1218
- l1219
- l1220
- l1221
- l1222
- l1223
- l1224
- l1225
- l1226
- l1227
- l1228
- l1229
- l1230
- l1231
- l1232
- l1233
- l1234
- l1235
- l1236
- l1237
- l1238
- l1239
- l1240
- l1241
- l1242
- l1243
- l1244
- l1245
- l1246
- l1247
- l1248
- l1249
- l1250
- l1251
- l1252
- l1253
- l1254
- l1255
- l1256
- l1257
- l1258
- l1259
- l1260
- l1261
- l1262
- l1263
- l1264
- l1265
- l1266
- l1267
- l1268
- l1269
- l1270
- l1271
- l1272
- l1273
moved: []
cross_topic_links:
- l1113
- l1117
- l1118
- l1121
- l1122
- l1123
- l1124
- l1127
- l1130
- l1139
- l1140
- l1142
- l1143
- l1144
- l1145
- l1147
- l1148
- l1149
- l1150
- l1151
- l1152
- l1153
- l1154
- l1155
- l1156
- l1157
- l1159
- l1160
- l1161
- l1164
- l1166
- l1167
- l1172
- l1175
- l1176
- l1177
- l1178
- l1179
- l1180
- l1181
- l1182
- l1183
- l1188
- l1189
- l1190
- l1194
- l1195
- l1199
- l1204
- l1205
- l1206
- l1208
- l1211
- l1212
- l1217
- l1219
- l1220
- l1221
- l1222
- l1225
- l1226
- l1228
- l1229
- l1230
- l1234
- l1236
- l1237
- l1239
- l1241
- l1242
- l1243
- l1244
- l1245
- l1246
- l1247
- l1248
- l1249
- l1250
- l1251
- l1252
- l1253
- l1254
- l1255
- l1256
- l1257
- l1258
- l1259
- l1260
- l1261
- l1262
- l1263
- l1264
- l1265
- l1266
- l1267
- l1268
- l1269
- l1270
- l1271
- l1272
- l1273
---

# Graph review: pcb-layout added (2026-10-12)

Researcher's review after proposing the pcb-layout subject. Every item below is deferred until the user decides; the agent flips the decision fields and fills `added`, `merged`, `relinked`, `moved` and `cross_topic_links` afterwards. Full tables are in `inbox/proposal-pcb-layout.md`; links in `inbox/links-pcb-layout.yaml`.

## Concepts (20)

Each is a two-to-three-minute idea at the black-box layer with four-slot criteria (problem, mechanism, limits, connection), two must_not entries quoting the wrong belief, and three gated prompts (scenario, what_if, why_not).

| slug | why it is its own node | decision |
| --- | --- | --- |
| field-containment-principle | the subject's shared principle; states the field side of what loop-area-principle states from the current side | deferred |
| laminate-core-prepreg-and-dielectric | the material facts (pressed thickness, Dk variation, symmetry) that make the stack-up a fab conversation | deferred |
| pcb-stack-up-selection | the decision that fixes every reference plane and impedance before routing | deferred |
| hdi-and-microvias | black box for what pitch forces; thin because IPC-2226 is paid | deferred |
| ground-plane-stitching-and-layer-changes | the layout pattern (numbers) behind the high-speed return-path principle | deferred |
| decoupling-capacitor-impedance-and-connection-inductance | the mechanism; marked conflicting on the two-value question | deferred |
| decoupling-placement-and-mounting | the plane-spacing rule that decides whether location matters | deferred |
| pdn-hierarchy-bulk-local-and-plane-capacitance | the bands, the hand-over and the bulk/ferrite trades | deferred |
| placement-by-function | zoning before routing | deferred |
| io-entry-point-and-cable-as-antenna | the failure mode that turns a passing bench board into a failing product | deferred |
| copper-current-capacity-ipc-2152 | current as a temperature limit; the inner-layer question | deferred |
| power-plane-islands-and-thermal-reliefs | islands, via arrays and the relief trade with numbers | deferred |
| routing-rules-and-their-reasons | every rule with its reason; the bend and 3W myths as must_nots | deferred |
| via-design-anti-pads-and-stubs | the stub resonance and back-drilling | deferred |
| mixed-signal-grounding | one plane partitioned, AGND and DGND at the converter, when a split still appears | deferred |
| guard-rings-and-leakage | leakage against coupling; three-dimensional guard | deferred |
| thermal-vias-and-copper-pours | the dissipation path and the solder-wicking trade | deferred |
| emc-driven-layout-edges-and-20h | edge rules and the contested 20-H rule; marked conflicting | deferred |
| dfm-rules-tolerances-and-fab-documentation | tolerances, classes and the fab drawing | deferred |
| assembly-and-test-dfa-dft | fiducials, panels, test points; thin | deferred |

## Links in both directions

Forward links (pl001-pl129) come from the new concepts' frontmatter. Reverse links (pl130-pl162) propose neighbour or same_principle edges from existing concepts: return-current-and-reference-plane, return-path-discontinuities, loop-area-principle, characteristic-impedance-and-stackup, crosstalk-and-guard-traces, differential-pair-coupling-and-intra-pair-skew, skew-and-length-matching, ddr-fly-by-length-matching-and-odt, grounding-and-shielding, common-mode-and-differential-mode-noise, conducted-and-radiated-emissions-limits, thermal-resistance-and-junction-temperature, esd-immunity-iec-61000-4-2, termination-as-impedance-matching, differential-signalling, pcb-and-chip-antennas, power-sequencing-failures, system-on-module, adc-basics, buck-converter, debug-and-bring-up, linear-regulator-and-ldo, edge-rate-versus-margin, input-protection-front-end. None of those files was edited; the user decides whether the agent adds the links to links.yaml and the frontmatter. Decision: deferred.

## Cross-topic same_principle links

- loop-area-principle (power) is named as the principle behind ground-plane-stitching, decoupling-placement, mixed-signal-grounding and emc-driven-layout, and behind the return-current-and-reference-plane (high-speed) to ground-plane-stitching edge.
- field-containment-principle (new) is linked both ways with loop-area-principle and with differential-signalling (embedded-interfaces).
- thermal-resistance-and-junction-temperature (power) is named behind copper-current-capacity and thermal-vias.
Decision: deferred.

## Duplicates and merges to consider

1. field-containment-principle against loop-area-principle: one physics, two sides. Proposal: keep both, linked; merge into loop-area-principle if the user finds the split artificial. Decision: deferred.
2. ground-plane-stitching-and-layer-changes against return-path-discontinuities: pattern against failure mode, numbers against physics. Proposal: keep both; fold the numbers into the high-speed file if one node is preferred. Decision: deferred.

## Reclassifications

routing-rules-and-their-reasons could become a Compare-mode recurring_pattern if it proves to be only an aggregation of the high-speed concepts it requires. Decision: deferred.

## Orphans

None among the new concepts. The existing graph's orphan list is unchanged by this proposal (no existing file was modified).

## Sources that could not be fetched

ADI MT-031 and MT-101 (timeouts on all analog.com hosts), Henry Ott's tech tips (403), Hubing's annotated guideline list (bot wall), the Shim and Hubing 20-H full text (abstract only), the IPC APEX via-stub paper (TLS), the Clemson CVEL tutorial pages (DNS). The paid IPC standards (2152, 2221, 2226, 6012, 7093, 7351) are represented by agreeing vendor and fabricator restatements. The user's own fab and assembler capability sheets would be better primary sources for the two thin concepts.

## Decisions (2026-10-12)

Applied under the user's blanket approval: every concept and every non-analogy link confirmed; merges and moves kept as the researcher recommended; analogy links kept as text in the concept files.
