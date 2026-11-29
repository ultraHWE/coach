---
slug: pcie-lanes-links-and-layers
name: "PCIe: lanes, links and the three-layer stack"
subjects: [high-speed-digital-design]
kind: protocol
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery]]", "[[Layering and abstraction]]"]
causes: []
neighbour: ["[[Data link layer]]", "[[Physical layer]]", "[[Sequence numbers and cumulative acknowledgements]]", "[[Protocol data unit, service data unit and control information]]", "[[PCIe link training, equalisation and the generations]]", "[[Skew and length matching: why the rules are what they are]]"]
same_principle: ["[[Layering and abstraction]]", "[[Sliding window and flow control]]"]
analogy:
  - target: "[[A motorway with a variable number of lanes where every lorry is numbered, checked at each junction, and resent if it arrives damaged]]"
    breaks_where: "junction checks are hop-by-hop, which is PCIe's data link layer, but the motorway has no equivalent of credits: a lorry is never refused entry for lack of a parking space at the far end"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what PCIe replaced and why it is built the way it is: parallel PCI shared one wide bus whose common clock, bus loading and arbitration capped it at tens of megahertz, so PCIe is point-to-point serial, a link made of one to sixteen lanes, each lane a transmit pair and a receive pair (four wires, dual simplex) running at a negotiated rate, with bytes striped across lanes and the lane count and rate negotiated at start-up so that one connector and one driver stack serve a x1 card at 2.5 GT/s and a x16 at 32 GT/s; because each lane is an independent SerDes, lanes need no length matching to each other and the receiver de-skews them (20, 8 and 6 ns allowed at 2.5, 5 and 8 GT/s)."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'instead of one wide shared bus, each device gets its own bundle of fast serial wires, and the bundle can be one lane wide or sixteen'"
  - id: c2
    slot: mechanism
    text: "Explains the three layers and what each promises: the transaction layer builds and consumes transaction layer packets (memory, I/O, configuration and message requests and their completions) as split transactions, so a read request leaves and the link is free until the completion returns; the data link layer gives each TLP a sequence number and a 32-bit link CRC, acknowledges good packets and NAKs bad ones so that the transmitter replays from its retry buffer, and carries the flow-control credits; the physical layer frames the packets, scrambles and codes them (8b/10b or 128b/130b), stripes bytes across lanes and recovers the clock; each layer sees only its neighbours, which is why the electrical layer has changed five times under an unchanged software model."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the credit-based flow control and why it is hop-by-hop: before any TLP is sent the receiver advertises how much buffer it has, per packet type, as credits; the transmitter may send only while the packet fits inside the credits it has not yet consumed, and the receiver returns credits as it frees buffers, so a packet is never sent to a full buffer and the ACK/NAK retry only has to deal with corruption, not overflow; the counters are modular and credit-return latency costs nothing while the limit is not reached, which is the sliding window of the transport subject applied one hop at a time, and it is why PCIe needs no end-to-end rate control in the bus itself."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the limits and the costs: the lane rate is raw bits, so payload is lower by the coding (a 2.5 GT/s lane gives 250 MB/s, an 8 GT/s lane 985 MB/s) and lower again by packet headers and the data link overhead, which hurts small packets most; the hop-by-hop retry means a single marginal lane drops the whole link to a lower width or rate rather than failing one lane; the point-to-point topology needs a switch to fan out, so a root complex, switches and endpoints form a tree; and the latency of a split transaction across a tree is microseconds, which is why PCIe carries bulk and memory-mapped traffic but is not a fabric for fine-grained synchronisation."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: its lanes are [[SerDes and the embedded clock: 8b/10b, 128b/130b and clock-data recovery]]; its stack is [[Layering and abstraction]] with its physical and data link layers instances of the [[Physical layer]] and [[Data link layer]]; its sequence numbers and ACK/NAK are the hop-long version of [[Sequence numbers and cumulative acknowledgements]], its credits are [[Sliding window and flow control]], and a TLP inside a data-link frame is a [[Protocol data unit, service data unit and control information]]; [[PCIe link training, equalisation and the generations]] brings the link up and [[Skew and length matching: why the rules are what they are]] explains why its lanes are not matched to each other."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
  - id: m1
    text: "a x16 PCIe slot requires all sixteen lanes to be length-matched to each other within a few mils"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
  - id: m2
    text: "the data link layer's ACK and NAK provide end-to-end delivery from the CPU to the device across switches"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "An NVMe drive negotiates x4 at Gen 3 on one motherboard slot and x2 at Gen 3 on another slot of the same board; the second slot's traces to lanes 2 and 3 pass under a DC-DC converter. Reason through what the link did at start-up, why the width changed rather than the speed, and what the layering means for the operating system's view of the drive."
  - lens: what_if
    text: "If a PCIe receiver stopped advertising credits for one packet type while continuing to ACK packets of other types, what would the transmitter do, what would the software see, and why is this different from a NAK?"
  - lens: why_not
    text: "Why does PCIe put retransmission in the data link layer of every hop instead of leaving reliability to the endpoints, as TCP does across the Internet?"
---

# PCIe: lanes, links and the three-layer stack

**In one breath.** PCIe is a point-to-point serial link built from one to sixteen lanes, with a small network stack on top: packets, per-hop retry and credit-based flow control. The software sees the same model whatever the wires are doing.

**Why it exists.** Parallel PCI shared one wide bus. Common clock, bus loading and arbitration capped it at tens of megahertz. PCIe drops the shared bus. Each lane is a transmit pair and a receive pair, four wires, running at a rate negotiated at start-up. Bytes stripe across lanes. So one connector and one driver stack serve a x1 card at 2.5 GT/s and a x16 at 32 GT/s. Each lane is its own SerDes and the receiver de-skews them, so lanes need no length matching to each other.

**How it works.** Three layers, each talking only to its neighbours. The transaction layer builds packets: memory, I/O, configuration and message requests, and their completions. They are split transactions, so a read goes out and the link is free until the answer comes back. The data link layer stamps each packet with a sequence number and a 32-bit CRC. Good packets get an ACK; bad ones get a NAK and the sender replays from its retry buffer. The physical layer frames, scrambles and codes the packets, stripes them across lanes and recovers the clock. Flow control runs on credits, one hop at a time. The receiver advertises its buffer space per packet type. The sender transmits only while the packet fits its remaining credits, and the receiver hands credits back as it frees buffers. Nothing is sent into a full buffer, so retry only handles corruption.

**Where it breaks.** The lane rate is raw bits. Coding, headers and link overhead come off the top, and small packets suffer most. A single marginal lane drops the whole link to a lower width or rate. Fan-out needs switches: a tree of root complex, switches and endpoints. A split transaction across that tree takes microseconds, so PCIe moves bulk and memory-mapped traffic but is no fabric for fine-grained synchronisation. The layering is why the electrical layer has changed five times under an unchanged software model.

**Nearest thing you already know.** A motorway with a variable number of lanes, where every lorry is numbered, checked at each junction and resent if damaged. The motorway has no credits: no lorry is ever refused entry for lack of parking at the far end.

## Notes

The layer description is from the Wikipedia article because the PCI-SIG base specification is members-only; it matches the public PCI-SIG overview. The analogy to a motorway is deliberately weak on credits, which the breaks_where notes. Lane-to-lane skew allowed: 20, 8 and 6 ns at 2.5, 5 and 8 GT/s. Per-lane payload: 250 MB/s at 2.5 GT/s, 985 MB/s at 8 GT/s.

## Sources

- [Wikipedia PCI Express](sources/high-speed-digital-design/wikipedia-pcie-and-line-codes.md)
- [Granite River Labs (training sequence)](sources/high-speed-digital-design/grl-pcie-link-equalization.md)
