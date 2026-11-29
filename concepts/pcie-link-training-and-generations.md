---
slug: pcie-link-training-and-generations
name: "PCIe link training, equalisation and the generations"
subjects: [high-speed-digital-design]
kind: protocol
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[PCIe: lanes, links and the three-layer stack]]", "[[Equalisation as a black box: de-emphasis, CTLE and DFE]]"]
causes: []
neighbour: ["[[Ethernet auto-negotiation]]", "[[Eye diagrams, bathtub curves and BER]]", "[[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]]", "[[PCIe electrical details: AC-coupling capacitors and the 100 MHz reference clock]]"]
same_principle: []
analogy:
  - target: "[[Two radio operators who begin on a slow, agreed channel to exchange their capabilities and only then switch to the fastest channel both can manage]]"
    breaks_where: "radio operators do not retune each other's transmitters; in PCIe each end requests changes to the other's transmitter settings and judges the result on its own received eye"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why a serial link needs a start-up procedure and what it must decide: nothing can be assumed at power-up (is anything connected, how many lanes, which lane is which, polarity, what rate both ends support, what equaliser settings this channel needs), so the link training and status state machine starts at the lowest rate that every generation shares (2.5 GT/s), detects a receiver by its termination, exchanges training ordered sets to get bit and symbol lock, agrees lane count and numbering (with lane reversal and polarity inversion allowed), reaches the operational state L0, and only then enters Recovery to change speed, because the slow rate works on any channel and the fast rate does not until it is equalised."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/grl-pcie-link-equalization.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'both ends start slow and simple, agree what they both can do, then step up to the fastest rate they can both still hear each other at'"
  - id: c2
    slot: mechanism
    text: "Explains equalisation negotiation from Gen 3: at 8 GT/s and above a fixed de-emphasis is not enough, so in the Recovery.Equalization substate the downstream port sends its requested transmitter presets (eleven combinations of pre-shoot and de-emphasis, P0 to P10) in phase 0, the link moves to the new rate and repeats them in phase 1 until the error rate is at or below 1e-4, then in phase 2 the downstream port adjusts the upstream transmitter's settings lane by lane until it sees 1e-12 at its own receiver, and in phase 3 the roles reverse; each end tunes the other's transmitter because only the receiver can see its own eye, and the whole procedure must finish within the specification's time limit."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/grl-pcie-link-equalization.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the generations as a sequence of trade-offs: 1.0 and 2.0 doubled the rate (2.5 to 5 GT/s) on 8b/10b with fixed de-emphasis; 3.0 went to 8 GT/s but changed the code to 128b/130b so that payload nearly doubled (985 against 500 MB/s per lane) while the symbol rate rose only 60 percent, and added negotiated equalisation; 4.0 and 5.0 doubled to 16 and 32 GT/s on the same code, each time tightening the loss budget and the reference-clock stability (plus or minus 300 ppm through Gen 4, 100 ppm from Gen 5); 6.0 kept 32 GBaud but moved to four-level PAM4 signalling for 64 GT/s, which costs 9.5 dB of eye height and so required forward error correction and fixed-size flits in place of variable packets; 7.0 doubles again on PAM4."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the failure modes a board designer sees: a channel with too much loss or a marginal lane does not fail outright, it trains to a lower rate or a narrower width (a x4 card appearing as x2 at Gen 3 is a lane problem, a x4 at Gen 1 is a channel problem), so link width and speed in the operating system are the first signal-integrity diagnostic; training can also fail on the reference clock (wrong architecture or SSC on one side only, which overruns the elastic buffer), on AC-coupling capacitors outside the allowed range, or on swapped lanes beyond what reversal covers; and since Gen 5 a link may bypass intermediate rates or skip equalisation when both ends store known-good settings, so a change of board can expose settings that a previous board never exercised."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/pcie-reference-clock-ti-snaa386-congatec-an45.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it brings up [[PCIe: lanes, links and the three-layer stack]] and negotiates the blocks of [[Equalisation as a black box: de-emphasis, CTLE and DFE]] against the budget of [[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]]; its 1e-12 target is read on the [[Eye diagrams, bathtub curves and BER]]; it depends on the clocking choices in [[PCIe electrical details: AC-coupling capacitors and the 100 MHz reference clock]]; and it is the same job as [[Ethernet auto-negotiation]], which also starts from a mode every generation shares."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/grl-pcie-link-equalization.md
    source_confidence: solid
  - id: m1
    text: "a PCIe link that negotiates a lower speed than the card supports has a software or driver problem"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/grl-pcie-link-equalization.md
    source_confidence: solid
  - id: m2
    text: "PCIe 3.0 doubled the throughput of 2.0 by doubling the lane rate"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A carrier board for a compute module links to an FPGA at Gen 3 x4 on the bench, but in the product enclosure, after warming up, it drops to Gen 1 x4 and stays there until a reboot. Reason through what the state machine did, which quantity most plausibly drifted with temperature, and why the link did not recover on its own."
  - lens: what_if
    text: "If an endpoint supported only Gen 1 presets but was plugged into a Gen 4 root complex, what would the two ends do at start-up, at what rate would they settle, and where in the procedure would the difference first show?"
  - lens: why_not
    text: "Why does PCIe make each end adjust the other end's transmitter during training, rather than letting each transmitter pick its own settings from the channel it measures?"
---

# PCIe link training, equalisation and the generations

**In one breath.** A PCIe link wakes up slow, works out what is on the other end, and only then climbs to full speed, tuning each side's transmitter as it goes. If the channel is marginal it settles for less speed or fewer lanes instead of failing.

**Why it exists.** At power-up nothing can be assumed. Is anything connected? How many lanes, in which order, with which polarity? What rate do both ends support, and what equaliser settings does this channel need? The slow rate works on any channel; the fast rate does not work until it is equalised. So the link has to bootstrap.

**How it works.** Training starts at 2.5 GT/s, the rate every generation shares. It detects a receiver by its termination. It swaps training ordered sets to get bit and symbol lock, then agrees lane count and numbering, with lane reversal and polarity inversion allowed. It reaches the working state, L0, and only then enters Recovery to change speed. From 8 GT/s it also negotiates equalisation. The downstream port sends its requested transmitter presets. The link moves to the new rate and gets to an error rate of 1e-4. Then each end adjusts the other end's transmitter, lane by lane, until it sees 1e-12 at its own receiver. Each end tunes the other because only a receiver can see its own eye.

**Where it breaks.** The generations are a chain of trade-offs. The first two doubled the rate to 5 GT/s on 8b/10b with fixed de-emphasis. The third went to 8 GT/s but switched to 128b/130b, so payload nearly doubled while the rate rose only 60 percent, and added negotiated equalisation. The next two doubled to 16 and 32 GT/s, tightening loss and clock budgets each time. Then four-level PAM4 reached 64 GT/s, at a cost in eye height that forced forward error correction and fixed-size flits. For a board designer, a bad channel trains lower: a x4 card showing x2 points at a lane, a x4 at Gen 1 at the channel. So the link width and speed the operating system reports are your first signal-integrity check. Newer links can skip equalisation using stored settings, which a new board may not suit.

**Nearest thing you already know.** Two radio operators who start on a slow agreed channel, swap capabilities, then move to the fastest channel both can handle. Radio operators do not retune each other's transmitters; PCIe ends do, judging the result on their own received eye.

## Notes

The LTSSM states, phases and BER thresholds are from a compliance laboratory's blog restating the base specification; the specification itself is members-only. The 9.5 dB PAM4 penalty is the standard 20 log(3) figure and is stated from general knowledge. Generation numbers: 1.0 and 2.0 at 2.5 and 5 GT/s; 3.0 at 8 GT/s (985 against 500 MB/s per lane); 4.0 and 5.0 at 16 and 32 GT/s; 6.0 at 64 GT/s on 32 GBaud PAM4; 7.0 doubles again. Equalisation phases 0 to 3 run in the Recovery.Equalization substate with presets P0 to P10. Clock stability is 300 ppm through Gen 4 and 100 ppm from Gen 5. Rate bypass and equalisation skip arrived with Gen 5.

## Sources

- [Granite River Labs: PCIe dynamic link equalization](sources/high-speed-digital-design/grl-pcie-link-equalization.md)
- [Wikipedia PCI Express (generations table)](sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md)
- [TI SNAA386 and congatec AN45 (clock stability per generation)](sources/high-speed-digital-design/pcie-reference-clock-ti-snaa386-congatec-an45.md)
