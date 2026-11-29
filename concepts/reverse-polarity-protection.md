---
slug: reverse-polarity-protection
name: "Reverse-polarity protection: diode versus ideal-diode MOSFET"
subjects: [power-electronics-and-protection]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Where the lost power goes: energy conservation in power conversion]]"]
causes: []
neighbour: ["[[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]", "[[Protection robustness against voltage drop]]", "[[The TVS diode: breakdown, clamping voltage and peak pulse power]]", "[[The boost and the buck-boost: charging the inductor first]]", "[[IEC 60945: what maritime equipment must survive beyond the generic standard]]"]
same_principle: []
analogy:
  - target: "[[A one-way valve against a gate that opens only when it sees the right pressure on the right side]]"
    breaks_where: "the check valve costs a fixed pressure drop; the MOSFET gate costs almost nothing once open but needs something to drive it, and its body diode means it is still a check valve for the first instant after connection"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why the protection is mandatory and what the simplest form costs: a reversed battery or connector puts a negative supply across parts rated for -0.3 to -0.4 V, so 'designers and manufacturers must ensure that any reverse current flow and reverse bias voltage is low enough to prevent damage' (TI SLVA139), the IMO's general requirements demand protection from 'accidental reversal of the power supply polarity', and ISO 16750-2 applies -14 V for 60 s; a series diode blocks it completely but 'The forward voltage drop across the diode shortens the usable battery life, i.e., a dual alkaline battery pack capable of providing 1.8 V, is limited to 1.8 V - 0.6 V = 1.2 V', hurts the efficiency of any boost behind it, and dissipates VF x I continuously (a Schottky at 0.4 V and 5 A is 2 W)."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva139-reverse-polarity.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a diode stops the current going the wrong way but steals half a volt all the time; a transistor can do the same job almost for free but needs a bit more circuitry'"
  - id: c2
    slot: mechanism
    text: "Explains the MOSFET alternative with its mechanism: the FET is placed with 'the body diode oriented in the direction of normal current flow', a P-channel in the positive rail with its gate pulled to ground or an N-channel in the ground return with its gate pulled to the positive rail; connected correctly, the gate is driven and 'its channel shorts out the diode', leaving a drop of rDS(on) x ILOAD (51 to 85 milliohm parts in SOT-23, so tens of millivolts and milliwatts); connected backwards, the gate voltage is of the wrong sign, the channel never turns on and the body diode blocks; ideal-diode controllers add a charge pump so an N-channel can sit in the positive rail and switch off on reverse current as well as reverse voltage."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva139-reverse-polarity.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States where each wins and what the FET adds in risk: the diode is right for low currents ('~2A-3A or less' in the MPS primer), is immune to gate damage and needs no driver, and 'Forward voltage drop (VF) of diode becomes limiting factor at higher loads & temperature'; the FET is right above a few amperes and at low supply voltages where every hundred millivolts of headroom matters, but its gate must be protected against the supply's transients (a 40 V load dump exceeds most gate ratings, so a zener and resistor or a controller are needed), its body diode conducts for a moment before the channel is established, and an N-channel in the ground return lifts the board's ground above the supply's, which breaks any shared-ground interface."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/mps-cold-crank-to-load-dump-primer.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it requires [[Where the lost power goes: energy conservation in power conversion]] to price the drop; it is one stage of [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]] and the clearest instance of [[Protection robustness against voltage drop]]; a bidirectional [[The TVS diode: breakdown, clamping voltage and peak pulse power]] is needed on lines that may see reverse plug-in; the diode's cost is largest in front of [[The boost and the buck-boost: charging the inductor first]] running from a cell; and the requirement itself is written into [[IEC 60945: what maritime equipment must survive beyond the generic standard]] through IMO A.694(17)."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/iec60945-and-imo-a694.md
    source_confidence: solid
  - id: m1
    text: "'a Schottky diode is the lossless answer to reverse-polarity protection'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva139-reverse-polarity.md
    source_confidence: solid
  - id: m2
    text: "'an N-channel MOSFET in the ground return is a free lunch: no drop and no side effects'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva139-reverse-polarity.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A two-cell alkaline product uses a series diode for reverse protection and its boost converter's runtime is 30 percent shorter than predicted; the proposed fix is a Schottky. Estimate what the diode is costing and argue for or against the alternative."
  - lens: what_if
    text: "If a 12 V automotive input's reverse-protection diode were replaced by a P-channel MOSFET with its gate tied straight to ground, what new stress appears during a 40 V load dump and what must be added?"
  - lens: why_not
    text: "Why not use a keyed connector and skip the electronic protection entirely?"
---

# Reverse-polarity protection: diode versus ideal-diode MOSFET

**In one breath.** Someone will plug the battery in backwards, so the input needs something that blocks reverse voltage. A diode is simple and costs you its drop forever; a MOSFET costs almost nothing once on, but needs care.

**Why it exists.** Typical chips are rated for only -0.3 to -0.4 V of reverse bias. Reverse the supply and the whole board sees a negative rail. So protection is mandatory: the marine general requirements demand it, and automotive tests apply -14 V for a minute. A series diode blocks completely, but you pay its drop at every instant. A two-cell alkaline pack giving 1.8 V is left with 1.2 V after a 0.6 V diode. That also hurts the efficiency of [[The boost and the buck-boost: charging the inductor first]] behind it, and a Schottky at 0.4 V and 5 A still burns 2 W.

**How it works.** Put a MOSFET in the path with its body diode pointing the way normal current flows. Use a P-channel in the positive rail or an N-channel in the ground return. Plugged in right, the gate is driven, the channel turns on and shorts out the body diode, and the drop is just on-resistance times current: tens of millivolts. Plugged in backwards, the gate sees the wrong sign, the channel stays off and the body diode blocks. Ideal-diode controllers add a charge pump so an N-channel can sit in the positive rail and also switch off on reverse current.

**Where it breaks.** The diode is right below about 2 to 3 A: no gate to damage, no driver, but its drop grows painful with load and temperature. The FET wins above a few amperes and on low-voltage rails, but brings risks. Its gate must survive the supply's transients, and a 40 V load dump exceeds most gate ratings, so you add a zener and resistor or a controller. The body diode conducts for an instant before the channel turns on. And an N-channel in the ground return lifts the board's ground above the supply's, which breaks any shared-ground interface. It is the clearest case of [[Protection robustness against voltage drop]], inside [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]].

**Nearest thing you already know.** It is a one-way check valve versus a gate that opens only when it sees the right pressure on the right side. The analogy breaks because the gate needs something to drive it, and its body diode makes it a check valve for the first instant anyway.

## Notes

No user notes yet. SLVA139 is dated (2003) for its example parts, not for the principle; the MPS primer (2021) gives the same split at 2 to 3 A. The requirement comes from IMO A.694(17), carried into [[IEC 60945: what maritime equipment must survive beyond the generic standard]]; the -14 V for 60 s test is ISO 16750-2.

## Sources

- [TI SLVA139: Reverse current and battery protection circuits](sources/power-electronics-and-protection/ti-slva139-reverse-polarity.md)
- [MPS: From cold crank to load dump](sources/power-electronics-and-protection/mps-cold-crank-to-load-dump-primer.md)
- [IMO A.694(17) and the IEC 60945 preview](sources/power-electronics-and-protection/iec60945-and-imo-a694.md)
