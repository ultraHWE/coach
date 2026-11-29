---
slug: debug-and-bring-up
name: "Debug and bring-up: JTAG, SWD, boundary scan and the serial console"
subjects: [embedded-compute-platforms]
kind: tool
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The microcontroller as a system]]", "[[Reset and the boot chain]]"]
causes: []
neighbour: ["[[Power sequencing failures]]", "[[The watchdog timer]]", "[[UART: asynchronous framing on an agreed baud rate]]", "[[USB host and device roles, enumeration and descriptors]]", "[[Physical layer]]"]
same_principle: []
analogy:
  - target: "[[A mechanic's diagnostic port, stethoscope and test lamp]]"
    breaks_where: "the diagnostic port needs the engine computer alive, so the first tools on a dead board are the ones that need no software at all: the scope on the rails and the scan chain through the pins"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what bring-up is up against: on a new board nothing works until the chain of power, reset, clock, boot and console is proven, and when it fails there is no software running to report why, so the engineer needs ways in that do not depend on firmware: a debug port into the core, a scan path through the pins that works with the core held still, and a console that the earliest boot stage can write to."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/wikipedia-jtag.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'ways to look inside a board that has no working program yet: a plug that controls the chip, a test path through its pins, and a printout from the very first start-up code'"
  - id: c2
    slot: mechanism
    text: "Explains the debug port: a debug access port lets a host halt the core, read and write core registers when it is halted, read and write the whole memory map including peripheral registers even while the core runs, set hardware breakpoints and data watchpoints, single-step and program flash; JTAG does this over four or five pins (TDI, TDO, TCK, TMS and optional nTRST) with a serial shift protocol and a sixteen-state test access port machine, ARM's Serial Wire Debug does the same over two pins (SWDIO and SWCLK sharing the TMS and TCK positions) with parity checking, and trace (ITM software messages, ETM instruction trace) streams out without stopping the core."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains boundary scan and why it needs no firmware: IEEE 1149.1 adds a shift-register cell at every signal pin, chained around the device's boundary and reachable through the same test access port, so with EXTEST the host drives and samples the pins from outside the core logic and can test solder joints under a BGA, shorts and opens between chips and the presence of unpowered peripherals using the vendor's BSDL description, which is what the standard was created for when probes could no longer reach the connections; devices daisy-chain TDO to TDI so one connector reaches every chip, and BYPASS shortens the chain to the one of interest."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/wikipedia-jtag.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Explains the console and the order of work, and where the tools stop: a serial console is the earliest software-visible channel, each boot stage prints there, so where the output stops says which stage died (BootROM, first loader, second loader, UEFI, kernel on Orin), and a ROM that cannot read its boot medium offers USB recovery instead; but a debugger cannot help when a bad power sequence holds the core in reset, when the debug port's domain is off in deep sleep, or when a watchdog resets a halted core, so bring-up goes in order: rails and the enable-reset handshake on the scope, then reset release and clock, then debug-port identity, then boundary scan of the board, then first console output."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: it reaches [[The microcontroller as a system]] through its bus; it watches [[Reset and the boot chain]] stage by stage; [[Power sequencing failures]] and [[The watchdog timer]] are its usual adversaries; the console is a [[UART: asynchronous framing on an agreed baud rate]] and recovery mode is [[USB host and device roles, enumeration and descriptors]] with the module as device; and boundary scan tests the [[Physical layer]] of every on-board link, the connections rather than the protocols."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: m1
    text: "a JTAG debugger can always take control of the core, whatever state the board is in"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: m2
    text: "boundary scan runs the firmware's self-test through the pins"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/wikipedia-jtag.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A freshly assembled board: the debug probe reports no target, the console is silent, and the 3.3 V rail is present. Give the ordered list of checks you would make before suspecting the firmware, and why in that order."
  - lens: what_if
    text: "If the debug port shared its power domain with the logic gated off in the deepest sleep mode, what would a developer see when attaching mid-sleep, and how would you design around it?"
  - lens: why_not
    text: "Why does boundary scan need a dedicated shift register at every pin, rather than simply having the CPU toggle its pins under debugger control?"
---

# Debug and bring-up: JTAG, SWD, boundary scan and the serial console

**In one breath.** Bring-up is getting a brand-new board from "nothing happens" to a console prompt. You do it with tools that need as little working software as possible, because at first there is none.

**Why it exists.** On a fresh board, power, reset, clock, boot and console all have to work before anything can tell you what is wrong. When one link fails, no software is running to report it. So you need ways in that do not depend on firmware: a port into the core, a path through the pins that works with the core held still, and a console the very first boot stage can write to.

**How it works.** Start with the tool that needs least. A scope on the rails and on the enable-reset handshake needs nothing at all. Boundary scan shifts values into a cell at every pin, so you can drive and read the pins from outside the core logic. That tests solder joints under a BGA and shorts between chips with the core held in reset. The debug port comes next: JTAG over four or five pins, or ARM's Serial Wire Debug over two. It halts the core, reads and writes registers and memory, sets breakpoints, programs flash, and can read memory while the core runs. Last is the serial console, a [[UART: asynchronous framing on an agreed baud rate]]. Each stage of [[Reset and the boot chain]] prints there, so where the output stops tells you which stage died. A boot ROM that finds no boot medium falls back to USB recovery, with the module acting as the device in [[USB host and device roles, enumeration and descriptors]].

**Where it breaks.** The debugger is not all-powerful. It cannot reach a core that [[Power sequencing failures]] hold in reset. It loses the port if deep sleep switches off the debug domain. And [[The watchdog timer]] does not know you halted the core, so it resets it under you. That is why the order is fixed: rails, reset and clock, debug-port identity, boundary scan of the board, then first console output.

**Nearest thing you already know.** It is a mechanic's toolkit: diagnostic port, stethoscope and test lamp. The analogy stops where the diagnostic port needs the engine computer alive; on a dead board the first tools are the ones that need no software, the scope on the rails and the scan through the pins. Boundary scan tests the [[Physical layer]] of every on-board link, the wires rather than the protocols.

## Notes

The boundary-scan standard is IEEE 1149.1. The debug-port material is from the ARM whitepaper (primary); boundary scan from Wikipedia only (secondary), hence thin on c3 and m2; the console-per-stage and recovery behaviour from the Orin data sheet and boot flow. Memfault's engineering articles on Cortex-M debug interfaces were reachable but not cached for want of space; they agree with the ARM text.

## Sources

- [Cortex-M for Beginners (ARM, 2016)](sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md)
- [Wikipedia: JTAG](sources/embedded-compute-platforms/wikipedia-jtag.md)
- [Jetson Orin NX data sheet (Nvidia, Connect Tech mirror)](sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md)
- [Jetson Orin boot flow (Nvidia)](sources/embedded-compute-platforms/nvidia-jetson-orin-boot-flow.md)
