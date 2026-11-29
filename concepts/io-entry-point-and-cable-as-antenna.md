---
slug: io-entry-point-and-cable-as-antenna
name: "The connector and its cable as the antenna: filter and clamp at the entry point"
subjects: [pcb-layout]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Placement before routing: partition by function and keep noisy and sensitive apart]]", "[[ESD immunity per IEC 61000-4-2: contact and air discharge]]", "[[Common-mode and differential-mode noise and the input filter]]"]
causes: []
neighbour: ["[[PCB and chip antennas and their ground-plane dependence]]", "[[Grounding and shielding]]", "[[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]", "[[Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes]]", "[[Ethernet magnetics and galvanic isolation]]"]
same_principle: []
analogy:
  - target: "[[A castle whose only weak point is the gate: everything that comes in or goes out passes there, so the guards, the portcullis and the moat bridge are all at the gate, not spread along the walls]]"
    breaks_where: "a castle gate is only crossed on purpose; a cable is an antenna that couples energy in and out whether or not any signal is sent on it, so the entry point must be guarded even for cables that carry nothing"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why the connector is where boards fail: the board itself is small compared with a wavelength below a few hundred megahertz, but a cable is a quarter-wave or half-wave dipole over most of the emissions and immunity bands (NXP's table: lambda/4 is 25 cm at 300 MHz, 75 cm at 100 MHz), so common-mode current driven onto a cable by a few millivolts of ground noise at the connector radiates efficiently, and in the other direction an ESD strike or a radiated field arrives on the cable and enters at the connector; the failure mode is a board that passes on the bench and fails when its cables are plugged in."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the board is too small to be a good aerial, but the cable hanging off it is a perfect one, so the connector is where the trouble gets in and out'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism that drives the cable: the cable's common-mode current is set by the voltage between the connector's ground reference and the rest of the board's ground, so any current that flows through the ground between the connector and the circuitry (a return current across a split, an ESD discharge, a switching loop's return) raises that voltage and drives the cable; NXP's number is that 20 nH (about 20 mm) of ground carrying a 10 A, 10 ns ESD edge develops 20 V, and the layout answer is to make the connector region a quiet, solid extension of the ground plane, bond the cable screen to chassis at the connector, and keep every noisy or high-speed circuit, and every trace that does not go to the connector, away from it."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the entry-point rules and their reasons: every line that crosses the boundary is filtered and clamped at the connector, with the TVS first so that its path to ground is shorter and less inductive than the path to the protected IC, the shunt capacitor returned to 'Chassis ground for immunity (ESD), signal ground for emissions', series ferrites rather than low-loss inductors above 50 MHz because a lossy element absorbs energy instead of resonating with it, and the power entry carrying its own clamp and bulk capacitor before the regulators; the limits are that a filter capacitor also loads a high-speed line (USB and Ethernet pairs tolerate only picofarads and rely on common-mode chokes or magnetics instead), that a chassis bond that is good for ESD can create a low-frequency ground loop between two earthed ends, and that a connector shell left unbonded, or a cable screen tied by a pigtail, turns the screen into an antenna of its own."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the connector edge is reserved by [[Placement before routing: partition by function and keep noisy and sensitive apart]]; the strike it must survive is [[ESD immunity per IEC 61000-4-2: contact and air discharge]] and the noise it must not export is [[Common-mode and differential-mode noise and the input filter]] measured against [[Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes]]; the cable is the same radiator as [[PCB and chip antennas and their ground-plane dependence]] but unintended; the screen bond is [[Grounding and shielding]]; the power connector's own treatment is [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]; and the Ethernet jack solves the same problem with [[Ethernet magnetics and galvanic isolation]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
  - id: m1
    text: "'a cable only radiates if a fast signal is deliberately sent down it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/nxp-an10897-esd-emc-layout.md
    source_confidence: solid
  - id: m2
    text: "'the ESD diode protects the IC wherever it is placed, because it is in parallel with the pin'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A sensor board's I2C link to a 2 m remote probe works on the bench but the microcontroller resets when the probe cable is handled in winter, and the board fails radiated emissions at 150-250 MHz only with the probe connected. The I2C traces run 40 mm across the board from the connector to the MCU, past the switching regulator. Explain what the cable is doing in each failure and what the connector region should have looked like."
  - lens: what_if
    text: "If the TVS array for a USB connector were moved 25 mm inboard, next to the USB PHY, with the same parts and the same ground vias, what changes in the voltage the PHY sees during a contact discharge, and why?"
  - lens: why_not
    text: "Why not solve cable radiation by adding a 1 nF capacitor to ground on every line of a high-speed differential connector, since that is what works for the slow I/O?"
---

# The connector and its cable as the antenna: filter and clamp at the entry point

**In one breath.** The board is rarely the antenna; its cable is. So you keep the connector's ground quiet and filter and clamp every line right where it enters.

**Why it exists.** Below a few hundred megahertz the board is small against a wavelength and radiates poorly. A cable is not: at 300 MHz a quarter wave is 25 cm, so most cables are good dipoles. A few millivolts of ground noise at the connector push common-mode current onto it, and it radiates. The reverse holds too: an ESD strike or a radio field lands on the cable and walks in. Hence the board that passes on the bench and fails with cables attached.

**How it works.** The cable's common-mode current is set by the voltage between the connector's ground and the rest of the board's ground. Any current crossing the ground between them raises it: a detouring return, an ESD discharge, a switching loop. NXP's number: 20 nH of ground, about 20 mm, carrying a 10 A, 10 ns ESD edge develops 20 V. So make the connector area quiet, solid ground, bond the screen to chassis there, and keep noisy circuits and unrelated traces away, as [[Placement before routing: partition by function and keep noisy and sensitive apart]] plans. Then treat every crossing line at the entry. The TVS goes first, with a shorter path to ground than the protected chip has. Shunt capacitors return to chassis for immunity or to signal ground for emissions. Above 50 MHz use lossy ferrites, which absorb energy instead of ringing with it.

**Where it breaks.** A shunt capacitor loads a fast line. USB and Ethernet pairs tolerate only picofarads, so they use common-mode chokes or [[Ethernet magnetics and galvanic isolation]] instead. A chassis bond that helps ESD can form a low-frequency ground loop between two earthed ends. An unbonded shell, or a pigtailed screen, becomes an antenna itself. And an ESD diode placed far from the connector does not protect, even though it is in parallel with the pin.

**Nearest thing you already know.** It is a castle whose only weak point is the gate, so the guards and the portcullis all sit there, not along the walls. It breaks because a gate is only crossed on purpose, while a cable couples energy in and out whether or not it carries a signal, so even an idle cable's entry needs guarding.

## Notes

NXP AN10897 supplies the antenna taxonomy and the ground-inductance number; TI's ESD layout guide (cached under the power subject) supplies the clamp-placement rule. Related: [[Common-mode and differential-mode noise and the input filter]], [[Grounding and shielding]], [[PCB and chip antennas and their ground-plane dependence]], [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]].

## Sources

- [NXP AN10897: A guide to designing for ESD and EMC](sources/pcb-layout/nxp-an10897-esd-emc-layout.md)
- [TI system-level ESD guide and ESD layout guide](sources/power-electronics-and-protection/ti-esd-protection-guides.md)
- [TI SLYT499 (two references make a dipole)](sources/pcb-layout/ti-slyt499-mixed-signal-grounding.md)
