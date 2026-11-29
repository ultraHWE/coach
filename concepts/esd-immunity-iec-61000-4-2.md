---
slug: esd-immunity-iec-61000-4-2
name: "ESD immunity per IEC 61000-4-2: contact and air discharge"
subjects: [power-electronics-and-protection]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The TVS diode: breakdown, clamping voltage and peak pulse power]]", "[[The loop-area principle: every current returns]]"]
causes: []
neighbour: ["[[Surge immunity per IEC 61000-4-5: the combination wave]]", "[[Electrical fast transients per IEC 61000-4-4]]", "[[Grounding and shielding]]", "[[USB signalling and speed tiers]]", "[[CAN: differential bus with dominant and recessive arbitration]]", "[[The antenna as a transducer: radiation resistance, gain and polarisation]]"]
same_principle: ["[[End-to-end versus hop-by-hop functions]]"]
analogy:
  - target: "[[A spark from a doorknob: harmless to a person, lethal to a transistor the size of a dust grain]]"
    breaks_where: "the person feels only the shock; the system-level standard is about the current's path and its inductance, not the sensation, and the gun's 150 pF through 330 ohm delivers a 30 A, sub-nanosecond peak that no human touch reproduces exactly"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the threat and the standard's model: a charged person touching a connector or case discharges through the equipment, so IEC 61000-4-2 fires a generator with a 150 pF, 330 ohm network at the product, contact discharge at 2, 4, 6 or 8 kV and air discharge at 2, 4, 8 or 15 kV (level 4), with a 0.8 ns rise to a first peak of about 30 A at 8 kV; the device-level ratings an IC carries (2 kV HBM, CDM) are 'not sufficient to protect devices in a system' because 'The energy associated with a system-level ESD strike is much higher', and the silicon area needed for system-level clamps is so much larger that it is cheaper to put them in a separate part."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a person's spark into a connector is far more than a chip's own protection can take, so a diode next to the connector has to dump it to ground before it gets there'"
  - id: c2
    slot: mechanism
    text: "Explains the discharge path as the whole design: the TVS 'breaks down and creates a low impedance path that limits the peak voltage and current by diverting the current flow to ground', and the voltage the protected IC sees is VESD = Vbr + RDYN x IESD + L x dIESD/dt, where for 8 kV the slope is (30 A) / (0.8 ns) = 4 x 10^10 A/s 'So even with 0.25 nH of inductance an additional 10 V is presented to the system'; hence the rules: the TVS as near the connector as rules allow, the protected IC much further from the TVS than the TVS is from the connector so that the path to the IC has more inductance than the path to the clamp, no stubs, no vias before the TVS, and the TVS-to-ground inductance 'perhaps ... the most predominant parasitic influencing VESD'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains protection at the connector versus at the IC and what the clamp costs the signal: the IC's own cells are at the end of a long, inductive path and cannot carry the current, so the external clamp at the entry point does the work and the IC's cells only mop up; the clamp's capacitance is in parallel with the line, so antenna and gigabit lines need 0.13 to 0.3 pF parts while audio tolerates 10 pF; its working voltage must cover the signal's whole swing (bidirectional for audio, 24 V on CAN because of possible battery miswiring); and its clamp at 8 kV is characterised by a 16 A transmission-line pulse, with dynamic resistance deciding the result."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Describes the test and the other half of the failure: discharges go to every point an operator can touch, directly (contact preferred, air where contact is impossible) and indirectly to horizontal and vertical coupling planes beside the equipment, ten per polarity a second apart in the marine version at 6 kV contact and 8 kV air, with criterion B, so a reset or a corrupted frame fails even though nothing is damaged; and because the current ultimately returns through the chassis or earth, a ground shift between the connector's ground and the IC's ground is the usual cause of such upsets, cured by a chassis bond next to the connector and tightly coupled planes rather than by a bigger diode."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it requires [[The TVS diode: breakdown, clamping voltage and peak pulse power]] and [[The loop-area principle: every current returns]]; [[Grounding and shielding]] is its remedy for the ground-shift half; its neighbours [[Surge immunity per IEC 61000-4-5: the combination wave]] and [[Electrical fast transients per IEC 61000-4-4]] differ in energy and time scale; the lines it protects are those of [[USB signalling and speed tiers]], [[CAN: differential bus with dominant and recessive arbitration]] and [[The antenna as a transducer: radiation resistance, gain and polarisation]]; and the logic that a check at each part's pins cannot protect the assembled product, only protection at the system boundary can, is [[End-to-end versus hop-by-hop functions]] in reverse."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
  - id: m1
    text: "'an IC rated for 2 kV HBM survives a 2 kV IEC contact discharge'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
  - id: m2
    text: "'the TVS can go anywhere along the trace, since its clamp voltage is what matters'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A USB port with a 0.5 pF, 15 kV-rated protection array still resets the processor on a 4 kV contact discharge to the connector shell; the array sits 25 mm inboard beside the controller and its ground is a single via to an inner plane. Explain what the processor saw and why the diode's rating was never the issue."
  - lens: what_if
    text: "If a product's ESD test moved from direct contact discharges on the connector to indirect discharges on the coupling planes, what kind of weakness would be exposed instead of the connector pins?"
  - lens: why_not
    text: "Why not rely on the ESD cells every modern IC already has on its pins instead of adding external diodes?"
---

# ESD immunity per IEC 61000-4-2: contact and air discharge

**In one breath.** The ESD (electrostatic discharge) test zaps your product the way a charged person touching a connector would. Passing it is less about the diode you pick and more about where the current goes once it is inside.

**Why it exists.** A person walks across a carpet and touches a USB shell. Tens of amperes arrive in under a nanosecond. An IC's own ESD cells are rated for factory handling, a far smaller event, and sit behind a long inductive trace. So the product needs its own clamp at the entry point, a [[The TVS diode: breakdown, clamping voltage and peak pulse power]] part.

**How it works.** The test gun is a 150 pF capacitor behind 330 ohms. Contact discharge goes up to 8 kV, air discharge up to 15 kV. At 8 kV the current rises in 0.8 ns to about 30 A. The voltage your IC sees is the TVS breakdown, plus its dynamic resistance times the current, plus trace inductance times how fast the current rises. That last term dominates: at this slope every quarter nanohenry adds about 10 V. So put the TVS right at the connector, keep its ground path short, avoid stubs and vias before it, and put the IC well behind it so the path to the IC has more inductance than the path to the clamp. That is [[The loop-area principle: every current returns]] at nanosecond speed.

**Where it breaks.** A big diode in the wrong place still fails. A 15 kV array placed 25 mm inboard on one ground via still lets the processor reset at 4 kV. The clamp also costs the signal: its capacitance loads the line, so antenna and gigabit lines need a fraction of a picofarad. Its working voltage must cover the whole signal swing, up to 24 V on CAN. And the second half of the test is upset, not damage. The returning current shifts the ground between connector and IC, causing resets and corrupted frames. The cure is a chassis bond next to the connector and tightly coupled planes, in [[Grounding and shielding]].

**Nearest thing you already know.** It is the spark from a doorknob: harmless to you, lethal to a transistor the size of a dust grain. The analogy breaks because the test is about the current's path and inductance, not the sensation.

## Notes

No user notes yet. The 30 ns and 60 ns current points of the waveform (16 A and 8 A at 8 kV) are stated in the standard but only the 8 kV first-peak figure appears in the TI note; Wikipedia confirms the verification points without values. Device-level ratings (HBM, CDM) per TI SSZB130; the clamping equation VESD = Vbr + RDYN x I + L x di/dt and layout rules per TI SLVA680. Marine version (IACS UR E10): 6 kV contact, 8 kV air, ten discharges per polarity, criterion B.

## Sources

- [TI system-level ESD guide and ESD layout guide](sources/power-electronics-and-protection/ti-esd-protection-guides.md)
- [Wikipedia bundle: IEC 61000-4-x and shielding](sources/power-electronics-and-protection/wikipedia-emc-immunity-bundle.md)
- [IACS UR E10: marine type-approval tests](sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md)
