---
slug: debugging-real-time-code
name: "Debugging real-time code: probe, breakpoints, trace and the cost of printf"
subjects: [embedded-firmware]
kind: tool
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]", "[[The interrupt service routine as a callback that preempts you mid-statement]]"]
causes: []
neighbour: ["[[Faults, asserts, reset causes and post-mortem without a console]]", "[[Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI]]", "[[UART: asynchronous framing on an agreed baud rate]]", "[[The watchdog as a software contract: kick only from a health-checking loop]]", "[[Determinism over throughput: worst-case execution time, deadlines and bounded resources]]"]
same_principle: []
analogy:
  - target: "[[Attaching a debugger to a service and adding log lines]]"
    breaks_where: "pausing a service pauses only that process and a log line costs microseconds the service will never notice; halting a microcontroller stops the control loop while the motor and the bus keep going, and a printf over a UART can take milliseconds in the very path whose timing is being investigated, so the act of observing changes what is observed"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why debugging firmware is a different activity and what the tools are: there is no process to attach to and no console by default, so visibility comes through the chip's debug access port over SWD or JTAG via a probe that maps the pins to USB, through a serial port the firmware writes to, or through trace hardware; and the central difficulty is that the program interacts with physical time, so stopping it at a breakpoint stops the firmware but not the world ('a halted core stops kicking' the watchdog, a bus transaction times out, a motor keeps its last command), and the bugs that matter most, races, latency, missed deadlines, are exactly the ones that disappear or change when the program is slowed or halted."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-unit-testing-profiling-debug-interfaces.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'you can pause the chip and look at any address through a probe, but pausing a program that is driving hardware changes the problem, so for timing bugs you need tools that watch without stopping'"
  - id: c2
    slot: mechanism
    text: "Explains what each tool gives and how it works: the debug access port lets a host read and write memory and registers, halt, step and set hardware breakpoints and watchpoints while the core runs, 'pretty much the same operation regardless of the ARM MCU being used'; a watchpoint on a variable's address catches the wild write that corrupts it, which a breakpoint never could; the DWT cycle counter timestamps code to the cycle with no interrupt; the ITM over the single SWO pin streams printf-style data and hardware events (exception entry and exit, periodic pc samples) with 'the CPU does not need to wait', so a profile or an interrupt timeline can be taken from a running system; a full ETM trace records every instruction executed but needs a trace probe and pins; a logic analyser on the bus and GPIO pins toggled at the entry and exit of a routine measure timing from outside the chip with no software cost beyond the toggle; and a serial console is the universal fallback."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-unit-testing-profiling-debug-interfaces.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the costs and traps: printf over a UART at 115200 baud takes nearly 90 microseconds per character and if the driver blocks it holds the task for the whole string, so FreeRTOS lists 'inappropriate use of printf()' among its common sources of error, both for the time and for the stack it consumes, and the remedy is a short binary log into a RAM ring buffer drained at low priority, or ITM; a breakpoint in an interrupt handler or a critical section leaves the system in a state no real run reaches; a debugger reading a peripheral's data register in a watch window consumes the byte the firmware was about to read; single-stepping with the watchdog enabled resets the chip, so the watchdog must be paused on halt; the probe's reset and flash operations hide the behaviour of a cold power-up; and optimised builds make the source view lie about variables and line order, so a timing bug reproduced only at -O2 must be debugged at -O2 with trace rather than at -O0 with breakpoints."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is the software use of the probe and console from [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]; the exception timeline it records is [[The interrupt service routine as a callback that preempts you mid-statement]] at work; the console it prints to is [[UART: asynchronous framing on an agreed baud rate]]; the saved registers it inspects after a crash are [[Faults, asserts, reset causes and post-mortem without a console]]; its halt rule is a clause of [[The watchdog as a software contract: kick only from a health-checking loop]]; the cycle counter is how [[Determinism over throughput: worst-case execution time, deadlines and bounded resources]] is measured; and the bugs it cannot reach are pushed off target by [[Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-watchdog-best-practices.md
    source_confidence: solid
  - id: m1
    text: "'adding a printf to a suspect routine is a harmless way to see what it is doing'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md
    source_confidence: solid
  - id: m2
    text: "'if a bug cannot be reproduced under the debugger with breakpoints, it is a hardware problem'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/interrupt-unit-testing-profiling-debug-interfaces.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A bug corrupts one field of a configuration struct roughly once an hour; the field is never written by the code that owns it. Breakpoints have found nothing. Describe the tool you would reach for, why it finds this where a breakpoint cannot, and what you would do if the corruption then stopped happening."
  - lens: what_if
    text: "If a product's only debug channel were a UART at 9600 baud and the suspect routine runs every 2 ms, what logging strategy would still work, and what would a single printf in that routine do to the system?"
  - lens: why_not
    text: "Why not debug a timing problem by lowering the clock speed or adding delays until the breakpoints behave, then scaling back up?"
---

# Debugging real-time code: probe, breakpoints, trace and the cost of printf

**In one breath.** You can pause the chip and read any address through a probe, but pausing a program that drives hardware changes the problem. For timing bugs you need tools that watch without stopping.

**Why it exists.** There is no process to attach to and, by default, no console. And the program lives in physical time. Hit a breakpoint and the firmware stops, but the world does not: the watchdog stops being kicked, a bus transaction times out, a motor keeps its last command. The bugs that hurt most, races, latency, missed deadlines, are exactly the ones that vanish or change when you slow the program down.

**How it works.** A probe talks to the chip's debug port over SWD or JTAG, as in [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]. Through it the host reads and writes memory, halts, steps and sets hardware breakpoints. A watchpoint on a variable catches the wild write that corrupts it, which no breakpoint can. A cycle counter timestamps code to the cycle. The ITM streams printf data and exception events over one pin without the core waiting, giving an interrupt timeline from a running system. Full instruction trace needs a trace probe. A logic analyser on toggled pins measures timing from outside. A serial console is the fallback that always works.

**Where it breaks.** printf over a UART at 115200 baud costs nearly 90 microseconds per character, and a blocking driver holds the task for the whole string while eating stack. Log a short binary record into a RAM ring buffer drained at low priority, or use ITM. A breakpoint inside a handler or critical section leaves a state no real run reaches. A watch window reading a peripheral's data register consumes the byte the firmware wanted. Single-step with the watchdog running and the chip resets, so pause it on halt. The probe's reset hides how a cold power-up behaves. And a bug that only shows up optimised has to be chased optimised, with trace, not unoptimised with breakpoints.

**Nearest thing you already know.** It is attaching a debugger to a service and adding log lines. The analogy stops at the world outside: pausing a service pauses one process and a log line costs nothing it notices, while halting the chip freezes the control loop with the hardware still moving, and a printf lands in the very path whose timing you are investigating.

## Notes

The debug port, SWD and probes come from the Interrupt debug-interfaces post; ITM, SWO, pc sampling and the cycle counter from its profiling post; printf and stack from the FreeRTOS troubleshooting chapter; watchdog-on-halt from the Interrupt watchdog post. The per-character UART cost is arithmetic from the baud rate. The optimisation trap is stated at -O2 versus -O0 in the criteria.

## Sources

- [Interrupt: debug interfaces; profiling on Cortex-M](sources/embedded-firmware/interrupt-unit-testing-profiling-debug-interfaces.md)
- [FreeRTOS Kernel Book: troubleshooting, printf](sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md)
- [Interrupt: watchdog behaviour with a debugger](sources/embedded-firmware/interrupt-watchdog-best-practices.md)
