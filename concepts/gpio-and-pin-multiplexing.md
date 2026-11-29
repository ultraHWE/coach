---
slug: gpio-and-pin-multiplexing
name: "GPIO and pin multiplexing"
subjects: [embedded-compute-platforms]
kind: interface
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The microcontroller as a system]]"]
requires: ["[[The microcontroller as a system]]"]
causes: []
neighbour: ["[[Physical layer]]", "[[I2C: the open-drain two-wire bus]]", "[[Power sequencing failures]]", "[[Timers and PWM]]"]
same_principle: []
analogy:
  - target: "[[A railway junction with points]]"
    breaks_where: "points route whole trains, but a pad also sets how hard the signal is driven and what it does when nobody drives it, and a pad left unconnected is not idle but noisy and wasteful"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the two problems a pad solves: a package has far fewer pins than the die has functions (the kernel's example is a 64-pin package whose pins are wanted by SPI, I2C, MMC and UART blocks at once), so most pins are shared between a general-purpose I/O function and several peripheral functions chosen per pin; and a pin must be electrically right for its job, push-pull to drive fast edges, open-drain to share a wire, pulled to a level so that an input never floats, with drive strength and slew chosen against ringing and emission."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/linux-pinctrl.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'each pin is a switch that can be a plain input or output or be handed to one of a few built-in peripherals, and it must be told how to behave electrically'"
  - id: c2
    slot: mechanism
    text: "Explains what is in a pad and how it is steered: an output driver that can be tri-stated, with selectable drive strength and push-pull or open-drain mode; an input receiver, CMOS or Schmitt-trigger to clean slow edges; weak pull-up and pull-down resistors; and a multiplexer set by register bits (MSP430 PxSEL and PxSEL2 choose I/O, primary or secondary peripheral function; Orin's pinmux controller drives per-pad controls in groups) that routes the pad either to the GPIO registers (direction, output value, input value, on MSP430 PxDIR, PxOUT, PxIN) or to the peripheral, with GPIO inputs able to raise an interrupt on an edge."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the failure modes and fixed facts: a floating CMOS input draws shoot-through current and picks up noise, so unused pins are pulled or driven (TI's start-up code enables pull-downs on pins the package does not even bring out); an open-drain output can only pull low, so it needs an external pull-up whose value with the wire's capacitance sets the rise time; too much drive strength rings and radiates, too little misses timing; the multiplexer is exclusive, so two peripherals wanting the same pin cannot both be used and the pinout is a design-time decision; and the pad has a defined state at reset (Orin enables weak pull-ups on chip-select pads) and may be frozen in deep sleep, both of which the board must tolerate."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: the pad is the [[Physical layer]] of every on-board link at the chip boundary (the electrical means at a pin, not the protocol), [[I2C: the open-drain two-wire bus]] is the open-drain case, [[Timers and PWM]] and the serial peripherals reach the world only through the multiplexer, [[Power sequencing failures]] happen at these pads (ESD diodes to the I/O rail and the rule that no pin may sit above 0.5 V while a module is in reset), and on an SoC the kernel's pinctrl subsystem owns the mux with the device tree stating each function."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/linux-pinctrl.md
    source_confidence: solid
  - id: m1
    text: "a push-pull GPIO output can be shared with other drivers on the same wire"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/linux-pinctrl.md
    source_confidence: solid
  - id: m2
    text: "an unconnected input pin simply reads as zero and costs nothing"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A board's sleep current is 400 microamps instead of the expected 5, and the firmware does enter the deepest sleep. Give two pin-level explanations, and how you would find the culprit with a multimeter."
  - lens: what_if
    text: "If every pad were hard-wired to a single function, what would change for the chip vendor's product line and for the board designer's schematic?"
  - lens: why_not
    text: "Why do the two-wire bus lines use open-drain outputs with pull-up resistors rather than ordinary push-pull drivers, which would give faster edges?"
---

# GPIO and pin multiplexing

**In one breath.** Every pin on the chip is a small switchbox: it can be a plain input or output, or be handed to one of a few built-in peripherals. You also have to tell it how to behave electrically.

**Why it exists.** The die has far more functions than the package has pins. SPI, I2C, UART and an SD card block may all want the same few pins. So most pins are shared, and you pick one function per pin when you design the board. And a pin has to be electrically right for its job: push-pull to drive fast edges, open-drain to share a wire, pulled to a level so an input never floats.

**How it works.** A pad has an output driver that can be switched off, with selectable strength and push-pull or open-drain mode. It has an input receiver, sometimes a Schmitt trigger to clean up slow edges. It has weak pull-up and pull-down resistors. And it has a multiplexer, set by register bits, that connects the pad either to the GPIO registers (direction, output value, input value) or to a peripheral such as [[Timers and PWM]]. A GPIO input can also raise an interrupt on an edge. On a Linux SoC the kernel owns the mux, and the device tree says which function each pin gets.

**Where it breaks.** A floating input is not idle: it picks up noise and draws current, so unused pins get pulled or driven. An open-drain output can only pull low, so it needs an external pull-up, and that resistor with the wire's capacitance sets the rise time; [[I2C: the open-drain two-wire bus]] lives on this. Too much drive strength rings and radiates; too little misses timing. The mux is exclusive, so two peripherals wanting one pin cannot both run, and the pinout is frozen early. The pad also has a fixed state at reset and may be frozen in deep sleep, and the board must tolerate both. Drive a pin before its chip is powered and you get [[Power sequencing failures]].

**Nearest thing you already know.** It is a railway junction with points: the mux decides which line the signal takes. The analogy stops there, because a pad also sets how hard the signal is driven and what happens when nobody drives it.

## Notes

The pad is the [[Physical layer]] of every on-board link at the chip boundary: the electrical means at a pin, not the protocol. Sources: the kernel's pinctrl documentation for the multiplexing problem and vocabulary, the MSP430 guide for the register model and the floating-pin warning, the Orin data sheet for the structure of a modern multi-purpose pad (driver, receiver, pulls, reset and deep-sleep behaviour). ST's GPIO wiki could not be fetched.

## Sources

- [Linux pinctrl subsystem](sources/embedded-compute-platforms/linux-pinctrl.md)
- [MSP430x2xx Family User's Guide (TI SLAU144K)](sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md)
- [Jetson Orin NX data sheet (Nvidia, Connect Tech mirror)](sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md)
