---
slug: dram-refresh
name: "DRAM refresh"
subjects: [memory-technologies]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Sense amplifier, destructive read and write-back]]", "[[Charge as a leaky store]]"]
causes: []
neighbour: ["[[PSRAM: DRAM behind an SRAM-like interface]]", "[[Row hammer]]"]
same_principle: []
analogy:
  - target: "[[Retransmission and the retransmission timeout]]"
    breaks_where: "retransmission is triggered by evidence of loss, a missing acknowledgement, and resends only what was lost; refresh is blind and periodic, rewriting every row whether or not it has decayed, because a decaying cell gives no signal until it is already wrong"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why refresh must exist and who owes it: the charge in every cell leaks away on a time constant of seconds that shrinks with temperature and is worse for some cells than others, so unless every row is rewritten within the guaranteed retention time the weakest cell silently flips, and because the memory itself has no way to tell a decayed 1 from a written 0, the restoration has to be scheduled externally and unconditionally rather than triggered by any symptom."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'every bucket leaks, so a timer goes round topping every one of them up before any can run dry'"
  - id: c2
    slot: mechanism
    text: "Explains how a refresh is performed and why it is cheap per row: opening a row already reads every cell on it through the sense amplifiers and writes the full value back, so a refresh is simply an activate followed by a precharge with no column access, performed on a whole row in parallel; the SDRAM keeps its own row counter, so the controller issues a bare REFRESH command and the device supplies the address and, with its internal timer, can even refresh itself in self-refresh mode with no clock from outside."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/wikipedia-memory-refresh.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the numbers and their arithmetic: JEDEC requires 8,192 refresh commands within 64 ms, so one every tREFI of 7.8 us, halved to 3.9 us between 85 C and 95 C because leakage doubles; each command on an 8 Gb DDR4 die occupies the bank for tRFC of 350 ns, during which that bank cannot serve requests, so roughly 4.5 percent of array time goes to refresh and a request that lands on a refreshing bank waits up to 350 ns, which the controller hides by postponing or pulling in up to eight refreshes within a 9 times tREFI window."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains why the period is conservative and what it does not protect against: most cells retain data for seconds, but the 64 ms figure must cover the weakest cell at the highest temperature after process variation, so the memory refreshes most cells hundreds of times more often than they need; and the schedule assumes normal leakage, so a disturbance that accelerates leakage, such as hammering an adjacent row, can empty a cell between two refreshes that would otherwise have been in time, which is why shortening the interval is one of the costly defences."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/kim-isca14-rowhammer.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: refresh is the running cost of [[Charge as a leaky store]], it reuses the [[Sense amplifier, destructive read and write-back]] mechanism, it is the one command in the [[SDRAM command protocol and timing parameters]] that the controller owes on a clock rather than on demand, it is what [[PSRAM: DRAM behind an SRAM-like interface]] takes over internally, and the interval it sets is the window within which [[Row hammer]] must do its damage."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
  - id: m1
    text: "refresh reads each cell, checks whether it has decayed, and rewrites only the ones that need it"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/wikipedia-memory-refresh.md
    source_confidence: solid
  - id: m2
    text: "the memory controller has to send the row address with every refresh command"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/wikipedia-memory-refresh.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A real-time task that reads a small table from main memory every few microseconds shows a rare latency spike of several hundred nanoseconds that no cache miss can explain. Reason through what in the memory system can insert a stall of that length on a bank that was otherwise idle, and how the controller settings could move or shrink it."
  - lens: what_if
    text: "If a die's density doubled while its row count stayed at 8,192, what would have to change about the time each refresh takes and the share of bandwidth it consumes, and what option in the standard exists to limit the worst-case stall?"
  - lens: why_not
    text: "Why do the standards fix a hard interval for rewriting every row, rather than letting the device detect which cells are getting weak and restore just those?"
---

# DRAM refresh

**In one breath.** Refresh is the memory rewriting every row on a timer, blind, before the leakiest cell forgets. It costs a few percent of bandwidth and the odd stall of a few hundred nanoseconds.

**Why it exists.** Every cell leaks, on a time constant of seconds that shrinks with heat and varies from cell to cell. Wait too long and the weakest cell silently flips. The chip cannot tell a decayed 1 from a written 0, so there is no symptom to react to. The rewrite has to be scheduled from outside and done unconditionally. That is the running cost of [[Charge as a leaky store]].

**How it works.** Opening a row already reads every cell on it through the sense amplifiers and writes the full value back. So a refresh is just an activate and a precharge with no column access, a whole row at once; it reuses the [[Sense amplifier, destructive read and write-back]]. The chip keeps its own row counter, so the controller sends a bare REFRESH and the chip picks the row. It is the one command in the [[SDRAM command protocol and timing parameters]] owed on a clock, not on demand. The rule is 8,192 refreshes per 64 ms, one every 7.8 µs, twice as often above 85 C. In self-refresh the chip runs its own timer with no outside clock, which is how memory survives sleep.

**Where it breaks.** Each refresh holds the bank for 350 ns on an 8 Gb DDR4 die. That is about 4.5 percent of array time, and a request landing on a refreshing bank waits the full 350 ns. Controllers hide it by postponing or pulling in up to eight refreshes, or by using finer-grained modes with shorter, more frequent bursts. The period is deliberately pessimistic: most cells get refreshed hundreds of times more often than needed. And it assumes normal leakage. Anything that speeds up the leak, heat or [[Row hammer]], can drain a cell between two refreshes; shortening the interval is one of the costly defences. [[PSRAM: DRAM behind an SRAM-like interface]] does all this internally so you never see it.

**Nearest thing you already know.** It looks like [[Retransmission and the retransmission timeout]]: resend before data is lost. It breaks on the trigger: retransmission reacts to evidence of loss and resends only what was lost, while refresh is blind and rewrites every row, because a decaying cell gives no signal until it is already wrong.

## Notes

The 4.5 percent is tRFC1 divided by tREFI for the 8 Gb Micron part (350 ns / 7.8 µs); older or smaller parts are well under 1 percent, 16 Gb parts (tRFC 550 ns) are higher. Postponing and pulling in are allowed within a window of 9 × tREFI. The fine-granularity options are the 2x and 4x modes.

## Sources

- [Micron 8Gb DDR4 datasheet, refresh requirement, REFRESH command, Table 51](sources/memory-technologies/micron-ddr4-datasheet.md)
- [Wikipedia: Memory refresh](sources/memory-technologies/wikipedia-memory-refresh.md)
- [Drepper, 2.2.3 Recharging](sources/memory-technologies/drepper-cpumemory.md)
- [Kim et al. ISCA 2014, sections 2.4 and 6.2](sources/memory-technologies/kim-isca14-rowhammer.md)
- The 8,192-per-64 ms requirement and its 32 ms variant above 85 C are JEDEC's, quoted in the Micron datasheet.
