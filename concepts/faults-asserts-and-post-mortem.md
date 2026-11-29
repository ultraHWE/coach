---
slug: faults-asserts-and-post-mortem
name: "Faults, asserts, reset causes and post-mortem without a console"
subjects: [embedded-firmware]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Undefined behaviour with nothing underneath to catch it]]", "[[Startup: from the reset vector to main()]]", "[[The interrupt service routine as a callback that preempts you mid-statement]]"]
causes: []
neighbour: ["[[The watchdog as a software contract: kick only from a health-checking loop]]", "[[Debugging real-time code: probe, breakpoints, trace and the cost of printf]]", "[[The MPU as the only process isolation you get]]", "[[Storing settings in flash: write granularity, wear and power loss]]"]
same_principle: []
analogy:
  - target: "[[Crash reporting: a stack trace and a core dump uploaded to an error tracker]]"
    breaks_where: "a server's crash handler runs in a process the kernel still protects and can write to disk and network at leisure; a Cortex-M fault handler runs on a core whose stack may be the thing that is corrupt, with eight words of saved registers as its only trace, and must save what it can to a RAM region that survives reset or to flash before it reboots, because nothing else will"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what the hardware will and will not tell you: the core turns a few classes of error into exceptions, a bus error on a fetch or data access, an undefined instruction, an unaligned access or divide by zero if enabled, an MPU violation, and escalates to HardFault when a fault handler itself faults or the fault is disabled, but everything else, a wild write that lands in valid RAM, a logic error, a hang, produces no event at all; and the only state the fault handler receives is the eight-word frame the core pushed (r0 to r3, r12, lr, the faulting pc and xPSR) plus the fault status and address registers, which 'are only cleared by a system reset or by writing a 1 to them'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the chip catches a few gross errors and hands you a dozen saved registers; everything else you must detect yourself with asserts, and then you must save the evidence before the reset erases it'"
  - id: c2
    slot: mechanism
    text: "Explains the practice that makes faults useful: the fault handler reads the stacked frame (choosing the main or process stack from the EXC_RETURN bits) to find the faulting instruction and the fault registers to find the cause, then records a minimal crash record (pc, lr, fault status, a reason code, a task name) into a .noinit RAM region that the startup code does not zero, or a core dump of registers and stack into a reserved flash partition (Zephyr's core dump module 'enables dumping the CPU registers and memory content for offline debugging' and can be fed to a GDB server with the ELF), then resets; on the next boot the firmware reads the chip's reset-cause register (power-on, brown-out, watchdog, software, pin) and the saved record, counts them, and reports them when a channel is available; asserts extend the same path to logic errors, because 'asserts generally occur while the system is still in control (e.g. not in a HardFault, etc)', so the system can 'safely perform cleanup operations and record debugging information'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the limits and the choices they force: an imprecise bus fault reports a pc some instructions after the write that caused it, because the write was buffered; a fault during stacking leaves the handler running on a corrupt stack, so the handler must assume nothing about memory and do its work in a few registers; a crash record in RAM survives a warm reset but not a power cycle and must be validated with a magic or CRC because RAM powers up random; writing to flash from a fault handler stalls on internal flash and may fail if the flash driver was mid-operation; a default handler that is 'a while(1){} loop', as most vendor startup files provide, converts every fault into a silent hang that only the watchdog ends; and asserts compiled out of production 'is a mistake', because an inconsistent system that keeps running is worse than one that reboots and reports."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: faults are the visible fraction of [[Undefined behaviour with nothing underneath to catch it]]; the handler is an exception from [[The interrupt service routine as a callback that preempts you mid-statement]] with the same stacked frame; the .noinit region and the reset-cause read belong to [[Startup: from the reset vector to main()]]; the MemManage fault that catches a stack overflow comes from [[The MPU as the only process isolation you get]]; a crash record in flash uses [[Storing settings in flash: write granularity, wear and power loss]]; the watchdog reset is one of the causes read at boot in [[The watchdog as a software contract: kick only from a health-checking loop]]; and the live-debugger view of the same registers is [[Debugging real-time code: probe, breakpoints, trace and the cost of printf]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-testing-native-sim-coredump-tfm.md
    source_confidence: solid
  - id: m1
    text: "'the faulting pc reported by a bus fault is always the instruction that performed the bad access'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md
    source_confidence: solid
  - id: m2
    text: "'a corrupted variable or a hung loop raises a hard fault, so a fault handler catches all crashes'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Devices in the field reboot a few times a day and the only evidence is a counter of power-on resets that never increases while a counter of 'other' resets does. The firmware's fault handler is the vendor default. Lay out, in order, the smallest changes that would turn these reboots into a diagnosis, and what each one would reveal."
  - lens: what_if
    text: "If a Cortex-M core reported every bus fault precisely, at the cost of never buffering writes, what would firmware gain in diagnosability and what would it pay in throughput and in interrupt latency?"
  - lens: why_not
    text: "Why not have the fault handler print a full report over the UART and wait for a developer, instead of saving a few words and resetting?"
---

# Faults, asserts, reset causes and post-mortem without a console

**In one breath.** When firmware crashes, nobody prints a stack trace. Your fault handler grabs the few registers the core saved, stashes a crash record somewhere that survives reset, reboots, and reports it next time.

**Why it exists.** The core turns only a few gross errors into exceptions: a bus error, an undefined instruction, an MPU violation, an unaligned access or divide by zero if enabled. If a fault handler itself faults, it escalates to HardFault. Everything else, a wild write into valid RAM, a logic error, a hang, produces no event at all. See [[Undefined behaviour with nothing underneath to catch it]]. And when a fault does fire, the handler gets only the eight words the core pushed plus the fault status registers.

**How it works.** The handler works out which stack was in use, reads the faulting pc from the saved frame and the cause from the status registers. It writes a small record (pc, return address, cause, task name) into a RAM region the startup code does not zero, or a core dump into a reserved flash partition. Then it resets. On the next boot, the firmware reads the chip's reset-cause register (power-on, brown-out, watchdog, software, pin), checks the saved record, counts it, and reports it when it has a channel. Asserts use the same path for logic errors, while the system is still in control enough to clean up and record. Keep them in production builds: an inconsistent system that keeps running is worse than one that reboots and tells you.

**Where it breaks.** An imprecise bus fault reports a pc a few instructions after the real write, because the write was buffered. A fault while stacking leaves the handler on a corrupt stack, so it must trust no memory. A RAM record survives a warm reset but not a power cycle, and needs a magic number or CRC because RAM powers up random. Writing flash from a handler can stall or fail if the flash driver was mid-operation. And the vendor's default handler is an endless loop, which turns every fault into a silent hang that only the watchdog ends.

**Nearest thing you already know.** It is crash reporting: a stack trace and a core dump sent to an error tracker. The analogy stops at protection: a server's crash handler runs in a process the kernel still guards and writes at leisure, while a fault handler may be standing on the corrupt stack, with a dozen saved words, and must save the evidence itself before rebooting.

## Notes

Fault types, escalation and status registers are from the Arm user guide; frame recovery, imprecise faults, the default handler, asserts and the no-init RAM region from the Interrupt posts; the core dump module from Zephyr. Reset-cause registers are vendor-specific and stated generically.

## Sources

- [Cortex-M4 Devices Generic User Guide: fault handling](sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md)
- [Interrupt: HardFault debugging, asserts, .noinit RAM](sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md)
- [Zephyr: core dump](sources/embedded-firmware/zephyr-testing-native-sim-coredump-tfm.md)
