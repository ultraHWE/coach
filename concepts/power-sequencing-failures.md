---
slug: power-sequencing-failures
name: "Power sequencing failures"
subjects: [embedded-compute-platforms]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The system-on-module and its carrier board]]"]
requires: ["[[The system-on-module and its carrier board]]", "[[GPIO and pin multiplexing]]"]
causes: []
neighbour: ["[[Reset and the boot chain]]", "[[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]", "[[Power domains and sleep modes]]"]
same_principle: []
analogy:
  - target: "[[Opening valves on a plumbing system in the wrong order]]"
    breaks_where: "water only goes where pipes lead; a logic signal driven into an unpowered chip finds a path through protection diodes that no schematic draws, and can leave the chip latched in a state only a power cycle clears"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why order and timing matter at all: a modern SoC has several supplies (core, DRAM, I/O at 1.8 and 3.3 V, analog) and CMOS logic only behaves when all of them are inside their ranges together; if an I/O rail is up while the core is down, or a signal is driven into a pad whose rail is off, current flows through parasitic diodes and the device can latch up (a parasitic thyristor turns on and only a power cycle clears it), draw excessive current, or come up in an undefined state, which TI gives as the reason power-up and power-down must follow a deterministic sequence."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-slyy101-power-rail-sequencing.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a chip with several supplies must have them switched on and off in the right order, or current sneaks in through its protection circuits and it can jam or be damaged'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism of the commonest case, backfeeding: every pad has ESD diodes to its I/O rail, so a peripheral driving high into an unpowered module lifts the module's I/O rail through the upper diode (Toradex's worked example: a 1.6 V output, 1.3 V at the pin after the series resistor, the off rail lifted to 1 V), which can start parts of the chip, produce start-and-crash oscillation, violate the absolute maximum of VDD plus 0.3 V that the diode itself defines, and heat diodes rated for tens of amps for nanoseconds but not for milliamps continuously; the ordering case is the same physics from the other side, a carrier that enables its rails before the module's enable or reset release puts more than the allowed 0.5 V on pins of a module still in reset."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/toradex-verdin-carrier-board-design-guide.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains why it is hard to diagnose and how to pin it down: the symptoms are intermittent because they depend on ramp rates, temperature and which peripheral happened to be driving, they look like software (boots sometimes, a peripheral missing until a cold start), and the damage is cumulative; the checks are to scope every rail together with the enable and reset handshake on one timebase, measure residual voltage on rails that should be off, and measure backfeed current across series resistors; prevention is to let the PMIC's sequencer own order and delays (RC, GPIO, strobe or instruction-based schemes in TI's taxonomy), gate carrier rails and buffers from the module's enable and sleep signals, ignore signals the module says are undefined early (Verdin: blank CTRL_FORCE_OFF for 400 ms), and use series resistors or non-backfeeding buffers on signals from always-on domains."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-slyy101-power-rail-sequencing.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is the failure mode of [[The system-on-module and its carrier board]] contract, the pads involved are those of [[GPIO and pin multiplexing]], the handshake it breaks is the start of [[Reset and the boot chain]] (the sequence ends when reset is released), the carrier's sleep rails connect it to [[Power domains and sleep modes]], and it is found with the oscilloscope-first discipline of [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]], because a debugger cannot attach to a core that a bad sequence holds in reset."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md
    source_confidence: solid
  - id: m1
    text: "as long as every rail eventually reaches its nominal voltage, the order and ramp timing do not matter"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/ti-slyy101-power-rail-sequencing.md
    source_confidence: solid
  - id: m2
    text: "a signal cannot power a chip; current only flows in through the supply pins"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/toradex-verdin-carrier-board-design-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A product boots reliably from cold, but about one warm restart in twenty leaves the Ethernet PHY on the carrier undetected until the next cold boot. Give two sequencing hypotheses and the oscilloscope measurement that separates them."
  - lens: what_if
    text: "If the module's I/O rail could be guaranteed to come up before any carrier rail, which failure modes would disappear and which would remain?"
  - lens: why_not
    text: "Why not simply tie all carrier rails to the input supply and rely on the module's own reset to sort things out, which is the cheapest carrier design?"
---

# Power sequencing failures

**In one breath.** A board with several supply rails has to bring them up and down in the right order and fast enough. Get it wrong and the chip half-powers itself through its own pins, crashes or latches up, and it looks like a software bug.

**Why it exists.** A modern SoC has several supplies: core, DRAM, I/O at two voltages, analog. CMOS logic only behaves when all of them are in range at the same time. If the I/O rail is up while the core is down, or a signal is driven into a pad whose rail is off, current takes paths no schematic draws. The chip can latch up, draw too much current, or wake in an undefined state.

**How it works.** The commonest case is backfeeding. Every pad has ESD diodes to its I/O rail. A neighbouring chip drives a pin high while the module is unpowered, and current flows through the upper diode into the dead rail and lifts it to around a volt. That can start parts of the chip and crash them in a loop. It exceeds the absolute maximum rating, which the diode itself defines. And it slowly cooks diodes built for nanosecond ESD pulses, not continuous milliamps. The ordering case is the same physics from the other side: a carrier that powers its rails before the module releases reset puts voltage on pins of a chip that is not ready. Module datasheets turn this into rules, such as no pin above 0.5 V while the Orin is in reset.

**Where it breaks.** It is intermittent: it depends on ramp rates, temperature and which peripheral happened to be driving. It looks like software, booting sometimes, and the damage adds up. Diagnosis follows [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]], scope first: every rail plus the enable and reset handshake on one timebase, leftover voltage on rails that should be off. Prevention: let the PMIC sequencer own the order, gate carrier rails and buffers from the module's signals, and put series resistors on signals from always-on domains.

**Nearest thing you already know.** It is opening valves on a plumbing system in the wrong order. The analogy stops at the pipes: water only goes where pipes lead, but a signal into an unpowered chip finds a path through protection diodes, and can leave it latched until a power cycle.

## Notes

This is the failure mode of the [[The system-on-module and its carrier board]] contract; the pads are those of [[GPIO and pin multiplexing]]; the sequence ends when reset is released, the start of [[Reset and the boot chain]]; carrier sleep rails tie it to [[Power domains and sleep modes]]. Other module rules from the old body: carrier rails up within 10 ms of the Verdin's enable; 3.3 V I/O down within 1.5 ms of reset at shutdown. TI SLYY101 gives the semiconductor-level reasons and the sequencer taxonomy; the Toradex guide the backfeeding mechanism with numbers; the Orin data sheet the module-level limits. ADI's AN-1311 and TI SLVA073 (core-first versus I/O-first ordering, which differs by device) could not be cached, so the concept does not state a universal order: the device's own data sheet decides.

## Sources

- [Power-rail sequencing (TI SLYY101)](sources/embedded-compute-platforms/ti-slyy101-power-rail-sequencing.md)
- [Verdin Carrier Board Design Guide (Toradex)](sources/embedded-compute-platforms/toradex-verdin-carrier-board-design-guide.md)
- [Jetson Orin NX data sheet (Nvidia, Connect Tech mirror)](sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md)
