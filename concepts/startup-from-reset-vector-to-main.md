---
slug: startup-from-reset-vector-to-main
name: "Startup: from the reset vector to main()"
subjects: [embedded-firmware]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Reset and the boot chain]]", "[[The memory map and memory-mapped registers as the API]]", "[[The cross toolchain and the linker script as the placement of code and data]]"]
causes: []
neighbour: ["[[The watchdog timer]]", "[[Clocks, oscillators and the PLL]]", "[[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]]", "[[Stack sizing and stack overflow as silent corruption]]"]
same_principle: []
analogy:
  - target: "[[A process entry point where the runtime sets up argv, the heap and global constructors before calling main]]"
    breaks_where: "on a hosted system the loader and the C library do that work and it cannot be skipped; on a microcontroller the author owns the startup file, and forgetting to zero .bss or to copy .data does not fail loudly but leaves globals holding whatever the RAM powered up with"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what has to happen before C code can run and why it is firmware's own job: C promises that objects with static storage duration are initialised before main (zero if no initialiser, the written value otherwise), that a stack exists and that globals live at known addresses, but a core coming out of reset has RAM full of random bits, no stack pointer worth anything and the program's initial values sitting in flash; with no loader to do it, the firmware must contain a routine that establishes the C world the compiler assumed, and if it does not, globals silently hold garbage."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-zero-to-main-and-bootloader.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the chip wakes up knowing only two numbers: where the stack starts and which function to run first; that function has to fill in RAM before main can trust any variable'"
  - id: c2
    slot: mechanism
    text: "Explains the sequence and the causes: on reset the Cortex-M core reads word 0 of the vector table into the main stack pointer and word 1 as the address of the reset handler, then jumps (Arm: 'execution restarts from the address provided by the reset entry in the vector table', privileged, in Thread mode); the reset handler copies the .data initial values from their flash load address to their RAM run address using the linker's _etext, _sdata and _edata symbols, zeroes .bss between _sbss and _ebss, optionally runs vendor SystemInit (clock tree, errata workarounds), calls the C library's init (constructors via __libc_init_array in newlib) and finally main, with an infinite loop after it because there is nowhere to return to."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-zero-to-main-and-bootloader.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the traps around the sequence: the vector table must sit where the core looks (0x0 at reset, or wherever the bootloader points VTOR) and be aligned to a power of two no smaller than its size, or the first interrupt jumps into nothing; on parts whose watchdog is running from reset (TI's MSP430 'powers up active in watchdog mode') the startup code must service or configure it before its interval expires or the chip resets before main; anything that must survive a reset, a reboot reason or a crash record, has to live in a section the startup code deliberately does not zero (.noinit), and SystemInit must not depend on globals because .data has not been copied when it runs on some vendors' startup files."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: this is the software end of [[Reset and the boot chain]] (the hardware delivers the core to word 1 of the table; everything after is this concept); the addresses it copies between come from [[The cross toolchain and the linker script as the placement of code and data]]; the first thing it may have to touch is [[The watchdog timer]] and the clock tree from [[Clocks, oscillators and the PLL]]; the stack pointer it loads sets the budget in [[Stack sizing and stack overflow as silent corruption]]; and when a bootloader is present it runs this sequence first and then repeats the jump for the application in [[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/embedded-artistry-newlib-startup.md
    source_confidence: solid
  - id: m1
    text: "'main() is the first code that runs after reset'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/interrupt-zero-to-main-and-bootloader.md
    source_confidence: solid
  - id: m2
    text: "'uninitialised global variables are zero because RAM powers up cleared'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/interrupt-zero-to-main-and-bootloader.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A device works when flashed and run from the debugger, but after a power cycle a counter that should start at zero occasionally starts at a huge value, and the problem disappears when the counter is given an explicit initialiser of 0. Explain what the startup code did in each case and why the explicit zero changed the outcome."
  - lens: what_if
    text: "If the reset handler called main() before copying the .data section, which kinds of variables would be wrong, which would be fine, and how would the bug present?"
  - lens: why_not
    text: "Why not keep every variable's initial value in RAM to begin with, so that nothing has to be copied at startup?"
---

# Startup: from the reset vector to main()

**In one breath.** main() is not the first code that runs. A short startup routine you own builds the C world first: stack pointer, initialised globals, zeroed globals. Then it calls main.

**Why it exists.** C promises that globals hold their initial values, or zero, before main runs, that a stack exists, and that globals live at known addresses. A core coming out of reset has none of that. RAM holds random bits, the stack pointer means nothing, and your initial values are sitting in flash. There is no loader to fix it. If the firmware does not do it, globals silently hold garbage.

**How it works.** The core reads two words from the start of the vector table. The first becomes the stack pointer. The second is the address of the reset handler, and the core jumps there. From that point on it is your code. The reset handler copies the initial values of globals from where [[The cross toolchain and the linker script as the placement of code and data]] stored them in flash to the RAM addresses the code expects. It zeroes the uninitialised globals. It may run the vendor's system init, which sets up the clock tree and errata fixes. It runs the C library's constructors. Then it calls main, with an endless loop after it, because there is nowhere to return to.

**Where it breaks.** The vector table must sit where the core looks, and be aligned, or the first interrupt jumps into nothing. On some parts the watchdog is already running at reset, so startup must service or configure [[The watchdog timer]] before it expires, or the chip resets before reaching main. Anything meant to survive a reset, a reboot reason or a crash record, has to live in a section startup deliberately does not zero. And on some vendors' startup files the system init runs before globals are copied, so it must not rely on them.

**Nearest thing you already know.** It is a process entry point, where the runtime sets up argv, the heap and global constructors before main. The analogy stops at ownership: on a hosted system the loader does that and you cannot skip it, while on a microcontroller you own the startup file, and a missed copy or zeroing does not fail loudly; globals just hold whatever RAM powered up with.

## Notes

The reset read of the stack pointer and start address and the copy and zero loops are quoted in the Interrupt post from the Arm pseudo-code and reference manual; the newlib startup sequence from Embedded Artistry; the no-init section from Interrupt; the watchdog-active-from-reset fact (TI MSP430) from the guide cited in the existing watchdog concept. A bootloader runs this sequence for itself, then repeats the jump for the application.

## Sources

- [Interrupt: From Zero to main(): Bare metal C; bootloader](sources/embedded-firmware/interrupt-zero-to-main-and-bootloader.md)
- [Embedded Artistry: newlib startup on Arm](sources/embedded-firmware/embedded-artistry-newlib-startup.md)
- [Interrupt: .noinit RAM](sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md)
- [Cortex-M4 Devices Generic User Guide: reset, vector table](sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md)
