---
slug: cell-protection-and-balancing
name: "Cell protection and balancing in packs"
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
neighbour: ["[[Charger ICs and power-path management]]", "[[Fuel gauging as a black box]]", "[[Thermal resistance and junction temperature as the limit]]", "[[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]"]
same_principle: []
analogy:
  - target: "[[A convoy of trucks chained together: it stops when the weakest truck's tank is empty and cannot refuel past the fullest truck's tank]]"
    breaks_where: "in a series string the weakest cell ends both charge and discharge, but balancing can shift fuel between trucks only slowly, in milliamps, and passive balancing does it by burning the surplus rather than moving it"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the protector as an independent last line and gives its thresholds: separate from the charger and the gauge, a protector such as the BQ297xx opens the pack's series FETs on overvoltage (factory settings 3.85 to 4.60 V in 50 mV steps, commonly 4.275 to 4.45 V, with a 1 to 1.25 s delay), undervoltage (2.0 to 2.8 V, 20 to 144 ms delay), charge overcurrent and discharge overcurrent sensed as the voltage across the FETs (for example -100 mV and 100 to 200 mV, 4 to 16 ms) and short circuit (0.3 to 0.6 V in about 250 us); a BMS adds temperature windows and, for high-voltage packs, ground-fault detection, keeping the cells inside their 'safe operating area'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-bq2970-cell-protector.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a watchdog in the pack that disconnects the cell if the voltage or current goes outside safe limits, whatever the charger or the device is doing'"
  - id: c2
    slot: mechanism
    text: "Explains why the thresholds and delays sit where they do: the overvoltage trip is placed 50 to 250 mV above the 4.20 V charge ceiling with a one-second delay so that it acts only when the charger has failed and never on a transient; the undervoltage trip sits below the system's own cut-off so the device shuts down gracefully first; the overcurrent thresholds are RDS(on) times current, with delays long enough to ride through motor and radio pulses and a short-circuit delay of hundreds of microseconds because that is how long the FETs survive a hard short; recovery delays and the '0 V charging' option decide whether a fully drained pack may be revived."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-bq2970-cell-protector.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains why packs in series need balancing and why it is slow and imperfect: cells differ in capacity, self-discharge, temperature and impedance, so the weakest cell reaches the overvoltage trip first on charge and the undervoltage trip first on discharge and the pack's usable capacity shrinks to its weakest member; passive balancing bleeds the most charged cells through a load near the top of charge, active balancing shuffles energy 'from the most charged cells to the least charged cells'; but cell voltage is a poor proxy for state of charge and for LiFePO4 'it is no indicator at all', so equalising voltages does not equalise charge, and LiFePO4's higher self-discharge 'can cause balancing issues with aging'."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/wikipedia-battery-management-system.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Lists the BMS functions beyond the cell: contactors with a precharge resistor or supply 'until load capacitors charge' so the relay does not close into a discharged capacitance, a check that a relay is not already welded before recharging, state-of-health as remaining capacity against original, and responses that range from opening the switch to asking the load to throttle or running heaters and fans, because a protector that only disconnects is a last resort rather than a management strategy."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/wikipedia-battery-management-system.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it: it requires [[Li-ion CC/CV charging and why other chemistries differ]] for the ceiling it guards; [[Charger ICs and power-path management]] and [[Fuel gauging as a black box]] are the other two pack functions, deliberately independent of it; its FETs and bleed resistors answer to [[Thermal resistance and junction temperature as the limit]]; and the precharge of a contactor is the inrush problem of [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]] seen from the battery's side."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-bq2970-cell-protector.md
    source_confidence: solid
  - id: m1
    text: "'the protector's overvoltage threshold equals the charge voltage, 4.20 V'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-bq2970-cell-protector.md
    source_confidence: solid
  - id: m2
    text: "'balancing the cells to the same voltage balances their state of charge'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/wikipedia-battery-management-system.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A four-cell series pack reaches 'full' in 40 minutes and 'empty' in half its rated run time, with one cell always reaching the limits first; the balancer is passive and runs only above 4.1 V. Explain the lost capacity and why the balancer cannot cure it quickly."
  - lens: what_if
    text: "If a protector's discharge-overcurrent delay were shortened from 8 ms to 0.5 ms to protect the FETs better, what would change in a device with a motor or a radio transmitter?"
  - lens: why_not
    text: "Why not let the charger IC's own overvoltage and current limits protect the cell, since it already measures both?"
---

# Cell protection and balancing in packs

**In one breath.** The protector is a small chip in the pack that opens the battery's FETs when a cell goes too high, too low, or carries too much current, no matter what the charger thinks. Balancing is the slow job of keeping cells in a series string from drifting apart.

**Why it exists.** Chargers fail, and a Li-ion cell pushed past its ceiling or drained to nothing is a safety problem. So the pack carries its own last line, independent of the charger and of [[Fuel gauging as a black box]]. In a series string there is a second problem. Cells differ in capacity, self-discharge, temperature and impedance. The weakest one hits the top limit first on charge and the bottom limit first on discharge, so the whole pack shrinks to its weakest member.

**How it works.** The protector watches each cell and the voltage across its own FETs. The overvoltage trip sits 50 to 250 mV above the 4.20 V ceiling set by [[Li-ion CC/CV charging and why other chemistries differ]], with about a one-second delay, so it fires only when the charger has really failed. Undervoltage sits below the system's own cut-off, so the device shuts down gracefully first. Overcurrent is read as current times FET resistance, with delays long enough to ride through motor and radio pulses. A hard short trips in hundreds of microseconds, because that is how long the FETs survive. Balancing then either bleeds the fullest cells through a resistor near the top of charge (passive) or shuffles energy from full cells to empty ones (active).

**Where it breaks.** Balancing works on voltage, and voltage is a poor stand-in for state of charge. For LiFePO4 it says almost nothing, so equal voltages do not mean equal charge, and aging makes it worse. It is also slow: milliamps against amps. A BMS (battery management system) goes further, with temperature windows, ground-fault detection, contactor precharge and state of health. It prefers throttling the load to disconnecting, because a protector that only cuts off is a last resort. Bleed resistors and FETs still answer to [[Thermal resistance and junction temperature as the limit]].

**Nearest thing you already know.** It is like a convoy of trucks chained together: it stops when the emptiest tank runs dry and cannot fill past the fullest one. The analogy breaks on refuelling: balancing moves fuel between trucks only slowly, and passive balancing burns the surplus rather than moving it.

## Notes

Balancing is marked thin: the Analog Devices active-balancing article timed out, so balancing is sourced from Wikipedia's BMS page and Battery University BU-205. The protector thresholds are from the TI datasheet (BQ297xx) and are solid. [[Charger ICs and power-path management]] is the separate charging function; contactor precharge is the inrush problem of [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]] seen from the battery.

## Sources

- [TI BQ297xx datasheet: single-cell protector](sources/power-electronics-and-protection/ti-bq2970-cell-protector.md)
- [Wikipedia: Battery management system](sources/power-electronics-and-protection/wikipedia-battery-management-system.md)
- [Battery University bundle (BU-205, LiFePO4 balancing)](sources/power-electronics-and-protection/batteryuniversity-charging-bundle.md)
