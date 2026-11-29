---
slug: input-protection-front-end
name: "The input protection front end as a system: fuse, reverse polarity, clamp and inrush"
subjects: [power-electronics-and-protection]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Reverse-polarity protection: diode versus ideal-diode MOSFET]]", "[[The TVS diode: breakdown, clamping voltage and peak pulse power]]", "[[Surge immunity per IEC 61000-4-5: the combination wave]]"]
causes: []
neighbour: ["[[Automotive transients: load dump and cold crank]]", "[[Protection robustness against voltage drop]]", "[[IEC 60945: what maritime equipment must survive beyond the generic standard]]", "[[Common-mode and differential-mode noise and the input filter]]", "[[Thermal resistance and junction temperature as the limit]]", "[[Power over Ethernet]]"]
same_principle: []
analogy:
  - target: "[[Airport security in sequence: the identity check, the metal detector, the bag scanner, each catching what the others cannot]]"
    breaks_where: "security stages are independent; the front end's stages interact: the fuse must survive the surge the clamp passes, the inrush limiter must not defeat the fuse's coordination, and the clamp only protects what sits behind it in the current path"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Lists what an input must survive and why one part cannot do it: wrong polarity, overvoltage of microseconds (surge) or hundreds of milliseconds (load dump), a downstream fault that must not start a fire, inrush at power-up that is set by the bulk capacitance and the ramp, I = C x dV/dt (a 100 uF load switched onto a 3.3 V rail drew 6.88 A and pulled the rail to 960 mV, TI SLVA670), and conducted noise in both directions; each threat has a different time scale and energy, so the front end is a sequence of stages whose order is part of the design."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva670-inrush.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the power connector is where everything bad arrives, so there is a chain of parts in a particular order, each handling one kind of trouble'"
  - id: c2
    slot: mechanism
    text: "Gives the order from the connector inward and the reason for each position: the fuse (or PTC) first, so that a clamp that fails short opens it and so that its resistance is part of the series impedance; reverse-polarity protection next, so that the clamp and everything behind see only the right sign; the TVS across the rail at that point, so it clamps the node every downstream part hangs on and shares the surge with the series impedance in front of it; then the inrush limiter or soft-start, the EMI filter and the bulk capacitance that absorbs what the clamp lets through (dV = Q / C); and only then the converter, which must still be rated above the clamp voltage, since the TVS holds VCLAMP, not VBR."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slvae37-surge-diode-selection.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains fuse coordination as the quiet part of the design: a fuse is 'the intentional weak link', its rating 'typically derated 25% for operation at 25 C to avoid nuisance opening' and further at higher ambient; it opens on I2t, so the inrush and the surge the clamp passes must stay below about 20 percent of its nominal melting I2t or a time-delay type must be chosen; its interrupting rating must exceed the available fault current and its voltage rating the open-circuit voltage; and in a tree of fuses the downstream one must clear before the upstream one starts to melt, which is why a fuse that blows randomly at cold power-up and a fuse that stayed intact while the TVS died are the same mistake made twice."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/littelfuse-fuseology-design-guide.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains inrush limiting and its trade: the peak is reduced only by slowing the ramp, 'increasing the voltage rise time on the load capacitance', by a regulator's soft-start, a gate-RC MOSFET or a slew-controlled load switch (22 uF to 3.3 V limited to 600 mA needs at least 121 us of rise time), and more bulk capacitance buys less droop at the price of more inrush, thicker traces and bigger connectors, so the capacitance is set by the holdup and transient budget, not by habit."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva670-inrush.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it requires [[Reverse-polarity protection: diode versus ideal-diode MOSFET]], [[The TVS diode: breakdown, clamping voltage and peak pulse power]] and [[Surge immunity per IEC 61000-4-5: the combination wave]] as its stages and its sizing case; [[Automotive transients: load dump and cold crank]] is its harshest variant and [[Protection robustness against voltage drop]] its running cost; the supply variations and reversal requirement of [[IEC 60945: what maritime equipment must survive beyond the generic standard]] are its design inputs; [[Common-mode and differential-mode noise and the input filter]] is the filter stage; [[Thermal resistance and junction temperature as the limit]] derates its fuse and clamp; and the port protection of [[Power over Ethernet]] is the same pattern on a data connector."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md
    source_confidence: solid
  - id: m1
    text: "'put the TVS first at the connector and the fuse after it, so the fuse is protected too'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/littelfuse-fuseology-design-guide.md
    source_confidence: solid
  - id: m2
    text: "'a bigger bulk capacitor at the input is always safer'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva670-inrush.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A controller with a 2 A fast-acting fuse, a TVS and 470 uF of bulk capacitance blows fuses randomly at power-up in winter, and once lost its TVS in a surge test with the fuse still intact. Explain both with the order and the ratings of its stages."
  - lens: what_if
    text: "If the front end's fuse were moved after the TVS to protect the clamp from fault current, what changes when the TVS fails short, and what changes in the surge test?"
  - lens: why_not
    text: "Why not design the front end for the worst transient only, since a part that survives 4 kV surges survives everything smaller?"
---

# The input protection front end as a system: fuse, reverse polarity, clamp and inrush

**In one breath.** The power input is where every bad thing arrives, each on its own time scale, so you protect it with a chain of stages: fuse, reverse-polarity, clamp, inrush limiting, filter, bulk capacitance. The order matters as much as the parts.

**Why it exists.** One input has to survive the wrong polarity, microsecond surges, load dumps lasting hundreds of milliseconds, a downstream short that must not start a fire, inrush at power-up and noise in both directions. No single part handles all of that. Inrush alone is set by capacitance and ramp speed, current equals C times dV/dt: switching 100 uF onto a 3.3 V rail drew 6.88 A and dragged the rail to 960 mV.

**How it works.** Start at the connector. The fuse goes first, so a clamp that fails short blows it, and its resistance helps share the surge. Next comes [[Reverse-polarity protection: diode versus ideal-diode MOSFET]], so everything behind sees only the right sign. Then [[The TVS diode: breakdown, clamping voltage and peak pulse power]] across the rail, clamping the node everything else hangs on. Then inrush limiting or soft-start, the EMI filter, and bulk capacitance that turns the charge the clamp lets through into a small bump. Last comes the converter, rated above the clamp voltage, not the breakdown voltage, because the clamp holds higher than it starts.

**Where it breaks.** Fuse coordination is the quiet failure. A fuse is the intended weak link, derated about 25 percent at room temperature and more when hot. It opens on I2t, so inrush and surge pulses must stay well under its melting I2t, or you pick a time-delay type. Its interrupting and voltage ratings must beat the available fault. A fuse that blows at cold power-up and a fuse that survived while the TVS died are the same mistake twice. Inrush only drops if you slow the ramp. And more bulk capacitance buys less droop at the cost of more inrush, thicker traces and bigger connectors. [[Surge immunity per IEC 61000-4-5: the combination wave]] is the sizing case; [[Automotive transients: load dump and cold crank]] is the harshest variant.

**Nearest thing you already know.** It is airport security in sequence: ID check, metal detector, bag scanner, each catching what the others miss. The analogy breaks because airport stages are independent, while here they interact: the fuse must survive what the clamp passes, and the clamp only protects what sits behind it.

## Notes

No user notes yet. NTC inrush limiters and hot-swap controllers are not covered by the cached sources; the TI note (SLVA670) covers soft-start, discrete and integrated slew-controlled switches, including 22 uF to 3.3 V at 600 mA needing at least 121 us of rise. Fuse rules per Littelfuse: keep pulses under about 20 percent of nominal melting I2t.

## Sources

- [TI SLVA670A: Managing inrush current](sources/power-electronics-and-protection/ti-slva670-inrush.md)
- [Littelfuse Fuseology Design Guide](sources/power-electronics-and-protection/littelfuse-fuseology-design-guide.md)
- [TI SLVAE37: How to select a surge diode](sources/power-electronics-and-protection/ti-slvae37-surge-diode-selection.md)
- [IACS UR E10: marine type-approval tests](sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md)
- [Wikipedia bundle: TVS diode, fuse, load dump](sources/power-electronics-and-protection/wikipedia-protection-bundle.md)
