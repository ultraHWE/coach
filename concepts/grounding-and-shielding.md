---
slug: grounding-and-shielding
name: "Grounding and shielding"
subjects: [power-electronics-and-protection]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The loop-area principle: every current returns]]", "[[Common-mode and differential-mode noise and the input filter]]"]
causes: []
neighbour: ["[[ESD immunity per IEC 61000-4-2: contact and air discharge]]", "[[Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes]]", "[[The flyback and isolated supplies: why isolate and how a transformer does it]]", "[[Ethernet magnetics and galvanic isolation]]", "[[IEC 60945: what maritime equipment must survive beyond the generic standard]]", "[[Conducted versus radiated testing and the anechoic chamber]]"]
same_principle: []
analogy:
  - target: "[[A castle: a continuous wall with a few guarded gates, every drawbridge bonded to the wall]]"
    breaks_where: "a wall stops what it is thick enough to stop; a shield's openings matter by their length against the wavelength, not their area, and a cable that enters without being bonded to the wall at the entry point is a gate left open, not a piece of wall"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Separates the two jobs and the failures each prevents: grounding gives every current a low-impedance, small-loop return so that a fast current does not lift one part of the circuit relative to another (during an 8 kV strike the voltage at the protected IC is Vbr + RDYN x I + L x di/dt, and the inductance term dominates), while shielding stops fields crossing a boundary in either direction; the classic failures are ground shifts during ESD, ground loops between two earthed points that do not agree, and enclosures defeated by a slot or an unbonded cable."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'give the noise a short way home so it does not wander through your circuit, and put a metal box around the parts that must not talk to the outside'"
  - id: c2
    slot: mechanism
    text: "Explains how a shield works and where it leaks: a conductor cancels an electric field by the current it induces and cancels a changing magnetic field by eddy currents, so 'internal fields stay inside, and external fields stay outside'; what is not reflected is absorbed within the skin depth; 'holes force current to flow around them, which reduces reflection', so apertures must be 'significantly smaller than the wavelength' of what is to be blocked (a microwave door grid stops 12 cm waves and passes light); below about 100 kHz a changing magnetic field passes a thin conductor and needs high-permeability material (mu-metal) in a closed shape; and a cable screen is part of the wall only if it is bonded at the entry, which is why connector shells and chassis screws sit next to the protection ground."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/wikipedia-emc-immunity-bundle.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the grounding choices and their trade: 'Having a chassis ground for the TVS that is separated from the digital and/or analog ground by inductance provides very good protection against ESD related failures. Yet it presents great challenges when routing high speed circuits across multiple ground planes. For this reason, many designs use one common ground' with tightly coupled planes, a ground plane on both sides of the board, power and signal layers separated by a ground plane, and the grounds of the hot-loop parts tied to it at one place; the pattern is planes and short bonds at high frequency, with deliberate single points only where a DC ground loop (two earthed ends of a long link) must be broken by isolation."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Names the costs and the regulatory corners: isolation breaks a loop but adds a capacitive path (interwinding capacitance) that common-mode current still takes; shields add mass, cost and thermal resistance; earth-leakage capacitors are limited by safety; marine rules require 'earthing exposed metallic parts of the equipment but this should not cause any terminal of the source of electrical energy to be earthed' and a marked compass safe distance because the enclosure's own magnetic field disturbs a magnetic compass (IMO A.694(17))."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/iec60945-and-imo-a694.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it applies [[The loop-area principle: every current returns]] and [[Common-mode and differential-mode noise and the input filter]]; the ESD path of [[ESD immunity per IEC 61000-4-2: contact and air discharge]] is its hardest test; it is the radiated remedy for [[Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes]]; the loops it breaks by isolation are those of [[The flyback and isolated supplies: why isolate and how a transformer does it]] and [[Ethernet magnetics and galvanic isolation]]; its marine corners are in [[IEC 60945: what maritime equipment must survive beyond the generic standard]]; and the shielded room of [[Conducted versus radiated testing and the anechoic chamber]] is the same physics scaled up."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-snva021-layout-guidelines.md
    source_confidence: solid
  - id: m1
    text: "'connecting all grounds together at one star point is always the cleanest layout'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
  - id: m2
    text: "'a shield with many small holes is as good as a solid one as long as the total open area is small'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/wikipedia-emc-immunity-bundle.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A metal-enclosed controller passes radiated emissions with its lid on but fails at 600 MHz once a 15 cm ventilation slot is cut, and it fails ESD when the USB cable's shield is tied to the board ground with a short wire instead of to the enclosure. Explain both with the same two ideas."
  - lens: what_if
    text: "If a design moved its ESD diodes' ground from the chassis to the signal ground plane to simplify routing, what changes during a strike and what would compensate?"
  - lens: why_not
    text: "Why not isolate every interface and every ground, so that no loop can ever form?"
---

# Grounding and shielding

**In one breath.** Grounding gives every current a short, low-inductance way home, so a fast current does not lift one part of the board against another. Shielding stops fields crossing a boundary, in either direction.

**Why it exists.** During an ESD strike the current returns through ground, and a few nanohenries of path lift the IC's ground against the connector's, so the processor resets. Two boxes earthed at different points do not agree on what zero is, and current flows in the cable between them: a ground loop. And a metal enclosure that should have been quiet radiates because of one slot or one unbonded cable. Both jobs apply [[The loop-area principle: every current returns]].

**How it works.** A conductor cancels an electric field by the current it induces and a changing magnetic field by eddy currents. Fields inside stay in, fields outside stay out, and what is not reflected is absorbed within the skin depth. Holes force current to flow around them, so an opening must be much smaller than the wavelength; a microwave door's grid stops 12 cm waves and passes light. A cable screen is part of the wall only if it is bonded at the entry, which is why connector shells and chassis screws sit beside the protection ground. On the board, a separate chassis ground for the ESD diodes protects best but makes high-speed routing hard. So most designs use one common ground with tightly coupled planes.

**Where it breaks.** "One star point is always cleanest" is wrong at high frequency: there you want planes and short bonds. A deliberate single point, or isolation, is for breaking a DC ground loop between two earthed ends of a long link. Isolation then leaves a capacitive path that common-mode current still takes, as in [[Common-mode and differential-mode noise and the input filter]]. Below about 100 kHz a thin conductor does not stop a magnetic field; you need high-permeability material in a closed shape. Shields add mass, cost and heat. On ships you earth the exposed metal without earthing a supply terminal and mark how close the box may sit to the compass.

**Nearest thing you already know.** It is a castle: a continuous wall with a few guarded gates, every drawbridge bonded to the wall. The analogy breaks because a shield's openings matter by their length against the wavelength, not their area, and an unbonded cable is an open gate, not a piece of wall.

## Notes

Henry Ott's and Analog Devices' grounding articles could not be fetched; the rules here are from the TI layout and ESD notes, Wikipedia's shielding page and the IMO resolution (A.694(17), behind IEC 60945). Its hardest test is [[ESD immunity per IEC 61000-4-2: contact and air discharge]].

## Sources

- [TI system-level ESD guide and ESD layout guide](sources/power-electronics-and-protection/ti-esd-protection-guides.md)
- [Wikipedia bundle: IEC 61000-4-x and electromagnetic shielding](sources/power-electronics-and-protection/wikipedia-emc-immunity-bundle.md)
- [TI AN-1149: layout guidelines for switching power supplies](sources/power-electronics-and-protection/ti-snva021-layout-guidelines.md)
- [IMO A.694(17) and the IEC 60945 preview](sources/power-electronics-and-protection/iec60945-and-imo-a694.md)
