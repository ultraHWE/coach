---
slug: memory-map-and-memory-mapped-registers
name: "The memory map and memory-mapped registers as the API"
subjects: [embedded-firmware]
kind: interface
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Firmware: a program with no operating system underneath]]", "[[The microcontroller as a system]]"]
causes: []
neighbour: ["[[GPIO and pin multiplexing]]", "[[Memory hierarchy and the density-speed trade-off]]", "[[SRAM: the six-transistor cell]]", "[[volatile, compiler reordering and memory barriers]]", "[[The cross toolchain and the linker script as the placement of code and data]]"]
same_principle: []
analogy:
  - target: "[[A REST API where every endpoint is a fixed URL and the request is a GET or a PUT]]"
    breaks_where: "a register read can have side effects (reading a data register pops the receive FIFO, reading a status register may clear it), a write can be ignored or trigger hardware the moment it lands, and nothing validates the request, so a wrong address is not a 404 but silent corruption or a bus fault"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem and the design that answers it: a microcontroller has no device files, drivers or system calls, so the program needs a way to command peripherals with the instructions it already has, and the answer is to give every peripheral control, status and data register an address in the same flat space as flash and SRAM, so that configuring a timer or reading a UART byte is a load or a store to a known address (the Cortex-M map reserves 0x40000000 to 0x5FFFFFFF for peripherals, 0x20000000 for SRAM and 0x0 for code, and the vendor's datasheet fills in each block)."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the hardware's knobs and dials are just addresses; write a number there and the pin goes high'"
  - id: c2
    slot: mechanism
    text: "Explains how a register access differs from a memory access and why that matters to the compiler and the core: the Arm memory model classes the peripheral region as Device memory, meaning accesses have side effects, must not be cached or merged, and are kept in order relative to each other, which the core enforces by memory type while the compiler must be told separately through volatile that the value at an address can change behind its back or that a read must not be optimised away; the vendor header files are nothing more than named pointers to these addresses with bit-field masks, and a HAL is a layer of functions over the same stores."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where the model bites: a register is not a variable, so reading it twice can give two answers and reading it once can consume data (a receive register pops the FIFO) or clear a flag; a write may take effect only after the bus transaction completes, which can be after the next instruction has started, so clearing an interrupt flag at the end of a handler needs a barrier or a read-back or the handler re-enters; and the address space is flat and unprotected, so a pointer bug that lands in the peripheral block reprograms hardware rather than faulting (unless an MPU is configured), which is why GCC warns that volatile bit-fields are unwise for hardware and vendors publish register-level errata."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/gcc-manual-volatiles.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: the map is the software view of [[The microcontroller as a system]] and is made real by the vendor's SRAM, flash and peripheral blocks from [[Memory hierarchy and the density-speed trade-off]]; [[GPIO and pin multiplexing]] is the simplest register API (a direction register, an output register, an input register); the correct way to touch it in C is [[volatile, compiler reordering and memory barriers]]; and the same map, written down as MEMORY regions, is what [[The cross toolchain and the linker script as the placement of code and data]] uses to decide where code and data live."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/gnu-ld-linker-scripts-and-picolibc-linking.md
    source_confidence: solid
  - id: m1
    text: "'a memory-mapped register behaves like a global variable: reading it just returns the last value written'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/gcc-manual-volatiles.md
    source_confidence: solid
  - id: m2
    text: "'writing to a peripheral register that does not exist raises an error the program can catch'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A driver reads a UART status register, sees the data-ready bit, then reads the data register, and occasionally gets a byte that is not the one the status announced. The code has no threads. Give two hypotheses rooted in how registers differ from memory and the cheapest check for each."
  - lens: what_if
    text: "If a microcontroller exposed its peripherals through a system-call interface instead of addresses, what would firmware gain and what would it lose, in cost and in latency?"
  - lens: why_not
    text: "Why not let the compiler treat peripheral registers exactly like variables and simply tell programmers to be careful about ordering?"
---

# The memory map and memory-mapped registers as the API

**In one breath.** On a microcontroller, talking to hardware means reading and writing fixed addresses. The peripherals' registers sit in the same address space as flash and RAM, and that map is your whole hardware API.

**Why it exists.** There are no device files, no drivers from an OS, no system calls. The program needs to command a timer or read a UART with the instructions it already has. So every peripheral's control, status and data registers get an address in one flat space next to flash and SRAM. Configuring a timer is a store; reading a byte is a load. The core's map reserves blocks for code, SRAM and peripherals, and the vendor's datasheet fills in each block.

**How it works.** Write a bit to a direction register and a pin becomes an output; [[GPIO and pin multiplexing]] is the simplest case. Read a data register and a byte leaves the UART's receive queue. The vendor's header files are just named pointers to these addresses plus bit masks. A HAL is a layer of functions over the same stores. The core treats the peripheral region as device memory: accesses have side effects, are never cached or merged, and stay in order. The compiler knows none of that unless you tell it with volatile, as in [[volatile, compiler reordering and memory barriers]].

**Where it breaks.** A register is not a variable. Read it twice and you can get two answers. Read it once and you may consume data or clear a flag. A write may only land after the next instruction has started, so clearing an interrupt flag at the end of a handler needs a barrier or a read-back, or the handler fires again. The space is flat and unprotected: a pointer bug that lands in the peripheral block reprograms hardware instead of faulting, unless an MPU is set up. That is also why GCC warns against volatile bit-fields for hardware, and why vendors publish register errata.

**Nearest thing you already know.** It is a REST API with fixed endpoints: GET reads state, PUT changes it. The analogy stops at side effects and validation: a read can consume data or clear a flag, a write can act at once or be silently ignored, and a wrong address gets no 404, only silent corruption or a bus fault.

## Notes

The address ranges (code at 0x0, SRAM at 0x20000000, peripherals from 0x40000000) and memory types come from the Arm user guide, the compiler's view from the GCC manual, and the link to the linker's MEMORY regions from the binutils manual. Read-twice and consume-on-read are standard datasheet behaviour (UART and FIFO registers), stated as general practice rather than from one cached datasheet.

## Sources

- [Cortex-M4 Devices Generic User Guide: memory model and ordering](sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md)
- [GCC manual: when is a volatile object accessed](sources/embedded-firmware/gcc-manual-volatiles.md)
- [GNU ld: MEMORY command](sources/embedded-firmware/gnu-ld-linker-scripts-and-picolibc-linking.md)
