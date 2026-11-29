---
slug: reset-and-boot-chain
name: "Reset and the boot chain"
subjects: [embedded-compute-platforms]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The microcontroller as a system]]"]
requires: ["[[The microcontroller as a system]]", "[[Clocks, oscillators and the PLL]]", "[[Microprocessor and SoC versus microcontroller]]", "[[Abstraction layers: hardware, boot, OS, application]]"]
causes: []
neighbour: ["[[The watchdog timer]]", "[[Power sequencing failures]]", "[[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]", "[[DDR signalling: strobe, double data rate and training]]"]
same_principle: ["[[Abstraction layers: hardware, boot, OS, application]]"]
analogy:
  - target: "[[Climbing a ladder you build as you go]]"
    breaks_where: "each boot stage must also prove the next one is genuine before stepping on it, and if a rung is missing the chain stops with no way to report why"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why reset and boot are hard problems rather than a switch: after power the registers and SRAM hold garbage and logic misbehaves while the supply is still rising, so hardware must hold the core in reset until the supply is valid (power-on and brown-out reset; the MSP430 supply supervisor can force a POR below a chosen threshold) and then start it at a fixed, known address; and on a chip whose program lives in external DRAM the problem compounds, because nothing large can be loaded until the memory that would hold it has been initialised and trained, so boot must proceed in stages each small enough to fit where the previous one could put it."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the chip is held still until its power is steady, then starts at one fixed place, and a big chip has to wake up its memory before it can load its real program'"
  - id: c2
    slot: mechanism
    text: "Explains the microcontroller case step by step: when reset releases, the core reads the reset vector from a fixed location (MSP430: the word at 0xFFFE; Cortex-M: the vector table at address 0, whose first entry is the initial stack pointer and second the reset handler), startup code sets the stack pointer, copies initialised data from flash to SRAM and zeroes the uninitialised data, configures the watchdog (MSP430's is already running with a 32768-cycle interval on the internal oscillator) and the clocks, and calls main; the program runs in place from flash, so there is no load at all."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the SoC case with Orin as the instance: a boot ROM hard-wired in the SoC starts on the boot-and-power-management processor as it leaves reset, initialises the boot medium (QSPI), loads the boot configuration table and the first loader (MB1) into on-chip RAM while the security ROM authenticates them; MB1 configures pinmux and firewalls, initialises the SDRAM from the memory configuration table, programs the PMIC to enable the CPU rail, creates memory carveouts and loads MB2; MB2 on the CPU complex hands to UEFI, which loads the kernel from NVMe or eMMC; each stage runs where the previous one could place it and initialises exactly what the next one needs."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-boot-flow.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains how it fails and what bounds it: a broken stage stops the chain with no OS to report it, and the ROM's only recourse is a recovery path (Orin enters USB recovery when the table or loader cannot be read); the chain of trust means each stage verifies the next (MB1 is signed and encrypted with Nvidia's key), so a self-built stage is rejected unless the right keys are fused; boot time grows with stages and DRAM training; and on a microcontroller a watchdog that powers up active resets a startup routine that dawdles, which the MSP430 guide warns about explicitly."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: it is [[Abstraction layers: hardware, boot, OS, application]] built in time order, [[Microprocessor and SoC versus microcontroller]] is why external memory forces stages, [[DDR signalling: strobe, double data rate and training]] is what the first loader's SDRAM initialisation actually does, [[The watchdog timer]] is a reset source and a boot-time hazard, [[Power sequencing failures]] sit before the first instruction (the sequence ends when reset is released), and [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]] is how you see which stage died."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-boot-flow.md
    source_confidence: solid
  - id: m1
    text: "a microcontroller's firmware is loaded into RAM at reset before it runs"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: m2
    text: "on an SoC the CPU starts executing the kernel from DRAM straight after reset"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-boot-flow.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A new carrier board for an SoC module shows nothing on the serial console after power-up, but the same module boots on the vendor's reference board. Walk through the boot stages and say which could be sensitive to the carrier and why."
  - lens: what_if
    text: "If main memory were already valid at power-on, say a battery-backed SRAM, how many boot stages would an SoC still need, and what would each still have to do?"
  - lens: why_not
    text: "Why does the boot ROM inside the SoC not simply load the kernel itself, given that it can already read the boot medium?"
---

# Reset and the boot chain

**In one breath.** Reset holds the chip still until power is good, then starts it at a fixed address. Boot is everything from that first instruction to a running program, and on a big chip it is a relay of small loaders.

**Why it exists.** At power-on the registers and RAM hold garbage, and logic misbehaves while the supply rises. So hardware holds the core in reset until the supply is valid, resets it again if the supply sags, then starts it at a fixed address. With the program in external DRAM it gets worse: nothing big loads until that memory is initialised and trained. So boot goes in stages, each small enough to fit where the previous one could put it.

**How it works.** On [[The microcontroller as a system]] it is short. The core reads the reset vector from a fixed spot in flash. Startup code sets the stack, copies initialised data into SRAM, zeroes the rest, sets up watchdog and clocks, and calls main. The program runs in place, so nothing is loaded. On an SoC like Orin, the other side of [[Microprocessor and SoC versus microcontroller]], a boot ROM loads a small first loader into on-chip RAM. That loader trains the DRAM (see [[DDR signalling: strobe, double data rate and training]]) and programs the PMIC to power the CPU. A second loader hands to UEFI, which loads the kernel. Each stage verifies the next. It is [[Abstraction layers: hardware, boot, OS, application]] built in time order.

**Where it breaks.** When a stage fails, there is no OS to say why. The ROM's only fallback is recovery mode over USB, and you find the dead stage through the serial console of [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]. The chain of trust rejects a stage you built yourself unless the right keys are fused. Boot time grows with every stage and with DRAM training. On a microcontroller, [[The watchdog timer]] may already be running at power-up, so slow startup code gets reset before main. And [[Power sequencing failures]] happen before the first instruction: the sequence ends when reset is released.

**Nearest thing you already know.** It is climbing a ladder you build as you go: each rung lets you reach the next. The analogy stops twice: each stage must also prove the next rung is genuine before stepping on it, and a missing rung stops the climb with no way to report why.

## Notes

The Orin flow is the r35.3.1 developer guide source (BootROM, PSCROM, MB1 on BPMP, MB2, UEFI); the ST MPU boot-chain wiki page (ROM, TF-A, U-Boot) could not be fetched. The MSP430 guide supplies the POR/PUC/BOR distinction, the reset vector at 0xFFFE and the watchdog-at-startup hazard; the ARM whitepaper the Cortex-M vector table layout.

## Sources

- [Jetson Orin boot flow (Nvidia)](sources/embedded-compute-platforms/nvidia-jetson-orin-boot-flow.md)
- [Jetson Orin NX data sheet (Nvidia, Connect Tech mirror)](sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md)
- [MSP430x2xx Family User's Guide (TI SLAU144K)](sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md)
- [Cortex-M for Beginners (ARM, 2016)](sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md)
