---
slug: firmware-without-an-os
name: "Firmware: a program with no operating system underneath"
subjects: [embedded-firmware]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The microcontroller as a system]]", "[[Abstraction layers: hardware, boot, OS, application]]"]
causes: []
neighbour: ["[[Microprocessor and SoC versus microcontroller]]", "[[The memory map and memory-mapped registers as the API]]", "[[The superloop: polling and cooperative scheduling]]", "[[Undefined behaviour with nothing underneath to catch it]]"]
same_principle: []
analogy:
  - target: "[[A backend service deployed to a container]]"
    breaks_where: "the container still has a kernel that owns the hardware, schedules the process, catches a null dereference and reclaims memory when the process dies; firmware is the kernel, the process and the init system at once, and nothing below it will notice when it goes wrong"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what is different about firmware and why the difference is structural rather than a matter of size: on a microcontroller the program image in flash is the only software there is, so the things an operating system did for a backend process, owning devices, scheduling, memory protection, catching faults, loading the program, are either done by the firmware itself or not done at all, and the hardware does not know the difference between a correct program and a crashed one (Arm: when reset is deasserted, execution restarts from the address in the vector table, privileged, in Thread mode, and that is all the hardware promises)."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'there is no Linux underneath; your program is the whole machine, so if it crashes nothing is left to restart it except a hardware timer'"
  - id: c2
    slot: mechanism
    text: "Explains how the program meets the hardware with nothing in between: peripherals appear as addresses in one flat memory map (the Cortex-M map places code at 0x0, SRAM at 0x20000000 and peripherals at 0x40000000), the program talks to them with ordinary loads and stores, interrupts are addresses in a table that the core jumps to, and the C runtime that a desktop program takes for granted, initialised globals, a stack pointer, a zeroed .bss, is set up by a few dozen lines of startup code that the firmware author owns (Interrupt: the Reset_Handler copies .data, zeroes .bss and calls main)."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-zero-to-main-and-bootloader.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what the absence of an OS costs and why the usual safety nets are gone: there is no process boundary, so a wild pointer write corrupts another module's data silently rather than killing a process; there is no demand paging or garbage collector, so memory is a fixed budget decided at link time; and an RTOS, if used, adds a scheduler and synchronisation objects but still runs in the same address space with the same privileges as the application, which is why FreeRTOS lists 'the heap space is allowed to grow into memory used by other variables' as a source of 'difficult to debug errors' rather than a crash."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: firmware is the software layer of [[The microcontroller as a system]] and occupies the 'boot', 'OS' and 'application' layers of [[Abstraction layers: hardware, boot, OS, application]] by itself; the line between a microcontroller running firmware and a microprocessor running Linux is exactly the line drawn in [[Microprocessor and SoC versus microcontroller]]; and every later concept in this subject, the memory map, the startup code, interrupts as callbacks, the RTOS, follows from the fact stated here that nothing sits underneath."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md
    source_confidence: solid
  - id: m1
    text: "'an RTOS is a small operating system that gives firmware the same protection and isolation a desktop OS gives processes'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md
    source_confidence: solid
  - id: m2
    text: "'a null pointer dereference on a microcontroller crashes the program with an error like a segmentation fault'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A colleague ports a small service to a microcontroller and asks where the equivalent of the process list, the crash log and the memory limit live. Walk through what each of those becomes when there is no operating system, and who is responsible for it."
  - lens: what_if
    text: "If a function in one module writes through a pointer that is one element past the end of its array, what happens on a server process, and what happens on a bare-metal microcontroller, step by step?"
  - lens: why_not
    text: "Why not run a cut-down Linux on every device instead of writing firmware, given that Linux already handles scheduling, drivers and memory protection?"
---

# Firmware: a program with no operating system underneath

**In one breath.** There is no Linux underneath. Your program is the whole machine, so if it crashes, nothing is left to restart it except a hardware timer.

**Why it exists.** On a server, the operating system owns the devices, schedules your process, isolates its memory, catches a bad pointer and cleans up when it dies. On a microcontroller, the image in flash is the only software there is. Every one of those jobs is either done by the firmware itself or not done at all. That is a structural difference, not a size difference, and every other idea in this subject follows from it.

**How it works.** The core comes out of reset and reads two words from the start of the vector table: a stack pointer and a start address. It jumps there, privileged, and runs that program forever. That is all the hardware promises. Peripherals are just addresses in one flat map, as in [[The memory map and memory-mapped registers as the API]]; you talk to them with ordinary loads and stores. Interrupts are entries in a table the core jumps to. Even the C runtime you take for granted, a stack, initialised globals, zeroed variables, is set up by a few dozen lines of startup code you own.

**Where it breaks.** With no process boundary, a wild pointer write does not kill anything. It silently corrupts another module's data. A null dereference is not a segfault; see [[Undefined behaviour with nothing underneath to catch it]]. There is no paging and no garbage collector, so memory is a fixed budget set at link time. An RTOS does not change this. It adds a scheduler and synchronisation objects, but runs in the same address space with the same privileges as your code, so a heap growing into other variables shows up as a baffling bug, not a crash.

**Nearest thing you already know.** It is like a backend service in a container: one program, started at boot, meant to run forever. The analogy stops at the kernel. The container still has one underneath that schedules it, isolates its memory, reports a crash and restarts it. Firmware is the kernel, the process and the init system at once, and the only thing that notices a hang is a hardware timer listening for silence.

## Notes

The Arm reset behaviour, the startup sequence and the lack of memory isolation are stated directly by the Arm user guide, the Interrupt zero-to-main post and the FreeRTOS kernel book. The analogy and its edge are the researcher's framing for a learner coming from backend work.

## Sources

- [Cortex-M4 Devices Generic User Guide: exception model, reset](sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md)
- [Interrupt: From Zero to main()](sources/embedded-firmware/interrupt-zero-to-main-and-bootloader.md)
- [FreeRTOS Kernel Book: heap memory management](sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md)
- [Interrupt: faults, MPU, asserts](sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md)
