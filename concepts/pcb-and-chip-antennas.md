---
slug: pcb-and-chip-antennas
name: "PCB and chip antennas and their ground-plane dependence"
subjects: [rf-engineering]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: ["[[The antenna as a transducer: radiation resistance, gain and polarisation]]"]
part_of: []
requires: ["[[The half-wave dipole and the quarter-wave monopole]]", "[[The bandwidth-versus-efficiency trade-off]]"]
causes: []
neighbour: ["[[Matching networks: L and pi sections and why they are narrow-band]]", "[[The vector network analyser]]", "[[Conducted versus radiated testing and the anechoic chamber]]"]
same_principle: []
analogy:
  - target: "[[A guitar string whose body is the soundboard: the same string sounds different on every guitar]]"
    breaks_where: "a soundboard only colours the tone; the ground plane is half the radiator, so changing it can silence the antenna, not merely alter it"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why these antennas exist and what they give up: a product has no room for a 31 mm quarter wave at 2.4 GHz, let alone 82 mm at 915 MHz, so the element is meandered or folded into copper on the board (an inverted-F or meander line) or shrunk into a ceramic chip whose dielectric slows the wave; both are electrically small monopoles, so by the Chu limit they are narrower or less efficient than the full-size element, and both depend on the board's ground plane to be the other half of the radiator."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the antenna is squeezed into a copper squiggle or a small ceramic block, and the circuit board's ground is secretly the rest of the antenna'"
  - id: c2
    slot: mechanism
    text: "Describes how the ground plane and surroundings act: the return current of the element flows in the ground copper, so the size and shape of that copper set the resonant frequency, the impedance, the pattern and the efficiency; TI's dongle antenna has about 250 MHz of bandwidth stand-alone and about 100 MHz when plugged into a laptop, and plastic encapsulation shifts the resonance downward because the dielectric loads the element, which is compensated by shortening it; a chip antenna's datasheet figures are measured on the vendor's own test board with a documented ground size and change on any other board."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/ti-swra117d-2p4ghz-pcb-antenna.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States the design consequences: copy the reference layout exactly including the ground outline and keep-out, reserve a pi-network footprint at the feed because the final match is only known in the final housing, and tune in situ, since optimising on a bare board can reduce performance in the product; the VSWR of 2 (return loss about 9.5 dB, 90 percent of power delivered) that defines the band must hold across the ISM band with the enclosure, the battery and the user's hand present, and a broad dip on a tiny antenna may signal loss rather than quality."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it is a derivative of [[The half-wave dipole and the quarter-wave monopole]] with the board as ground; its narrowness and loss are [[The bandwidth-versus-efficiency trade-off]]; the in-situ match is done with [[Matching networks: L and pi sections and why they are narrow-band]] read on [[The vector network analyser]], and the real figure of merit, total radiated power and efficiency rather than peak gain, comes from [[Conducted versus radiated testing and the anechoic chamber]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
  - id: m1
    text: "'a chip antenna is matched to 50 ohm by the manufacturer, so it needs no matching components on my board'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/ti-swra161b-antenna-selection-guide.md
    source_confidence: solid
  - id: m2
    text: "'the antenna can be tuned on the bare board; the plastic housing does not affect it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/ti-swra117d-2p4ghz-pcb-antenna.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A 2.4 GHz module passes every test on the evaluation kit, but in the product, a battery-powered puck with a 25 mm board inside a plastic shell, the resonance sits at 2.35 GHz and range is halved. Give the two most likely causes and the measurement that tells them apart."
  - lens: what_if
    text: "If the ground copper under a PCB antenna were extended by a further 40 mm along the feed axis, what would you expect to change in the resonant frequency, the bandwidth and the pattern, and why does the direction of extension matter?"
  - lens: why_not
    text: "Why do designers reserve a three-component matching footprint at the antenna feed even when the reference design shows a single zero-ohm link there?"
---

# PCB and chip antennas and their ground-plane dependence

**In one breath.** Most products use an antenna printed in board copper or a small ceramic chip, and either way the board's ground plane is half the antenna. Change the board, the housing or what sits next to it, and you have a different antenna.

**Why it exists.** A straight quarter-wave element is 31 mm at 2.4 GHz and 82 mm at 915 MHz. Most products have no room for that. So the element gets meandered or folded into copper, as an inverted-F or meander line, or compressed into a ceramic chip. Both are electrically small monopoles, built on [[The half-wave dipole and the quarter-wave monopole]], and they inherit the monopole's need for a ground to work against.

**How it works.** The element's return current flows in the ground copper. So the size and shape of that copper set the resonant frequency, impedance, pattern and efficiency. TI's 2.4 GHz inverted-F dongle shows it plainly: about 250 MHz of bandwidth on its own, about 100 MHz once plugged into a laptop. Plastic encapsulation pulls the resonance lower, and you compensate by shortening the element. Even where you route the measurement coax moves the resonance by 5 to 10 MHz.

**Where it breaks.** Chip-antenna datasheets are measured on the vendor's test board. On a board with a different ground size and shape, performance and matching change. Even when the vendor says the antenna is matched to 50 ohm, you often need extra matching components. So copy the reference layout exactly, ground outline and keep-out included. Keep a pi footprint at the feed for [[Matching networks: L and pi sections and why they are narrow-band]], and tune it on [[The vector network analyser]] with the antenna in its final environment. Tuning on a bare board can make the product worse. Small size means narrow band, per [[The bandwidth-versus-efficiency trade-off]], so a broad dip on a tiny antenna may be loss, not quality. The figure that counts is radiated power and efficiency from [[Conducted versus radiated testing and the anechoic chamber]].

**Nearest thing you already know.** A guitar string whose body is the soundboard: the same string sounds different on every guitar. It stops at how much: a soundboard only colours the tone, but the ground plane is half the radiator, so changing it can silence the antenna, not merely alter it.

## Notes

The 31 mm and 82 mm lengths are from TI AN058 table 1. Both are kinds of [[The antenna as a transducer: radiation resistance, gain and polarisation]].

## Sources

- [TI AN058: Antenna selection guide](sources/rf-engineering/ti-swra161b-antenna-selection-guide.md)
- [TI AN043: Small size 2.4 GHz PCB antenna](sources/rf-engineering/ti-swra117d-2p4ghz-pcb-antenna.md)
- [Wikipedia bundle: antenna fundamentals (Chu-Harrington limit)](sources/rf-engineering/wikipedia-antenna-fundamentals.md)
