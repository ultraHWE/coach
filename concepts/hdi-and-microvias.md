---
slug: hdi-and-microvias
name: "HDI and microvias as a black box: when pitch forces sequential lamination"
subjects: [pcb-layout]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[The stack-up: layer count, layer order and which plane each signal sees]]", "[[Via design: the barrel, the anti-pad, the stub and back-drilling]]"]
causes: []
neighbour: ["[[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]]", "[[The system-on-module and its carrier board]]", "[[Decoupling placement and mounting: via-first, short loops and when location matters]]"]
same_principle: []
analogy:
  - target: "[[A building where a lift shaft (a through via) wastes floor space on every storey it passes, so the architect adds short stairs between adjacent floors instead]]"
    breaks_where: "stairs between any two floors cost the same; a microvia can only span one thin build-up layer, and stacking several of them means filling and plating each one before the next is drilled, so depth is paid for in press cycles and reliability, not just in floor space"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why HDI exists: a mechanically drilled through via must be about 0.15-0.2 mm with a 0.25 mm or larger pad and passes every layer, so under a fine-pitch BGA the escape vias consume the routing channels on every layer and the pads will not fit between balls; Altium's white paper states the cost, 'Anywhere a via is placed, you are connecting to the other layer(s) but you lose routing area on these layers due to the via placement and clearance rules', and Atlas's pitch table puts the threshold at about 0.65 mm pitch for 1-N-1 with via-in-pad, 0.4 mm for 2-N-2 with stacked microvias, 0.3 mm and below for any-layer."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/hdi-microvias-altium-atlas.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'when the chip's balls are closer together than a drilled hole and its pad, you need tiny laser-drilled holes that only go one layer down'"
  - id: c2
    slot: mechanism
    text: "Describes the black box: a microvia is, per IPC-2226 as Altium quotes it, 'a via with a diameter of .15mm or slightly less than 6 mils', laser-drilled through one thin build-up dielectric to the layer below, with an aspect ratio (depth to diameter) held at or below about 1:1 so the plating reaches the bottom; build-ups are added one press cycle at a time ('1-N-1' is one build-up layer per side over an N-layer core, '2-N-2' two), and deeper connections are made by staggering microvias with a short trace between them or stacking them, which needs each lower via copper-filled and planarised before the next is drilled."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/hdi-microvias-altium-atlas.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "States the costs and the reliability limit: Atlas puts 1-N-1 at +30-40% board cost, staggered microvias at +50-70%, stacked at +70-100%, and any-layer at 2-3 times a standard multilayer with 2-4 weeks longer lead time, so HDI pays when it saves two or more layers or is simply forced by pitch; stacked microvias are the highest-risk structure, cracking in thermal cycling from incomplete fill, CTE mismatch or stacking across a core-to-build-up boundary, so guides limit stacks to about three levels, require at least 95% fill and forbid stacking across the material boundary; and via-in-pad, which HDI usually needs, must be filled and planarised (IPC-4761 Type VII) or the solder wicks away from the joint."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/hdi-microvias-altium-atlas.md
    source_confidence: thin
  - id: c4
    slot: connection
    text: "Connects it: it is a choice inside [[The stack-up: layer count, layer order and which plane each signal sees]] that adds press cycles; the via physics it modifies (no stub, tiny barrel, short length) is [[Via design: the barrel, the anti-pad, the stub and back-drilling]]; its fabrication limits belong to [[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]]; the fine-pitch modules of [[The system-on-module and its carrier board]] are built this way so that the carrier board need not be; and microvia-in-pad is the shortest possible decoupling connection in [[Decoupling placement and mounting: via-first, short loops and when location matters]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/hdi-microvias-altium-atlas.md
    source_confidence: thin
  - id: m1
    text: "'a microvia is just a small through-hole via; it goes through the whole board like any other'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/hdi-microvias-altium-atlas.md
    source_confidence: thin
  - id: m2
    text: "'stacking microvias is always better than staggering them because the connection is shorter'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/hdi-microvias-altium-atlas.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A team moves an accelerator from a 0.8 mm pitch package to a 0.4 mm pitch package on the same six-layer board and finds the fab quote has tripled and the lead time doubled. Explain what in the board construction changed, step by step, and why the same six layers now cost so much more."
  - lens: what_if
    text: "If a design needed a connection from the top layer to layer 4 of a 2-N-2 build and the designer chose to stack three microvias rather than stagger them, what does the fab have to do differently and what failure does that invite?"
  - lens: why_not
    text: "Why not simply drill smaller through-holes under a fine-pitch BGA, since a 0.1 mm mechanical drill exists?"
---

# HDI and microvias as a black box: when pitch forces sequential lamination

**In one breath.** When the BGA pitch gets too fine, normal drilled vias no longer fit between the balls, so you build the board up in thin layers and connect them with tiny laser-drilled microvias.

**Why it exists.** A mechanically drilled via is a hole through the whole board, about 0.15 to 0.2 mm with a pad around it. It connects the layers you want, but it also blocks routing on every layer it passes through. Under a fine-pitch BGA, the escape vias eat every routing channel, and the pads will not fit between the balls at all. Around 0.65 mm pitch you start to need help; at 0.4 mm and below you need a lot of it.

**How it works.** A microvia is a laser-drilled hole of about 0.15 mm or less. It goes through one thin build-up dielectric to the layer just below, no further. It is kept about as deep as it is wide, so plating can reach the bottom. The fab presses the core first, then adds build-up layers one press cycle at a time. One per side over a core is "1-N-1", two is "2-N-2", and the extreme is any-layer. To go deeper you either stagger microvias, with a short trace between each, or stack them. Stacking means filling each lower via with copper and flattening it before drilling the next. Via-in-pad usually comes along, and it must be filled and flat or solder wicks away from the joint.

**Where it breaks.** Cost climbs fast: roughly a third more for 1-N-1, up to two or three times a normal board for any-layer, with weeks of extra lead time. So HDI pays when it saves two or more layers or when pitch forces it. Stacked microvias are the weak spot. They crack in thermal cycling when under-filled, when materials expand differently, or when stacked across the core boundary. Guides cap stacks at about three levels. Shorter is not automatically better.

**Nearest thing you already know.** A through via is a lift shaft that wastes floor space on every storey it passes, so the architect adds short stairs between neighbouring floors instead. It breaks because stairs are cheap to add anywhere, while every extra microvia level costs a press cycle, a copper fill and some reliability.

## Notes

Thin: IPC-2226 itself is paid, so the definitions and limits come from an EDA-vendor white paper and a fabricator's guide, which agree on the microvia definition and the 1:1 aspect ratio but give slightly different cost premiums and pad sizes. The user may want to open this box later with IPC-2226 and IPC-6012 microvia reliability data. Via-in-pad fill is IPC-4761 Type VII. It is a choice inside [[The stack-up: layer count, layer order and which plane each signal sees]] and changes the via physics of [[Via design: the barrel, the anti-pad, the stub and back-drilling]]; see also [[The system-on-module and its carrier board]] and [[Decoupling placement and mounting: via-first, short loops and when location matters]].

## Sources

- [Altium HDI white paper; Atlas PCB HDI design guide](sources/pcb-layout/hdi-microvias-altium-atlas.md)
- [Altium: IPC-6012 Class 3 via-in-pad requirements](sources/pcb-layout/altium-fab-classes-current-and-stackup.md)
