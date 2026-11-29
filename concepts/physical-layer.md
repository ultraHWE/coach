---
slug: physical-layer
name: "Physical layer"
subjects: [osi-model]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[OSI reference model]]"]
requires: ["[[Layering and abstraction]]"]
causes: []
neighbour: ["[[Data link layer]]"]
same_principle: []
analogy: []
criteria_version: 2
criteria:
  - id: c1
    slot: problem
    text: "Explains why there is a layer below framing: bits must become signals on a medium and back, and the rules for that (voltages, timing, connectors, encoding, how a connection is activated and released) are entirely medium-specific, so the model isolates them in one layer whose only promise upward is a bit stream, letting everything above be medium-independent."
    axes: {accuracy: 1}
    must_not: false
    source: sources/osi-model/wikipedia-osi-model.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the rules for turning bits into signals on a wire, fibre or radio, and back'"
  - id: c2
    slot: mechanism
    text: "Explains what it provides and how: the mechanical, electrical, functional and procedural means to activate, maintain and de-activate physical connections for bit transmission between data-link entities, where a physical connection may pass through intermediate systems that relay bits within this layer."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the limit of its promise and the consequence: the service is a raw, usually unreliable bit stream in which bits may be altered, lost or created, and it has no notion of where a unit begins, so the layer above must frame and check; that unreliability is the reason the data link layer exists."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/osi-model/cnp3-reference-models.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains why it resists the model's own categories: its services and functions are determined by the medium and are too diverse to classify as connection-mode or connectionless, and it is the only layer whose entities communicate directly over the medium rather than through a layer below."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: it is the bottom of [[Layering and abstraction]], the one layer with nothing beneath it, and it serves the [[Data link layer]]; in a real machine it is the network interface card's transceiver and the attached medium, and the Internet model barely specifies it, which is why authors disagree whether the link layer includes it."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/osi-model/microsoft-learn-windows-osi.md
    source_confidence: solid
  - id: m1
    text: "the physical layer marks where frames start and detects transmission errors"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m2
    text: "the physical layer is just the cable, with no procedures or signalling rules"
    axes: {accuracy: 1}
    must_not: true
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A link shows intermittent bit errors under load while every software stack involved is correct. Explain why the model does not expect this layer to notice or fix those errors itself."
  - lens: what_if
    text: "If the rules for signalling bits were not isolated in their own layer, what would have to change elsewhere in the stack each time a new medium appeared?"
  - lens: why_not
    text: "Why does the model stop this layer at carrying bits, rather than letting it also mark where a unit starts and ends, which the hardware could easily do?"
---

# Physical layer

**In one breath.** Layer 1 is the rules for turning bits into signals on a wire, a fibre or a radio channel, and back again. It promises a stream of bits and nothing more.

**Why it exists.** Bits have to become voltages, light pulses or radio waves, and then bits again at the other end. The rules for that are entirely tied to the medium: voltage levels, timing, connectors, line encoding, how a connection is switched on and off. Put all of that in one layer, and everything above it can ignore what the medium is. You change copper for fibre, and the [[Data link layer]] does not care.

**How it works.** The layer supplies the mechanical, electrical, functional and procedural means to bring a physical connection up, keep it up and take it down, and to carry bits over it between data-link entities. "Procedural" matters: this is not just the cable, it includes the signalling rules. What it hands upward is a transparent bit stream in order, plus notice of faults and quality figures such as error rate and data rate. A physical connection may pass through intermediate boxes that relay bits within this layer. In a real machine, it is the network card's transceiver and the medium attached to it.

**Where it breaks.** The bit stream is usually unreliable. Bits get flipped by interference, lost, or invented. The layer has no idea where a frame starts, and it does not check errors; that is exactly why the data link layer exists above it. It also refuses the model's own categories. Its services depend so much on the medium that the standard does not even try to call them connection-mode or connectionless. And it is the one layer whose entities really talk to each other over the medium, because there is nothing beneath it; it is the floor of [[Layering and abstraction]]. The Internet model barely specifies it, which is why authors disagree on whether the Internet link layer includes it.

**Nearest thing you already know.** It is like the electrical spec of a USB port: shape, pins, voltages, timing, with no idea what the bytes mean. The analogy breaks because USB's spec goes on up into framing and devices, while this layer stops dead at bits and hands everything else upward.

## Sources

- [ITU-T X.200 / ISO/IEC 7498-1:1994](sources/osi-model/itu-t-x200.md)
- [CNP3 open textbook: The reference models](sources/osi-model/cnp3-reference-models.md)
- [Wikipedia: OSI model](sources/osi-model/wikipedia-osi-model.md)
- [Microsoft Learn: Windows network architecture and the OSI model](sources/osi-model/microsoft-learn-windows-osi.md)
