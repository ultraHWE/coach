---
slug: layering-principles
name: "Principles for choosing the seven layers"
subjects: [osi-model]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Layering and abstraction]]"]
causes: []
neighbour: []
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why there had to be stated principles: nothing proves that any particular layering is the best possible (X.200 says so itself), so the designers needed reasoned rules for how many layers to have and where to cut, trading describability against separation of concerns."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: thin
  - id: c2
    slot: mechanism
    text: "Explains the two-sided rule: do not create so many layers that describing and integrating them gets harder than necessary, but do separate functions that are manifestly different in process or technology and collect similar functions together, because a boundary between unlike functions is cheap and one between like functions is expensive."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains where a boundary goes: where the service description is small and interactions across it are few, where past experience has shown success, where a different level of abstraction begins (morphology, syntax, semantics), and where a standard interface might later be useful, because each of these makes the boundary cheap to specify and stable over time."
    axes: {mechanism: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Explains the change-isolation goal and what it cost: a layer of easily localised functions can be rebuilt on new technology without changing what its neighbours expect, but RFC 871 argued the ISO approach forced modularity by multiplying narrow layers rather than trusting designers, and RFC 3439 counts the extra layers as added complexity."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/rfc871.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it to the graph: these rules are [[Layering and abstraction]] applied to the specific seven cuts, the level-of-abstraction rule is why the [[Presentation layer]] and [[Application layer]] are separate, and the sublayering rules are what IEEE 802 used for the [[MAC and LLC sublayers]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: thin
  - id: m1
    text: "the seven layers were proven to be the optimal division"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A standards group proposes splitting one existing layer into two because its specification has grown long. Say which of the stated rules the proposal must satisfy before the split pays off, and what would show that it does not."
  - lens: what_if
    text: "If a new medium changed how bits are signalled, how far up the stack should the change be felt according to the stated rules, and which rule says so?"
  - lens: why_not
    text: "Why did the designers separate data representation from the application protocols, rather than let each application protocol carry its own encoding as the Internet suite does? Argue from the stated boundary rules."
---

# Principles for choosing the seven layers

**In one breath.** Seven is not a magic number. The designers wrote down rules of thumb for how many layers to have and where to put the cuts, and admitted they could not prove the result was the best one.

**Why it exists.** Nothing proves that any particular layering is optimal, and the standard says so itself. Too few layers and unrelated jobs get tangled together. Too many and the thing becomes hard to describe and to integrate. The designers needed reasoned rules for that trade-off, so that later standards work could follow the same logic.

**How it works.** The rules come in pairs that pull against each other. Do not create so many layers that describing and joining them gets harder than it needs to be. But do separate functions that are clearly different in process or technology, and collect similar functions together. Then, for where a boundary goes: put it where the service description is small and few interactions cross it; where past experience shows it works; where a different level of abstraction starts, as with syntax versus meaning; and where a standard interface might be useful later. Each of these makes a boundary cheap to specify and stable over time. Together they are [[Layering and abstraction]] applied to seven specific cuts. The goal behind all of them is change isolation: a layer of tightly grouped functions can be rebuilt on new technology without changing what its neighbours expect. The level-of-abstraction rule is why the [[Presentation layer]] and the [[Application layer]] are separate. The matching rules for sublayers are what the 802 committee used for the [[MAC and LLC sublayers]].

**Where it breaks.** Critics from the ARPANET side argued that the OSI designers forced modularity by multiplying narrow layers instead of trusting protocol designers. Internet architects later counted every extra layer as added complexity. The Internet's own model gets by with four. The common mistake is to treat the seven as proven; they are a judgement call.

**Nearest thing you already know.** It is how you decide where to split a monolith into services: cut where the interface is small and the parts change independently. The analogy stops at enforcement: a service boundary in your code can be moved next sprint, while a layer boundary is built on by every vendor at once, so a bad cut is far harder to undo.

## Notes

Source confidence is thin: only X.200 states these principles; secondary sources summarise them without adding evidence. RFC 871 and RFC 3439 argue the trade-off was struck badly, which is covered under [[OSI as a reference, not an implementation]].

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
