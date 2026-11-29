---
slug: mpu-as-process-isolation
name: "The MPU as the only process isolation you get"
subjects: [embedded-firmware]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The memory map and memory-mapped registers as the API]]", "[[Stack sizing and stack overflow as silent corruption]]"]
causes: []
neighbour: ["[[Faults, asserts, reset causes and post-mortem without a console]]", "[[Device security basics: attack surface, secure boot, debug-port locking and secrets in flash]]", "[[Microprocessor and SoC versus microcontroller]]", "[[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]]"]
same_principle: []
analogy:
  - target: "[[Virtual memory and process isolation on a server]]"
    breaks_where: "an MMU gives every process its own address space with paging, so isolation is the default and costs nothing to the programmer; an MPU only attaches permissions to a handful of fixed regions of one shared physical space, must be reprogrammed on every task switch, and isolates only what the designer explicitly carves out, with everything else running privileged and unprotected"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what is missing on a microcontroller and what the MPU can give back: there is no address translation, so every task, the kernel and every driver share one physical address space and one privilege level by default, and a wild write anywhere corrupts anything; the memory protection unit 'divides the memory map into a number of regions, and defines the location, size, access permissions, and memory attributes of each region' (eight on a Cortex-M4, plus a background region), and 'if a program accesses a memory location that is prohibited by the MPU, the processor generates a MemManage fault', which turns a silent corruption into a visible event at the instant it happens."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a few programmable fences in one shared memory; cross one and you get a fault instead of silent damage, but only where you put a fence'"
  - id: c2
    slot: mechanism
    text: "Explains how it is used: regions carry read, write and execute permissions separately for privileged and unprivileged code, so a kernel can run tasks unprivileged and let them touch only their own stack, the code and read-only data, and whatever partitions they were granted; 'in an OS environment, the kernel can update the MPU region setting dynamically based on the process to be executed', which is what Zephyr's user mode does, reprogramming a region to fit the incoming thread's stack on each context switch so that 'a thread exceeding its stack buffer will start pushing data onto memory it doesn't have access to and a memory access violation exception will be generated'; a guard region of a few bytes placed just below a supervisor stack catches overflow there too; execute-never on RAM and peripherals stops data being run as code; and flash can be marked read-only so a stray pointer cannot reprogram it."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-user-mode-and-memory-protection.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the limits and the costs: the region count is tiny and regions on the ARMv7-M MPU must be power-of-two sized and aligned to their size, so stacks and partitions are padded and placement becomes a linker-script puzzle; every system call from an unprivileged thread crosses a privilege boundary with argument validation, which Zephyr says it otherwise does 'little or no' of 'for performance and footprint reasons'; the kernel and every privileged thread are still trusted and unprotected, so 'stack overflows for threads running in supervisor mode may be caught, but the integrity of the system cannot be guaranteed'; changing regions needs a DSB and ISB before the new settings apply; and none of this is an MMU, so there is no paging, no copy-on-write and no way to give two tasks the same virtual address, which is the line between an MCU and a microprocessor running Linux."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-user-mode-and-memory-protection.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it attaches permissions to [[The memory map and memory-mapped registers as the API]]; its most valuable single use is the guard that makes [[Stack sizing and stack overflow as silent corruption]] visible; the fault it raises is handled in [[Faults, asserts, reset causes and post-mortem without a console]]; sandboxing untrusted code and locking flash are tools in [[Device security basics: attack surface, secure boot, debug-port locking and secrets in flash]]; the switch-time reprogramming makes it part of [[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]] when user mode is on; and the absence of an MMU is the hardware fact behind [[Microprocessor and SoC versus microcontroller]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md
    source_confidence: solid
  - id: m1
    text: "'an MPU gives each task its own address space like an MMU does, just with fewer pages'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/zephyr-user-mode-and-memory-protection.md
    source_confidence: solid
  - id: m2
    text: "'enabling the MPU protects the whole system; the kernel is safe from a bug in any task'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/zephyr-user-mode-and-memory-protection.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A team enables the MPU with a guard region under each task stack and the product starts faulting in one task every few hours, where previously it had run for weeks with occasional unexplained resets. The team wants to disable the MPU again. Explain what the two behaviours have in common and what you would tell them."
  - lens: what_if
    text: "If an MPU offered sixty-four regions of arbitrary size and alignment instead of eight power-of-two ones, which of the current costs of using it would disappear and which would remain?"
  - lens: why_not
    text: "Why not run every RTOS task in unprivileged mode behind the MPU by default, as an operating system does with processes?"
---

# The MPU as the only process isolation you get

**In one breath.** The MPU lets you fence off a handful of memory regions so a bad write faults on the spot instead of corrupting something quietly. It is the closest a microcontroller gets to process isolation.

**Why it exists.** A microcontroller has no address translation. Every task, the kernel and every driver share one physical address space and, by default, one privilege level. A wild write anywhere can corrupt anything, and nobody notices until much later. The memory protection unit attaches permissions to a few regions, eight on a Cortex-M4, and raises a fault the instant an access breaks them. Silent corruption becomes a visible event, at the moment it happens.

**How it works.** Each region carries read, write and execute rights, separately for privileged and unprivileged code. So a kernel can run tasks unprivileged and let them touch only their own stack, the code, read-only data and whatever they were granted. On every task switch the kernel reprograms a region to fit the incoming thread's stack; overflow it and you fault instead of trampling the neighbour. That is the guard behind [[Stack sizing and stack overflow as silent corruption]]. A small guard region under a privileged stack does the same there. Execute-never on RAM and peripherals stops data from being run as code. Flash marked read-only cannot be reprogrammed by a stray pointer.

**Where it breaks.** You get very few regions. On the common Cortex-M MPU they must be power-of-two sized and aligned to their size, so stacks get padded and placement turns into a linker-script puzzle. Every system call from an unprivileged thread crosses a privilege boundary and validates its arguments, which costs time. The kernel and every privileged thread stay trusted and unprotected, so the system's integrity still depends on them. Changing regions needs barriers before the new settings take effect. And it is not an MMU: no paging, no copy-on-write, no giving two tasks the same virtual address. That missing MMU is the line drawn in [[Microprocessor and SoC versus microcontroller]].

**Nearest thing you already know.** It is virtual memory and process isolation on a server. The analogy stops at the default: an MMU isolates every process for free, while an MPU isolates only what you carve out by hand, and everything else still runs privileged in one shared space.

## Notes

The region model and fault behaviour are from the Arm user guide; the user-mode threat model, per-switch stack region, guard regions, validation cost and supervisor-mode caveat from Zephyr; execute-never and the use cases from the Interrupt MPU post.

## Sources

- [Cortex-M4 Devices Generic User Guide: optional MPU](sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md)
- [Zephyr: user mode overview and memory protection design](sources/embedded-firmware/zephyr-user-mode-and-memory-protection.md)
- [Interrupt: fix bugs and secure firmware with the MPU](sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md)
