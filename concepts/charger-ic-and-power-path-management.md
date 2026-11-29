---
slug: charger-ic-and-power-path-management
name: "Charger ICs and power-path management"
subjects: [power-electronics-and-protection]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Li-ion CC/CV charging and why other chemistries differ]]", "[[Thermal resistance and junction temperature as the limit]]"]
causes: []
neighbour: ["[[Cell protection and balancing in packs]]", "[[Fuel gauging as a black box]]", "[[USB-C orientation, the CC pins and power delivery]]", "[[The linear regulator and the LDO: dropout, dissipation and PSRR]]", "[[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]"]
same_principle: []
analogy:
  - target: "[[A hotel fed by a mains pipe of limited flow, with a tank: guests drink from the pipe first and the tank fills with whatever is left]]"
    breaks_where: "the tank cannot push water back into the pipe; in power-path management the battery supplements the input when the load exceeds the source, and the charger also throttles the fill rate when the pipe's pressure (the input voltage) sags"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what a charger IC with power path solves that a bare charger cannot: a product with an external source and a battery must power the system immediately even with a dead or missing cell, charge the battery at the same time, never draw more than the source can give (USB's 100 or 500 mA, a weak adapter, a thin cable), and still terminate charge correctly while a load is running; if the system simply hangs on the battery, the charger cannot distinguish charge current from load current, the system's draw looks like a cell that never fills, and termination never happens, which the BQ2407x solves by powering 'the system while simultaneously and independently charging the battery'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-bq24075-charger-power-path.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the chip feeds the device from the plug first, uses what is left to charge the battery, and lets the battery help out if the plug cannot keep up'"
  - id: c2
    slot: mechanism
    text: "Describes the loops and their priority: the system rail is fed from the input through a current limit set by a resistor or the USB mode pins; charge current is what remains after the system's draw; if the system rail droops to VOUT minus the DPPM threshold (30 to 180 mV) the charge current is reduced first so 'supplying the system load at all times while monitoring the charge'; if the input itself sags to VIN-DPM (about 4.5 V) the input current is cut back to protect a poor source; if the load exceeds the input, battery supplement mode connects the cell (entered at VOUT = VBAT - 40 mV); pre-charge below 3 V, termination at a programmed fraction of the fast-charge current, a recharge threshold, safety timers (30 min pre-charge, 5 h fast charge) and a thermistor window on the TS pin complete the state machine."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-bq24075-charger-power-path.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the linear charger's thermal limit and the switching alternative: a linear charger dissipates (VIN - VBAT) x ICHG, up to about 3 W at 5 V in, a 3 V cell and 1.5 A, so the BQ2407x folds its current back under thermal regulation and notes that 'The IC operational charging life is reduced to 20,000 hours, when charging at 1.5A and 125 C'; above an ampere or two, or with a higher input voltage, a switching charger is used for the same reason a buck replaces an LDO; input overvoltage protection at about 6.6 V guards against bad adapters, and the termination current and recharge threshold trade capacity against needless cycling."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-bq24075-charger-power-path.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it requires [[Li-ion CC/CV charging and why other chemistries differ]] for the profile it implements and [[Thermal resistance and junction temperature as the limit]] for its foldback; [[Cell protection and balancing in packs]] is a separate, independent last line inside the pack, not a function of the charger; [[Fuel gauging as a black box]] needs the charger's termination to define 'full'; the input it is allowed to draw is negotiated by [[USB-C orientation, the CC pins and power delivery]]; it is an instance of [[The linear regulator and the LDO: dropout, dissipation and PSRR]] with a current limit; and the adapter connector in front of it is [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-bq2970-cell-protector.md
    source_confidence: solid
  - id: m1
    text: "'with power-path management the battery and the system share one node, so the system runs from the battery while it charges'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-bq24075-charger-power-path.md
    source_confidence: solid
  - id: m2
    text: "'the charger IC also protects the cell against overvoltage and short circuit, so a pack protector is redundant'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-bq2970-cell-protector.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A handheld with a single-cell linear charger never reports 'charge complete' while it is used plugged in, and its case gets hot near the charger when the battery is empty. Explain both from the charger's loops and its dissipation."
  - lens: what_if
    text: "If the same charger were fed through a long thin USB cable whose voltage sags to 4.3 V under load, which loop acts, what happens to the charge current, and why does the system keep running?"
  - lens: why_not
    text: "Why not connect the external supply straight to the battery through a diode and let the battery feed the system, as early designs did?"
---

# Charger ICs and power-path management

**In one breath.** A charger with power path feeds the product from the input first and charges the battery with whatever is left. So the device boots with a dead or missing cell, never overloads a weak USB port, and still knows when the battery is full.

**Why it exists.** The early way was to hang the system on the battery and charge the battery. That breaks in two places. A dead cell means a dead product until it recovers. And the charger cannot tell charge current from load current, so a running system looks like a cell that never fills, and charge never terminates. On top of that the source is often weak: a USB port allowed 100 or 500 mA, a cheap adapter, a thin cable.

**How it works.** Think of three loops in priority order. First, the input current is capped, by a resistor or by the USB mode pins. The system takes what it needs from that. Second, if the system rail starts to droop, the charger cuts charge current before the system feels it. Third, if the input voltage itself sags, around 4.5 V, the input current is cut back to protect a poor source. If the load is bigger than the input can give, the battery is connected to help. Around that sits a charging state machine following [[Li-ion CC/CV charging and why other chemistries differ]]: gentle pre-charge below 3 V, termination at a fraction of the fast-charge current, a recharge threshold, safety timers and a thermistor window.

**Where it breaks.** A linear charger burns (input minus battery voltage) times charge current, up to about 3 W at 5 V in, a 3 V cell and 1.5 A. It survives by folding current back under thermal regulation, governed by [[Thermal resistance and junction temperature as the limit]], and running hot shortens its life. Above an ampere or two you switch to a switching charger, for the same reason a buck replaces [[The linear regulator and the LDO: dropout, dissipation and PSRR]]. And the charger is not the pack's protection: [[Cell protection and balancing in packs]] is a separate, independent device.

**Nearest thing you already know.** It is like a hotel on a mains pipe of limited flow, with a tank: guests drink from the pipe first and the tank fills with what is left. The analogy breaks because the battery does push back, supplementing the load when the pipe cannot keep up, and the charger slows the fill when the pipe's pressure sags.

## Notes

No user notes yet. Only one datasheet is cached (TI BQ2407x); the behaviour described is typical of single-cell chargers across vendors. In TI's terms the system-droop loop is DPPM and the input-sag loop is VIN-DPM.

## Sources

- [TI BQ2407x datasheet: standalone 1-cell 1.5 A linear battery chargers with power path](sources/power-electronics-and-protection/ti-bq24075-charger-power-path.md)
- [TI BQ297xx datasheet: cell protector](sources/power-electronics-and-protection/ti-bq2970-cell-protector.md)
