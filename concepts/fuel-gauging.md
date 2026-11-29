---
slug: fuel-gauging
name: "Fuel gauging as a black box"
subjects: [power-electronics-and-protection]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Li-ion CC/CV charging and why other chemistries differ]]"]
causes: []
neighbour: ["[[Charger ICs and power-path management]]", "[[Cell protection and balancing in packs]]", "[[Retransmission and the retransmission timeout]]"]
same_principle: ["[[Charge as a leaky store]]"]
analogy:
  - target: "[[A car's fuel gauge that trusts the float only when the car is parked level, and counts litres pumped the rest of the time]]"
    breaks_where: "petrol volume does not change with how fast you drive or how cold it is; a cell's usable capacity falls at high current and low temperature because of the I x R drop, so the gauge must also learn the cell's resistance to say how much is really left"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why neither voltage nor a current count is enough: the terminal voltage is a poor indicator of state of charge because the curve is flat over much of the range (for LiFePO4 'it is no indicator at all'), sags with load through the internal resistance and shifts with temperature, while integrating current drifts with offset, misses self-discharge and does not know that the capacity is fading; and the quantity the user wants, remaining run time, depends on the load, because full-charge capacity 'is lower at higher rates and low temperatures because the cell I*R drop causes the Terminate Voltage threshold to be reached earlier' (TI SLUA450)."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slua450-impedance-track.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the voltage lies while the battery is working and counting the current drifts, so the gauge uses the voltage when the battery is resting and counts in between'"
  - id: c2
    slot: mechanism
    text: "Describes the Impedance Track method as the black box: when the cell is relaxed (after at least 30 minutes with dV/dt below 4 uV/s) the gauge reads the open-circuit voltage and looks up depth of discharge in a chemistry-specific OCV(DOD, T) table; between such readings it coulomb-counts, DOD = DOD0 + PassedCharge / Qmax, every second; from two relaxed readings around a charge or discharge it learns the true chemical capacity, Qmax = PassedCharge / (DOD2 - DOD1); during discharge it learns the resistance profile, R(DOD) = (V - OCV(DOD, T)) / I, in a 15-point table normalised to 0 C; and it then simulates the discharge at the present load and temperature down to the terminate voltage to report remaining capacity."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slua450-impedance-track.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States when the learning cannot happen and what that does to accuracy: a relaxed reading takes about an hour below 80 percent depth and 3 to 4 hours above it, longer when cold, with a 5 h cap; Qmax is not updated above 40 C or below 10 C, nor from readings in the flat 3737 to 3800 mV region, nor unless at least 37 percent of design capacity has passed (90 percent on the first cycle); the OCV correction assumes a current below C/20; and the tables are chemistry-specific, so a cell swap without a new profile, a pack that never rests, or a life of shallow cycles leaves the gauge running on stale Qmax and resistance, which is where the sudden shutdowns on a cold burst come from."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slua450-impedance-track.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it requires [[Li-ion CC/CV charging and why other chemistries differ]] because the chemistry's curve and the charger's termination define what 'full' means; [[Charger ICs and power-path management]] and [[Cell protection and balancing in packs]] are the other two pack functions, each a separate device sharing the same taps; the way it learns Qmax and resistance from noisy observations with smoothing and guards is the same shape as the round-trip estimator in [[Retransmission and the retransmission timeout]]; and the self-discharge the coulomb counter cannot see is [[Charge as a leaky store]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/wikipedia-battery-management-system.md
    source_confidence: solid
  - id: m1
    text: "'state of charge can be read from the terminal voltage with a lookup table'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/wikipedia-battery-management-system.md
    source_confidence: solid
  - id: m2
    text: "'a fuel gauge just integrates the current in and out of the cell'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slua450-impedance-track.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A gauge reads 40 percent, the device pulls a 2 A burst in a cold car and shuts down on low voltage within seconds; after warming up it reads 35 percent and runs for an hour. Explain what the gauge knew, what it did not, and which learned parameter would have prevented the surprise."
  - lens: what_if
    text: "If a pack were used only in short shallow cycles never followed by a long rest, what happens to the gauge's learning and to its accuracy over months?"
  - lens: why_not
    text: "Why not gauge a LiFePO4 pack from its voltage, as is done for lead acid?"
---

# Fuel gauging as a black box

**In one breath.** A fuel gauge tells you how much run time is really left in a battery at the load you are drawing now. It does that by mixing a voltage reading, a current count and a learned model of the cell.

**Why it exists.** The obvious methods both lie. Voltage is flat over much of the curve, sags under load through internal resistance and shifts with temperature; for LiFePO4 it tells you almost nothing. Counting current in and out drifts with offset, misses self-discharge and does not know the cell is fading. And the number the user wants depends on the load: at high current or low temperature the cell's resistance drop hits the cut-off voltage early, so less capacity is usable. Without a model you get a device that shows 40 percent and dies on a cold burst.

**How it works.** In the Impedance Track method the gauge waits until the cell has rested and its voltage has settled. Then it reads open-circuit voltage and looks up depth of discharge in a table for that chemistry. Between rests it counts charge every second. Two rested readings on either side of a charge or discharge tell it the cell's true capacity. During discharge it learns the cell's resistance across depth of discharge. Finally it simulates the rest of the discharge at the present load and temperature, down to the cut-off voltage, and reports what is left.

**Where it breaks.** Learning only happens under strict conditions. A rested reading takes an hour or more, three to four hours near empty, longer when cold. Capacity is not updated outside 10 to 40 C, nor in the flat part of the voltage curve, nor unless enough charge has passed. The tables are chemistry-specific. So a pack that never rests, a life of shallow cycles, or a cell swap without a new profile leaves the gauge running on stale numbers. That is where the sudden cold-weather shutdowns come from. It depends on [[Li-ion CC/CV charging and why other chemistries differ]] for what "full" means, and it cannot see the self-discharge described in [[Charge as a leaky store]].

**Nearest thing you already know.** It is a car's fuel gauge that trusts the float only when parked level, and counts litres pumped the rest of the time. The analogy breaks because petrol does not shrink when you drive hard or it is cold, but a cell's usable capacity does, so the gauge must also learn the cell's resistance.

## Notes

No user notes yet. Only TI's algorithm (SLUA450) is sourced; other vendors' gauges (Maxim ModelGauge and similar) use the same three inputs with different models. Its learn-under-guards structure is the same shape as the estimator in [[Retransmission and the retransmission timeout]]. [[Charger ICs and power-path management]] and [[Cell protection and balancing in packs]] are separate pack functions.

## Sources

- [TI SLUA450A: Theory and implementation of Impedance Track fuel gauging](sources/power-electronics-and-protection/ti-slua450-impedance-track.md)
- [Wikipedia: Battery management system](sources/power-electronics-and-protection/wikipedia-battery-management-system.md)
