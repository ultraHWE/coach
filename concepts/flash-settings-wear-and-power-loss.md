---
slug: flash-settings-wear-and-power-loss
name: "Storing settings in flash: write granularity, wear and power loss"
subjects: [embedded-firmware]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The memory map and memory-mapped registers as the API]]"]
causes: []
neighbour: ["[[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]]", "[[Memory hierarchy and the density-speed trade-off]]", "[[Faults, asserts, reset causes and post-mortem without a console]]", "[[A check matched to its error model: parity, checksum, CRC and ECC each catch what their own medium breaks]]"]
same_principle: ["[[A check matched to its error model: parity, checksum, CRC and ECC each catch what their own medium breaks]]"]
analogy:
  - target: "[[An append-only log or write-ahead journal in a database]]"
    breaks_where: "the database journal exists for crash consistency on a disk that can be rewritten in place; the flash journal exists for a medium that cannot rewrite a byte at all, only clear whole pages a limited number of times, so the log is also the wear-levelling scheme and the page erase count is the device's lifetime"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the three properties of flash that make 'save the settings' a design problem rather than a write call: a bit can be programmed from 1 to 0 but only returned to 1 by erasing a whole page (Zephyr's example part has 1024-byte pages), programming is only allowed in aligned write blocks, and every page tolerates a limited number of erases ('each page can be erased about 20,000 times'), so a setting rewritten in place every minute would wear out its page in two weeks, and a power loss in the middle of an erase or a write leaves a page in an undefined state that a naive reader will trust."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-power-management-and-flash-storage.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'you cannot overwrite a byte, only erase a big block, and each block only survives a few thousand erases, so you write new versions one after another and clean up rarely'"
  - id: c2
    slot: mechanism
    text: "Explains the journaling design that answers all three at once: records are appended to a sector as id-data pairs, 'elements are appended to a sector until storage space in the sector is exhausted', then the next sector is erased and any live record whose latest copy lives only in the sector about to be reclaimed is copied forward, so writes spread over every sector (wear levelling by rotation) and the latest record for an id is found by scanning; each record is written data first, then an 8-byte metadata entry with a CRC that 'only ensures that a write has been completed', so a record cut off by power loss has no valid metadata and 'is ignored during initialization'; and one sector is always kept empty so the copy-forward has somewhere to go."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-power-management-and-flash-storage.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the arithmetic and the remaining traps: expected life in minutes is SECTOR_COUNT times SECTOR_SIZE times PAGE_ERASES divided by (writes per minute times (data size plus 8)), so Zephyr's example of a 4-byte value written every minute across two 1 kB sectors gives about 6.5 years, and the levers are more or larger sectors and fewer writes (NVS skips a write when the value is unchanged); a store that is nearly full erases constantly, so free space must be reserved; the metadata CRC does not protect the data itself unless a data CRC is enabled; internal flash is often also the code memory, so a write stalls instruction fetch or needs code running from RAM and an erase of tens of milliseconds is a hard real-time disruption; and a bootloader's state must survive the same hazards, which is why MCUboot writes its swap status as independently padded single-byte records."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/mcuboot-design.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: flash is a region of [[The memory map and memory-mapped registers as the API]] with the density and erase economics of [[Memory hierarchy and the density-speed trade-off]]; the same append-and-erase discipline underlies the image slots and swap status of [[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]]; a crash record saved to flash for [[Faults, asserts, reset causes and post-mortem without a console]] uses the same store; and the CRC that marks a complete write is a check chosen for a specific failure, the torn write, which is the principle in [[A check matched to its error model: parity, checksum, CRC and ECC each catch what their own medium breaks]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-power-management-and-flash-storage.md
    source_confidence: solid
  - id: m1
    text: "'a setting can be updated in place in flash the way a variable is updated in RAM'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/zephyr-power-management-and-flash-storage.md
    source_confidence: solid
  - id: m2
    text: "'a CRC over a stored record proves the record is the latest version of the setting'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/zephyr-power-management-and-flash-storage.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A battery-powered meter stores its running total to internal flash every ten seconds by erasing and rewriting the same page, and units in the field begin losing their totals after about a year. Explain what has happened to the page, how a different layout would have changed the lifetime, and what the meter should do about power loss during a write."
  - lens: what_if
    text: "If a flash part allowed rewriting individual bytes in place but kept its erase-count limit, which parts of a journaling store would still be needed and which could go?"
  - lens: why_not
    text: "Why not keep settings in RAM backed by a small battery, or in an external EEPROM, instead of building a journal on the microcontroller's own flash?"
---

# Storing settings in flash: write granularity, wear and power loss

**In one breath.** You cannot overwrite a setting in flash. You append a new copy, erase old pages only when you must, and make sure a write cut off by a power loss is ignored.

**Why it exists.** Flash has three awkward rules. Writing can turn a bit from 1 to 0, but only erasing a whole page turns it back. Writes go in aligned blocks. And each page survives a limited number of erases, around 20,000 on Zephyr's example part. Rewrite a setting in place every minute and its page is dead in about two weeks. Lose power mid-erase or mid-write and the page is left in a state a naive reader will happily trust.

**How it works.** The answer is a journal. Records go one after another into a sector. When it fills, the next sector is erased, and any live record whose only copy sits in the sector about to be reclaimed is copied forward. Writes rotate over every sector, which is the wear levelling. Reading means scanning for the latest copy of an id. Each record is written data first, then a small metadata entry with a CRC that says "this write finished". A record torn by power loss has no valid entry and is skipped at start-up. One sector stays empty so the copy-forward always has room.

**Where it breaks.** Lifetime is sectors times sector size times erases per page, divided by bytes written per minute. Zephyr's example, a 4-byte value every minute over two 1 kB sectors, lasts about 6.5 years. The levers are more or bigger sectors and fewer writes, such as skipping unchanged values. A nearly full store erases constantly, so keep free space. The metadata CRC proves the write finished, not that the data is right or that it is the latest version. Internal flash usually holds your code too, so an erase can stall execution for tens of milliseconds. And [[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]] has to survive the same hazards with its own state.

**Nearest thing you already know.** It is a write-ahead log in a database. The analogy stops at the medium: a database journals for crash safety on a disk that can rewrite in place, while flash cannot rewrite a byte at all, so the log is also the wear-levelling scheme and the erase count is the device's lifetime.

## Notes

The page and erase figures, the append and copy-forward algorithm, the metadata CRC and the lifetime formula are from Zephyr's NVS documentation; MCUboot writes its swap status as independently padded single-byte records for the same reason. The code-fetch stall during an internal flash write is standard datasheet behaviour without a cached vendor source.

## Sources

- [Zephyr: Non-Volatile Storage (NVS), flash wear](sources/embedded-firmware/zephyr-power-management-and-flash-storage.md)
- [MCUboot design: swap status, reset recovery](sources/embedded-firmware/mcuboot-design.md)
