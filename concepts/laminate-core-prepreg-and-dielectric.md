---
slug: laminate-core-prepreg-and-dielectric
name: "Core, prepreg and the dielectric constant: what the laminate sets and why symmetry matters"
subjects: [pcb-layout]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Characteristic impedance: what the trace geometry and the dielectric set]]"]
causes: []
neighbour: ["[[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]]", "[[The stack-up: layer count, layer order and which plane each signal sees]]", "[[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]]"]
same_principle: []
analogy:
  - target: "[[Plywood: rigid cured sheets glued together with layers of wet glue that squeeze to an unknown thickness when pressed]]"
    breaks_where: "plywood's glue thickness only changes the board's thickness; a prepreg's pressed thickness and resin content change the dielectric constant the signal sees, so the trace impedance, not just the dimensions, depends on how the press cycle went"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what the two materials are and why the distinction exists: a core is a cured glass-resin sheet with copper already bonded on both faces, so its thickness and dielectric constant are fixed before lamination; a prepreg is the same glass cloth with partially cured resin that flows and sets in the press to glue cores together, so its final thickness and resin content, and therefore its dielectric constant, are only known after pressing; Altium's note says the prepreg maker 'specifies a Dk range for the raw material, not the Dk after pressing, which is what the signal actually sees', and that some low-loss prepregs vary 'beyond 50%'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/altium-fab-classes-current-and-stackup.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'cores are the finished boards, prepreg is the glue that becomes board; you only know the glue's thickness after it has been squeezed'"
  - id: c2
    slot: mechanism
    text: "Explains what sets the dielectric constant and why it is not one number: the composite is glass (Dk about 6) and resin (Dk about 3), so the effective Dk rises with glass content and falls with resin content; different glass styles (106, 1080, 2116, 7628) have different thread density and resin fill, and Altium reports about 10% Dk difference between 106 and 106/1080 cores, enough to require new trace widths; the weave is also non-uniform at the scale of a trace, which is the fibre-weave skew problem of differential pairs; and Dk falls with frequency, so the value must be quoted at the frequency that matters."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/pcb-layout/altium-fab-classes-current-and-stackup.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains symmetry and warpage as a consequence of the materials: the laminate is pressed hot and cools with copper and resin contracting differently, so if the two halves of the stack about the centre differ in dielectric thickness, copper weight or copper pattern density the board bows and twists; PCD&F lists what must mirror (dielectric thickness and build-up, pattern density layer to layer, foil thickness, layer count), recommends identical prepreg plies at mirrored positions and copper thieving to balance a sparse signal layer against a plane, and warns that 2 oz and heavier copper limits minimum geometries; the trade is that impedance targets sometimes want an asymmetric centre core, which the fabricator must then balance elsewhere."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/pcb-layout/pcdandf-balancing-stackups.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it gives the Dk and the heights that [[Characteristic impedance: what the trace geometry and the dielectric set]] turns into an impedance, which is why controlled-impedance traces are routed over core where possible; the loss tangent of the same resin is the subject of [[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]]; the choice of which layers get which material is [[The stack-up: layer count, layer order and which plane each signal sees]]; and the pressed thickness being the fab's decision is why [[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]] insists the stack-up be agreed before routing."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/altium-fab-classes-current-and-stackup.md
    source_confidence: solid
  - id: m1
    text: "'FR-4 has a dielectric constant of 4.5, so any FR-4 board of the same thickness gives the same trace impedance'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/altium-fab-classes-current-and-stackup.md
    source_confidence: solid
  - id: m2
    text: "'warpage is a mechanical problem the fab fixes by pressing harder; the designer's layer order has nothing to do with it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/pcb-layout/pcdandf-balancing-stackups.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A second production lot of a board, built by a different fab from the same Gerbers and the same nominal stack-up table, measures 46 ohm on traces that were 50 ohm in the first lot. The copper weights and the overall thickness are within tolerance. Reason through what most likely changed and why the Gerbers could not have prevented it."
  - lens: what_if
    text: "If a six-layer board had a full ground plane on layer 2 and only a few traces on layer 5, with everything else mirrored, what happens to the board after reflow and what would the fab add to prevent it?"
  - lens: why_not
    text: "Why not route every controlled-impedance trace against a prepreg layer, since the prepreg layers are the ones the designer can ask to be thinned to any value?"
---

# Core, prepreg and the dielectric constant: what the laminate sets and why symmetry matters

**In one breath.** A board is rigid cores glued together with prepreg. The cores are known quantities; the prepreg only settles its thickness and dielectric constant in the press, and that is why your impedance depends on the fab.

**Why it exists.** "FR-4 is 4.5" is the number people carry around, and it is wrong often enough to matter. Two FR-4 boards of the same thickness can give different trace impedances. And a board can come out of the press bowed for reasons that trace back to your layer order, not to the fab pressing too gently.

**How it works.** A core is a cured sheet of glass cloth and resin with copper already bonded to both faces. Its thickness and dielectric constant are fixed before pressing. A prepreg is the same glass cloth with resin only partly cured. In the press the resin flows and sets, gluing the cores together. Only then do you know its final thickness and resin content. The maker gives a range for the raw material, not for what the signal sees after pressing. The dielectric constant itself is a mix of glass, around 6, and resin, around 3. So it shifts with the weave style and how much resin there is. It differs by about 10% between common cores, and falls as frequency rises. That is why controlled-impedance traces go over core where possible, the impedance math in [[Characteristic impedance: what the trace geometry and the dielectric set]] needs these heights, and the stack-up has to come from the fab.

**Where it breaks.** Some low-loss prepregs vary by more than 50% in pressed dielectric constant, so a datasheet number is a starting guess. Warpage is the other trap. The board is pressed hot and then cools, and copper and resin shrink by different amounts. If the two halves about the centre do not mirror each other in dielectric thickness, copper weight and copper density, the board bows and twists. The fix is in your design: identical prepreg plies at mirrored positions, and copper thieving on sparse layers.

**Nearest thing you already know.** It is plywood: rigid sheets glued with wet glue that squeezes to an unknown thickness. The analogy stops at the glue: in plywood it only changes thickness, but in a board the pressed prepreg also changes the dielectric constant, so the impedance depends on how the press cycle went.

## Notes

The Dk values for glass and resin are general engineering knowledge, stated here for the mechanism; the sources give the consequences (10% between cores, beyond 50% for some prepregs) rather than the constituent values. Related: [[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]], [[The stack-up: layer count, layer order and which plane each signal sees]], [[Design for manufacturing: fab tolerances, IPC classes and what the fab drawing must say]].

## Sources

- [Altium: prepreg vs core for controlled impedance; specifying impedance](sources/pcb-layout/altium-fab-classes-current-and-stackup.md)
- [PCD&F: Balancing stackups and circuitry](sources/pcb-layout/pcdandf-balancing-stackups.md)
