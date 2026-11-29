---
slug: ethernet-auto-negotiation
name: "Ethernet auto-negotiation"
subjects: [embedded-interfaces]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO)]]"]
causes: []
neighbour: ["[[TCP three-way handshake]]", "[[USB-C orientation, the CC pins and power delivery]]", "[[Ethernet magnetics and galvanic isolation]]"]
same_principle: []
analogy:
  - target: "[[Two travellers listing the languages they speak and settling on the best one both know]]"
    breaks_where: "travellers can switch language mid-conversation; link partners must settle before any frame is sent, and a partner who says nothing is assumed to speak only the oldest dialect, half duplex"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why it exists: by 1995 one RJ-45 socket could be 10 or 100 Mbit/s, half or full duplex, and later 1000 Mbit/s with a master/slave timing role, so two PHYs with different abilities had to agree on one mode before a single frame could be exchanged, and they had to do it with a signal that a 10BASE-T device which knew nothing of negotiation would still tolerate."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/unh-iol-clause28-auto-negotiation.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'each end lists what it can do, and both pick the best mode they share'"
  - id: c2
    slot: mechanism
    text: "Explains the signalling and why it is backward compatible: each PHY sends fast link pulse bursts, 17 clock pulses 125 us apart with a data pulse present or absent between each pair to encode a 16-bit link code word, repeated every 16 ms, which is exactly the spacing of 10BASE-T's normal link pulses, so an old device sees a healthy link and simply stays up, while a negotiating partner decodes the word: a 5-bit selector, an 8-bit technology ability field, remote fault, acknowledge and next-page bits."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/unh-iol-clause28-auto-negotiation.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the resolution: after each side has received three consistent bursts it sets the acknowledge bit, after three more acknowledged bursts both move to complete-acknowledge and exchange optional next pages (where gigabit abilities and the master/slave choice live), then each applies the same priority table to the intersection of abilities (full duplex above half at every speed, higher speed above lower) so both necessarily choose the same highest common mode, and no link is formed if there is none."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/unh-iol-clause28-auto-negotiation.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains parallel detection and the duplex-mismatch failure it causes: a partner that sends no bursts but only 10BASE-T link pulses or 100BASE-TX idle can still be detected by its signal and linked at that speed, but its duplex cannot be learned that way, so the standard forces half duplex; hence a port hard-coded to 100 full against an auto-negotiating port yields a link that is up but mismatched, with late collisions on the half-duplex side and checksum errors on the full-duplex side, ping still working and throughput collapsing under load."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-autonegotiation.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it runs entirely inside the PHY of [[Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO)]] and its advertisement and result are read over MDIO, it travels through the same [[Ethernet magnetics and galvanic isolation]] as data, and it is the same capability-exchange-before-data shape as [[USB-C orientation, the CC pins and power delivery]] and, one layer up, the parameter agreement of the [[TCP three-way handshake]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/wikipedia-autonegotiation.md
    source_confidence: solid
  - id: m1
    text: "if one end of a link is set manually, the auto-negotiating end will detect its duplex setting and match it"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/unh-iol-clause28-auto-negotiation.md
    source_confidence: solid
  - id: m2
    text: "auto-negotiation exchanges its capability words inside ordinary Ethernet frames"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/unh-iol-clause28-auto-negotiation.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A server was given a fixed 100 Mbit/s full-duplex setting years ago; after the switch is replaced the link light is on, ping is fine, but a backup that used to take an hour now takes all night and the switch logs late collisions. Explain what each end decided and why neither reports an error."
  - lens: what_if
    text: "If the two ends used different priority tables, what could happen even when both correctly received each other's abilities?"
  - lens: why_not
    text: "Why is the capability exchange carried on bursts of link pulses rather than in a special Ethernet frame sent at the lowest common speed?"
---

# Ethernet auto-negotiation

**In one breath.** Before any frame moves, the two Ethernet PHYs swap a list of what they can do and both pick the best mode they share: speed, duplex and, for gigabit, who keeps the timing.

**Why it exists.** The same RJ-45 socket might be 10 or 100 Mbit/s, half or full duplex, and later gigabit with a master and slave timing role. Two ports with different abilities have to settle on one mode before they can exchange a single frame. And they have to do it with a signal that an old 10BASE-T device, which has never heard of negotiation, will not choke on.

**How it works.** Each PHY sends bursts of fast link pulses. A burst is a row of clock pulses with a data pulse present or absent between each pair, which spells out a 16-bit code word: a selector, the list of abilities, a remote-fault bit, an acknowledge bit and a next-page bit. Bursts repeat every 16 ms, exactly the spacing of 10BASE-T's normal link pulses. So an old device just sees a healthy link and stays up. A negotiating partner decodes the word instead. After three matching bursts a side sets acknowledge. After three more, both are done and swap optional next pages, where the gigabit abilities and the master/slave choice live. Then each applies the same priority table to what they have in common: faster beats slower, full duplex beats half. Same inputs, same table, same answer on both ends; no common mode, no link.

**Where it breaks.** A partner that sends no bursts can still be spotted from its plain link pulses or idle signal, and linked at that speed. Its duplex cannot be learned that way, so the auto end assumes half duplex. Hard-code one port to 100 full and leave the other on auto, and you get a link that is up but mismatched. Late collisions on the half-duplex side, checksum errors on the full-duplex side, ping fine, throughput collapsing under load.

**Nearest thing you already know.** Two travellers listing the languages they speak and settling on the best one both know, the same capability-exchange-before-data shape as [[USB-C orientation, the CC pins and power delivery]] and, one layer up, the [[TCP three-way handshake]]. The edge: travellers can switch language mid-conversation; link partners must settle before any frame is sent, and a silent partner is assumed to speak the oldest dialect, half duplex. It all runs inside the PHY of [[Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO)]], read out over MDIO, through the same [[Ethernet magnetics and galvanic isolation]] as the data.

## Notes

Burst detail: 17 clock pulses 125 us apart; the code word is a 5-bit selector, an 8-bit technology ability field, then remote fault, acknowledge and next page. Defined in IEEE 802.3 clause 28. The UNH-IOL note predates gigabit (its priority list stops at 100BASE-TX); the Wikipedia page supplies the gigabit entries and the duplex-mismatch symptoms.

## Sources

- [UNH InterOperability Laboratory: Clause 28 Auto-Negotiation](sources/embedded-interfaces/unh-iol-clause28-auto-negotiation.md)
- [Wikipedia: Autonegotiation](sources/embedded-interfaces/wikipedia-autonegotiation.md)
