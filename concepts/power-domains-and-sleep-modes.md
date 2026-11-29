---
slug: power-domains-and-sleep-modes
name: "Power domains and sleep modes"
subjects: [embedded-compute-platforms]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The microcontroller as a system]]"]
requires: ["[[Clocks, oscillators and the PLL]]", "[[Interrupts and the NVIC]]", "[[Power versus performance]]"]
causes: []
neighbour: ["[[DMA: direct memory access]]", "[[GPIO and pin multiplexing]]", "[[Power sequencing failures]]", "[[Nvidia Jetson Orin NX as a system-on-module]]"]
same_principle: ["[[Power versus performance]]"]
analogy:
  - target: "[[Turning off rooms of a house at night]]"
    breaks_where: "a dark room is instantly usable when you flip the switch, but a stopped oscillator or a power-gated block needs time and sometimes a reload of its contents before it can work again"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why a chip is cut into domains: a device that is mostly idle must spend its life at microamps yet wake in time for the next event, and when idle the big consumers are the clock tree toggling and leakage in powered logic, so the chip is divided into blocks whose clocks and supplies can be stopped separately, and a sleep mode is a named combination of which blocks stay alive; the MSP430 figure makes the point in numbers, roughly 300 microamps per MHz active, 55 with the CPU clock stopped, under 2 with only the 32 kHz clock running, 0.1 with everything off."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the chip can switch off parts of itself in stages, keeping only a slow clock and a way to be woken, so it spends almost nothing while waiting'"
  - id: c2
    slot: mechanism
    text: "Explains how a mode is entered and left: on the MSP430 the mode bits live in the status register, so one instruction stops the CPU clock (LPM0), the main oscillator (LPM3, leaving the 32 kHz crystal for the real-time clock and timers) or everything (LPM4), an interrupt pushes those bits with the return state and the return instruction restores the mode automatically, which makes sleep-until-interrupt a single instruction in a loop; on Cortex-M the WFI and WFE instructions enter sleep or deep sleep, sleep-on-exit drops straight back to sleep after a handler, and a wake-up interrupt controller watches for events while the core's own power is gated with its state retained; on the Orin module the same idea appears as ON, SLEEP and OFF, with a deep sleep in which only the resume circuitry is powered, the pads hold their last level and wake comes from a thermal event, a USB VBUS or a connector wake pin."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the price of depth: the deeper the mode the more is lost and the longer the return, since a stopped oscillator must restart (the MSP430 DCO in about a microsecond, a crystal or PLL far longer) and state in a power-gated domain must be retained or reloaded, so a deadline bounds how deep you may go; peripherals whose clock is stopped are dead, so a serial receiver cannot wake you from a mode that stopped its clock; pads frozen in deep sleep must suit the board, and the Orin resets its pinmux registers on exit so software must reprogram them; and the floor is leakage plus whatever stays on (real-time clock, pull resistors, external parts), so board-level leaks usually swamp the chip's own figure."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is the microcontroller's instance of [[Power versus performance]] (finish fast, then sleep); a mode is defined by [[Clocks, oscillators and the PLL]] left running; it is left through [[Interrupts and the NVIC]]; [[DMA: direct memory access]] lets data move while the core sleeps; [[GPIO and pin multiplexing]] decides what the pads do while asleep; and on a module the carrier's sleep rails are gated by the same state through signals such as Verdin's CTRL_SLEEP_MOCI#, which ties it to [[Power sequencing failures]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: m1
    text: "in the deepest sleep mode the chip draws no current at all"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: m2
    text: "waking from any sleep mode is instantaneous"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A data logger sleeps between samples, and its measured average current is ten times what the datasheet's sleep and active figures predict. Walk through where the extra charge is going, on the chip and on the board."
  - lens: what_if
    text: "If the real-time clock had to run from the same oscillator as the CPU, which sleep modes would become unusable for a device that must wake every second?"
  - lens: why_not
    text: "Why do controllers provide several intermediate sleep modes rather than just on and off, which would be simpler to reason about?"
---

# Power domains and sleep modes

**In one breath.** A sleep mode is just a named choice of which clocks and supplies stay on. An event-driven device lives in a loop of sleep, handle, sleep, and spends almost all its time asleep.

**Why it exists.** A battery device is idle most of the time but must still wake in time for the next event. When idle, the big drains are the clock tree toggling and leakage in powered logic. So the chip is cut into blocks whose clocks and supplies can be stopped separately. The MSP430 numbers make the point: roughly 300 microamps per megahertz running, under 2 with only the 32 kHz clock alive, 0.1 with everything off.

**How it works.** Stopping the CPU clock removes the biggest dynamic consumer. Stopping the main oscillator removes the rest of the clock tree and leaves a slow crystal for timekeeping, so a mode is defined by which [[Clocks, oscillators and the PLL]] stay running. Gating power to whole domains removes their leakage too, but their state must be retained or reloaded. Entering a mode is one instruction. Leaving it is an interrupt through [[Interrupts and the NVIC]], and when the handler returns the previous mode comes back automatically. On Cortex-M, sleep-on-exit drops straight back to sleep after a handler, and a small wake-up controller watches for events while the core's power is off. [[DMA: direct memory access]] keeps data moving while the core sleeps. The Orin module has the same idea at board scale: on, sleep and off, with pads holding their last level in deep sleep.

**Where it breaks.** Deeper costs more to leave. A stopped oscillator must restart, a crystal or PLL far slower than an RC, and gated state must come back, so your deadline caps how deep you go. A peripheral whose clock is stopped is dead, so a serial receiver cannot wake you from a mode that stopped its clock. Pads frozen in sleep must suit the board, which is [[GPIO and pin multiplexing]] again, and the Orin resets its pin mux on exit, so software must reprogram it. The floor is never zero: leakage plus whatever stays on, and board-level leaks usually swamp the chip's own figure. On a module, carrier sleep rails follow the same state, which ties this to [[Power sequencing failures]].

**Nearest thing you already know.** It is turning off the rooms of a house at night. The analogy stops at the light switch: a dark room is usable instantly, but a stopped oscillator or a power-gated block needs time, and sometimes a reload, before it works again.

## Notes

This is the microcontroller's instance of [[Power versus performance]]: finish fast, then sleep. MSP430 mode definitions and currents from the TI guide (the figure is for the F21x1 family at 1 MHz); Cortex-M sleep architecture from the ARM whitepaper; module-level ON/SLEEP/OFF and deep-sleep pad behaviour from the Orin NX data sheet. ST's power-control wiki could not be fetched.

## Sources

- [MSP430x2xx Family User's Guide (TI SLAU144K)](sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md)
- [Cortex-M for Beginners (ARM, 2016)](sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md)
- [Jetson Orin NX data sheet (Nvidia, Connect Tech mirror)](sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md)
- [Verdin Carrier Board Design Guide (Toradex)](sources/embedded-compute-platforms/toradex-verdin-carrier-board-design-guide.md)
