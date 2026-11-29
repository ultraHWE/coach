---
slug: serial-psram-for-microcontrollers
name: "Serial PSRAM for microcontrollers"
subjects: [memory-technologies]
kind: interface
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: ["[[PSRAM: DRAM behind an SRAM-like interface]]"]
part_of: []
requires: ["[[PSRAM: DRAM behind an SRAM-like interface]]", "[[Memory hierarchy and the density-speed trade-off]]"]
causes: []
neighbour: ["[[DDR signalling: strobe, double data rate and training]]", "[[Data link layer]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why a microcontroller takes its RAM over a few serial pins: the chip has a few hundred kilobytes of on-die SRAM at most, a parallel DRAM channel would need dozens of pins, a PHY, training and a controller it cannot afford, while the same quad or octal SPI bus already used for the flash can carry a pseudo-static memory with 8 to 12 signals, no refresh duty and no training, so megabytes of RAM arrive at the cost of latency and bandwidth rather than of pins and silicon."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/espressif-esp32s3-external-ram.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the microcontroller borrows a big slow memory over the same thin cable it uses for its flash, and keeps a small fast copy of whatever it is using'"
  - id: c2
    slot: mechanism
    text: "Explains the transaction and what each part covers: chip-select falls, the host clocks an opcode (Fast Read Quad EBh) and a 24-bit address, then a fixed number of wait cycles (6 on the AP Memory part; a latency count of one or two on HyperRAM, doubled when the device flags a pending refresh on RWDS) during which the DRAM row opens, then data streams at 4 or 8 bits per clock, on both edges for the DDR HyperBus (up to 400 MB/s at 200 MHz), wrapping within a burst or running linearly across the open page, until chip-select rises and ends the burst, which is the moment the device is free to refresh."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/ap-memory-aps6404l.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains how the host hides the slowness and where it fails: the microcontroller maps the device into its address space behind the same cache used for flash, so variables with locality run at nearly internal-RAM speed, but a working set above the cache (over 32 KB on ESP32) falls back to raw serial speed and evicts cached code, the memory becomes inaccessible whenever the flash cache is disabled (a flash write) because the two share the controller, and DMA descriptors and task stacks must stay in internal RAM for the same reason; the hierarchy's illusion is only as deep as the cache."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/espressif-esp32s3-external-ram.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the electrical and timing rules that come with the simplicity: the memory and the flash must run from the same I/O voltage (1.8 V or 3.3 V) because they share the bus and the wrong pairing damages a chip; the host must raise chip-select before the maximum chip-select-low time (8 us on the AP Memory part at 85 C, 4 us on HyperRAM) and so must split long DMA bursts; bursts that cross the 1 KB internal page are limited to 84 MHz instead of 133 MHz; and at 120 MHz octal operation the timing margins are small enough that the vendor restricts it, which is the point where the pin-cheap link starts to need the calibration it was meant to avoid."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/ap-memory-aps6404l.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: this is the microcontroller form of [[PSRAM: DRAM behind an SRAM-like interface]], sitting in the [[Memory hierarchy and the density-speed trade-off]] behind the on-chip cache; it is the low-pin-count opposite of [[DDR signalling: strobe, double data rate and training]], giving up prefetch, strobes and training for a slow clock; and its transaction format, an opcode and address delimited by chip-select with wait cycles before payload, is the framing function that the [[Data link layer]] performs over a raw bit pipe."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/infineon-hyperram-s27ks0642.md
    source_confidence: solid
  - id: m1
    text: "once mapped into the address space, external serial RAM behaves exactly like internal SRAM for every kind of data"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/espressif-esp32s3-external-ram.md
    source_confidence: solid
  - id: m2
    text: "the wait cycles after the address are there to let the serial bus settle, not because of anything inside the memory"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/ap-memory-aps6404l.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A firmware engineer moves a 200 KB audio buffer from internal RAM to the external serial memory and the audio task starts missing deadlines, although a small lookup table moved the same way runs at full speed. Explain the difference from how the host reaches the external device."
  - lens: what_if
    text: "If the microcontroller lost its cache in front of the external memory, which of the current restrictions would disappear, which would become worse, and what would the average access cost become for code with good locality?"
  - lens: why_not
    text: "Why does the host accept several dead clock cycles after every address instead of the device returning data immediately, as a static memory on the same bus would?"
---

# Serial PSRAM for microcontrollers

**In one breath.** When a microcontroller needs megabytes of RAM, you hang a PSRAM chip on the same quad or octal SPI bus as the flash. You pay in latency and bandwidth instead of pins and silicon.

**Why it exists.** A microcontroller has a few hundred kilobytes of on-chip SRAM at most. A parallel DRAM channel would need dozens of pins, a PHY, training and a controller the chip cannot afford. The serial flash bus is already there. Put a [[PSRAM: DRAM behind an SRAM-like interface]] on it and you get megabytes over 8 to 12 signals, with no refresh duty and no training.

**How it works.** Chip-select falls. The host clocks out an opcode and a 24-bit address. Then come a fixed number of wait cycles; those are the DRAM row opening inside the chip, not the bus settling. On HyperRAM the wait doubles when the chip flags a pending refresh. Then data streams at 4 or 8 bits per clock, on both edges for HyperBus, until chip-select rises. The host maps the whole device into its address space behind the cache it already uses for flash, so data with good locality runs at nearly internal-RAM speed. That is the [[Memory hierarchy and the density-speed trade-off]] working at small scale.

**Where it breaks.** The illusion is only as deep as the cache. A working set bigger than the cache falls to raw serial speed and evicts your cached code. When the flash cache is switched off, during a flash write, the RAM disappears too, because both share the controller. That is why DMA descriptors and task stacks must stay in internal RAM. The hidden refresh shows through as a maximum chip-select-low time, so long DMA bursts must be split. Bursts that cross the internal page run at a lower clock. The PSRAM and the flash must share an I/O voltage, or you damage a chip. At the top clock rates vendors restrict operation: the cheap link starts needing the calibration it was meant to avoid.

**Nearest thing you already know.** It is the low-pin-count opposite of [[DDR signalling: strobe, double data rate and training]]: no prefetch, no strobes, no training, just a slow clock. Its transaction, opcode and address framed by chip-select with wait cycles before the payload, is the framing job a [[Data link layer]] does over a raw bit pipe. The comparison stops at the wait cycles: they are not protocol overhead but the far end physically opening a row.

## Notes

Numbers from the AP Memory APS6404L (QSPI, 64 Mb), Infineon HyperRAM S27KS0642 (octal DDR, 64 Mb) and the Espressif ESP32/ESP32-S3 guides: Fast Read Quad is opcode EBh; 6 wait cycles on the AP part, a latency count of one or two on HyperRAM; HyperBus up to 400 MB/s at 200 MHz; on ESP32, working sets over 32 KB fall to raw serial speed; chip-select-low limit 8 µs (AP, 85 C) and 4 µs (HyperRAM); page-crossing bursts limited to 84 MHz instead of 133 MHz on a 1 KB page; I/O at 1.8 V or 3.3 V; 120 MHz octal operation restricted. Other vendors (ISSI, Winbond, Micron) differ in detail, not in mechanism.

## Sources

- [AP Memory APS6404L datasheet](sources/memory-technologies/ap-memory-aps6404l.md)
- [Infineon HyperRAM S27KS0642 datasheet](sources/memory-technologies/infineon-hyperram-s27ks0642.md)
- [Espressif: Support for External RAM (ESP32-S3 and ESP32)](sources/memory-technologies/espressif-esp32s3-external-ram.md)
