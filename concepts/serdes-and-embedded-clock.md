---
slug: serdes-and-embedded-clock
name: "SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery"
subjects: [high-speed-digital-design]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Clocking, framing and addressing on serial links]]", "[[Source-synchronous clocking: send the clock with the data]]"]
causes: []
neighbour: ["[[USB signalling and speed tiers]]", "[[Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO)]]", "[[Differential pairs on a board: coupling, differential impedance and intra-pair skew]]", "[[Jitter: random, deterministic and total jitter at a BER]]", "[[PCIe electrical details: AC-coupling capacitors and the 100 MHz reference clock]]"]
same_principle: []
analogy:
  - target: "[[Morse code sent without a metronome: the listener keeps time from the dots and dashes themselves, so long silences are forbidden]]"
    breaks_where: "Morse has no symbol alignment problem; a SerDes must also find where each 10- or 130-bit word starts, which is what comma symbols and sync headers are for"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what a SerDes does and why the clock is embedded: a serialiser takes a wide parallel word and shifts it out on one differential pair at gigabits per second, and a deserialiser rebuilds the word; at those rates a separate clock trace cannot be matched to the data within a bit time (a 32 GT/s bit is about 31 ps), so no clock is sent and the receiver recovers one from the data's own transitions with a phase-locked loop (clock and data recovery), which only works if the data is guaranteed to have transitions often enough for the loop to stay locked and no long runs of one level that would drift it; the price is a line code that spends some of the raw bit rate on that guarantee."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the receiver works out the timing from the edges in the data itself, so the data has to keep changing often enough to keep it on the beat'"
  - id: c2
    slot: mechanism
    text: "Explains 8b/10b as the strong guarantee: each byte is mapped to a 10-bit symbol (a 5b/6b and a 3b/4b block) chosen from two variants so that the running count of ones and zeros stays within plus or minus 2 (DC balance), no more than five identical bits occur in a row, and special comma symbols such as K28.5 mark where symbols start, which gives the receiver bit lock, symbol alignment and a DC-free spectrum that can pass through an AC-coupling capacitor; the cost is 20 percent of the raw rate (PCIe 1 and 2, SATA, USB 3.0, 1000BASE-X, DisplayPort 1), which is why a 2.5 GT/s PCIe lane delivers 250 MB/s."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains 64b/66b and 128b/130b as the cheap statistical guarantee: a 2-bit sync header (01 data, 10 control) is prefixed to a block whose payload is scrambled by a known polynomial rather than looked up in a table, so transitions are guaranteed only at the header and DC balance and run length are made likely rather than certain (a run of 65 identical bits is possible but vanishingly rare), which cuts the overhead to 3.1 percent (64b/66b, 10 Gigabit Ethernet) or 1.5 percent (128b/130b, PCIe 3 onward, so an 8 GT/s lane delivers 985 MB/s rather than 800); the move happened because the strong guarantees were not worth a 25 percent loss of payload once receivers could tolerate longer runs, and the scrambler also spreads the spectrum so emissions do not pile up at one frequency."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the limits: the recovered clock tracks the data's jitter only within the loop's bandwidth, so slow wander is followed and fast jitter is suffered, which is why jitter specifications are stated through a filter and why a reference clock shared by both ends (common clock) makes the problem easier; the deserialiser has to find symbol boundaries (comma or header hunting) and lane order and polarity before any data is valid, which is part of what link training does; and because the clock is extracted from the signal, everything that closes the eye (loss, crosstalk, reflections) also degrades the clock, so equalisation sits before the recovery loop and the two are tuned together."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/pcie-reference-clock-ti-snaa386-congatec-an45.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it answers the first two of the four questions in [[Clocking, framing and addressing on serial links]] for gigabit links and supersedes [[Source-synchronous clocking: send the clock with the data]] where no clock trace can be matched; its lanes are the pairs of [[Differential pairs on a board: coupling, differential impedance and intra-pair skew]]; its DC balance is what allows [[PCIe electrical details: AC-coupling capacitors and the 100 MHz reference clock]]; its recovery loop decides which [[Jitter: random, deterministic and total jitter at a BER]] counts; it hosts [[Equalisation as a black box: de-emphasis, CTLE and DFE]]; and [[USB signalling and speed tiers]] and the SGMII in [[Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO)]] are instances alongside [[PCIe: lanes, links and the three-layer stack]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md
    source_confidence: solid
  - id: m1
    text: "a PCIe 2.0 lane at 5 GT/s delivers 5 Gbit/s of payload"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
  - id: m2
    text: "scrambling in 128b/130b guarantees DC balance and a maximum run length in the same way that 8b/10b does"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A custom link sends raw 8-bit data straight from a shift register over a differential pair at 2 Gbit/s with no coding, and it works with random video data but loses lock whenever the frame contains a large black area. Reason through what the black area does to the receiver and what the two standard families of fix each cost."
  - lens: what_if
    text: "If PCIe had kept 8b/10b at 8 GT/s instead of moving to 128b/130b, what would the payload rate per lane have been, and what property of the newer receivers made the change acceptable?"
  - lens: why_not
    text: "Why does a multi-gigabit link recover its clock from the data instead of sending a clock on a matched trace next to it, as DDR does with its strobe?"
---

# SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery

**In one breath.** A SerDes squeezes a wide bus onto one fast differential pair and sends no clock at all. The receiver pulls the clock out of the data, so the data has to be coded to keep changing.

**Why it exists.** At gigabit rates you cannot match a clock trace to the data within a bit time; a 32 GT/s bit is about 31 ps. So the serialiser shifts the wide word out on one pair, and the deserialiser rebuilds it with a clock it recovers itself. A phase-locked loop locks onto the data's transitions. That only works if transitions come often enough and the line never sits at one level for long. The price is a line code that spends some raw bit rate on that promise.

**How it works.** There are two ways to buy the promise. 8b/10b buys it hard. Each byte maps to a 10-bit symbol picked so the running count of ones and zeros stays within plus or minus 2, never more than five equal bits in a row. Special comma symbols mark where symbols start. You get bit lock, symbol alignment and a DC-free signal that passes an AC-coupling capacitor, for 20 percent of the raw rate. That is why a 2.5 GT/s PCIe lane delivers 250 MB/s. 64b/66b and 128b/130b buy it statistically. A 2-bit sync header leads a block whose payload is scrambled. Transitions are guaranteed only at the header; balance and short runs become likely, not certain. Overhead drops to 3.1 or 1.5 percent, so an 8 GT/s PCIe lane delivers 985 MB/s, not 800. The scrambler also spreads the spectrum so emissions do not pile up at one frequency.

**Where it breaks.** The recovered clock follows jitter only inside its loop bandwidth: slow wander is tracked, fast jitter is suffered. That is why jitter specs come with a filter, and why a shared reference clock helps. The deserialiser must find symbol boundaries, lane order and polarity before any data is valid. And because the clock comes from the signal, whatever closes the eye also degrades the clock. So equalisation sits before the recovery loop and the two are tuned together.

**Nearest thing you already know.** Morse code sent without a metronome: the listener keeps time from the dots and dashes, so long silences are forbidden. Morse has no word-alignment problem; a SerDes also has to find where each 10- or 130-bit word starts.

## Notes

Black box: what the code guarantees, what it costs and what the recovery loop needs; the loop's circuit is not opened. The USB 2.0 NRZI comparison relies on the existing USB concept's source. 8b/10b is used by PCIe 1 and 2, SATA, USB 3.0, 1000BASE-X and DisplayPort 1; 64b/66b by 10 Gigabit Ethernet; 128b/130b by PCIe 3 onward. K28.5 is the usual comma symbol.

## Sources

- [Wikipedia: PCIe, 8b/10b, 64b/66b, clock recovery](sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md)
- [TI SNAA386 (common clock and the CDR)](sources/high-speed-digital-design/pcie-reference-clock-ti-snaa386-congatec-an45.md)
- [Beyond Logic USB in a NutShell (via the existing USB concept)](sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md)
