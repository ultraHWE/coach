---
slug: linux-vs-rtos-on-a-device
name: "Embedded Linux against an RTOS: when you need an MMU, a filesystem and a network stack"
subjects: [embedded-linux]
kind: trade_off
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Microprocessor and SoC versus microcontroller]]", "[[Superloop or RTOS: when the kernel pays for itself]]"]
causes: []
neighbour: ["[[Choosing between an MCU, an MPU or SoM, and an accelerator]]", "[[User space and kernel space: the MMU boundary and system calls]]", "[[PREEMPT_RT: bounded latency on Linux, measured with cyclictest, and when the hard loop stays on an MCU]]", "[[Build the distribution, do not install one: why embedded Linux images are built from source]]"]
same_principle: []
analogy:
  - target: "[[A full application server on a Linux VM against a single-purpose edge function]]"
    breaks_where: "the edge function is small but still runs on somebody else's operating system with no timing promise; an RTOS is chosen precisely because it gives a bounded response time and lets you own every byte, while the big stack on a device also costs a memory chip, a multi-stage boot and a board support package you maintain yourself"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what Linux buys and what it demands: once a product needs several independently written programs that must not corrupt each other, a full userland, filesystems on block or raw flash ('Raw flash storage is supported too') and networking ('extensive networking support': Ethernet, Wi-Fi, IPv4 and IPv6, firewalling), Linux gives processes behind an MMU and decades of reusable drivers and packages; the price is hardware a microcontroller does not have, since 'Linux does not support small microcontrollers (8 or 16 bit)', and memory, since 'a very basic Linux system can work within 8 MB of RAM' while a realistic one 'will usually require at least 32 MB of RAM', which means external DRAM, an SoC and a boot chain; so the choice is driven by the software the product must run, not by a wish for a faster chip."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-hardware-requirements.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'Linux lets many separate programs share a big chip safely and gives you ready-made networking and files, but it needs a processor with memory protection and tens of megabytes of RAM; an RTOS is one small program with a scheduler that fits on a microcontroller'"
  - id: c2
    slot: mechanism
    text: "Explains how an RTOS gets its small size and predictability, using Zephyr as the instance: it is a 'small-footprint kernel designed for use on resource-constrained and embedded systems', it 'Allows system resources to be defined at compile-time, which reduces code size and increases performance', it schedules 'cooperative, priority-based, non-preemptive, and preemptive threads' so the highest-priority ready thread runs, and on parts without an MMU or MPU it links application and kernel into one image where 'Both the application code and kernel code execute in a single shared address space'; and it notes that a modern RTOS also has a 'Native Networking Stack supporting multiple protocols' and file systems, so a network stack or a filesystem alone does not force Linux: what Linux adds is isolated processes, dynamic loading of software and the size of the ecosystem."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/zephyr-introduction.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains why Linux does not by default bound response time and what that means for the split: 'By default, the Linux kernel uses the SCHED_OTHER scheduling policy', and under it 'the policy does not guarantee immediate preemption' when another task becomes runnable, while interrupt handlers and spinlocks that disable preemption add more unbounded paths; real-time policies and PREEMPT_RT, after which 'the kernel becomes fully preemptible, with the exception of a few critical code paths', reduce 'the latency between a high-priority task becoming runnable and its actual execution on the CPU' but do not turn a general-purpose system into one whose worst case is proved; so a hard loop with a deadline of tens of microseconds usually stays on a microcontroller core, often one inside the same SoC, while Linux runs networking, storage, UI and updates."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-real-time-theory.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Names the costs that arrive with Linux beyond the chip: a multi-stage boot before the application runs, a kernel, bootloader and device tree for the exact board, a distribution built from source with its own licence obligations, a larger attack surface that must be patched over the life of the product, and higher idle power; and observes that the cheapest path is hardware whose SoC is supported upstream, because between well-supported and poorly-supported hardware 'there will be huge differences in development time and cost', so the board support situation is part of the decision."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-hardware-requirements.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects to the graph: the hardware line underneath is [[Microprocessor and SoC versus microcontroller]] (an MMU and external DRAM), and the step below this one is [[Superloop or RTOS: when the kernel pays for itself]]; the isolation Linux gets from the MMU is [[User space and kernel space: the MMU boundary and system calls]], against the partial answer of [[The MPU as the only process isolation you get]]; the latency gap and its partial fix are [[PREEMPT_RT: bounded latency on Linux, measured with cyclictest, and when the hard loop stays on an MCU]]; choosing Linux commits you to [[The embedded Linux boot sequence: ROM code, SPL, U-Boot, kernel, initramfs, init]] and to [[Build the distribution, do not install one: why embedded Linux images are built from source]]; and the hardware side of the same decision is [[Choosing between an MCU, an MPU or SoM, and an accelerator]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-hardware-requirements.md
    source_confidence: solid
  - id: m1
    text: "'needing a network stack or a filesystem is by itself the reason to move from an RTOS to Linux'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/zephyr-introduction.md
    source_confidence: solid
  - id: m2
    text: "'a faster processor running Linux will meet any deadline that a slower microcontroller running an RTOS meets'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/kernel-real-time-theory.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A battery-powered gateway must sample four sensors every 10 ms, log to an SD card and upload over Wi-Fi with TLS. One engineer proposes Zephyr on a Cortex-M33, another Linux on a Cortex-A7 module. Lay out what each choice buys and costs for this product, and say which requirement you would let decide."
  - lens: what_if
    text: "If the same product later gained a touchscreen interface written by a separate team and a third-party monitoring agent delivered as a binary, how would the case for one platform or the other change, and why?"
  - lens: why_not
    text: "Why not run the whole machine, including its 1 kHz motor-control loop, on the Linux processor, given that it is a hundred times faster than the microcontroller beside it?"
---

# Embedded Linux against an RTOS: when you need an MMU, a filesystem and a network stack

**In one breath.** An RTOS is one small program with a scheduler that you link into a single image. Linux is a full operating system with separate processes, a huge ecosystem, and an appetite for an MMU and tens of megabytes of RAM.

**Why it exists.** Products grow. A sensor node becomes a gateway with a web UI, TLS, logging, an updater and a vendor's agent. On an RTOS all of that shares one address space, so one stray pointer takes the device down. Linux puts each program in its own process behind the MMU, and you reuse drivers and packages instead of writing them.

**How it works.** The RTOS side, Zephyr for instance, fixes its resources at compile time and always runs the highest-priority ready thread. It also has networking and filesystems now, so "we need TCP" does not decide it on its own. Linux needs a 32- or 64-bit SoC with external DRAM, around 8 MB as a floor and 32 MB in practice, plus a boot chain (see [[Microprocessor and SoC versus microcontroller]]). In exchange you get isolated processes, a full userland, every common bus and a mature network stack.

**Where it breaks.** Linux does not bound response time by default: the normal scheduler does not preempt right away, and interrupts and locks add more delay. [[PREEMPT_RT: bounded latency on Linux, measured with cyclictest, and when the hard loop stays on an MCU]] narrows the gap but proves no worst case. So hard loops stay on a microcontroller core, often inside the same SoC. Linux also brings a slower boot, a board support package, licence work and a bigger attack surface to patch for years. Poorly supported hardware multiplies all of that.

**Nearest thing you already know.** It is the choice between a full application server on a Linux VM and a single-purpose edge function. The analogy stops at time: the edge function still runs on someone else's OS with no timing promise, while an RTOS is picked precisely because it bounds the response and lets you own every byte.

## Notes

Linux without an MMU exists (uClinux), but it loses what you came for: there is no fork() and other processes can write your memory, per the no-MMU notes. The RAM figures are Bootlin's rules of thumb, not limits, and rest on that one secondary source (c1 thin); the cost list (c4) likewise.

## Sources

- [Bootlin, embedded hardware for Linux systems](sources/embedded-linux/bootlin-el-hardware-requirements.md)
- [Zephyr Project, introduction](sources/embedded-linux/zephyr-introduction.md)
- [Zephyr Project, scheduling](sources/embedded-linux/zephyr-scheduling.md)
- [Linux kernel, real-time preemption theory of operation](sources/embedded-linux/kernel-real-time-theory.md)
- [Linux kernel, how real-time kernels differ](sources/embedded-linux/kernel-real-time-differences.md)
- [Linux kernel, no-MMU memory mapping support](sources/embedded-linux/kernel-nommu-mmap.md)
