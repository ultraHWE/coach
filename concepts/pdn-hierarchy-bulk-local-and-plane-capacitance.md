---
slug: pdn-hierarchy-bulk-local-and-plane-capacitance
name: "The PDN hierarchy: bulk, local and plane capacitance against a target impedance"
subjects: [pcb-layout]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[What a decoupling capacitor supplies and why its connection inductance sets its bandwidth]]"]
causes: []
neighbour: ["[[Decoupling placement and mounting: via-first, short loops and when location matters]]", "[[The stack-up: layer count, layer order and which plane each signal sees]]", "[[The buck converter: inductor, switch, duty cycle and conduction modes]]", "[[Power sequencing failures]]", "[[Feedback control stability: phase margin and compensation]]"]
same_principle: []
analogy:
  - target: "[[A water supply with a reservoir, a street tank and a header tank in the roof: each is sized for how fast it must respond, and none can replace the others]]"
    breaks_where: "water tanks simply add; capacitors of different sizes connected through different inductances form resonant circuits with each other, so a badly chosen mid-size tank can make the pressure worse at some frequency than having no tank at all"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem as an impedance over frequency: the load draws current at every frequency from the regulator's loop bandwidth up to the clock harmonics, so the network must hold Z(f) below V_ripple / I_transient across the whole band, and no single element covers it; TI's bands make the hierarchy concrete, the regulator to about 30 kHz, bulk electrolytic or tantalum 70 Hz to 40 kHz, secondary bulk near the chip 15 kHz to 1 MHz, ceramic pin capacitors 1 MHz to 250 MHz, and plane and on-die capacitance above 250 MHz."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/ti-sprabv2-bga-decoupling.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'big slow capacitors for slow demands, small fast ones for fast demands, and the copper sheets themselves for the fastest'"
  - id: c2
    slot: mechanism
    text: "Explains why each tier hands over to the next: each capacitor is a series RLC whose impedance turns inductive above its resonance, so the bulk part's 5 nH of leads takes over at a few hundred kilohertz and the local ceramics must carry the band from there; TI's rule is one 0.1 uF (smallest package) per two power pins plus one bulk part of about 15 uF per ten pins, because 'This bulk capacitance recharges the smaller capacitors, but are not low enough inductance to replace them'; and the plane pair, with the only lead being 'the tiny length from the chip's die to the plane and back', is the sole element that works to 10 GHz, which is why pairing power and ground within 10 mil can remove discrete capacitors rather than add them."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/ti-sprabv2-bga-decoupling.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the trade-offs and side effects: too much bulk capacitance slows the rail's start-up ramp enough to change the power sequencing order and can trip a regulator's inrush or stability limits; a ferrite bead that isolates an analogue or PLL rail also 'is inserted between the planes and the power pin, so the benefits of planar capacitance are lost', which is why TI forbids beads on digital core rails and insists the chip-side capacitor of the pi filter always exists; a plane pair is a resonant cavity whose modes can radiate (Hubing's disadvantage of power planes); and Hubing's advice that on closely spaced planes 'too much capacitance is ok, too much inductance is not ok' sets the direction of every trade."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/ti-sprabv2-bga-decoupling.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: each tier's bandwidth is set by [[What a decoupling capacitor supplies and why its connection inductance sets its bandwidth]], and the local tier's mounting by [[Decoupling placement and mounting: via-first, short loops and when location matters]]; the plane tier exists only if [[The stack-up: layer count, layer order and which plane each signal sees]] put power and ground close together; the lowest tier is the output filter and loop of [[The buck converter: inductor, switch, duty cycle and conduction modes]] and its stability under [[Feedback control stability: phase margin and compensation]]; and the start-up side effect of bulk capacitance is a cause of [[Power sequencing failures]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/ti-sprabv2-bga-decoupling.md
    source_confidence: solid
  - id: m1
    text: "'the regulator's output capacitor is the decoupling; the small capacitors at the chip are belt and braces'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/ti-sprabv2-bga-decoupling.md
    source_confidence: solid
  - id: m2
    text: "'a ferrite bead in series with the core supply isolates the processor from supply noise with no downside'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/ti-sprabv2-bga-decoupling.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A processor board resets intermittently under heavy load after a cost-down removed half of the 0.1 uF capacitors under the BGA and added one large 100 uF electrolytic near the regulator to compensate. Explain, tier by tier, why the total capacitance went up but the processor sees a worse supply."
  - lens: what_if
    text: "If a board designer added a ferrite bead between the plane and the core-voltage pins of a processor to pass a conducted-emissions test, what happens to the supply impedance the processor sees above about 200 MHz, and what would the symptom be?"
  - lens: why_not
    text: "Why not put a single very large, very low-ESR ceramic capacitor at each chip instead of a hierarchy of sizes, given that modern ceramics have low inductance regardless of value?"
---

# The PDN hierarchy: bulk, local and plane capacitance against a target impedance

**In one breath.** No single part can hold the supply steady at every frequency, so you stack them: the regulator for slow changes, bulk capacitors next, small ceramics at the pins, and the planes and die for the fastest edges.

**Why it exists.** A chip draws current at every frequency, from the slow load steps the regulator sees up to the clock harmonics. So the target is an impedance, allowed ripple over the current step, held across that whole band. The regulator gives up at tens of kilohertz, every capacitor above its own resonance. You need a relay team.

**How it works.** TI's bands: the regulator to about 30 kHz, bulk electrolytics or tantalums roughly 70 Hz to 40 kHz, secondary bulk near the chip about 15 kHz to 1 MHz, ceramics at the pins 1 MHz to 250 MHz. Above that, only plane and on-die capacitance remain. Each tier hands over where its own inductance makes it inductive, as [[What a decoupling capacitor supplies and why its connection inductance sets its bandwidth]] explains. A bulk part with about 5 nH of leads stops helping at a few hundred kilohertz. It recharges the ceramics, never replaces them. TI's rule is one 0.1 uF per two power pins and one bulk part of about 15 uF per ten pins. The plane pair is the only element that works to 10 GHz, because its only lead is the tiny die-to-plane path. Put power and ground within 10 mil and you can remove discrete capacitors.

**Where it breaks.** Too much bulk slows the start-up ramp, which can reorder [[Power sequencing failures]] and trip a regulator's inrush or stability limits. A ferrite bead on a rail cuts it off from the plane capacitance. So beads belong on analogue and PLL rails as pi filters, with the chip-side capacitor always fitted, and never on digital core rails. The plane pair is also a cavity that can resonate. Hubing's rule of direction: on closely spaced planes, too much capacitance is fine, too much inductance is not.

**Nearest thing you already know.** It is a water supply with a reservoir, a street tank and a header tank in the roof, each sized for how fast it must respond. It breaks because tanks just add, while capacitors on different inductances resonate with each other, so a badly chosen middle tier can make one frequency worse than having none.

## Notes

Target-impedance numbers are design-specific; the sources give the method (Z_max = V_noise / I_device) and the bands, not a universal figure. NXP AN10897 adds that bulk should be at least ten times the sum of local capacitance. Related: [[Decoupling placement and mounting: via-first, short loops and when location matters]], [[The stack-up: layer count, layer order and which plane each signal sees]], [[The buck converter: inductor, switch, duty cycle and conduction modes]], [[Feedback control stability: phase margin and compensation]].

## Sources

- [TI SPRABV2: BGA decoupling](sources/pcb-layout/ti-sprabv2-bga-decoupling.md)
- [Hubing: Printed Circuit Board Decoupling](sources/pcb-layout/hubing-power-bus-decoupling.md)
- [NXP AN10897 (bulk at least ten times the sum of local capacitance)](sources/pcb-layout/nxp-an10897-esd-emc-layout.md)
