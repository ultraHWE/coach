---
slug: psram
name: "PSRAM: DRAM behind an SRAM-like interface"
subjects: [memory-technologies]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[Memory hierarchy and the density-speed trade-off]]"]
requires: ["[[DRAM refresh]]", "[[Row and column addressing and the open row]]"]
causes: []
neighbour: ["[[SRAM: the six-transistor cell]]", "[[DRAM refresh]]"]
same_principle: ["[[Layering and abstraction]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the gap it fills: a small system wants megabytes of RAM, which only a capacitor cell can give cheaply, but cannot afford a DRAM controller that schedules activates, precharges and refreshes, so the device puts the refresh counter, the timer and the row logic on the DRAM die and presents the host with the static memory's contract, address in, data out, nothing owed on a clock; the device is more exactly a DRAM array with a built-in controller than a new kind of cell."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/infineon-hyperram-s27ks0642.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it is leaky-bucket memory that tops itself up, so the outside world can treat it as if it never leaked'"
  - id: c2
    slot: mechanism
    text: "Explains how the hiding works: internal refresh logic walks the rows on its own timer whenever the host is not accessing the array, and because a row cannot be refreshed while a host burst holds it open, the device either inserts a refresh at the start of the next transaction, signalling the extra latency on a strobe pin (HyperRAM drives RWDS high to double the initial latency), or relies on the host never holding chip-select low longer than a bound so that a pending refresh can always slip into the gap between bursts."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/infineon-hyperram-s27ks0642.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the cost of the hidden refresh and derives the number: the array still needs 8,192 rows refreshed in 64 ms at 85 C, one every 7.8 us, so the maximum chip-select-low time tCSM is set to half of that, about 4 us, to guarantee that a longest-possible burst starting just before a refresh is due cannot make the device miss one; the host must split longer transfers, the limit shrinks as temperature rises (1 us at 125 C), and a burst that overruns it does not fail loudly but lets a row decay, which is why the AP Memory datasheet warns that not raising chip-enable in time will block internal refresh operations and cause memory failure."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/infineon-hyperram-s27ks0642.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains what is not hidden: the access latency is still a DRAM row open, so the serial command carries wait cycles (6 to 8 on a QSPI part) or an initial latency count, crossing an internal page costs more and lowers the allowed clock (84 MHz instead of 133 MHz for bursts that cross a 1 KB page), the standby current rises with temperature because the self-refresh runs faster, and the latency of any single access is not deterministic because a refresh may be inserted in front of it; the device is static only in its contract, not in its timing."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/ap-memory-aps6404l.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: the device wraps [[DRAM refresh]] and [[Row and column addressing and the open row]] inside the package and exposes the interface of [[SRAM: the six-transistor cell]], which is [[Layering and abstraction]] applied to one chip, the hidden layer leaking through only as a latency bound and a burst limit; its microcontroller form is [[Serial PSRAM for microcontrollers]], and it occupies the slot in the [[Memory hierarchy and the density-speed trade-off]] between on-chip SRAM and a full DRAM channel."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/wikipedia-dram.md
    source_confidence: solid
  - id: m1
    text: "PSRAM uses a different, non-leaking cell that needs no refresh at all"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/wikipedia-memory-refresh.md
    source_confidence: solid
  - id: m2
    text: "because refresh is internal, the host may hold a burst open for as long as it likes"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/ap-memory-aps6404l.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A product using an external pseudo-static memory works for months, then a firmware update that streams large DMA blocks in one transaction starts corrupting data, but only in a hot enclosure. Reason from how the device keeps its data to what the update broke and why temperature exposes it."
  - lens: what_if
    text: "If the device were made to refresh rows during a host burst instead of only between bursts, what would it have to add internally, and what would change for the host about latency and the chip-select rule?"
  - lens: why_not
    text: "Why not simply put a full DRAM controller into every microcontroller and use an ordinary DRAM die, since the controller logic is small compared with the array?"
---

# PSRAM: DRAM behind an SRAM-like interface

**In one breath.** PSRAM is ordinary DRAM with its own little controller on the die, so a microcontroller can treat it like static RAM: address in, data out, nothing owed on a clock.

**Why it exists.** A small system wants megabytes of RAM. Only the capacitor cell gives that cheaply. But a small chip cannot afford a full DRAM controller scheduling activates, precharges and refreshes. So the vendor moves the refresh counter, the timer and the row logic onto the memory die and shows the host the contract of [[SRAM: the six-transistor cell]]. It is not a new kind of cell; it is a DRAM array with a built-in controller.

**How it works.** The device runs [[DRAM refresh]] on its own timer, walking the rows whenever the host leaves the array alone. The catch is that it cannot refresh a row while your burst holds the array open. Parts solve this one of two ways. Some insert the refresh at the start of the next transaction and tell you on a strobe pin that this one will take longer. Others rely on you never holding chip-select low longer than a set bound, so a pending refresh can always slip into the gap.

**Where it breaks.** That bound comes straight from DRAM physics. The array still needs a row refreshed every 7.8 µs, so the maximum chip-select-low time is half that, about 4 µs, and it shrinks as the part gets hotter. Longer transfers must be split. Overrun the limit and nothing fails loudly; a row just decays. The latency is not hidden either. Every access is still a row open from [[Row and column addressing and the open row]], so commands carry wait cycles, crossing an internal page costs more, standby current climbs with temperature, and any single access may land behind a refresh. It is static in its contract, not in its timing.

**Nearest thing you already know.** It is [[Layering and abstraction]] inside one package, like a managed runtime hiding garbage collection. The edge is the same as a GC pause: the hidden work leaks out as latency, plus a burst limit you must obey or lose data.

## Notes

Example numbers: chip-select-low limit about 4 µs at 85 C and 1 µs at 125 C; QSPI parts use 6 to 8 wait cycles; bursts that cross a 1 KB page drop the clock from 133 MHz to 84 MHz. HyperRAM drives RWDS high to double the initial latency when a refresh is pending. Wikipedia and older Micron CellularRAM literature describe parallel-bus PSRAM with hidden refresh; the mechanism here comes from two current serial parts, the ones the user will meet. The microcontroller form is [[Serial PSRAM for microcontrollers]]; it sits in the [[Memory hierarchy and the density-speed trade-off]] between on-chip SRAM and a full DRAM channel.

## Sources

- [Infineon HyperRAM S27KS0642 datasheet, general description and section 6 (tCSM)](sources/memory-technologies/infineon-hyperram-s27ks0642.md)
- [AP Memory APS6404L datasheet, introduction, command termination, timing](sources/memory-technologies/ap-memory-aps6404l.md)
- [Wikipedia: Dynamic random-access memory, Pseudostatic RAM](sources/memory-technologies/wikipedia-dram.md)
- [Wikipedia: Memory refresh](sources/memory-technologies/wikipedia-memory-refresh.md)
