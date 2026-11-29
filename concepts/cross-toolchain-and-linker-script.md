---
slug: cross-toolchain-and-linker-script
name: "The cross toolchain and the linker script as the placement of code and data"
subjects: [embedded-firmware]
kind: tool
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The memory map and memory-mapped registers as the API]]"]
causes: []
neighbour: ["[[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]", "[[Startup: from the reset vector to main()]]", "[[No heap, or a bounded one: static allocation against fragmentation]]", "[[Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI]]"]
same_principle: []
analogy:
  - target: "[[A deployment manifest that says which artefact goes on which host with how much memory]]"
    breaks_where: "a manifest is read by an orchestrator at deploy time and can be changed without rebuilding; the linker script is consumed at build time, bakes absolute addresses into every branch and pointer, and a wrong region is not a failed deploy but a program that runs from the wrong place or overwrites its own stack"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why firmware needs a placement step that a hosted program does not: with no loader, no virtual memory and no relocation at run time, every function and variable must be given its final absolute address at build time, and the build must know the chip's real memory regions (flash at one origin, SRAM at another, each with a fixed length) so that code lands in non-volatile memory, variables land in RAM and nothing is placed where there is no memory; the linker script is the file that describes that mapping (GNU ld: 'the main purpose of the linker script is to describe how the sections in the input files should be mapped into the output file, and to control the memory layout of the output file')."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/gnu-ld-linker-scripts-and-picolibc-linking.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the compiler on your laptop produces Arm code, and a text file tells the linker which bytes go into flash and which into RAM'"
  - id: c2
    slot: mechanism
    text: "Explains how the pieces fit: a cross compiler running on the host emits object files for the target instruction set; the linker script's MEMORY command names the regions with origin and length, SECTIONS assigns input sections (.text, .rodata, .data, .bss, the vector table) to them, and the location counter hands out addresses; initialised data gets two addresses, a load address (LMA) in flash where its initial values are stored and a run address (VMA) in RAM where the program expects it, and the script exports symbols such as _sdata, _edata and _sbss so the startup code can copy and zero exactly the right ranges; the output is an ELF with addresses, from which objcopy makes the raw binary that is flashed, and the map file records where everything went."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/gnu-ld-linker-scripts-and-picolibc-linking.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what the linker does and does not check and what follows for size and flashing: ld 'will warn about regions that become too full' but 'will not shuffle sections around to fit', so a build that overflows flash fails at link time while a stack or heap that grows at run time past its reserved space is never checked at all; picolibc notes that every initialised variable costs its size twice (initial values in flash plus the copy in RAM), so making data const saves RAM; the firmware size reported by size is flash plus RAM, not one number; and the binary carries no addresses, so flashing it at the wrong offset or with a vector table that is not aligned to the required power of two produces a part that does nothing at all."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/gnu-ld-linker-scripts-and-picolibc-linking.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: the script is [[The memory map and memory-mapped registers as the API]] written as MEMORY regions; the symbols it exports are consumed by [[Startup: from the reset vector to main()]]; the stack and heap it reserves are the fixed budget behind [[No heap, or a bounded one: static allocation against fragmentation]]; the binary it produces is loaded through the probe described in [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]; and a bootloader and an application are two link scripts sharing one memory map, which is how [[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]] finds the application's entry point."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-zero-to-main-and-bootloader.md
    source_confidence: solid
  - id: m1
    text: "'the linker script is only needed for exotic chips; a normal project can let the compiler decide where things go'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/gnu-ld-linker-scripts-and-picolibc-linking.md
    source_confidence: solid
  - id: m2
    text: "'if the firmware fits in flash the linker has checked that it fits in RAM too'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/gnu-ld-linker-scripts-and-picolibc-linking.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A build links without warnings and flashes fine, but a global array that was declared with an initial value reads as zeros at run time on one board revision and correctly on another. The two revisions differ only in their RAM size. Walk through what the linker and the startup code did and where the revision difference enters."
  - lens: what_if
    text: "If a project moved its lookup tables from initialised RAM arrays to const arrays, what changes in the flash budget, the RAM budget and the startup time, and why?"
  - lens: why_not
    text: "Why not have the microcontroller relocate the program at boot, the way a desktop loader does, instead of fixing every address at build time?"
---

# The cross toolchain and the linker script as the placement of code and data

**In one breath.** The compiler on your laptop produces code for the chip, and a text file, the linker script, tells the linker which bytes go in flash and which in RAM. Firmware is not loaded; it is placed.

**Why it exists.** On a server, a loader and virtual memory decide where your program lives. A microcontroller has neither, so every function and variable needs its final address at build time. The build must know the chip's real flash and SRAM regions, so code lands in flash, variables in RAM, and nothing where there is no memory. That map is [[The memory map and memory-mapped registers as the API]] written down for the linker.

**How it works.** A cross compiler on the host turns your C into object files for the target. The linker script then names the memory regions with a start and a length, and assigns each kind of section to one: code, constants, initialised data, zeroed data, the vector table. Initialised data gets two addresses: where its starting values sit in flash, and where the program expects it in RAM. The script exports symbols marking those boundaries, so [[Startup: from the reset vector to main()]] can copy the values across and zero the rest. Out comes an ELF with addresses, stripped into the raw binary the probe flashes, plus a map file of where everything went.

**Where it breaks.** The linker warns when a region overflows, so a too-big build fails at link time. It never checks a stack or heap that grows past its reservation at run time; that budget is yours, as in [[No heap, or a bounded one: static allocation against fragmentation]]. Every initialised variable costs its size twice, once in flash and once in RAM, so making data const saves RAM. "Firmware size" is two numbers, flash and RAM. The raw binary has no addresses: flash it at the wrong offset, or with a misaligned vector table, and the part does nothing. A bootloader and an application are two link scripts sharing one map; that is how the bootloader finds the application's entry.

**Nearest thing you already know.** It is a deployment manifest: which artefact goes on which host with how much memory. The analogy stops at timing. A manifest is read at deploy time and edited without rebuilding; the linker script is consumed at build time and bakes addresses into every branch, so a wrong region gives a program that runs from the wrong place or overwrites its own stack.

## Notes

The load/run address distinction, the copy loop, the region semantics and the overflow warning are from the binutils manual; the twice-cost of initialised data and the stack reservation from picolibc; the shared bootloader-and-application map from Interrupt. Build systems (CMake, vendor IDEs) are treated as black boxes driving the same compiler and linker.

## Sources

- [GNU ld manual and picolibc linking](sources/embedded-firmware/gnu-ld-linker-scripts-and-picolibc-linking.md)
- [Interrupt: zero to main and the bootloader](sources/embedded-firmware/interrupt-zero-to-main-and-bootloader.md)
