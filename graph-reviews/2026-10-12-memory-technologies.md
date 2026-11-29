---
subject: memory-technologies
date: '2026-10-12'
trigger: add-subject
decisions:
- kind: concept
  what: memory-hierarchy
  decision: approved
  note: Memory hierarchy and the density-speed trade-off (principle, solid)
- kind: concept
  what: charge-storage-and-leakage
  decision: approved
  note: Charge as a leaky store (principle, solid)
- kind: concept
  what: sram-6t-cell
  decision: approved
  note: 'SRAM: the six-transistor cell (component, solid)'
- kind: concept
  what: sram-static-noise-margin
  decision: approved
  note: 'Static noise margin: the SRAM cell''s stability limit (trade_off, thin)'
- kind: concept
  what: dram-1t1c-cell
  decision: approved
  note: 'DRAM: the one-transistor, one-capacitor cell (component, solid)'
- kind: concept
  what: dram-sense-amplifier-and-destructive-read
  decision: approved
  note: Sense amplifier, destructive read and write-back (mechanism, solid)
- kind: concept
  what: dram-refresh
  decision: approved
  note: DRAM refresh (mechanism, solid)
- kind: concept
  what: dram-row-and-column-addressing
  decision: approved
  note: Row and column addressing and the open row (mechanism, solid)
- kind: concept
  what: sdram-command-protocol-and-timing
  decision: approved
  note: SDRAM command protocol and timing parameters (protocol, conflicting)
- kind: concept
  what: ddr-signalling-and-training
  decision: approved
  note: 'DDR signalling: strobe, double data rate and training (interface, solid)'
- kind: concept
  what: psram
  decision: approved
  note: 'PSRAM: DRAM behind an SRAM-like interface (component, solid)'
- kind: concept
  what: serial-psram-for-microcontrollers
  decision: approved
  note: Serial PSRAM for microcontrollers (interface, solid)
- kind: concept
  what: soft-errors-and-ecc
  decision: approved
  note: Soft errors and ECC (failure_mode, conflicting)
- kind: concept
  what: row-hammer
  decision: approved
  note: Row hammer (failure_mode, solid)
- kind: link
  what: mt1 memory-hierarchy requires layering-and-abstraction
  decision: approved
  note: cross-topic
- kind: link
  what: mt2 memory-hierarchy neighbour sram-6t-cell
  decision: approved
- kind: link
  what: mt3 memory-hierarchy neighbour dram-1t1c-cell
  decision: approved
- kind: link
  what: mt4 memory-hierarchy same_principle layering-and-abstraction
  decision: approved
  note: cross-topic
- kind: link
  what: mt5 charge-storage-and-leakage part_of memory-hierarchy
  decision: approved
- kind: link
  what: mt6 charge-storage-and-leakage causes dram-refresh
  decision: approved
- kind: link
  what: mt7 charge-storage-and-leakage neighbour dram-1t1c-cell
  decision: approved
- kind: link
  what: mt8 sram-6t-cell part_of memory-hierarchy
  decision: approved
- kind: link
  what: mt9 sram-6t-cell requires memory-hierarchy
  decision: approved
- kind: link
  what: mt10 sram-6t-cell neighbour dram-1t1c-cell
  decision: approved
- kind: link
  what: mt11 sram-6t-cell neighbour dram-sense-amplifier-and-destructive-read
  decision: approved
- kind: link
  what: mt12 sram-6t-cell same_principle dram-1t1c-cell
  decision: approved
- kind: link
  what: mt13 sram-static-noise-margin requires sram-6t-cell
  decision: approved
- kind: link
  what: mt14 sram-static-noise-margin neighbour soft-errors-and-ecc
  decision: approved
- kind: link
  what: mt15 dram-1t1c-cell part_of memory-hierarchy
  decision: approved
- kind: link
  what: mt16 dram-1t1c-cell requires charge-storage-and-leakage
  decision: approved
- kind: link
  what: mt17 dram-1t1c-cell requires memory-hierarchy
  decision: approved
- kind: link
  what: mt18 dram-1t1c-cell causes dram-sense-amplifier-and-destructive-read
  decision: approved
- kind: link
  what: mt19 dram-1t1c-cell neighbour sram-6t-cell
  decision: approved
- kind: link
  what: mt20 dram-sense-amplifier-and-destructive-read requires dram-1t1c-cell
  decision: approved
- kind: link
  what: mt21 dram-sense-amplifier-and-destructive-read causes dram-row-and-column-addressing
  decision: approved
- kind: link
  what: mt22 dram-sense-amplifier-and-destructive-read neighbour sram-6t-cell
  decision: approved
- kind: link
  what: mt23 dram-refresh requires dram-sense-amplifier-and-destructive-read
  decision: approved
- kind: link
  what: mt24 dram-refresh requires charge-storage-and-leakage
  decision: approved
- kind: link
  what: mt25 dram-refresh neighbour psram
  decision: approved
- kind: link
  what: mt26 dram-refresh neighbour row-hammer
  decision: approved
- kind: link
  what: mt27 dram-refresh analogy retransmission-timeout
  decision: rejected
  note: analogies stay as text in the concept file
- kind: link
  what: mt28 dram-row-and-column-addressing requires dram-1t1c-cell
  decision: approved
- kind: link
  what: mt29 dram-row-and-column-addressing requires dram-sense-amplifier-and-destructive-read
  decision: approved
- kind: link
  what: mt30 dram-row-and-column-addressing neighbour sdram-command-protocol-and-timing
  decision: approved
- kind: link
  what: mt31 sdram-command-protocol-and-timing requires dram-row-and-column-addressing
  decision: approved
- kind: link
  what: mt32 sdram-command-protocol-and-timing requires dram-refresh
  decision: approved
- kind: link
  what: mt33 sdram-command-protocol-and-timing neighbour ddr-signalling-and-training
  decision: approved
- kind: link
  what: mt34 sdram-command-protocol-and-timing neighbour service-protocol-interface
  decision: approved
  note: cross-topic
- kind: link
  what: mt35 ddr-signalling-and-training requires sdram-command-protocol-and-timing
  decision: approved
- kind: link
  what: mt36 ddr-signalling-and-training neighbour physical-layer
  decision: approved
  note: cross-topic
- kind: link
  what: mt37 ddr-signalling-and-training neighbour serial-psram-for-microcontrollers
  decision: approved
- kind: link
  what: mt38 ddr-signalling-and-training same_principle layering-and-abstraction
  decision: approved
  note: cross-topic
- kind: link
  what: mt39 psram part_of memory-hierarchy
  decision: approved
- kind: link
  what: mt40 psram requires dram-refresh
  decision: approved
- kind: link
  what: mt41 psram requires dram-row-and-column-addressing
  decision: approved
- kind: link
  what: mt42 psram neighbour sram-6t-cell
  decision: approved
- kind: link
  what: mt43 psram neighbour dram-refresh
  decision: approved
- kind: link
  what: mt44 psram same_principle layering-and-abstraction
  decision: approved
  note: cross-topic
- kind: link
  what: mt45 serial-psram-for-microcontrollers is_a psram
  decision: approved
- kind: link
  what: mt46 serial-psram-for-microcontrollers requires psram
  decision: approved
- kind: link
  what: mt47 serial-psram-for-microcontrollers requires memory-hierarchy
  decision: approved
- kind: link
  what: mt48 serial-psram-for-microcontrollers neighbour ddr-signalling-and-training
  decision: approved
- kind: link
  what: mt49 serial-psram-for-microcontrollers neighbour data-link-layer
  decision: approved
  note: cross-topic
- kind: link
  what: mt50 soft-errors-and-ecc requires dram-1t1c-cell
  decision: approved
- kind: link
  what: mt51 soft-errors-and-ecc requires charge-storage-and-leakage
  decision: approved
- kind: link
  what: mt52 soft-errors-and-ecc neighbour row-hammer
  decision: approved
- kind: link
  what: mt53 soft-errors-and-ecc neighbour sram-static-noise-margin
  decision: approved
- kind: link
  what: mt54 soft-errors-and-ecc analogy transport-checksum
  decision: rejected
  note: analogies stay as text in the concept file
- kind: link
  what: mt55 row-hammer requires dram-row-and-column-addressing
  decision: approved
- kind: link
  what: mt56 row-hammer requires dram-refresh
  decision: approved
- kind: link
  what: mt57 row-hammer requires charge-storage-and-leakage
  decision: approved
- kind: link
  what: mt58 row-hammer neighbour soft-errors-and-ecc
  decision: approved
- kind: link
  what: mt59 physical-layer neighbour ddr-signalling-and-training
  decision: approved
  note: cross-topic
- kind: link
  what: mt60 service-protocol-interface neighbour sdram-command-protocol-and-timing
  decision: approved
  note: cross-topic
- kind: link
  what: mt61 transport-checksum neighbour soft-errors-and-ecc
  decision: approved
  note: cross-topic
- kind: link
  what: mt62 data-link-layer neighbour serial-psram-for-microcontrollers
  decision: approved
  note: cross-topic
- kind: link
  what: mt63 layering-and-abstraction neighbour memory-hierarchy
  decision: approved
  note: cross-topic
- kind: link
  what: mt64 layering-and-abstraction neighbour psram
  decision: approved
  note: cross-topic
- kind: link
  what: mt65 retransmission-timeout neighbour dram-refresh
  decision: approved
  note: cross-topic
- kind: link
  what: mt66 sliding-window-flow-control neighbour dram-refresh
  decision: approved
  note: cross-topic
- kind: link
  what: mt67 head-of-line-blocking neighbour dram-refresh
  decision: approved
  note: cross-topic
- kind: merge
  what: sram-static-noise-margin into sram-6t-cell (optional fold)
  decision: rejected
  note: only if the user wants fewer nodes; otherwise keep as its own interview item kept as the researcher recommended; blanket
    approval 2026-10-12
- kind: merge
  what: serial-psram-for-microcontrollers into psram (optional fold)
  decision: rejected
  note: only if the user wants fewer nodes kept as the researcher recommended; blanket approval 2026-10-12
- kind: orphan
  what: 'none: every new concept has at least one requires or part_of that resolves'
  decision: approved
added:
- charge-storage-and-leakage
- ddr-signalling-and-training
- dram-1t1c-cell
- dram-refresh
- dram-row-and-column-addressing
- dram-sense-amplifier-and-destructive-read
- memory-hierarchy
- psram
- row-hammer
- sdram-command-protocol-and-timing
- serial-psram-for-microcontrollers
- soft-errors-and-ecc
- sram-6t-cell
- sram-static-noise-margin
merged: []
relinked:
- l236
- l237
- l238
- l239
- l240
- l241
- l242
- l243
- l244
- l245
- l246
- l247
- l248
- l249
- l250
- l251
- l252
- l253
- l254
- l255
- l256
- l257
- l258
- l259
- l260
- l261
- l262
- l263
- l264
- l265
- l266
- l267
- l268
- l269
- l270
- l271
- l272
- l273
- l274
- l275
- l276
- l277
- l278
- l279
- l280
- l281
- l282
- l283
- l284
- l285
- l286
- l287
- l288
- l289
- l290
- l291
- l292
- l293
- l294
- l295
- l296
- l297
- l298
- l299
- l300
moved: []
cross_topic_links:
- l236
- l239
- l268
- l270
- l272
- l278
- l283
- l292
- l293
- l294
- l295
- l296
- l297
- l298
- l299
- l300
---

# Graph review: memory-technologies (2026-10-12)

Trigger: a new subject was researched. The proposal is `inbox/proposal-memory-technologies.md`; the per-item decisions below are `deferred` until the user decides, after which the agent flips them and fills `added`, `merged`, `relinked`, `moved` and `cross_topic_links`.

## Whole-graph re-check

- **Duplicates to merge.** None found against the 42 confirmed concepts: the existing graph covers the OSI model and Internet transport and has no memory node. Within the proposal, two optional folds are listed (static noise margin into the SRAM cell; serial PSRAM into PSRAM) for a user who wants fewer nodes.
- **Links in both directions.** 58 links come from the new files' frontmatter; 9 run from existing concepts (`physical-layer`, `service-protocol-interface`, `transport-checksum`, `data-link-layer`, `layering-and-abstraction` x2, `retransmission-timeout`, `sliding-window-flow-control`, `head-of-line-blocking`) to new ones, all `neighbour`. Approving a reverse link means the existing concept's frontmatter gains an entry; the researcher did not edit any existing file.
- **Cross-topic same-principle links.** Three, all naming `layering-and-abstraction` as the principle (`mt4` memory hierarchy, `mt38` DDR PHY, `mt44` PSRAM), plus one inside the subject (`mt12` SRAM cell <-> DRAM cell, principle `memory-hierarchy`).
- **Classification tree.** `memory-hierarchy` is proposed as the subject root (`part_of` target for the two cells, the leaky-store principle and PSRAM), mirroring `osi-reference-model` and `tcp-ip-model` for the earlier subjects. No existing concept should move.
- **Orphans.** None: every new concept has at least one `requires` or `part_of` that resolves to a file, and every new concept has at least one inbound link from another new concept.
- **Cycles.** The `requires` graph with the 71 confirmed edges plus the 22 proposed ones is acyclic (checked by script).
- **Open connection point.** `ddr-signalling-and-training` names a future high-speed design subject (signal integrity, eyes, reflections) in its connection criterion; nothing links there yet.

## Proposals: concepts

- **memory-hierarchy** (principle, solid): Memory hierarchy and the density-speed trade-off. Decision: ______
- **charge-storage-and-leakage** (principle, solid): Charge as a leaky store. Decision: ______
- **sram-6t-cell** (component, solid): SRAM: the six-transistor cell. Decision: ______
- **sram-static-noise-margin** (trade_off, thin): Static noise margin: the SRAM cell's stability limit. Decision: ______
- **dram-1t1c-cell** (component, solid): DRAM: the one-transistor, one-capacitor cell. Decision: ______
- **dram-sense-amplifier-and-destructive-read** (mechanism, solid): Sense amplifier, destructive read and write-back. Decision: ______
- **dram-refresh** (mechanism, solid): DRAM refresh. Decision: ______
- **dram-row-and-column-addressing** (mechanism, solid): Row and column addressing and the open row. Decision: ______
- **sdram-command-protocol-and-timing** (protocol, conflicting): SDRAM command protocol and timing parameters. Decision: ______
- **ddr-signalling-and-training** (interface, solid): DDR signalling: strobe, double data rate and training. Decision: ______
- **psram** (component, solid): PSRAM: DRAM behind an SRAM-like interface. Decision: ______
- **serial-psram-for-microcontrollers** (interface, solid): Serial PSRAM for microcontrollers. Decision: ______
- **soft-errors-and-ecc** (failure_mode, conflicting): Soft errors and ECC. Decision: ______
- **row-hammer** (failure_mode, solid): Row hammer. Decision: ______

## Proposals: links

- `mt1` memory-hierarchy requires layering-and-abstraction: the hierarchy only works because each level presents the same address abstraction while hiding a different technology; that idea comes first. Decision: ______
- `mt2` memory-hierarchy neighbour sram-6t-cell: the technology that fills the fast, small levels. Decision: ______
- `mt3` memory-hierarchy neighbour dram-1t1c-cell: the technology that fills the capacious, slow level. Decision: ______
- `mt4` memory-hierarchy same_principle layering-and-abstraction: caches, main memory and storage each hide the level below behind the same byte-addressed interface, as layers hide the layer below. Decision: ______
- `mt5` charge-storage-and-leakage part_of memory-hierarchy: the subject's framing concept; the leaky store is the physics behind the dense end of the hierarchy. Decision: ______
- `mt6` charge-storage-and-leakage causes dram-refresh: leakage is the reason refresh exists and sets its period. Decision: ______
- `mt7` charge-storage-and-leakage neighbour dram-1t1c-cell: the cell is the principle made concrete. Decision: ______
- `mt8` sram-6t-cell part_of memory-hierarchy: the subject's framing concept; SRAM is the fast level. Decision: ______
- `mt9` sram-6t-cell requires memory-hierarchy: where SRAM is used and why follows from the cost-per-bit trade-off. Decision: ______
- `mt10` sram-6t-cell neighbour dram-1t1c-cell: the opposite design choice for a bit: active latch against passive charge. Decision: ______
- `mt11` sram-6t-cell neighbour dram-sense-amplifier-and-destructive-read: the DRAM sense amplifier is the same cross-coupled inverter pair, shared per row instead of built per bit. Decision: ______
- `mt12` sram-6t-cell same_principle dram-1t1c-cell: both cells sit on the same density-versus-speed curve, buying one with the transistors that would give the other. Decision: ______
- `mt13` sram-static-noise-margin requires sram-6t-cell: the margin is a property of the 6T latch and its access transistors. Decision: ______
- `mt14` sram-static-noise-margin neighbour soft-errors-and-ecc: noise margin for a latch and critical charge for a capacitor cell both say how large a disturbance flips a bit. Decision: ______
- `mt15` dram-1t1c-cell part_of memory-hierarchy: the subject's framing concept; DRAM is the capacious level. Decision: ______
- `mt16` dram-1t1c-cell requires charge-storage-and-leakage: every cost of the cell follows from storing a bit as leaking charge. Decision: ______
- `mt17` dram-1t1c-cell requires memory-hierarchy: why the cell is optimised for cost per bit rather than speed. Decision: ______
- `mt18` dram-1t1c-cell causes dram-sense-amplifier-and-destructive-read: the tiny, destructively read charge is why a per-row amplifier with write-back must exist. Decision: ______
- `mt19` dram-1t1c-cell neighbour sram-6t-cell: the opposite design choice for a bit. Decision: ______
- `mt20` dram-sense-amplifier-and-destructive-read requires dram-1t1c-cell: the amplifier exists to read the cell; the cell comes first. Decision: ______
- `mt21` dram-sense-amplifier-and-destructive-read causes dram-row-and-column-addressing: the row latched in the amplifiers is what makes an open row possible. Decision: ______
- `mt22` dram-sense-amplifier-and-destructive-read neighbour sram-6t-cell: same cross-coupled latch, used once per row instead of once per bit. Decision: ______
- `mt23` dram-refresh requires dram-sense-amplifier-and-destructive-read: a refresh is an activate and precharge; it reuses the sensing and write-back mechanism. Decision: ______
- `mt24` dram-refresh requires charge-storage-and-leakage: the period and the temperature rule follow from the leakage physics. Decision: ______
- `mt25` dram-refresh neighbour psram: PSRAM is the case where refresh is taken over inside the chip. Decision: ______
- `mt26` dram-refresh neighbour row-hammer: the refresh interval is the window within which hammering must do its damage. Decision: ______
- `mt27` dram-refresh analogy retransmission-timeout: both periodically re-send or re-write to counter loss on a timer. Decision: ______
- `mt28` dram-row-and-column-addressing requires dram-1t1c-cell: the array organisation is built from the cell. Decision: ______
- `mt29` dram-row-and-column-addressing requires dram-sense-amplifier-and-destructive-read: the open row lives in the sense amplifiers. Decision: ______
- `mt30` dram-row-and-column-addressing neighbour sdram-command-protocol-and-timing: the command set is the externally visible form of the row-column-precharge rhythm. Decision: ______
- `mt31` sdram-command-protocol-and-timing requires dram-row-and-column-addressing: ACTIVATE, READ and PRECHARGE are the row and column steps given names and spacings. Decision: ______
- `mt32` sdram-command-protocol-and-timing requires dram-refresh: REFRESH is the one command owed on a clock; its period comes from refresh. Decision: ______
- `mt33` sdram-command-protocol-and-timing neighbour ddr-signalling-and-training: the layer below, which carries the commands and bursts as signals. Decision: ______
- `mt34` sdram-command-protocol-and-timing neighbour service-protocol-interface: controller and device are peers running a protocol whose service to the processor is a flat, timing-free address space; the OSI vocabulary applies directly. Decision: ______
- `mt35` ddr-signalling-and-training requires sdram-command-protocol-and-timing: the signalling carries the command protocol; what a burst and a command are comes first. Decision: ______
- `mt36` ddr-signalling-and-training neighbour physical-layer: the DDR PHY is the physical layer of the memory channel: bits to signals, medium-specific rules isolated behind a trained interface. Decision: ______
- `mt37` ddr-signalling-and-training neighbour serial-psram-for-microcontrollers: the low-pin-count opposite: a slow serial clock instead of prefetch, strobes and training. Decision: ______
- `mt38` ddr-signalling-and-training same_principle layering-and-abstraction: training isolates board-specific timing so that the command protocol above is independent of the medium, as the physical layer does for a data link. Decision: ______
- `mt39` psram part_of memory-hierarchy: the subject's framing concept; PSRAM sits between on-chip SRAM and a full DRAM channel. Decision: ______
- `mt40` psram requires dram-refresh: what the device hides is refresh; the chip-select bound is derived from the refresh period. Decision: ______
- `mt41` psram requires dram-row-and-column-addressing: the wait cycles and page limits are a row open seen from outside. Decision: ______
- `mt42` psram neighbour sram-6t-cell: the interface it imitates. Decision: ______
- `mt43` psram neighbour dram-refresh: refresh is the hidden duty that leaks through as a latency bound. Decision: ______
- `mt44` psram same_principle layering-and-abstraction: a DRAM array wrapped in an SRAM contract is a layer hiding its medium; the abstraction leaks only as a burst bound. Decision: ______
- `mt45` serial-psram-for-microcontrollers is_a psram: a serial PSRAM is a PSRAM with a QSPI, OPI or HyperBus interface. Decision: ______
- `mt46` serial-psram-for-microcontrollers requires psram: the hidden refresh and its burst bound apply unchanged. Decision: ______
- `mt47` serial-psram-for-microcontrollers requires memory-hierarchy: the device is usable only behind the host cache; the locality argument is the hierarchy's. Decision: ______
- `mt48` serial-psram-for-microcontrollers neighbour ddr-signalling-and-training: the pin-rich opposite at the other end of the bandwidth scale. Decision: ______
- `mt49` serial-psram-for-microcontrollers neighbour data-link-layer: the transaction format (opcode, address, wait cycles, payload, delimited by chip-select) is the framing function a data link layer performs over a raw bit pipe. Decision: ______
- `mt50` soft-errors-and-ecc requires dram-1t1c-cell: a strike flips the cell by exceeding its critical charge; the cell comes first. Decision: ______
- `mt51` soft-errors-and-ecc requires charge-storage-and-leakage: a soft error is an instant loss of the stored charge. Decision: ______
- `mt52` soft-errors-and-ecc neighbour row-hammer: the deliberate, multi-bit relative that SECDED does not stop. Decision: ______
- `mt53` soft-errors-and-ecc neighbour sram-static-noise-margin: the SRAM counterpart of critical charge. Decision: ______
- `mt54` soft-errors-and-ecc analogy transport-checksum: both add redundancy to detect corruption of data they cannot trust. Decision: ______
- `mt55` row-hammer requires dram-row-and-column-addressing: the lever is word-line toggling, which is what an activation does. Decision: ______
- `mt56` row-hammer requires dram-refresh: the attack is a race against the refresh interval. Decision: ______
- `mt57` row-hammer requires charge-storage-and-leakage: hammering accelerates the normal leakage of neighbouring cells. Decision: ______
- `mt58` row-hammer neighbour soft-errors-and-ecc: same symptom, a wrong bit, from a software-triggered cause instead of radiation. Decision: ______
- `mt59` physical-layer neighbour ddr-signalling-and-training: a concrete physical layer the user designs: the DDR PHY turns commands into signals and isolates medium-specific timing. Decision: ______
- `mt60` service-protocol-interface neighbour sdram-command-protocol-and-timing: a hardware instance of the service, protocol and interface triad: pins, command set, flat address space. Decision: ______
- `mt61` transport-checksum neighbour soft-errors-and-ecc: the stored-data cousin: redundancy that must repair in place because there is no sender to retransmit. Decision: ______
- `mt62` data-link-layer neighbour serial-psram-for-microcontrollers: a serial memory transaction delimited by chip-select is framing over a raw bit pipe. Decision: ______
- `mt63` layering-and-abstraction neighbour memory-hierarchy: the memory system's instance of the principle: each level hides a technology behind the same interface. Decision: ______
- `mt64` layering-and-abstraction neighbour psram: a single-chip instance of the principle: a DRAM array behind an SRAM contract. Decision: ______
- `mt65` retransmission-timeout neighbour dram-refresh: both counter loss by re-sending or re-writing on a timer; refresh is blind and periodic, retransmission is triggered by a missing acknowledgement. Decision: ______
- `mt66` sliding-window-flow-control neighbour dram-refresh: the JEDEC rule allowing up to eight refreshes to be postponed or pulled in within 9 x tREFI is a bounded credit over a periodic obligation, a window in the same sense. Decision: ______
- `mt67` head-of-line-blocking neighbour dram-refresh: a request to a refreshing bank waits up to tRFC behind an unrelated operation; same symptom, different mechanism. Decision: ______

## Proposals: merges and reclassifications

- Optional fold: `sram-static-noise-margin` into the limits slot of `sram-6t-cell`. Justification: fewer nodes; cost: loses a self-contained interview item. Decision: ______
- Optional fold: `serial-psram-for-microcontrollers` into `psram`. Justification: fewer nodes; cost: the ESP32 cache-mapping material becomes a limits point. Decision: ______
- Optional retyping: `memory-hierarchy` from `principle` to `design_pattern` if the user wants the density-speed trade-off as a separate `principle` node. Decision: ______

## Source-quality flags for the user

- `sram-static-noise-margin` is `thin` (one lecture-note source; Seevinck 1987 paywalled).
- `soft-errors-and-ecc` is `conflicting` (Tezzaron 2004 versus Google 2009 on whether hard or soft errors dominate; named in the body).
- `sdram-command-protocol-and-timing` is `conflicting` on one detail (TI versus Micron on which bank-group spacing is shorter; datasheet followed, no criterion depends on it).

## Decisions (2026-10-12)

Applied under the user's blanket approval: every concept and every non-analogy link confirmed; merges and moves kept as the researcher recommended; analogy links kept as text in the concept files.
