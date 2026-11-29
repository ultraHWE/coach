---
slug: watchdog-timer
name: "The watchdog timer"
subjects: [embedded-compute-platforms]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: ["[[The microcontroller as a system]]"]
requires: ["[[Timers and PWM]]", "[[Reset and the boot chain]]"]
causes: []
neighbour: ["[[Clocks, oscillators and the PLL]]", "[[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]"]
same_principle: []
analogy:
  - target: "[[A dead man's switch on a train]]"
    breaks_where: "the switch only asks that the driver act within a window; a watchdog's kick must be tied to the tasks that matter, or a conscious driver with a stuck brake still passes the test"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what the watchdog is for and why the test is phrased as it is: software in an unattended device can hang in a loop, deadlock, corrupt its own state or block on a bus that never answers, and a hung program raises no error flag, so the system needs an independent agent that presumes software is dead unless it keeps receiving positive evidence of liveness and forces a controlled restart when the evidence stops (TI: the primary function is a controlled system restart after a software problem)."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a countdown that reboots the chip unless the program keeps resetting it, so a crashed program cannot stay crashed'"
  - id: c2
    slot: mechanism
    text: "Explains how it works: a free-running counter clocked from a source the program cannot stop by accident (the MSP430 WDT+ runs a 16-bit counter from ACLK or SMCLK with fail-safe logic that switches source if the chosen clock fails) generates a reset when it reaches the selected interval; the program restarts it with a write that must carry a password (0x5A in the upper byte), so a stray write from runaway code is itself a reset trigger; and after any reset the watchdog is already running with a 32768-cycle interval, so startup code must service or configure it before that expires."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where it misleads: kicking it from a periodic timer interrupt proves only that the interrupt still fires, so the kick must be gated on the tasks that matter; an interval too short resets during legitimately long work (a flash erase, DRAM training at boot) and too long leaves the device dead for that long; a fault that recurs produces an endless reset loop unless the reset cause is recorded (the MSP430 keeps its flag set) and the firmware degrades instead of repeating; and on an SoC the kernel's watchdog driver does the kicking, so the hardware interval must cover the whole boot."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: thin
  - id: c4
    slot: connection
    text: "Connects to the graph: it is a counter from [[Timers and PWM]] in a protective role, a reset source in [[Reset and the boot chain]] (its expiry produces the same power-up-clear as a power-on), its interval depends on [[Clocks, oscillators and the PLL]] (TI says halt it before changing its clock source, or the interval is wrong), and in [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]] a halted core stops kicking, so the watchdog must be frozen or disabled under a debugger."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: thin
  - id: m1
    text: "a watchdog detects the error itself and reports what went wrong"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: m2
    text: "servicing the watchdog from a periodic timer interrupt proves the application is running"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A field device reboots every thirty minutes. Logs show the main loop blocked on a bus transaction that never completed, yet the device reset only after an unusually long delay rather than promptly. Explain what the watchdog did and did not catch, and why the delay."
  - lens: what_if
    text: "If the watchdog counter were clocked from the same oscillator the CPU runs on, which failure would it no longer protect against?"
  - lens: why_not
    text: "Why not simply check a status flag in the main loop and reset if it indicates an error, instead of a hardware counter that must be fed?"
---

# The watchdog timer

**In one breath.** A watchdog is a hardware counter that resets the chip unless your program keeps restarting it. It assumes your software is dead until proven alive.

**Why it exists.** Software in an unattended device can hang in a loop, deadlock, corrupt its own state, or wait forever on a bus that never answers. None of that raises an error flag; a hung program cannot report itself. So you need an independent agent that forces a controlled restart when the signs of life stop. The only safe test of liveness is positive evidence arriving on time.

**How it works.** A counter from [[Timers and PWM]] runs from a clock the program cannot stop by accident, and on some parts it switches to a backup clock if its source fails. When it reaches the chosen interval, it resets the chip, which counts as a reset source in [[Reset and the boot chain]]. Your program restarts it with a write that must carry a password, so a stray write from runaway code is itself a reset. On many parts it is already running when the core leaves reset, so startup code has to service or configure it first. Its interval depends on [[Clocks, oscillators and the PLL]], so halt it before changing its clock source.

**Where it breaks.** The classic mistake is kicking it from a periodic timer interrupt. That proves only that the interrupt fires; the main loop can be dead. Tie the kick to the tasks that matter. Pick the interval with care: too short resets during legitimately long work like a flash erase or boot, too long leaves the device dead that long. A fault that recurs gives an endless reset loop unless the firmware records the reset cause and degrades instead of repeating. On a Linux SoC the kernel driver does the kicking, so the hardware interval must cover the whole boot. Under a debugger from [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]], a halted core stops kicking, so freeze or disable the watchdog. It never tells you what went wrong, only that something did.

**Nearest thing you already know.** It is a dead man's switch on a train. The analogy stops at what counts as proof: the switch only asks the driver to press within a window, so a conscious driver with a stuck brake passes; a watchdog kick must be tied to the work that matters.

## Notes

Source confidence is thin: only the MSP430 guide was reachable as a primary source (the ST watchdog wiki timed out), and the practice points in c3 and c4 (gating the kick on real tasks, freezing under a debugger) are standard engineering practice that the cached source does not state.

## Sources

- [MSP430x2xx Family User's Guide (TI SLAU144K)](sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md)
