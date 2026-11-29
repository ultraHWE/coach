---
subject: memory-technologies
date: 2026-10-12
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: approved, note: "per-item decisions in 2026-10-12-memory-technologies.md"}
---

# Proposal: memory-technologies (Memory technologies: DRAM, SRAM and PSRAM)

Researcher proposal, 2026-10-12. 14 concepts, 67 links (18 cross-topic with `osi-model` and `internet-transport`), 15 cached sources under `sources/memory-technologies/`. Everything is `confirmed: false`; nothing is used for gating or scheduling until the user approves. No existing file under `concepts/` was modified; links from existing concepts to new ones live only in `inbox/links-memory-technologies.yaml`.

## Sources

Primary first: two silicon-vendor datasheets (Micron DDR4, AP Memory QSPI PSRAM), the Infineon HyperRAM datasheet, a TI application note, the ISCA 2014 row hammer paper, the Google field study abstract and the Espressif SDK guide; then Drepper's reference text, a UCSB lecture, an open textbook chapter, a vendor white paper and four Wikipedia articles as secondary material.

| file | title |
| --- | --- |
| sources/memory-technologies/ap-memory-aps6404l.md | AP Memory APS6404L-3SQR 64Mb QSPI PSRAM datasheet, Rev. 2.3, 30 April 2020 |
| sources/memory-technologies/dive-into-systems-memory-hierarchy.md | Dive into Systems (Matthews, Newhall, Webb), Chapter 11: Storage and the Memory Hierarchy (sections 11.1 The memory hierarchy, 11.2 Storage devices, 11.3 Locality) |
| sources/memory-technologies/drepper-cpumemory.md | Ulrich Drepper: What Every Programmer Should Know About Memory, Version 1.0, 21 November 2007 (sections 2.1 RAM types and 2.2 DRAM access technical details) |
| sources/memory-technologies/espressif-esp32s3-external-ram.md | Espressif ESP-IDF Programming Guide, ESP32-S3: Support for External RAM (and the ESP32 page of the same guide) |
| sources/memory-technologies/google-dram-errors-in-the-wild.md | Schroeder, Pinheiro, Weber: DRAM Errors in the Wild: A Large-Scale Field Study, SIGMETRICS 2009 (Google Research publication page, abstract) |
| sources/memory-technologies/infineon-hyperram-s27ks0642.md | Infineon S27KL0642/S27KS0642 HyperRAM (Self-Refresh DRAM) 3.0 V/1.8 V, 64-Mbit, Automotive-E Grade 1, preliminary datasheet 002-31332 Rev. **, 2021-03-22 |
| sources/memory-technologies/kim-isca14-rowhammer.md | Kim, Daly, Kim, Fallin, Lee, Lee, Wilkerson, Lai, Mutlu: Flipping Bits in Memory Without Accessing Them: An Experimental Study of DRAM Disturbance Errors, ISCA 2014 |
| sources/memory-technologies/micron-ddr4-datasheet.md | Micron 8Gb: x4, x8, x16 DDR4 SDRAM datasheet (MT40A2G4, MT40A1G8, MT40A512M16), Rev. L 9/17 |
| sources/memory-technologies/tezzaron-soft-errors.md | Tezzaron Semiconductor: Soft Errors in Electronic Memory - A White Paper, Version 1.1, 5 January 2004 |
| sources/memory-technologies/ti-spracu1-ddr4-layout.md | Texas Instruments SPRACU1A, AM64x/AM243x DDR Board Design and Layout Guidelines (application note), October 2020, revised June 2021 |
| sources/memory-technologies/ucsb-ece122a-lecture16-sram.md | Kaustav Banerjee, ECE 122A VLSI Principles, Lecture 16: 6-transistor CMOS SRAM cell, static noise margin, 3T DRAM (UC Santa Barbara, Fall 2023) |
| sources/memory-technologies/wikipedia-dram.md | Wikipedia: Dynamic random-access memory |
| sources/memory-technologies/wikipedia-ecc-memory.md | Wikipedia: ECC memory |
| sources/memory-technologies/wikipedia-memory-refresh.md | Wikipedia: Memory refresh |
| sources/memory-technologies/wikipedia-sram.md | Wikipedia: Static random-access memory |

Fetch notes: the tool caps verbatim quotes at 125 characters, so the Wikipedia, Dive into Systems and Espressif caches mix short quotes with paraphrase; the PDFs (Micron, AP Memory, Infineon, TI, Kim, Drepper, Tezzaron, UCSB) were downloaded and their text extracted with pdftotext, so those quotes are verbatim.

## Concepts

| slug | name | kind | layer | is-a | part-of | source confidence | criteria (must_not) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| memory-hierarchy | Memory hierarchy and the density-speed trade-off | principle | black_box | - | - | solid | 5 (2) |
| charge-storage-and-leakage | Charge as a leaky store | principle | black_box | - | memory-hierarchy | solid | 5 (2) |
| sram-6t-cell | SRAM: the six-transistor cell | component | black_box | - | memory-hierarchy | solid | 5 (2) |
| sram-static-noise-margin | Static noise margin: the SRAM cell's stability limit | trade_off | black_box | - | - | thin | 5 (2) |
| dram-1t1c-cell | DRAM: the one-transistor, one-capacitor cell | component | black_box | - | memory-hierarchy | solid | 5 (2) |
| dram-sense-amplifier-and-destructive-read | Sense amplifier, destructive read and write-back | mechanism | black_box | - | - | solid | 5 (2) |
| dram-refresh | DRAM refresh | mechanism | black_box | - | - | solid | 5 (2) |
| dram-row-and-column-addressing | Row and column addressing and the open row | mechanism | black_box | - | - | solid | 5 (2) |
| sdram-command-protocol-and-timing | SDRAM command protocol and timing parameters | protocol | black_box | - | - | conflicting | 5 (2) |
| ddr-signalling-and-training | DDR signalling: strobe, double data rate and training | interface | black_box | - | - | solid | 5 (2) |
| psram | PSRAM: DRAM behind an SRAM-like interface | component | black_box | - | memory-hierarchy | solid | 5 (2) |
| serial-psram-for-microcontrollers | Serial PSRAM for microcontrollers | interface | black_box | psram | - | solid | 5 (2) |
| soft-errors-and-ecc | Soft errors and ECC | failure_mode | black_box | - | - | conflicting | 5 (2) |
| row-hammer | Row hammer | failure_mode | black_box | - | - | solid | 5 (2) |

All 14 are `layer: black_box`, `state: unseen`, `subjects: [memory-technologies]`. Criteria sit in the four slots (problem, mechanism, limits, connection), five points each plus two `must_not` entries phrased as the wrong belief; every point carries a source path and a confidence flag; each concept has three sample prompts (scenario, what_if, why_not) checked against the quality gate (one idea, complete answer definable, maps to criteria, within the black-box layer, not yes/no, no key term given away). The `requires` graph including the confirmed edges in `links.yaml` is acyclic (93 edges checked by script; every new `requires` edge points from a new concept to a new or existing one, never the reverse).

### How the subject hangs together

- `memory-hierarchy` is the framing concept and the subject's root: it carries the density-versus-speed trade-off as a `principle`, requires `layering-and-abstraction`, and the two cell concepts, the leaky-store principle and `psram` are `part_of` it.
- `charge-storage-and-leakage` is the second principle (the capacitor as a leaky store); `dram-1t1c-cell`, `dram-refresh`, `soft-errors-and-ecc` and `row-hammer` all require it.
- SRAM: `sram-6t-cell` with `sram-static-noise-margin` as its stability limit (the only `thin` concept; see below).
- DRAM chain: `dram-1t1c-cell` -> `dram-sense-amplifier-and-destructive-read` -> (`dram-refresh`, `dram-row-and-column-addressing`) -> `sdram-command-protocol-and-timing` -> `ddr-signalling-and-training`.
- PSRAM: `psram` requires refresh and addressing (the two things it hides); `serial-psram-for-microcontrollers` is_a `psram`.
- Failure modes: `soft-errors-and-ecc` and `row-hammer`, neighbours of each other, both anchored on the cell and the leaky store; row hammer also requires refresh and addressing.

### Coverage against the brief

The requested coverage is met with two adjustments: the memory hierarchy and the density-speed principle are one concept (they are the same trade-off seen from two sides, and keeping them apart would have forced a fifteenth node); the static noise margin is its own concept rather than a limits point, because for a hardware engineer it is a self-contained interview item (butterfly curve, read versus hold margin, cell ratio, VDD/2 ceiling). Soft errors and ECC are one `failure_mode` concept with ECC as its mechanism slot.

## Links

67 proposed links in `inbox/links-memory-technologies.yaml` (ids `mt1`-`mt67`). `mt1`-`mt58` are the frontmatter links of the new files (including two `analogy` links whose targets are existing concepts, with `breaks_where`); `mt59`-`mt67` run from existing concepts to new ones (neighbour only).

| id | from | to | type (principle) | justification |
| --- | --- | --- | --- | --- |
| mt1 | memory-hierarchy | layering-and-abstraction | requires | the hierarchy only works because each level presents the same address abstraction while hiding a different technology; that idea comes first |
| mt2 | memory-hierarchy | sram-6t-cell | neighbour | the technology that fills the fast, small levels |
| mt3 | memory-hierarchy | dram-1t1c-cell | neighbour | the technology that fills the capacious, slow level |
| mt4 | memory-hierarchy | layering-and-abstraction | same_principle (layering-and-abstraction) | caches, main memory and storage each hide the level below behind the same byte-addressed interface, as layers hide the layer below |
| mt5 | charge-storage-and-leakage | memory-hierarchy | part_of | the subject's framing concept; the leaky store is the physics behind the dense end of the hierarchy |
| mt6 | charge-storage-and-leakage | dram-refresh | causes | leakage is the reason refresh exists and sets its period |
| mt7 | charge-storage-and-leakage | dram-1t1c-cell | neighbour | the cell is the principle made concrete |
| mt8 | sram-6t-cell | memory-hierarchy | part_of | the subject's framing concept; SRAM is the fast level |
| mt9 | sram-6t-cell | memory-hierarchy | requires | where SRAM is used and why follows from the cost-per-bit trade-off |
| mt10 | sram-6t-cell | dram-1t1c-cell | neighbour | the opposite design choice for a bit: active latch against passive charge |
| mt11 | sram-6t-cell | dram-sense-amplifier-and-destructive-read | neighbour | the DRAM sense amplifier is the same cross-coupled inverter pair, shared per row instead of built per bit |
| mt12 | sram-6t-cell | dram-1t1c-cell | same_principle (memory-hierarchy) | both cells sit on the same density-versus-speed curve, buying one with the transistors that would give the other |
| mt13 | sram-static-noise-margin | sram-6t-cell | requires | the margin is a property of the 6T latch and its access transistors |
| mt14 | sram-static-noise-margin | soft-errors-and-ecc | neighbour | noise margin for a latch and critical charge for a capacitor cell both say how large a disturbance flips a bit |
| mt15 | dram-1t1c-cell | memory-hierarchy | part_of | the subject's framing concept; DRAM is the capacious level |
| mt16 | dram-1t1c-cell | charge-storage-and-leakage | requires | every cost of the cell follows from storing a bit as leaking charge |
| mt17 | dram-1t1c-cell | memory-hierarchy | requires | why the cell is optimised for cost per bit rather than speed |
| mt18 | dram-1t1c-cell | dram-sense-amplifier-and-destructive-read | causes | the tiny, destructively read charge is why a per-row amplifier with write-back must exist |
| mt19 | dram-1t1c-cell | sram-6t-cell | neighbour | the opposite design choice for a bit |
| mt20 | dram-sense-amplifier-and-destructive-read | dram-1t1c-cell | requires | the amplifier exists to read the cell; the cell comes first |
| mt21 | dram-sense-amplifier-and-destructive-read | dram-row-and-column-addressing | causes | the row latched in the amplifiers is what makes an open row possible |
| mt22 | dram-sense-amplifier-and-destructive-read | sram-6t-cell | neighbour | same cross-coupled latch, used once per row instead of once per bit |
| mt23 | dram-refresh | dram-sense-amplifier-and-destructive-read | requires | a refresh is an activate and precharge; it reuses the sensing and write-back mechanism |
| mt24 | dram-refresh | charge-storage-and-leakage | requires | the period and the temperature rule follow from the leakage physics |
| mt25 | dram-refresh | psram | neighbour | PSRAM is the case where refresh is taken over inside the chip |
| mt26 | dram-refresh | row-hammer | neighbour | the refresh interval is the window within which hammering must do its damage |
| mt27 | dram-refresh | retransmission-timeout | analogy | both periodically re-send or re-write to counter loss on a timer -- breaks where: retransmission is triggered by evidence of loss, a missing acknowledgement, and resends only what was lost; refresh is blind and periodic, rewriting every row whether or not it has decayed, because a decaying cell gives no signal until it is already wrong |
| mt28 | dram-row-and-column-addressing | dram-1t1c-cell | requires | the array organisation is built from the cell |
| mt29 | dram-row-and-column-addressing | dram-sense-amplifier-and-destructive-read | requires | the open row lives in the sense amplifiers |
| mt30 | dram-row-and-column-addressing | sdram-command-protocol-and-timing | neighbour | the command set is the externally visible form of the row-column-precharge rhythm |
| mt31 | sdram-command-protocol-and-timing | dram-row-and-column-addressing | requires | ACTIVATE, READ and PRECHARGE are the row and column steps given names and spacings |
| mt32 | sdram-command-protocol-and-timing | dram-refresh | requires | REFRESH is the one command owed on a clock; its period comes from refresh |
| mt33 | sdram-command-protocol-and-timing | ddr-signalling-and-training | neighbour | the layer below, which carries the commands and bursts as signals |
| mt34 | sdram-command-protocol-and-timing | service-protocol-interface | neighbour | controller and device are peers running a protocol whose service to the processor is a flat, timing-free address space; the OSI vocabulary applies directly |
| mt35 | ddr-signalling-and-training | sdram-command-protocol-and-timing | requires | the signalling carries the command protocol; what a burst and a command are comes first |
| mt36 | ddr-signalling-and-training | physical-layer | neighbour | the DDR PHY is the physical layer of the memory channel: bits to signals, medium-specific rules isolated behind a trained interface |
| mt37 | ddr-signalling-and-training | serial-psram-for-microcontrollers | neighbour | the low-pin-count opposite: a slow serial clock instead of prefetch, strobes and training |
| mt38 | ddr-signalling-and-training | layering-and-abstraction | same_principle (layering-and-abstraction) | training isolates board-specific timing so that the command protocol above is independent of the medium, as the physical layer does for a data link |
| mt39 | psram | memory-hierarchy | part_of | the subject's framing concept; PSRAM sits between on-chip SRAM and a full DRAM channel |
| mt40 | psram | dram-refresh | requires | what the device hides is refresh; the chip-select bound is derived from the refresh period |
| mt41 | psram | dram-row-and-column-addressing | requires | the wait cycles and page limits are a row open seen from outside |
| mt42 | psram | sram-6t-cell | neighbour | the interface it imitates |
| mt43 | psram | dram-refresh | neighbour | refresh is the hidden duty that leaks through as a latency bound |
| mt44 | psram | layering-and-abstraction | same_principle (layering-and-abstraction) | a DRAM array wrapped in an SRAM contract is a layer hiding its medium; the abstraction leaks only as a burst bound |
| mt45 | serial-psram-for-microcontrollers | psram | is_a | a serial PSRAM is a PSRAM with a QSPI, OPI or HyperBus interface |
| mt46 | serial-psram-for-microcontrollers | psram | requires | the hidden refresh and its burst bound apply unchanged |
| mt47 | serial-psram-for-microcontrollers | memory-hierarchy | requires | the device is usable only behind the host cache; the locality argument is the hierarchy's |
| mt48 | serial-psram-for-microcontrollers | ddr-signalling-and-training | neighbour | the pin-rich opposite at the other end of the bandwidth scale |
| mt49 | serial-psram-for-microcontrollers | data-link-layer | neighbour | the transaction format (opcode, address, wait cycles, payload, delimited by chip-select) is the framing function a data link layer performs over a raw bit pipe |
| mt50 | soft-errors-and-ecc | dram-1t1c-cell | requires | a strike flips the cell by exceeding its critical charge; the cell comes first |
| mt51 | soft-errors-and-ecc | charge-storage-and-leakage | requires | a soft error is an instant loss of the stored charge |
| mt52 | soft-errors-and-ecc | row-hammer | neighbour | the deliberate, multi-bit relative that SECDED does not stop |
| mt53 | soft-errors-and-ecc | sram-static-noise-margin | neighbour | the SRAM counterpart of critical charge |
| mt54 | soft-errors-and-ecc | transport-checksum | analogy | both add redundancy to detect corruption of data they cannot trust -- breaks where: a checksum only detects and relies on the sender to retransmit, and it guards data in flight; a stored word has no sender to ask again, so ECC must carry enough redundancy to repair in place (8 check bits per 64) and still cannot see errors beyond its design distance |
| mt55 | row-hammer | dram-row-and-column-addressing | requires | the lever is word-line toggling, which is what an activation does |
| mt56 | row-hammer | dram-refresh | requires | the attack is a race against the refresh interval |
| mt57 | row-hammer | charge-storage-and-leakage | requires | hammering accelerates the normal leakage of neighbouring cells |
| mt58 | row-hammer | soft-errors-and-ecc | neighbour | same symptom, a wrong bit, from a software-triggered cause instead of radiation |
| mt59 | physical-layer | ddr-signalling-and-training | neighbour | a concrete physical layer the user designs: the DDR PHY turns commands into signals and isolates medium-specific timing |
| mt60 | service-protocol-interface | sdram-command-protocol-and-timing | neighbour | a hardware instance of the service, protocol and interface triad: pins, command set, flat address space |
| mt61 | transport-checksum | soft-errors-and-ecc | neighbour | the stored-data cousin: redundancy that must repair in place because there is no sender to retransmit |
| mt62 | data-link-layer | serial-psram-for-microcontrollers | neighbour | a serial memory transaction delimited by chip-select is framing over a raw bit pipe |
| mt63 | layering-and-abstraction | memory-hierarchy | neighbour | the memory system's instance of the principle: each level hides a technology behind the same interface |
| mt64 | layering-and-abstraction | psram | neighbour | a single-chip instance of the principle: a DRAM array behind an SRAM contract |
| mt65 | retransmission-timeout | dram-refresh | neighbour | both counter loss by re-sending or re-writing on a timer; refresh is blind and periodic, retransmission is triggered by a missing acknowledgement |
| mt66 | sliding-window-flow-control | dram-refresh | neighbour | the JEDEC rule allowing up to eight refreshes to be postponed or pulled in within 9 x tREFI is a bounded credit over a periodic obligation, a window in the same sense |
| mt67 | head-of-line-blocking | dram-refresh | neighbour | a request to a refreshing bank waits up to tRFC behind an unrelated operation; same symptom, different mechanism |

## Cross-topic links

18 links join this subject to `osi-model` or `internet-transport`. The real dependencies and shared principles:

- **Physical layer <-> DDR signalling** (`mt36`, `mt59`): the DDR PHY is the physical layer of the memory channel; the brief asked for a PHY to be tied to the physical layer. The high-speed design subject does not exist yet; `ddr-signalling-and-training` names it as the connection point in criterion c5 and in its Notes.
- **Layering and abstraction** (`mt1`, `mt4`, `mt38`, `mt44`, `mt63`, `mt64`): the memory hierarchy, the trained PHY and PSRAM are each an instance of a layer hiding its medium; `same_principle` links carry `principle: layering-and-abstraction`.
- **Service, protocol and interface <-> SDRAM command protocol** (`mt34`, `mt60`): controller and device are peers running a protocol; the OSI triad applies directly.
- **Data link layer <-> serial PSRAM** (`mt49`, `mt62`): the chip-select-delimited transaction (opcode, address, wait cycles, payload) is framing over a raw bit pipe, as the brief's example suggests.
- **Transport checksum <-> soft errors and ECC** (`mt54` analogy, `mt61`): redundancy against corruption; the analogy breaks where ECC must repair in place without a sender.
- **Retransmission timeout <-> DRAM refresh** (`mt27` analogy, `mt65`): both re-send or re-write on a timer; refresh is blind and periodic, retransmission is evidence-driven.
- Two weaker neighbour links the user may well reject: `mt66` (sliding window <-> the JEDEC refresh-posting window of up to eight postponed refreshes within 9 x tREFI) and `mt67` (head-of-line blocking <-> a request stalled behind a refreshing bank). They are offered because the brief asked for flow-control and window connections where they exist; the mechanisms differ and only the shape is shared.

| id | from | to | type | justification |
| --- | --- | --- | --- | --- |
| mt1 | memory-hierarchy | layering-and-abstraction | requires | the hierarchy only works because each level presents the same address abstraction while hiding a different technology; that idea comes first |
| mt4 | memory-hierarchy | layering-and-abstraction | same_principle | caches, main memory and storage each hide the level below behind the same byte-addressed interface, as layers hide the layer below |
| mt27 | dram-refresh | retransmission-timeout | analogy | both periodically re-send or re-write to counter loss on a timer |
| mt34 | sdram-command-protocol-and-timing | service-protocol-interface | neighbour | controller and device are peers running a protocol whose service to the processor is a flat, timing-free address space; the OSI vocabulary applies directly |
| mt36 | ddr-signalling-and-training | physical-layer | neighbour | the DDR PHY is the physical layer of the memory channel: bits to signals, medium-specific rules isolated behind a trained interface |
| mt38 | ddr-signalling-and-training | layering-and-abstraction | same_principle | training isolates board-specific timing so that the command protocol above is independent of the medium, as the physical layer does for a data link |
| mt44 | psram | layering-and-abstraction | same_principle | a DRAM array wrapped in an SRAM contract is a layer hiding its medium; the abstraction leaks only as a burst bound |
| mt49 | serial-psram-for-microcontrollers | data-link-layer | neighbour | the transaction format (opcode, address, wait cycles, payload, delimited by chip-select) is the framing function a data link layer performs over a raw bit pipe |
| mt54 | soft-errors-and-ecc | transport-checksum | analogy | both add redundancy to detect corruption of data they cannot trust |
| mt59 | physical-layer | ddr-signalling-and-training | neighbour | a concrete physical layer the user designs: the DDR PHY turns commands into signals and isolates medium-specific timing |
| mt60 | service-protocol-interface | sdram-command-protocol-and-timing | neighbour | a hardware instance of the service, protocol and interface triad: pins, command set, flat address space |
| mt61 | transport-checksum | soft-errors-and-ecc | neighbour | the stored-data cousin: redundancy that must repair in place because there is no sender to retransmit |
| mt62 | data-link-layer | serial-psram-for-microcontrollers | neighbour | a serial memory transaction delimited by chip-select is framing over a raw bit pipe |
| mt63 | layering-and-abstraction | memory-hierarchy | neighbour | the memory system's instance of the principle: each level hides a technology behind the same interface |
| mt64 | layering-and-abstraction | psram | neighbour | a single-chip instance of the principle: a DRAM array behind an SRAM contract |
| mt65 | retransmission-timeout | dram-refresh | neighbour | both counter loss by re-sending or re-writing on a timer; refresh is blind and periodic, retransmission is triggered by a missing acknowledgement |
| mt66 | sliding-window-flow-control | dram-refresh | neighbour | the JEDEC rule allowing up to eight refreshes to be postponed or pulled in within 9 x tREFI is a bounded credit over a periodic obligation, a window in the same sense |
| mt67 | head-of-line-blocking | dram-refresh | neighbour | a request to a refreshing bank waits up to tRFC behind an unrelated operation; same symptom, different mechanism |

## What could not be sourced well

- **Static noise margin** (`sram-static-noise-margin`, `thin`): the construction and its dependencies rest on one set of university slides (UCSB ECE 122A, following Rabaey). The defining paper, Seevinck, List and Lohstroh, IEEE JSSC 1987, is paywalled; the Calhoun and Chandrakasan ESSCIRC 2005 slides have moved off their host. A second open source would raise it to solid.
- **Soft errors** (`soft-errors-and-ecc`, `conflicting`): Baumann's IEEE Design & Test 2005 survey is paywalled, so the physics comes from the 2004 Tezzaron white paper (dated, vendor) and the Wikipedia ECC article. The Tezzaron claim that hard errors are about 2 percent of memory errors conflicts with the Google field study's finding that hard errors dominate; the concept body names the disagreement and attributes it to different measurements (accelerated tests versus fleet logs).
- **SDRAM command protocol** (`conflicting` on one detail): TI SPRACU1A states that same-bank-group accesses are the faster case in DDR4; the Micron datasheet (JESD79-4) defines the short spacings for different bank groups. The datasheet is followed; no criterion depends on it. The JEDEC standard itself requires a login and could not be cached; the Micron datasheet, which states compliance with JESD79-4, stands in for it.
- **HyperRAM**: the English S27KS0641 datasheet was not reachable (Mouser mirror blocked, Infineon serves only CN/JA translations of that revision); the current S27KS0642 English preliminary datasheet of the same family was cached instead and carries the same refresh and tCSM rules.
- **AP Memory PSRAM**: the vendor's own download links were not fetchable; the PJRC-hosted Rev. 2.3 (2020) was used. Newer revisions (2.7, 2024) exist and may differ in the extended-temperature tCEM figure.
- **Google field study**: only the abstract is cached (the publication page); the per-DIMM age and utilisation findings are not used.
- **Memory hierarchy**: no Hennessy and Patterson text is openly available; Drepper and the Dive into Systems textbook carry the cost and locality argument, which is enough for a black-box concept.

## Suggested merges and reclassifications

- No merge with an existing concept is suggested: nothing in `osi-model` or `internet-transport` covers a memory technology, and the overlaps (layering, framing, checksums, timers, windows) are handled as cross-topic links, not duplicates.
- Within this proposal, if the user wants fewer than 14 nodes, the natural folds are `sram-static-noise-margin` into the limits slot of `sram-6t-cell` (its c4 already points there) and `serial-psram-for-microcontrollers` into `psram` (keeping the ESP32 cache material as a limits point).
- `memory-hierarchy` is typed `principle` because it carries the density-speed trade-off; if the user prefers the trade-off as a separate `principle` node, `memory-hierarchy` would become a `design_pattern` and the three `same_principle` links that name it as the principle (`mt12`) would move.

## What to do next

Approve, reject or change each concept and link in `graph-reviews/2026-10-12-memory-technologies.md`; the agent then flips `confirmed` on the approved concept files, appends approved links to `links.yaml` with fresh `l` ids, and runs `coach graph check`.
