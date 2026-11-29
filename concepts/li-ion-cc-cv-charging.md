---
slug: li-ion-cc-cv-charging
name: "Li-ion CC/CV charging and why other chemistries differ"
subjects: [power-electronics-and-protection]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The linear regulator and the LDO: dropout, dissipation and PSRR]]"]
causes: []
neighbour: ["[[Charger ICs and power-path management]]", "[[Cell protection and balancing in packs]]", "[[Fuel gauging as a black box]]", "[[Thermal resistance and junction temperature as the limit]]"]
same_principle: ["[[Charge as a leaky store]]"]
analogy:
  - target: "[[Filling a glass under a tap: full flow until it is nearly full, then a trickle to the brim, then the tap is shut]]"
    breaks_where: "water can be left trickling; a Li-ion cell must have the current switched off at full charge because a continuous trickle plates lithium metal on the anode, while a lead-acid cell is the opposite and needs a float to stay full"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why Li-ion charging is a two-stage voltage-limited process: the cell has a hard voltage ceiling, 'typically charge to 4.20V/cell. The tolerance is +/-50mV/cell', above which it is stressed and its safety compromised (cobalt chemistries run away thermally at about 150 C and 'Full charge promotes thermal runaway'), and it 'cannot absorb overcharge', so the charger must limit current while the voltage rises and then limit voltage while the current falls; a plain voltage source would push an unlimited current into an empty cell and a plain current source would overshoot the ceiling."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/batteryuniversity-charging-bundle.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'push a steady current in until the cell reaches its limit voltage, then hold that voltage and let the current die away, then stop'"
  - id: c2
    slot: mechanism
    text: "Walks through the profile with its numbers and the reasons: stage 1 is constant current at 0.5 to 1 C (0.8 C or less for longer life), reaching about 70 percent quickly; stage 2 holds 4.20 V while the current tapers, and 'Full charge occurs when the battery reaches the voltage threshold and the current drops to 3 percent of the rated current' (3 to 5 percent of the Ah rating; the BQ2407x defaults to 10 percent of the fast-charge current); a deeply discharged cell below about 3 V is first pre-charged at about a tenth of the current (BQ2407x VLOWV 3.0 V) because a damaged or copper-plated cell must not be hit with full current; and the charger then stops, because 'A continuous trickle charge would cause plating of metallic lithium and compromise safety', topping up only when the cell has sagged (between about 4.05 and 4.20 V)."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/batteryuniversity-charging-bundle.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the limits that the charger must enforce beyond the two loops: charging is permitted only from 0 to 45 C (fast charge 5 to 45 C), because 'plating of metallic lithium occurs on the anode during a sub-freezing charge', a permanent loss and a safety risk that shows no symptom on the charger's own waveforms; many chargers block charging above 50 C; and the ceiling is a trade, charging to 4.10 V gives about 80 to 90 percent of the capacity with longer life while 'Adding full saturation at the set voltage boosts the capacity by about 10 percent but adds stress due to high voltage', so a long-life product may deliberately stop short."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/batteryuniversity-charging-bundle.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Contrasts the other chemistries to show which rules are chemistry and which are physics: lead acid is charged in three stages, bulk current, absorption at 2.30 to 2.45 V/cell, then a float at 2.25 to 2.27 V/cell that it needs to offset self-discharge and avoid sulfation, with the voltage compensated at -3 mV/C per cell and a 12 to 16 h charge, the opposite of Li-ion's no-trickle rule; LiFePO4 charges to 3.65 V/cell from a 3.2 V nominal, 'Very flat voltage discharge curve but low capacity. One of safest Li-ions' (thermal runaway at 270 C, 2000 cycles and more), so voltage is useless as a state-of-charge indicator and its higher self-discharge 'can cause balancing issues with aging'."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/batteryuniversity-charging-bundle.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it requires [[The linear regulator and the LDO: dropout, dissipation and PSRR]] because a CC/CV charger is a regulator with a current loop and a voltage loop, the BQ2407x being an LDO with the cell as its load; [[Charger ICs and power-path management]] is the part that implements it with its timers and thermal foldback; [[Cell protection and balancing in packs]] sets its overvoltage trip just above the 4.20 V ceiling; [[Fuel gauging as a black box]] depends on the chemistry's voltage curve and on the charger's termination to know what 'full' means; [[Thermal resistance and junction temperature as the limit]] bounds a linear charger's (VIN - VBAT) x ICHG; and the cell's self-discharge is [[Charge as a leaky store]] in electrochemical form."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-bq24075-charger-power-path.md
    source_confidence: solid
  - id: m1
    text: "'a Li-ion cell can be kept topped up with a small trickle current like a NiCd or a lead-acid cell'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/batteryuniversity-charging-bundle.md
    source_confidence: solid
  - id: m2
    text: "'charging a Li-ion cell at 0 C is fine as long as the current is below 1 C'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/batteryuniversity-charging-bundle.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A battery pack in an outdoor data logger shows normal charge current and voltage profiles all winter, yet its capacity has dropped 30 percent by spring and one cell later vents under vibration. Explain what the charger allowed to happen and which single input it ignored."
  - lens: what_if
    text: "If a product's cells were switched from NMC to LiFePO4 with the charger left unchanged, what happens in each charge stage and in the fuel gauge?"
  - lens: why_not
    text: "Why not charge Li-ion from a constant voltage source from the start, which is simpler than two stages?"
---

# Li-ion CC/CV charging and why other chemistries differ

**In one breath.** You charge a Li-ion cell at constant current until it hits 4.2 V, hold 4.2 V while the current tapers, then switch off. No trickle, ever, and no charging below freezing.

**Why it exists.** A Li-ion cell has a hard ceiling, 4.20 V per cell within about 50 mV. Above it the cell is stressed and its safety drops, and it cannot absorb overcharge the way older chemistries can. A plain voltage source would slam unlimited current into an empty cell. A plain current source would sail past the ceiling. So you need both: limit current while voltage rises, then limit voltage while current falls.

**How it works.** A deeply drained cell, below about 3 V, gets a gentle pre-charge first, because a damaged cell must not take full current. Then constant current at 0.5 to 1 C, which gets you to about 70 percent quickly. Then the charger holds 4.20 V and the current tapers. When it falls to a few percent of the rating, the cell is full and the charger stops. It tops up only after the cell has sagged. That makes a charger a regulator with two loops; a linear one is [[The linear regulator and the LDO: dropout, dissipation and PSRR]] with a cell as the load.

**Where it breaks.** A continuous trickle plates lithium metal on the anode, so you must switch off at full. Charging below 0 C plates lithium too, and nothing on the charger's waveforms shows it; the window is roughly 0 to 45 C. The ceiling is also a choice: stopping at 4.10 V gives up 10 to 20 percent of capacity for longer life. Other chemistries flip the rules. Lead acid wants three stages ending in a float, which it needs to avoid sulfation. LiFePO4 charges to 3.65 V, is far safer, and has a curve so flat you cannot read state of charge from voltage, which is the headache in [[Fuel gauging as a black box]].

**Nearest thing you already know.** It is filling a glass under a tap: full flow until nearly full, a trickle to the brim, then the tap off. The analogy breaks at the end: you can leave water trickling, but a Li-ion cell must be cut off, while lead acid is the opposite and needs the float.

## Notes

No user notes yet. The JEITA charging-temperature guideline is not cached; BU-410 carries the 0 to 45 C window and the plating mechanism. Profile from Battery University BU-409, pre-charge threshold from TI BQ2407x, lead acid and LiFePO4 from BU-403 and BU-205. [[Charger ICs and power-path management]] implements it; [[Cell protection and balancing in packs]] sets its trip just above the ceiling.

## Sources

- [Battery University bundle: BU-409, BU-410, BU-403, BU-205](sources/power-electronics-and-protection/batteryuniversity-charging-bundle.md)
- [TI BQ2407x datasheet](sources/power-electronics-and-protection/ti-bq24075-charger-power-path.md)
