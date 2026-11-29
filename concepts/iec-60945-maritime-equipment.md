---
slug: iec-60945-maritime-equipment
name: "IEC 60945: what maritime equipment must survive beyond the generic standard"
subjects: [power-electronics-and-protection]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes]]", "[[Surge immunity per IEC 61000-4-5: the combination wave]]", "[[ESD immunity per IEC 61000-4-2: contact and air discharge]]"]
causes: []
neighbour: ["[[Electrical fast transients per IEC 61000-4-4]]", "[[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]", "[[Thermal resistance and junction temperature as the limit]]", "[[Grounding and shielding]]", "[[Conducted versus radiated testing and the anechoic chamber]]", "[[The LNA, the noise-figure cascade and receiver sensitivity]]"]
same_principle: []
analogy:
  - target: "[[A building code for a lighthouse: the same physics as a house, but written for salt spray, storms and a lamp that must never go out]]"
    breaks_where: "a lighthouse code can only demand a stronger building; IEC 60945 also demands something a building code never does, that the equipment must not disturb the other instruments on the same ship, so half of it is about what the device emits and how close it may sit to a compass"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what the standard is and whom it binds: SOLAS requires radio (chapters III and IV) and navigation equipment (chapter V) to be type-approved to IMO performance standards; IMO Resolution A.694(17) states the general requirements (operate through 'variations of power supply normally to be expected in a ship', protect against 'excessive current and voltage, transients and accidental reversal of the power supply polarity', survive sea states, vibration, humidity and temperature, achieve electromagnetic compatibility with the ship's other radio and navigation equipment, and mark a compass safe distance) and IEC 60945 'give[s] test methods and, where appropriate, limit values' for it, extended 'for EMC only' to all bridge-mounted equipment and anything near receiving antennas, with equipment classes protected, exposed, submerged and portable; the classification societies' IACS UR E10 applies the same conditions."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/iec60945-and-imo-a694.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it is the rulebook for anything on a ship's bridge: it must keep working through bad power, salt and vibration, and it must not upset the radios or the compass'"
  - id: c2
    slot: mechanism
    text: "States the supply environment the power input must be designed for, which is wider than any generic standard: AC permanent combinations of +6 / -10 percent voltage with +/-5 percent frequency and transients of +/-20 percent voltage for 1.5 s with +/-10 percent frequency for 5 s; DC +/-10 percent with 5 percent cyclic variation and 10 percent ripple; battery-fed equipment +30 to -25 percent while the battery is charging (+20 to -25 percent when not), 'including ripple voltage from the charging device'; three 30 s supply interruptions in five minutes with the stored program and data intact; so a nominal 24 V input must regulate from 18 V to 31.2 V continuously and ride through a 20 percent sag, and the front end must take reversal."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains how the EMC limits differ from CISPR 32 and why: conducted emissions are measured from 10 kHz, not 150 kHz, with bridge-and-deck limits of 96 falling to 50 dBuV over 10 to 150 kHz, 60 to 50 dBuV over 150 to 350 kHz and 50 dBuV to 30 MHz, because shipboard receivers work at long and medium wave; radiated emissions run to 2 GHz at 3 m with a 24 dBuV/m notch at 156 to 165 MHz to protect the marine VHF band; conducted RF immunity is 3 V rms but raised to 10 V rms at the spot frequencies 2, 3, 4, 6.2, 8.2, 12.6, 16.5, 18.8, 22 and 25 MHz where the ship's own HF transmitters sit; radiated immunity is 10 V/m to 2 GHz; ESD 6 kV contact and 8 kV air, EFT 2 kV / 1 kV, surge 1 kV line-to-earth and 0.5 kV line-to-line, with criterion A for continuous and B for transient phenomena."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "States the climate and mechanical conditions and what they do to a power design: dry heat at 55 C for 16 h, or 70 C for equipment mounted in consoles with other equipment, operating throughout; damp heat at 55 C and 95 percent for two 24 h cycles with insulation resistance checked; cold at +5 C, or -25 C for exposed and cold locations; vibration 2 to 13.2 Hz at +/-1 mm and 13.2 to 100 Hz at 0.7 g with 90 min dwells at resonances; inclination 22.5 degrees; salt mist for four 7-day cycles on exposed equipment; so every thermal derating is done at 70 C, every electrolytic is chosen for its hot life, and the enclosure must earth its exposed metal without earthing a supply terminal and declare its compass safe distance."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it requires [[Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes]], [[Surge immunity per IEC 61000-4-5: the combination wave]] and [[ESD immunity per IEC 61000-4-2: contact and air discharge]] because it parameterises them; [[Electrical fast transients per IEC 61000-4-4]] is the fourth; its supply band and reversal requirement are the inputs to [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]; its 70 C console case drives [[Thermal resistance and junction temperature as the limit]]; its earthing and compass rules sit in [[Grounding and shielding]]; its 3 m radiated test is [[Conducted versus radiated testing and the anechoic chamber]]; and the VHF notch and HF spot frequencies exist to protect the sensitivity described in [[The LNA, the noise-figure cascade and receiver sensitivity]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/iec60945-and-imo-a694.md
    source_confidence: solid
  - id: m1
    text: "'IEC 60945 is just CISPR 32 Class B plus a salt-spray test'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md
    source_confidence: solid
  - id: m2
    text: "'the marine conducted-emissions test starts at 150 kHz like the generic standards'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A commercial AIS transponder design that passes EN 55032 Class B and the generic IEC 61000-4-x levels is submitted for wheelhouse type approval and fails three tests. Predict which three are most likely and why each exists."
  - lens: what_if
    text: "If the same equipment were reclassified from 'protected' (wheelhouse) to 'exposed' (open deck), which test conditions change and what does that force in the enclosure and the power input?"
  - lens: why_not
    text: "Why not let shipboard equipment follow the industrial CISPR 11 Class A limits, since a ship is an industrial environment?"
---

# IEC 60945: what maritime equipment must survive beyond the generic standard

**In one breath.** IEC 60945 is the test book for radio and navigation gear on ships: wider supply swings, more heat, salt and vibration, and EMC limits written to protect the ship's own receivers and compass. Gear that passes the generic standards often fails it.

**Why it exists.** Ship radio and navigation gear must be type-approved, and an IMO resolution says in words what it must do. The equipment must ride through the ship's normal supply variations and survive overcurrent, transients and reversed polarity. It must survive sea motion, vibration, damp and heat, not disturb the ship's other radios, and declare a compass safe distance. IEC 60945 turns that into test methods and numbers. The victims are long-wave, HF and VHF receivers and a magnetic compass, not the neighbour's TV.

**How it works.** The power input faces the widest band. On AC it is +6/-10 percent with transients of 20 percent. Battery-fed equipment sees +30/-25 percent while charging, so a 24 V input must regulate from 18 V to 31.2 V. It must also take three 30 s interruptions in five minutes with its data intact. Heat runs to 70 C inside a console, with damp heat and salt mist on top. Conducted emissions are measured from 10 kHz, not 150 kHz, falling to 50 dBuV. Radiated limits run to 2 GHz with a 24 dBuV/m notch across the marine VHF band. Conducted RF immunity jumps to 10 V at the ship's HF transmitter frequencies. ESD is 6 kV contact and 8 kV air, EFT 2 and 1 kV, surge 1 and 0.5 kV.

**Where it breaks.** Thinking of it as "CISPR 32 Class B plus salt spray" fails three ways. The conducted test starts far lower in frequency, the VHF notch is much tighter, and the HF spot frequencies hit where generic tests do not. On the power side, every thermal derating is done at 70 C and every electrolytic is picked for hot life. That feeds straight into [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]] and [[Thermal resistance and junction temperature as the limit]].

**Nearest thing you already know.** It is a building code for a lighthouse: same physics as a house, written for storms and a lamp that must never go out. The analogy breaks because a building code only asks for strength, while this one also demands the device not disturb the other instruments on the ship.

## Notes

The IEC 60945 text is paywalled; its structure comes from the VDE preview and its limits from IACS UR E10 (Rev.6, 2014), which defers to IEC 60945 for navigation and radio equipment and is harmonised with IEC 60533. Edition differences (2002 versus the 1996 preview) may move individual values; the user should check the current edition before relying on a number. The legal chain is SOLAS (chapters III, IV, V) to IMO Resolution A.694(17) to IEC 60945. It parameterises [[Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes]], [[Surge immunity per IEC 61000-4-5: the combination wave]] and [[ESD immunity per IEC 61000-4-2: contact and air discharge]].

## Sources

- [IMO A.694(17) and the IEC 60945 preview](sources/power-electronics-and-protection/iec60945-and-imo-a694.md)
- [IACS UR E10: test specification for type approval](sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md)
