---
slug: skew-and-length-matching
name: "Skew and length matching: why the rules are what they are"
subjects: [high-speed-digital-design]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Source-synchronous clocking: send the clock with the data]]", "[[When a trace becomes a transmission line: electrical length and the critical length rule]]"]
causes: []
neighbour: ["[[Differential pairs on a board: coupling, differential impedance and intra-pair skew]]", "[[DDR board design: fly-by, length matching and on-die termination]]", "[[PCIe: lanes, links and the three-layer stack]]", "[[DDR signalling: strobe, double data rate and training]]"]
same_principle: []
analogy:
  - target: "[[Runners in lanes on a curved track start staggered so that equal distances end at the same line]]"
    breaks_where: "the stagger assumes every runner is equally fast; traces on different layers run at different speeds, so equal length is not equal time, which is the error the stripline-equivalent-length rule corrects"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: in any interface where several signals must be sampled against one clock or strobe, a difference in arrival time between them (skew) eats directly into the setup and hold margin of the slowest and fastest line (TI: skew within the DQ and DQS net classes directly reduces setup and hold margin), and since routed track has a delay proportional to its length, the layout tool is asked to hold the lengths of a group within a tolerance; the tolerance is set by the bit time and the receiver's remaining margin, which is why DDR4 tables are in picoseconds (3 ps address-to-clock per segment, 2 ps data-to-strobe) while a USB 2.0 pair tolerates 45 to 100 mils."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'all the wires in a group must take the same time to cross the board, or some bits arrive too late or too early for the shared tick'"
  - id: c2
    slot: mechanism
    text: "Explains how the rules are derived and why they are in time, not length: the budget starts from the bit time, subtracts the chips' guaranteed timing (clock-to-out window, setup and hold), jitter and the training resolution, and what remains is split between trace mismatch, via and package differences and velocity differences, then converted to length through the delay per unit length (TI's DDR4 guide uses 1 ps equals 5 mils, about 200 ps/in, for stripline); because microstrip and stripline travel at different speeds, lengths on different layers are first converted to a stripline-equivalent length, and vias add delay that a length rule does not see, so equal via counts and matched layer usage are part of the rule."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the trade-off and where matching stops being the answer: serpentines add length to the short lines, which costs board area, adds crosstalk between the serpentine's own segments and shifts the trace's impedance, so TI tells designers to add them close to the mismatched ends and to match the pairs of an interface but not the transmit group to the receive group; below a few tens of picoseconds the laminate's glass-weave variation and fabrication tolerance exceed what matching can hold, so the receiver must train a delay per lane (DDR write levelling and read training), and a serial link avoids the problem entirely by de-skewing lanes in a buffer at the receiver (PCIe allows 20, 8 and 6 ns of lane-to-lane skew at 2.5, 5 and 8 GT/s), which is why PCIe lanes need no length matching to each other."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it to the graph: it bounds the one term left by [[Source-synchronous clocking: send the clock with the data]] and converts time to length through [[When a trace becomes a transmission line: electrical length and the critical length rule]]; [[Differential pairs on a board: coupling, differential impedance and intra-pair skew]] is the same budget inside one signal; [[DDR board design: fly-by, length matching and on-die termination]] is the worked example, [[DDR signalling: strobe, double data rate and training]] absorbs the residue by training, and [[PCIe: lanes, links and the three-layer stack]] shows the alternative of de-skewing in the receiver."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: m1
    text: "two traces of equal length always have equal delay"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md
    source_confidence: solid
  - id: m2
    text: "the lanes of a PCIe link must be length-matched to each other as tightly as the two halves of a pair"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A DDR4 layout meets every length rule in the tool, yet byte lane 3 trains with a noticeably smaller window than the others. Lane 3 is the only one whose strobe pair changes layer twice while its data lines stay on one layer. Reason through what the tool's rule missed and how big the hidden error could be."
  - lens: what_if
    text: "If a design tightened its serpentine matching from 50 mils to 5 mils on a bus whose bit time is 10 ns, what would be gained, what would be lost, and how would you decide whether it was worth it?"
  - lens: why_not
    text: "Why does PCIe let its lanes differ in length by several nanoseconds of delay when DDR holds its byte lanes to a few picoseconds?"
---

# Skew and length matching: why the rules are what they are

**In one breath.** Length matching is a timing rule written in mils. The real budget is picoseconds of skew, and the layout tool just converts it to length.

**Why it exists.** When several signals are sampled against one clock or strobe, any difference in arrival time comes straight out of setup and hold margin. The early line eats hold, the late line eats setup. Routed track has delay proportional to its length, so you ask the layout tool to keep a group's lengths within a tolerance. How tight depends on the bit time and what margin the receiver has left: picoseconds for DDR4 (3 ps address-to-clock per segment, 2 ps data-to-strobe in TI's tables), but 45 to 100 mils for a USB 2.0 pair.

**How it works.** You derive the rule in time. Start from the bit time. Subtract the chips' guaranteed timing, the jitter and the training resolution. What is left gets split between trace mismatch, via and package differences, and velocity differences. Then convert to length through the delay per unit length; TI's DDR4 guide uses 1 ps per 5 mils. Microstrip is faster than stripline, so lengths on different layers first become a stripline-equivalent length. Vias add delay a length rule cannot see, so equal via counts and matched layer use are part of the rule.

**Where it breaks.** Serpentines add length to the short lines, but they cost board area, couple between their own segments and shift the impedance. So TI puts them near the mismatched end, and matches the pairs of an interface without matching the transmit group to the receive group. Below a few tens of picoseconds, glass weave and fabrication tolerance exceed what matching can hold. Then the receiver trains a delay per lane, as DDR does. A serial link skips the problem: it de-skews lanes in a buffer at the receiver. PCIe allows 20, 8 and 6 ns between lanes at 2.5, 5 and 8 GT/s, so its lanes need no matching to each other.

**Nearest thing you already know.** Runners on a curved track start staggered so equal distances end at the same line. The stagger assumes everyone runs at the same speed; traces on different layers do not, so equal length is not equal time, which is what the stripline-equivalent length corrects.

## Notes

Trade-off: matching accuracy against area, crosstalk and impedance, with training and receiver de-skew as the alternatives. The 1 ps per 5 mils figure is TI's normalisation for stripline on their stack-up, not a universal constant.

## Sources

- [TI SPRACU1A (skew tables, stripline-equivalent length)](sources/high-speed-digital-design/ti-spracu1-ddr4-layout.md)
- [TI SPRAAR7J (intra-pair matching at the mismatched end)](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
- [Wikipedia PCIe (lane-to-lane skew tolerance)](sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md)
