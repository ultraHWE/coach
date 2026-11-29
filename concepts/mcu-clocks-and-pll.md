---
slug: mcu-clocks-and-pll
name: "Clocks, oscillators and the PLL"
subjects: [embedded-compute-platforms]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The microcontroller as a system]]"]
requires: ["[[The microcontroller as a system]]"]
causes: []
neighbour: ["[[Timers and PWM]]", "[[Power domains and sleep modes]]", "[[Reset and the boot chain]]", "[[UART: asynchronous framing on an agreed baud rate]]"]
same_principle: []
analogy:
  - target: "[[Gearing a bicycle from one pedal cadence]]"
    breaks_where: "gears only divide or multiply a rate that is already there; a PLL also locks phase to its reference and takes time to do so, and a stopped pedal (crystal) must be restarted before any gear works"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why a clock system exists rather than one oscillator: every synchronous block needs an edge to act on and the chip needs several rates at once (a core at tens or hundreds of megahertz, a 32.768 kHz timebase that keeps running in sleep, peripheral clocks that divide cleanly to a baud rate or a sample rate), and no single source serves them, because a crystal is accurate but fixed in frequency and slow to start while an RC or digitally controlled oscillator starts in about a microsecond and needs no external parts but is off by percent; so the chip selects, divides, multiplies and gates."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'one accurate slow tick is turned into all the faster and slower ticks the chip needs, and the parts that are not needed are switched off'"
  - id: c2
    slot: mechanism
    text: "Explains the tree and the multiplier: sources (a watch crystal or a 4 to 32 MHz crystal, an internal DCO or RC, a very-low-power oscillator) feed multiplexers that pick the core clock and the peripheral clocks, dividers derive slower buses (MSP430 divides ACLK, MCLK and SMCLK by 1, 2, 4 or 8 and lets each peripheral choose its source), and a phase-locked loop multiplies: a voltage-controlled oscillator's output is divided by N and compared in phase with the reference, and the filtered error steers the VCO until the output sits at N times the reference with the crystal's long-term accuracy, which is how an 8 MHz crystal yields a core clock above 100 MHz; clocks to unused peripherals are gated off to save power."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/wikipedia-phase-locked-loop.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "Explains the edges: a PLL and a crystal need time to start and lock, so chips come out of reset on the internal oscillator and switch later (the MSP430 powers up on its DCO and the watchdog's first interval runs on it); a crystal can fail or be mis-loaded, so clock systems carry a fault detector and a fail-safe fallback (MSP430 raises an oscillator-fault NMI); the core clock can exceed what flash delivers, so a faster PLL setting adds wait states rather than proportional throughput (ARM: cores above 100 MHz against 30 to 50 MHz flash); and an RC source at a percent or two of error is fine for a synchronous bus but marginal for an asynchronous link that must stay within a few percent of its peer."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: everything downstream counts this clock, so [[Timers and PWM]] divide it with a prescaler, [[ADC basics]] convert on it, [[Power domains and sleep modes]] are defined by which oscillators stay running (MSP430 LPM3 keeps only the 32 kHz crystal for the real-time clock), [[Reset and the boot chain]] starts on the RC source, [[Power versus performance]] turns on frequency and voltage, and on an SoC the same tree is driven by the kernel's frequency scaling (Jetson modes cap CPU, GPU and memory clocks)."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-power-and-thermal.md
    source_confidence: solid
  - id: m1
    text: "a PLL makes a clock more accurate than its reference"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/wikipedia-phase-locked-loop.md
    source_confidence: thin
  - id: m2
    text: "the chip runs from the crystal straight after reset"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "After a firmware update a board's serial output is garbage for the first few tens of milliseconds after reset and then clean. What in the clock system explains this, and what would you check?"
  - lens: what_if
    text: "If the external crystal cracked in the field, what would a well-designed microcontroller do, and which of its functions would still be trustworthy afterwards?"
  - lens: why_not
    text: "Why do chip designers multiply a slow crystal with a feedback loop instead of simply fitting a crystal at the core frequency?"
---

# Clocks, oscillators and the PLL

**In one breath.** The clock system takes one or two oscillators and turns them into every rate the chip needs. The PLL is the part that multiplies a slow, accurate crystal up to a fast core clock.

**Why it exists.** Every synchronous block needs an edge to act on, and the chip needs several rates at once. The core wants tens or hundreds of megahertz. A 32 kHz timebase has to keep running in sleep. A UART or ADC wants a clock that divides cleanly to its baud or sample rate. No single source does all that. A quartz crystal is accurate but fixed and slow to start. An internal RC oscillator starts in about a microsecond and needs no parts on the board, but is off by a percent or more.

**How it works.** Sources feed multiplexers that pick the core clock and the peripheral clocks. Dividers derive slower buses, and each peripheral can often choose its own source. To go faster than the crystal, the PLL runs a voltage-controlled oscillator, divides its output by N, and compares that with the reference in phase. The error steers the oscillator until the output sits at exactly N times the reference. So an 8 MHz crystal becomes a core clock above 100 MHz with the crystal's long-term accuracy. Clocks to unused peripherals are gated off to save power. Everything downstream counts these edges: [[Timers and PWM]] divide it with a prescaler, [[Power domains and sleep modes]] are defined by which oscillators stay on.

**Where it breaks.** Crystals and PLLs take time to start and lock, so chips come out of reset on the internal oscillator and switch later; [[Reset and the boot chain]] begins on the RC source. A crystal can fail or be badly loaded, so the clock system watches it and falls back. A PLL does not make a clock more accurate than its reference. Faster is not always faster: above about 100 MHz the core outruns its flash and gains wait states, not throughput. And an RC clock fine for a synchronous bus can push a [[UART: asynchronous framing on an agreed baud rate]] out of tolerance with its peer.

**Nearest thing you already know.** It is gearing a bicycle from one pedal cadence. The analogy stops at the PLL: gears only scale a rate that already exists, while a PLL also locks phase to its reference and needs time to get there, and a stopped crystal must restart before any gear works.

## Notes

The PLL mechanism is sourced only from Wikipedia here (the ST clock-control wiki could not be fetched), so criterion c2 and misconception m1 are marked thin. The MSP430 family in the cached guide uses a DCO rather than a PLL; the tree, dividers, fail-safe and start-on-internal-oscillator behaviour are documented there (ACLK, MCLK and SMCLK with divide-by-1, 2, 4 or 8 and per-peripheral source selection).

## Sources

- [MSP430x2xx Family User's Guide (TI SLAU144K)](sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md)
- [Wikipedia: Phase-locked loop](sources/embedded-compute-platforms/wikipedia-phase-locked-loop.md)
- [Cortex-M for Beginners (ARM, 2016)](sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md)
- [Jetson power and thermal (Nvidia r36.3)](sources/embedded-compute-platforms/nvidia-jetson-power-and-thermal.md)
