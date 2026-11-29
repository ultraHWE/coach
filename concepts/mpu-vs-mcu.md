---
slug: mpu-vs-mcu
name: "Microprocessor and SoC versus microcontroller"
subjects: [embedded-compute-platforms]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The microcontroller as a system]]", "[[Memory hierarchy and the density-speed trade-off]]", "[[Abstraction layers: hardware, boot, OS, application]]"]
causes: []
neighbour: ["[[Reset and the boot chain]]", "[[The system-on-module and its carrier board]]", "[[DDR signalling: strobe, double data rate and training]]", "[[Serial PSRAM for microcontrollers]]"]
same_principle: []
analogy:
  - target: "[[A studio flat versus an office building with a landlord]]"
    breaks_where: "the building's landlord (the kernel) is also what makes it possible to let rooms to strangers safely; the flat has no landlord because it has one tenant who may touch everything, not because it is small"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what actually separates the two: when the application needs more memory than fits on a die at a sane cost (an operating system, a network stack, a frame buffer, a network's weights), the memory must be external DRAM, and once code and data live in large shared external memory you want processes that cannot corrupt each other and a kernel that owns the hardware; that is the microprocessor or SoC, while the microcontroller keeps everything on chip and runs one program with full access, so the dividing line is memory and the MMU, not clock speed."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a microcontroller has its memory inside and runs one program; a processor uses big external memory and needs an operating system to share it safely between programs'"
  - id: c2
    slot: mechanism
    text: "Explains how the MPU side works at black-box level: the chip has a DRAM controller and little or no on-chip program memory, so code is loaded from storage into DRAM by a boot chain; the MMU translates every virtual address to a physical one through page tables cached in the TLB, so each process sees its own address space, pages are loaded on demand and protected, and the kernel schedules processes and owns the drivers; caches sit between the cores and DRAM because DRAM answers in around a hundred nanoseconds against sub-nanosecond cores; the microcontroller core by contrast has at most a memory protection unit that partitions one flat physical map without translation and executes in place from flash."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/linux-mm-concepts.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the price each side pays: the MPU needs a multi-stage boot and DRAM training before any code runs, several power rails (core, DRAM, I/O) in a defined sequence and hence a PMIC, controlled-impedance DDR routing, higher idle power, and non-deterministic latency through caches, TLB misses and the scheduler, so hard real-time loops migrate back to a microcontroller core (many SoCs carry one, like Orin's boot-and-power-management processor); the MCU pays with fixed memory, no process isolation and no mainstream Linux, since the no-MMU path is a niche."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-boot-flow.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: [[The microcontroller as a system]] is the other side of the line; the [[Memory hierarchy and the density-speed trade-off]] is why DRAM is the only way to gigabytes; the MMU is what makes the OS layer of [[Abstraction layers: hardware, boot, OS, application]] possible; [[Reset and the boot chain]] is the consequence of external memory; [[DDR signalling: strobe, double data rate and training]] is what the controller drives and [[Serial PSRAM for microcontrollers]] is the MCU-side compromise; and [[The system-on-module and its carrier board]] exists to package the MPU with the DRAM and PMIC it forces on you."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: m1
    text: "the difference between a microcontroller and a microprocessor is clock speed and core count"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: m2
    text: "a Cortex-M memory protection unit gives it virtual memory like an MMU"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A team ports a Linux application to a microcontroller with 2 MB of flash and 512 KB of RAM and asks why the kernel's standard build will not run even though the code fits. What hardware feature is missing, and what does its absence change?"
  - lens: what_if
    text: "If DRAM were as fast and as cheap per bit as on-chip SRAM, which of the differences between a microcontroller and an application processor would remain?"
  - lens: why_not
    text: "Why not give every microcontroller an MMU and a DRAM controller so that one part covers both markets?"
---

# Microprocessor and SoC versus microcontroller

**In one breath.** The line between a microcontroller and an application processor is memory, not clock speed. Once your program needs external DRAM, you also need an MMU, a kernel and a boot chain, and that bundle is what an MPU is.

**Why it exists.** Some applications need more memory than fits on a die at a sane price: an operating system, a network stack, a frame buffer, a network's weights. That memory has to be external DRAM. Once code and data live in big shared external memory, you want processes that cannot trample each other and a kernel that owns the hardware. A microcontroller avoids all that by keeping everything on chip and running one program with full access.

**How it works.** The processor has a DRAM controller and little or no on-chip program memory. A boot chain loads code from storage into DRAM. The MMU translates every virtual address to a physical one through page tables, so each process sees its own protected address space and pages load on demand. The kernel schedules processes and owns the drivers. Caches sit between the cores and DRAM, because DRAM answers in around a hundred nanoseconds and the core wants sub-nanosecond; that is the [[Memory hierarchy and the density-speed trade-off]] at work. The MMU is what makes the OS layer in [[Abstraction layers: hardware, boot, OS, application]] possible. [[The microcontroller as a system]], by contrast, runs from flash in place and has at most a memory protection unit, which fences one flat map without translating it.

**Where it breaks.** Each side pays. The processor needs a multi-stage boot and DRAM training before any code runs, which is [[Reset and the boot chain]]. It needs several rails in sequence, a PMIC, carefully routed DDR traces, more idle power, and it has jittery latency from caches, TLB misses and the scheduler. So hard real-time loops move back onto a microcontroller core, and many SoCs carry one inside. [[The system-on-module and its carrier board]] exists to package the DRAM and PMIC for you. The microcontroller pays with fixed memory, no process isolation and no mainstream Linux.

**Nearest thing you already know.** It is a studio flat versus an office building with a landlord. The analogy stops at the landlord: the kernel is not overhead for its own sake, it is what lets strangers share the building safely; the flat has no landlord because it has one tenant who may touch everything.

## Notes

ARM's own taxonomy makes the same cut: application processors have an MMU and run full operating systems; microcontroller and real-time processors have at most a memory protection unit and run bare metal or an RTOS. The Microchip "differences between MCU and MPU development" page was found but could not be fetched (host unreachable); its claims as reported in search results (MPUs keep only enough SRAM to load a second-stage loader; DRAM chosen for density and cost) agree with the cached ARM, Linux and Nvidia sources used here.

## Sources

- [Cortex-M for Beginners (ARM, 2016)](sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md)
- [Linux memory management concepts](sources/embedded-compute-platforms/linux-mm-concepts.md)
- [Jetson Orin boot flow (Nvidia)](sources/embedded-compute-platforms/nvidia-jetson-orin-boot-flow.md)
