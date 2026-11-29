---
slug: decoupling-capacitor-impedance-and-connection-inductance
name: "What a decoupling capacitor supplies and why its connection inductance sets its bandwidth"
subjects: [pcb-layout]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: conflicting
is_a: []
part_of: []
requires: ["[[The loop-area principle: every current returns]]", "[[Edge rate against margin: rise time, not clock rate, sets the problem]]"]
causes: []
neighbour: ["[[Decoupling placement and mounting: via-first, short loops and when location matters]]", "[[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]]", "[[Common-mode and differential-mode noise and the input filter]]"]
same_principle: []
analogy:
  - target: "[[A water tank beside a tap: the tank's size says how long it can keep the pressure up, but the pipe between tank and tap says how fast it can respond when the tap opens]]"
    breaks_where: "a short fat pipe only helps; a short fat capacitor connection also raises the frequency at which the capacitor turns inductive, and two tanks with pipes of different length can slosh against each other, which is the anti-resonance that mixed capacitor values produce"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what the capacitor is for and the number that sizes the problem: an IC draws current in steps on every clock edge, the supply and its wiring cannot deliver current that fast, so the local capacitor is a charge reservoir that holds the pin voltage up while the slower parts of the network catch up; the noise it must hold below is V_noise = Z_supply x I_device, so the design target is an impedance, Z_max(f) = V_noisemax / I_devicemax, and Hubing's point that 'for some ICs, the high-frequency currents drawn from the power pins can be much greater than the high-frequency currents in the signals' is why the power pins, not the signals, often set the emissions."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/hubing-power-bus-decoupling.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a small local bucket of charge next to the chip, because the power supply is too far away to answer a demand that arrives in a nanosecond'"
  - id: c2
    slot: mechanism
    text: "Explains the impedance curve and what sets each part: below the self-resonant frequency the capacitor's impedance falls as 1/(2 pi f C), at resonance it equals the ESR, and above it rises as 2 pi f L where L is the whole loop, the capacitor body plus pads, traces, vias and the plane section; for surface-mount parts that loop dominates the body, which is why LearnEMC calls it 'connection inductance' rather than ESL and measures 0.6 nH for a tight pad-and-via layout against 15.7 nH when a trace runs to the via; the Kwak paper's band 1/(2 pi Z_t C) < f < Z_t/(2 pi L) says capacitance sets the low end and connection inductance the high end, so a 2.2 nF part on 0.5 nH works from 72 kHz to 320 MHz at a 1 ohm target."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/learnemc-connection-inductance-and-myths.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Draws the consequences that overturn old rules: because inductance is set by the package and mounting, not the value, a 0.1 uF and a 0.01 uF in the same 0402 footprint have 'exactly the same' high-frequency slope (TI SPRABV2), so a decade spread of values buys nothing above resonance and creates anti-resonant peaks between the parts' resonances, and TI now recommends one value (0.1-0.2 uF) in the smallest package; Hubing's rule that 100 capacitors on 1 nH equal 500 on 5 nH says count can be traded for mounting quality; and no board-level capacitor supplies significant charge in the first nanoseconds of an edge, which is why above a few hundred megahertz only plane and on-die capacitance remain."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/ti-sprabv2-bga-decoupling.md
    source_confidence: conflicting
  - id: c4
    slot: connection
    text: "Connects it: the connection inductance is the loop of [[The loop-area principle: every current returns]] drawn around one capacitor; the frequency content it must serve comes from the current edges of [[Edge rate against margin: rise time, not clock rate, sets the problem]]; how to make the loop small is [[Decoupling placement and mounting: via-first, short loops and when location matters]]; how the bands of bulk, local and plane capacitance are stacked is [[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]]; and the same series-L limit is why the filter capacitors of [[Common-mode and differential-mode noise and the input filter]] stop working at high frequency."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/hubing-power-bus-decoupling.md
    source_confidence: solid
  - id: m1
    text: "'small-value capacitors respond faster, so add 1 nF and 100 pF parts in parallel with the 100 nF to extend the decoupling to higher frequencies'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/learnemc-connection-inductance-and-myths.md
    source_confidence: solid
  - id: m2
    text: "'the capacitor's ESL on the datasheet is the inductance that limits it on the board'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/learnemc-connection-inductance-and-myths.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A board has 100 nF 0603 capacitors on every supply pin, each connected by a 3 mm trace to a via. Supply noise at 80 MHz is unchanged after doubling the number of capacitors. Reason through what limits these capacitors at 80 MHz and why doubling their number barely helped."
  - lens: what_if
    text: "If every decoupling capacitor on a board were swapped from 100 nF to 1 uF in the same 0402 package and the same footprint, what changes in the supply impedance curve below resonance, at resonance and above it?"
  - lens: why_not
    text: "Why not pick the capacitor whose self-resonant frequency sits exactly at the clock frequency, since its impedance is lowest there?"
---

# What a decoupling capacitor supplies and why its connection inductance sets its bandwidth

**In one breath.** A decoupling capacitor is a small bucket of charge next to the chip. Its value decides how long it can help; the loop that connects it decides how fast.

**Why it exists.** A chip pulls current in steps on every clock edge, and those edges carry high frequencies, as in [[Edge rate against margin: rise time, not clock rate, sets the problem]]. The regulator and its wiring are too far away to answer a demand that arrives in a nanosecond. The pin sags by supply impedance times current, so the target is an impedance: allowed noise over peak current. For some chips the fast current on the power pins is bigger than on the signals, so the supply, not the signals, sets the emissions.

**How it works.** Sweep a capacitor upward and its impedance falls. At its self-resonant frequency it bottoms out at its series resistance. Above that it turns into an inductor and the impedance climbs again. The inductance that matters is the whole loop: the body, the pads, any trace, the vias, and the patch of plane between them. On a surface-mount part that loop outweighs the body, which is why people call it connection inductance. In LearnEMC's measurements a tight pad-and-via layout came out around 0.6 nH; a trace run to the via took it to about 15.7 nH. So capacitance sets the bottom of the useful band and the connection sets the top.
**Where it breaks.** The old habit of putting 100 nF, 10 nF and 1 nF in parallel buys nothing up high. Parts in the same package have the same inductance, so above resonance they share the same slope. Worse, the spread of values creates anti-resonant peaks between them. TI now uses one value in the smallest package. Count trades against mounting quality: a hundred capacitors on 1 nH match five hundred on 5 nH. And no board capacitor helps in the first nanoseconds of an edge; up there only plane and on-die capacitance remain, per [[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]].

**Nearest thing you already know.** A water tank beside a tap: tank size says how long the pressure holds, the pipe says how fast it answers. It breaks because two tanks on pipes of different length can slosh against each other, which is the anti-resonance that mixed values cause.

## Notes

Conflicting on one point: NXP AN10897 still recommends "0.1 uF and a smaller 0.01 uF for ESD performance" in parallel, while TI SPRABV2 and LearnEMC say that with modern ceramic dielectrics the two values share the same inductance and that mixing widely different values sets up resonances. The concept follows TI and Hubing, who give the mechanism; NXP's advice reflects older capacitor construction and the ESD (lossy) case. ADI MT-101 "Decoupling Techniques", the other intended primary source, timed out on every analog.com host. The loop is [[The loop-area principle: every current returns]] around one capacitor; how to make it small is [[Decoupling placement and mounting: via-first, short loops and when location matters]].

## Sources

- [Hubing: Printed Circuit Board Decoupling; Fan et al.; Kwak et al.](sources/pcb-layout/hubing-power-bus-decoupling.md)
- [LearnEMC: connection inductance; EMC design myths](sources/pcb-layout/learnemc-connection-inductance-and-myths.md)
- [TI SPRABV2: BGA decoupling](sources/pcb-layout/ti-sprabv2-bga-decoupling.md), 2019
- [NXP AN10897 (the older two-value advice)](sources/pcb-layout/nxp-an10897-esd-emc-layout.md), 2010
