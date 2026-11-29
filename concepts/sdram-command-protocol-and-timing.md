---
slug: sdram-command-protocol-and-timing
name: "SDRAM command protocol and timing parameters"
subjects: [memory-technologies]
kind: protocol
layer: black_box
state: unseen
confirmed: true
source_confidence: conflicting
is_a: []
part_of: []
requires: ["[[Row and column addressing and the open row]]", "[[DRAM refresh]]"]
causes: []
neighbour: ["[[DDR signalling: strobe, double data rate and training]]", "[[Service, protocol and interface]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why the interface is a command protocol rather than an address bus: the array can only be driven in the row-sense-column-precharge rhythm, with fixed waits between the steps, and a synchronous device has no way to stretch a transaction, so the controller must issue each step as an explicit command on a clock edge and is itself responsible for never issuing the next step before the array can honour it; the protocol is the contract that makes the array's physics visible as a small command set with minimum spacings."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the controller talks to the memory in a few verbs, open this row, read this column, close the row, refresh, and must leave the right pauses between them'"
  - id: c2
    slot: mechanism
    text: "Explains a read as a command sequence with the cause of each wait: ACTIVATE with bank and row address starts the sense amplifiers; after tRCD (the sensing time, 13.75 ns on DDR4-3200) a READ with the column address can be issued; data appears CL cycles later (the CAS latency, the time to route the latched bits to the pins) as a burst of 8 words; a PRECHARGE, explicit or automatic, closes the row and after tRP the bank can be activated again; and REFRESH, issued every tREFI with no address, opens and closes the row chosen by the device's own counter."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what the timing numbers mean physically and why they do not scale with the clock: CL, tRCD and tRP are quoted in clocks (22-22-22 at DDR4-3200) but each is really about 13-14 ns of array time, sensing and equalising bit lines, which is why a faster speed grade simply has larger cycle counts; tRAS is the minimum time a row must stay open so that the write-back completes; and the module notation CL-tRCD-tRP-tRAS is read as the latency of a page hit, the extra cost of a page miss, and the cost of closing, respectively."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the utilisation consequence and the controller's levers: with every row miss costing tRP plus tRCD plus CL, a stream of random single accesses can leave the data bus idle most of the time (Drepper's example uses it two cycles in seven), so the controller reorders requests to hit open rows, interleaves banks so that one bank's activate overlaps another's burst, and postpones or pulls in refreshes within the 9 times tREFI window; the protocol permits all of this but guarantees nothing, because correctness is entirely the controller's duty."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: the commands are the externally visible form of [[Row and column addressing and the open row]] and [[DRAM refresh]]; below them the [[DDR signalling: strobe, double data rate and training]] layer decides how a command and its burst are physically carried; and in the vocabulary of [[Service, protocol and interface]] the controller and the device are peers running a protocol whose service to the processor is a flat, timing-free address space."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: m1
    text: "CAS latency is the total time from a memory request to data, so a lower CL number always means faster memory"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/micron-ddr4-datasheet.md
    source_confidence: solid
  - id: m2
    text: "the memory device checks the timing between commands and stalls the controller if it is too early"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/drepper-cpumemory.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A system moves from DDR4-2666 CL19 to DDR4-3200 CL22 modules and a latency-bound benchmark does not improve at all, while a streaming benchmark gains 20 percent. Explain both results from what the numbers describe physically."
  - lens: what_if
    text: "If a controller firmware bug issued the column command one clock earlier than the specified row-to-column delay, what would the device actually do, and what symptom would the system see?"
  - lens: why_not
    text: "Why does the interface expose row opening and closing as separate commands the controller must sequence, instead of accepting a full address and handling the row internally like a static memory does?"
---

# SDRAM command protocol and timing parameters

**In one breath.** SDRAM is not an address bus; it is a small command protocol where the controller tells the chip open this row, read that column, close the row, and those "CL-tRCD-tRP" numbers on the box are the minimum gaps between the commands.

**Why it exists.** The array only works in one rhythm: open a row, let it sense, pick columns, close it, with fixed waits between steps. A synchronous chip cannot stretch a transaction to buy time. So the controller sends each step as an explicit command on a clock edge, and it alone must never send the next step too early. The chip checks nothing. The protocol is the array's physics turned into a few commands with minimum spacings.

**How it works.** ACTIVATE with a bank and row starts the sense amplifiers. After the sensing time you send READ with a column. The data comes out a fixed number of cycles later, the CAS latency, as a burst of eight words. PRECHARGE, sent or automatic, closes the row, and after the precharge time the bank can open another. REFRESH carries no address; the chip opens and closes whatever row its own counter names. Mode-register writes set latencies and modes. These commands are the visible form of [[Row and column addressing and the open row]] and [[DRAM refresh]].

**Where it breaks.** The numbers look like clock counts but are really nanoseconds of array work, about 13-14 ns each on DDR4. A faster speed grade just quotes more cycles for the same time. So a lower CL alone does not mean faster memory. A row hit costs only the CAS latency; a row miss costs precharge plus sensing plus CAS, around 40 ns. A stream of random accesses can leave the data bus idle most of the time. Keeping it busy is the controller's job: reorder requests to hit open rows, overlap one bank's activate with another's burst, and slide refreshes within their slack. The protocol allows all of that and guarantees none of it.

**Nearest thing you already know.** In [[Service, protocol and interface]] terms the controller and chip are peers running a protocol, and the service to the processor is a flat, timing-free address space. Unlike most protocols, there is no handshake: the chip never says "not yet", so a timing bug is silent corruption, not a stall. Below it, [[DDR signalling: strobe, double data rate and training]] decides how commands and bursts are carried on the wires.

## Notes

DDR4-3200 example: 22-22-22 clocks, tRCD 13.75 ns. Module notation CL-tRCD-tRP-tRAS reads as page-hit latency, extra cost of a page miss, cost of closing, and the minimum open time for write-back. Drepper's random-access example uses the bus two cycles in seven. Refreshes may be postponed or pulled in within a 9 × tREFI window.

Source conflict: TI SPRACU1A says back-to-back accesses within a DDR4 bank group are faster than across groups; the Micron datasheet defines the short spacings (tRRD_S, tCCD_S) for different bank groups, so different groups are the faster case. The datasheet is followed; no criterion depends on it.

## Sources

- [Micron 8Gb DDR4 datasheet, Table 1, ACTIVATE, REFRESH](sources/memory-technologies/micron-ddr4-datasheet.md)
- [Drepper, 2.2.1 Read access protocol and 2.2.2 Precharge and activation](sources/memory-technologies/drepper-cpumemory.md)
- [Kim et al. ISCA 2014, Table 1](sources/memory-technologies/kim-isca14-rowhammer.md)
- [TI SPRACU1A, section 2.1](sources/memory-technologies/ti-spracu1-ddr4-layout.md)
- The bank-group spacing definitions are JESD79-4, as reproduced in the Micron datasheet.
