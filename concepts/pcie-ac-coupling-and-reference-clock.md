---
slug: pcie-ac-coupling-and-reference-clock
name: "PCIe electrical details: AC-coupling capacitors and the 100 MHz reference clock"
subjects: [high-speed-digital-design]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[PCIe: lanes, links and the three-layer stack]]", "[[SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery]]"]
causes: []
neighbour: ["[[Ethernet magnetics and galvanic isolation]]", "[[Jitter: random, deterministic and total jitter at a BER]]", "[[The spectrum analyser: occupied bandwidth, spurs and ACLR]]", "[[PCIe link training, equalisation and the generations]]"]
same_principle: []
analogy:
  - target: "[[Two musicians who tune to the same tuning fork can play together with no count-in; two with separate forks need to drift-correct constantly]]"
    breaks_where: "a tuning fork sets pitch, not time; a PCIe reference clock sets both the bit rate and, in common-clock mode, the correlated jitter that both ends share, which is what makes the shared fork easier, and no musician has an elastic buffer"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why every PCIe lane has a series capacitor on each line: the transmitter and receiver may be different chips on different supplies with different common-mode voltages, so a capacitor on each line of the pair passes the data edges but blocks the DC level, letting each end set its own bias and letting devices from any vendor be connected directly, which only works because the line code is DC balanced (8b/10b strictly, scrambled 128b/130b statistically); the specification's value range is 75 to 265 nF for Gen 1 and 2 and 176 to 265 nF from Gen 3 (TI's table: 175 min, 220 typical, 265 max), the lower bound set by droop during the longest allowed runs of one level and the upper bound by the capacitor's physical size and self-resonance, and the usual choice is 220 nF in 0402."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spracp4a-jacinto7-pcie-ac-coupling.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'a capacitor in each wire lets the fast wiggles through and stops the two chips arguing about what zero volts is'"
  - id: c2
    slot: mechanism
    text: "Explains where the capacitors go and why placement matters: they are the one unavoidable surface-mount discontinuity on the pair, so TI limits them to 0603 and recommends 0402 or smaller, places the two side by side and symmetric so both lines see the same disturbance, voids the reference plane under the pads two layers deep to offset the pads' extra capacitance, and puts them on the transmitter side near the connector for an add-in card so that the card, not the host, owns the DC level of what it drives; a mismatched pair of capacitors or an asymmetric placement converts part of the signal to common mode exactly as intra-pair skew does."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the reference clock and the four architectures: every generation uses a 100 MHz differential HCSL reference clock, and the choice is whether both ends share one clock source (common clock, the most widely supported, with the PLLs of both ends tracking the same source so their jitter is correlated) or each has its own (separate reference), and whether spread-spectrum modulation is applied; with separate references the two ends differ by up to 600 ppm and the receiver's elastic buffer must add or drop a symbol every 1666 clocks, and with independent spread (SRIS) a further 5000 ppm forces a correction as often as every 178 clocks, which is why SRIS needs deeper buffers and both ends must agree on the architecture before training."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/pcie-reference-clock-ti-snaa386-congatec-an45.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains spread spectrum and the clock's quality limits: modulating the 100 MHz clock downward by up to 0.5 percent at 30 to 33 kHz spreads the radiated energy so that the peak falls by about 9 dB (TI: -5 dB to -14 dB), which buys emissions margin at the cost of extra jitter and a receiver that must tolerate -100 to +2600 ppm; the clock's stability must be within 300 ppm through Gen 4 and 100 ppm from Gen 5 (and always 100 ppm with separate references), and its jitter is specified not raw but after a filter that mimics the transmit PLL and the receiver's clock recovery, because only the jitter those loops cannot track reaches the sampler, so a clock that looks noisy on a scope may be fine and one that looks clean may fail if its noise sits in the wrong band."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/pcie-reference-clock-ti-snaa386-congatec-an45.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: the capacitors sit on the lanes of [[PCIe: lanes, links and the three-layer stack]] and are possible because of the DC balance in [[SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery]]; the clock's filtered jitter is an input to [[Jitter: random, deterministic and total jitter at a BER]] and an agreed architecture is a precondition of [[PCIe link training, equalisation and the generations]]; the DC-decoupling job is the one [[Ethernet magnetics and galvanic isolation]] does with a transformer, and the spread-spectrum peak reduction is what [[The spectrum analyser: occupied bandwidth, spurs and ACLR]] would show."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/pcie-reference-clock-ti-snaa386-congatec-an45.md
    source_confidence: solid
  - id: m1
    text: "the AC-coupling capacitors on a PCIe lane are for ESD protection"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/ti-spracp4a-jacinto7-pcie-ac-coupling.md
    source_confidence: solid
  - id: m2
    text: "any clean 100 MHz oscillator at each end will do, since the receiver recovers its clock from the data anyway"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/pcie-reference-clock-ti-snaa386-congatec-an45.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A PCIe endpoint on a carrier board works when the host's reference clock is routed to it, and fails to train when the designer fits a local 100 MHz oscillator to save a clock buffer, even though the oscillator's jitter measures lower than the host clock's. Reason through what the two ends now disagree about and what in the receiver runs out."
  - lens: what_if
    text: "If the AC-coupling capacitors on a Gen 3 lane were changed from 220 nF to 10 nF, what would change in the signal the receiver sees during a long run of scrambled data, and at which generation would the same change have been harmless?"
  - lens: why_not
    text: "Why does PCIe distribute a 100 MHz reference to both ends of every link, when the receiver recovers its bit clock from the data?"
---

# PCIe electrical details: AC-coupling capacitors and the 100 MHz reference clock

**In one breath.** Every PCIe line has a small series capacitor so the two chips can sit at different DC levels. And both ends run off a 100 MHz reference clock whose arrangement both sides must agree on before the link trains.

**Why it exists.** Transmitter and receiver can be different vendors' chips on different supplies and common-mode voltages. A capacitor on each line of the pair passes the data edges and blocks the DC. Each end sets its own bias. That only works because the line code is DC balanced: strictly with 8b/10b, statistically with scrambled 128b/130b.

**How it works.** The allowed value is 176 to 265 nF from Gen 3. Droop during the longest runs of one level sets the floor; size and self-resonance set the ceiling. The usual part is 220 nF in 0402. They are the pair's one unavoidable surface-mount bump, so TI places the two side by side and symmetric, voids the plane under the pads two layers deep, and puts them on the transmitter side near the connector on an add-in card. Mismatch them and you convert signal to common mode, just like intra-pair skew. The reference clock is 100 MHz differential HCSL in every generation. The ends either share one source (common clock: the most widely supported, and both PLLs track the same jitter) or each has its own. With separate references the ends differ by up to 600 ppm, and the receiver's elastic buffer adds or drops a symbol every 1666 clocks. Independent spread spectrum adds up to 5000 ppm, a correction every 178 clocks, so deeper buffers.

**Where it breaks.** Spread spectrum pulls the clock down by up to 0.5 percent at 30 to 33 kHz. That cuts the emission peak by about 9 dB but adds jitter. Stability must be within 300 ppm through Gen 4 and 100 ppm from Gen 5. Jitter is specified after a filter that mimics the transmit PLL and the receiver's clock recovery. Only what those loops cannot track reaches the sampler. So a clock that looks noisy on a scope may pass, and a clean-looking one may fail if its noise sits in the wrong band.

**Nearest thing you already know.** Two musicians tuned to the same tuning fork play together easily; with separate forks they keep correcting drift. A fork sets pitch, not time, and no musician has an elastic buffer to absorb the difference.

## Notes

The capacitor range for Gen 1 and 2 comes from a TI forum answer quoting the base specification (via the search index; the page itself returned 403), corroborated by TI's SPRACP4A table for Gen 3 and by NXP datasheet statements; c1 is marked thin for that reason. The reason for the lower bound (baseline wander) is standard practice. Gen 1 and 2 allow 75 to 265 nF; TI's Gen 3 table reads 175 min, 220 typical, 265 max. TI quotes the spread-spectrum peak reduction as -5 to -14 dB.

## Sources

- [TI SPRACP4A table and TI E2E answer](sources/high-speed-digital-design/ti-spracp4a-jacinto7-pcie-ac-coupling.md)
- [TI SNAA386 and congatec AN45](sources/high-speed-digital-design/pcie-reference-clock-ti-snaa386-congatec-an45.md)
- [TI SPRAAR7J (capacitor placement)](sources/high-speed-digital-design/ti-spraar7-high-speed-layout.md)
