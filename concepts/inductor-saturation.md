---
slug: inductor-saturation
name: "Inductor saturation"
subjects: [power-electronics-and-protection]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The buck converter: inductor, switch, duty cycle and conduction modes]]"]
causes: []
neighbour: ["[[The boost and the buck-boost: charging the inductor first]]", "[[The flyback and isolated supplies: why isolate and how a transformer does it]]", "[[Thermal resistance and junction temperature as the limit]]", "[[Ethernet magnetics and galvanic isolation]]"]
same_principle: []
analogy:
  - target: "[[A sponge that soaks up water until it is full, after which everything poured on runs straight through]]"
    breaks_where: "a full sponge still holds what it absorbed; a saturated core has not stored the extra energy and the inductor also loses the property of limiting current, so the current ramp turns from a straight line into a spike within a single switching cycle"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what saturation is and why it matters in a converter: the inductor limits di/dt and stores energy in the magnetic field of its core, but a core's flux density approaches a maximum as its domains align (ferrites at 0.2 to 0.5 T, iron alloys 1.6 to 2.2 T), its relative permeability then 'decreases toward one' and the inductance collapses; since di/dt = V / L, the current that was ramping gently under VIN - VOUT now rises almost unchecked for the rest of the on-time, and the whole point of the inductor is lost in the moment it is most needed."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/wikipedia-converters-and-stability-bundle.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the core can only hold so much magnetism; past that the coil stops acting like an inductor and the current shoots up'"
  - id: c2
    slot: mechanism
    text: "Separates the two current ratings and the failure chain that follows from confusing them: Irms is a heating rating, 'an indirect measure of inductor temperature rise' from I^2 x DCR, limited by the insulation; Isat 'is a performance indicator related to the instantaneous inductor current', the point where inductance has fallen by a stated 10, 20 or 30 percent (Coilcraft); the converter's peak is IOUT + dIL / 2, and once that peak crosses the knee the ripple itself grows, the next peak is higher still, and either the IC's cycle-by-cycle current limit catches it or the switch, catch diode or rectifier sees a current it was never rated for, so the failure is often a shorted MOSFET with an inductor that looks perfectly healthy."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/coilcraft-doc1287-inductor-specifications.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains hard versus soft saturation and what shifts the knee: ferrite cores 'tend to have very flat inductance vs current curves until the knee where inductance drops off rapidly', powdered-iron and composite cores have 'more slowly sloping soft saturation curves' that give warning and margin at the price of more core loss; heat lowers a ferrite's saturation flux and raises its DCR, so the knee moves down exactly when the converter is hottest; and lowering L for a smaller part raises the ripple and the peak, which is why TI insists 'the inductor must always have a higher current rating than the maximum current ... because the current increases with decreasing inductance'."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/coilcraft-doc1287-inductor-specifications.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says when and how it shows itself: at the highest input voltage for a buck, where the ripple is largest (TI SLVA057 sizes Lmin there), at the lowest input for a boost where the average current is largest, during start-up inrush, during an output short, and when the IC's current limit is set above the inductor's Isat so that nothing stops the ramp; on a current probe the linear ramp curls upward near the end of the on-time, and open-core parts that cannot saturate are not the answer because they radiate."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva057-buck-power-stages.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it is measured against the peak current of [[The buck converter: inductor, switch, duty cycle and conduction modes]] and strikes [[The boost and the buck-boost: charging the inductor first]] first because their inductors carry the scaled-up input current; [[The flyback and isolated supplies: why isolate and how a transformer does it]] stores all its energy in a gapped core for this reason; [[Thermal resistance and junction temperature as the limit]] moves the knee; and the same B-H physics makes the transformer of [[Ethernet magnetics and galvanic isolation]] saturate on any DC that is allowed to flow through its windings."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md
    source_confidence: solid
  - id: m1
    text: "'an inductor rated for 3 A RMS is fine in a 3 A buck'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/coilcraft-doc1287-inductor-specifications.md
    source_confidence: solid
  - id: m2
    text: "'saturation is a slow thermal failure: the inductor gets hot and then fails'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/coilcraft-doc1287-inductor-specifications.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 2 A buck passes every bench test but fails in the field with a shorted high-side MOSFET, always at the highest input voltage and during cold starts. A current probe on the inductor shows the ramp curling upward near the end of each on-time. Explain the failure chain and the two specifications that were misread."
  - lens: what_if
    text: "If the ferrite inductor in a converter were replaced by a powdered-iron part of the same inductance and current rating, how would the behaviour at overload differ, and what new loss appears?"
  - lens: why_not
    text: "Why not simply pick an inductor with a saturation current far above the IC's current limit and forget about it?"
---

# Inductor saturation

**In one breath.** Push too much current through an inductor and its core fills up magnetically, the inductance collapses, and the current shoots up within one switching cycle. The inductor usually survives; the MOSFET does not.

**Why it exists.** An inductor's job in a converter is to limit how fast current changes and to store energy in its core. But a core's flux density has a ceiling, about 0.2 to 0.5 T for ferrite and 1.6 to 2.2 T for iron alloys. Near it, the magnetic domains are all lined up, permeability falls toward one and the inductance drops. Current rise is voltage over inductance, so the gentle ramp turns into a spike for the rest of the on-time. The inductor quits at the moment you need it most.

**How it works.** Datasheets give two current ratings that people mix up. Irms is a heating rating: how much current warms the part through its winding resistance. Isat is about the instantaneous current: where inductance has fallen by a stated 10, 20 or 30 percent. In [[The buck converter: inductor, switch, duty cycle and conduction modes]] the peak is load current plus half the ripple. Once that peak crosses the knee, ripple grows, the next peak is higher, and either the IC's current limit catches it or the switch or diode sees a current it was never rated for. That is why the failure is often a shorted MOSFET next to a healthy-looking inductor.

**Where it breaks.** Ferrite holds flat and then drops off a cliff. Powdered iron sags gradually, which gives warning but costs core loss. Heat lowers a ferrite's saturation point, so the knee moves down exactly when the converter is hottest. Shrinking L for a smaller part raises ripple and peak. It shows up at the worst corners: highest input for a buck, lowest input for [[The boost and the buck-boost: charging the inductor first]], start-up, an output short, or a current limit set above Isat. On a current probe the ramp curls upward near the end of the on-time. Open-core parts that cannot saturate are no fix, because they radiate.

**Nearest thing you already know.** It is a sponge that soaks up water until it is full, and then everything runs through. The analogy breaks because the saturated core has not stored the extra energy, and it also stops limiting current, so the ramp turns into a spike within a single cycle.

## Notes

No user notes yet. Coilcraft's DC-DC inductor selection page was not fetchable (403); Doc 1287 and Wikipedia's magnetic saturation page carry the physics. The flyback stores its energy in a gapped core for this reason ([[The flyback and isolated supplies: why isolate and how a transformer does it]]); temperature effects tie to [[Thermal resistance and junction temperature as the limit]].

## Sources

- [Coilcraft Doc 1287: inductor specifications](sources/power-electronics-and-protection/coilcraft-doc1287-inductor-specifications.md)
- [Wikipedia bundle: phase margin, flyback converter, magnetic saturation](sources/power-electronics-and-protection/wikipedia-converters-and-stability-bundle.md)
- [TI SLVA057: buck power stages](sources/power-electronics-and-protection/ti-slva057-buck-power-stages.md)
- [TI SLVA477C and SLVA372D: buck and boost power-stage calculations](sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md)
