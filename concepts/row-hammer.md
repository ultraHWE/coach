---
slug: row-hammer
name: "Row hammer"
subjects: [memory-technologies]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Row and column addressing and the open row]]", "[[DRAM refresh]]", "[[Charge as a leaky store]]"]
causes: []
neighbour: ["[[Soft errors and ECC]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what breaks and why it matters beyond reliability: repeatedly activating one row flips bits in physically adjacent rows that were never addressed, so the memory isolation that every operating system and hypervisor assumes, that an access to one address has no effect on another, fails in the hardware; Kim et al. induced errors in 110 of 129 commodity DDR3 modules from a user-level program, and the effect has since been used to escalate privileges from sandboxes, browsers and phones."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/kim-isca14-rowhammer.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'slamming one drawer over and over shakes the contents of the drawers next to it'"
  - id: c2
    slot: mechanism
    text: "Explains the physical cause from the cell and the array: each activation raises a row's word line to a boosted voltage and lowers it again, and in a scaled array the word line couples electrically to the cells of the neighbouring rows, so every toggle makes those cells leak a little faster than their normal rate; a victim cell that loses enough charge before its next scheduled refresh is read wrong by the sense amplifier, and because refresh is the only thing restoring it, the attack is a race between toggling rate and the refresh interval, won with as few as 139,000 activations within one 64 ms window."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/kim-isca14-rowhammer.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what the attack needs and why scaling made it possible: the aggressor must force genuine activations, so it alternates between two rows of the same bank or flushes the cache line between loads, since hits in the cache or in an open row never touch the word line; smaller cells hold less charge and sit closer to their neighbours, so modules made in 2012-2013 were all vulnerable while older ones were not; and temperature barely matters, which distinguishes it from ordinary retention failure."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/kim-isca14-rowhammer.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the defences and their costs from the mechanism: shortening the refresh interval works but needs 4 to 8 times the refresh rate to reach the threshold where errors vanish, costing bandwidth and power; SECDED ECC corrects one victim per word but two or more victims defeat it and three pass silently; the efficient answer is to refresh the neighbours of a row that is being activated too often, either probabilistically (PARA, p = 0.001 per activation) or by counting (target row refresh in LPDDR4 and DDR4 devices), which needs the physical adjacency map that vendors keep private and which later attacks have shown can be side-stepped when the counters are too few."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/kim-isca14-rowhammer.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: the failure lives in the word-line toggling of [[Row and column addressing and the open row]], it is an accelerated form of [[Charge as a leaky store]], its window is set by [[DRAM refresh]], and it is the deliberate, multi-bit relative of [[Soft errors and ECC]], differing in that it is triggered by software rather than by radiation and so is a security problem as much as a reliability one."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/wikipedia-ecc-memory.md
    source_confidence: solid
  - id: m1
    text: "hammering a row damages that row's own cells"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/kim-isca14-rowhammer.md
    source_confidence: solid
  - id: m2
    text: "ECC memory is immune to row hammer"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/kim-isca14-rowhammer.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A tight loop that reads the same two addresses millions of times a second causes bit flips in a page that neither address belongs to, but only when the two addresses are chosen a certain way, and never when the loop runs from a smaller buffer. Explain what the choice of addresses has to achieve and why the smaller buffer is harmless."
  - lens: what_if
    text: "If the refresh interval were halved across the board, what would happen to the number of activations an attacker needs, to the bandwidth available to everyone else, and to the attack's dependence on temperature?"
  - lens: why_not
    text: "Why is the fix in production hardware to refresh the neighbours of a frequently opened row, rather than simply to limit how often any row may be opened?"
---

# Row hammer

**In one breath.** Open and close one DRAM row fast enough and bits flip in the rows next to it, rows you never touched. It turned a reliability quirk into a security hole.

**Why it exists.** Every operating system and hypervisor assumes that writing one address cannot change another. Row hammer breaks that in hardware. Researchers flipped bits in most of the commodity DDR3 modules they tested, from an ordinary user-level program. The trick has since been used to escalate privileges from sandboxes, browsers and phones.

**How it works.** Each activation raises a row's word line to a boosted voltage and drops it again; that toggling is how [[Row and column addressing and the open row]] works. In a dense array the word line couples to the cells in the neighbouring rows. Every toggle makes them leak a bit faster, an accelerated version of [[Charge as a leaky store]]. A victim cell that drains far enough before its next [[DRAM refresh]] gets read wrong by the sense amplifier. So the attack is a race between your toggle rate and the refresh interval. To win it you need real activations. Cache hits and open-row hits never touch the word line, so the attacker alternates between two rows of one bank or flushes the cache between loads.

**Where it breaks.** Shrinking caused it: smaller cells hold less charge and sit closer together, so newer modules were vulnerable and older ones were not. Heat barely matters, which separates it from ordinary retention failure. The defences all have a price. Refreshing faster works but needs 4 to 8 times the refresh rate. Single-error-correcting ECC fixes one victim per word; two victims defeat it, and three can slip through silently. The efficient fix is to refresh the neighbours of any row being opened too often, either at random or with counters. That needs the physical row map vendors keep private, and later attacks beat implementations that had too few counters.

**Nearest thing you already know.** It is the deliberate, software-triggered cousin of [[Soft errors and ECC]]: both turn lost charge into wrong bits. The comparison breaks on intent: radiation strikes at random, while hammering is aimed by software at chosen neighbours, which makes it a security problem and not only a reliability one.

## Notes

Numbers from the primary paper: 110 of 129 DDR3 modules affected; as few as 139,000 activations within one 64 ms window; every module made in 2012-2013 vulnerable. Probabilistic neighbour refresh (PARA) used p = 0.001 per activation; the counting form is target row refresh in DDR4 and LPDDR4. The post-2014 history (TRRespass, ECCploit, DDR5 refresh management and the 2024-2025 attacks on it) is summarised only from the Wikipedia ECC article; the mechanism and numbers are from the primary paper.

## Sources

- [Kim et al. ISCA 2014: Flipping Bits in Memory Without Accessing Them](sources/memory-technologies/kim-isca14-rowhammer.md)
- [Wikipedia: ECC memory, limits](sources/memory-technologies/wikipedia-ecc-memory.md)
- [Micron 8Gb DDR4 datasheet, features (VPP word-line supply)](sources/memory-technologies/micron-ddr4-datasheet.md)
