---
slug: sram-static-noise-margin
name: "Static noise margin: the SRAM cell's stability limit"
subjects: [memory-technologies]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[SRAM: the six-transistor cell]]"]
causes: []
neighbour: ["[[Soft errors and ECC]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why a single figure of merit is needed: the cell must be as small as possible yet never flip on its own, and the two demands pull in opposite directions, so designers need a number that says how much noise voltage at the storage nodes the latch can absorb before it changes state, as a function of transistor sizing and supply voltage, and that number is what bounds how small the cell and how low the supply can go."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/ucsb-ece122a-lecture16-sram.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'it is how hard you can push on the stored bit before it tips over'"
  - id: c2
    slot: mechanism
    text: "Explains the butterfly construction: plot the voltage transfer curve of one inverter against the mirrored curve of the other, the two cross at the two stable states and the metastable point, and a noise source in series with each node shifts the curves towards each other, so the static noise margin is the side of the largest square that fits between the curves, because that is the largest equal noise on both nodes that still leaves two intersections instead of one."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/ucsb-ece122a-lecture16-sram.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "Explains why the read margin is the one that bites: in hold the nodes are isolated, but during a read the precharged bit line pulls the node storing 0 up through the access transistor to a voltage set by the ratio of pull-down to access device, so the margin shrinks to the gap between that lifted voltage and the other inverter's trip point, and a larger cell ratio (wider pull-down) buys margin at the cost of area, which is the central trade-off of the cell."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/ucsb-ece122a-lecture16-sram.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Explains the voltage and variation limits: even ideal inverters cannot give a margin above half the supply, so lowering VDD to save power shrinks the margin proportionally, and at very low VDD the pull-up never fully turns off; combined with random threshold variation across millions of cells, the weakest cell in the array sets the minimum operating voltage, which is why cache arrays often run on a separate, higher rail than the logic around them."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/ucsb-ece122a-lecture16-sram.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects to the graph: the margin is the quantitative form of the sizing rules in [[SRAM: the six-transistor cell]], and it plays the role for the latch that the critical charge plays for a capacitor cell in [[Soft errors and ECC]]: both say how large a disturbance flips a stored bit, and both fall as cells shrink and supplies drop, which is why SRAM soft-error rates have risen while DRAM rates have fallen."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/tezzaron-soft-errors.md
    source_confidence: solid
  - id: m1
    text: "making every transistor in the cell bigger always improves stability"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/ucsb-ece122a-lecture16-sram.md
    source_confidence: thin
  - id: m2
    text: "the hold margin is the margin that matters, because the cell spends almost all its time holding"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/ucsb-ece122a-lecture16-sram.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A cache array passes at the nominal supply but a handful of addresses fail when the chip is run at its low-power voltage, and the failures happen only when those lines are read, never while they are idle. Explain the mechanism and what is special about the failing cells."
  - lens: what_if
    text: "If the bit lines were precharged to half the supply instead of to the full supply before a read, how would the lifted voltage on the 0 node and the resulting margin change, and what would be the cost elsewhere?"
  - lens: why_not
    text: "Why is the margin defined by the largest square between two mirrored transfer curves, rather than simply by the distance between the two stable operating points?"
---

# Static noise margin: the SRAM cell's stability limit

**In one breath.** Static noise margin is how much noise an SRAM cell can take on its storage nodes before it flips. It is the number that tells you how small you can make the cell and how low you can drop the supply.

**Why it exists.** You want the cell as small as possible, and you want it never to flip by itself. Those pull in opposite directions. So designers need one number: how much noise voltage the latch absorbs before it changes state, given its transistor sizes and supply. That number is what bounds the cell size and the minimum voltage.

**How it works.** Plot one inverter's transfer curve against the other's, mirrored. You get a butterfly: the curves cross at the two stable states and at the unstable point between them. Noise on each node slides the curves toward each other. The margin is the side of the biggest square that fits inside a lobe of the butterfly, because that is the largest equal noise on both nodes that still leaves two stable states. In hold the nodes are isolated and the margin is comfortable. During a read the precharged bit line lifts the 0 node through the access transistor, toward the other inverter's trip point. That read margin is the smaller one, and the one that bites.

**Where it breaks.** A wider pull-down relative to the access transistor buys read margin but costs area; making every transistor bigger does not help on its own. Lowering the supply to save power shrinks the margin, and even perfect inverters cannot beat half the supply. At very low voltage the pull-up never fully turns off. Add random threshold variation across millions of cells and the weakest cell sets the minimum voltage for the whole array. That is why cache arrays often sit on a separate, higher rail than the logic around them.

**Nearest thing you already know.** It does for the latch what critical charge does for a capacitor cell in [[Soft errors and ECC]]: both say how big a disturbance flips a stored bit, and both fall as cells shrink and supplies drop. Picture a ball in one of two valleys; the margin is how hard you can shove it before it rolls over. The picture breaks during a read, when the hill itself gets lower. It is the number behind the sizing rules of [[SRAM: the six-transistor cell]].

## Notes

Thin sources: the construction and dependencies come from one set of university lecture slides (UCSB ECE 122A, following Rabaey); the original Seevinck, List and Lohstroh paper is paywalled and the Calhoun and Chandrakasan slides have moved. The cross-check with soft errors uses the Tezzaron white paper. Falling margins are why SRAM soft-error rates have risen while DRAM rates have fallen.

## Sources

- [UCSB ECE 122A Lecture 16](sources/memory-technologies/ucsb-ece122a-lecture16-sram.md)
- [Tezzaron: Soft Errors in Electronic Memory](sources/memory-technologies/tezzaron-soft-errors.md)
- Seevinck, List and Lohstroh, IEEE JSSC 1987 (paywalled, not cached); Calhoun and Chandrakasan, ESSCIRC 2005 slides (moved, not cached).
