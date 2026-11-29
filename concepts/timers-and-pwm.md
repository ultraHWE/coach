---
slug: timers-and-pwm
name: "Timers and PWM"
subjects: [embedded-compute-platforms]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The microcontroller as a system]]"]
requires: ["[[Clocks, oscillators and the PLL]]", "[[Interrupts and the NVIC]]"]
causes: []
neighbour: ["[[ADC basics]]", "[[The watchdog timer]]", "[[GPIO and pin multiplexing]]"]
same_principle: []
analogy:
  - target: "[[A metronome with adjustable marks on its swing]]"
    breaks_where: "a metronome's marks are read by a person, whereas the compare match flips a pin or starts a conversion with no one watching, and the number of marks per swing is fixed by how fast the clock ticks relative to the swing"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why timing is done in hardware: a controller must measure and produce time precisely (a 20 kHz motor drive with fine duty steps, a 1 ms tick, the width of an incoming pulse), and software cannot, because its timing jitters with interrupt latency and consumes the core; so a counter does the counting and the program only sets targets, which TI states as intervals controlled by hardware without impact from interrupt latency and PWM generated with no CPU resources."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a counter that ticks with the clock and can flip a pin or raise a flag when it reaches a number you chose, so timing does not depend on the program being quick'"
  - id: c2
    slot: mechanism
    text: "Explains the machine: a counter clocked from the system clock through a divider counts up to a period register and wraps (MSP430 up mode counts to TACCR0), raising an update interrupt; compare registers hold match values and an output unit changes a pin on match, so reset-on-match and set-on-wrap (output mode 7) gives a pulse-width-modulated output whose period is the period register plus one times the clock period and whose duty is the compare value over that period; capture mode does the reverse, latching the counter on an input edge so pulse widths and frequencies are measured to one clock tick; the Orin fan controller is the same machine, a divider with a varying pulse width."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the arithmetic that limits it: duty steps equal the timer clock divided by the PWM frequency, so a 20 kHz output from a 16 MHz clock has 800 steps, under ten bits, and faster PWM or a slower clock makes control coarser; a 16-bit counter wraps at 4 ms at 16 MHz, so long intervals need the divider or overflow counting; changing a period or compare value mid-cycle produces a malformed pulse unless the new value is latched at the update event; a pulse shorter than a clock period is invisible to capture; and PWM is only a timing primitive, the average it encodes appears only after a filter or the load's own inductance."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: thin
  - id: c4
    slot: connection
    text: "Connects to the graph: it is fed by [[Clocks, oscillators and the PLL]], its events trigger [[ADC basics]] (the MSP430 converter can be started by Timer_A so samples are evenly spaced) and [[DMA: direct memory access]], it signals through [[Interrupts and the NVIC]], its outputs leave through [[GPIO and pin multiplexing]], [[The watchdog timer]] is one of its counters in a protective role, and the operating system's tick (SysTick on Cortex-M) is the timer an RTOS keeps time with."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: m1
    text: "the PWM duty cycle sets the output voltage directly, so no filter or load inductance is involved"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: thin
  - id: m2
    text: "raising the PWM frequency costs nothing; the timer simply counts faster"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A motor controller behaves well at 2 kHz PWM, but at 40 kHz the speed steps become coarse and the firmware's duty table no longer tracks. Explain from the timer arithmetic what happened, and give two ways out."
  - lens: what_if
    text: "If the compare register took effect the instant it was written rather than at the next period boundary, what would you see on the output when the duty cycle is changed every cycle?"
  - lens: why_not
    text: "Why not generate a 1 kHz square wave by toggling a pin inside a timer interrupt, since the interrupt rate is modest?"
---

# Timers and PWM

**In one breath.** A timer is a hardware counter you give targets to, so time is kept by silicon instead of by code. PWM is the most common thing you do with it: a square wave whose on-time you set with one register.

**Why it exists.** A controller has to measure and produce time precisely: a 20 kHz motor drive with fine duty steps, a 1 ms tick, the width of an incoming pulse. Software cannot do that well. Its timing jitters with interrupt latency, and it eats the core. So a counter does the counting and the program only sets the numbers.

**How it works.** The counter ticks from the system clock through a divider, set up in [[Clocks, oscillators and the PLL]]. It counts up to a period register, wraps, and can raise an interrupt through [[Interrupts and the NVIC]] each time. Compare registers hold match values. Set the pin on wrap and clear it on match, and you get PWM: the period comes from the period register, the duty from the compare value over the period. The pin leaves the chip through [[GPIO and pin multiplexing]]. Capture runs the other way: an input edge latches the counter, so you measure pulse widths and frequencies to one tick. Timer events can also start [[ADC basics]] conversions so samples are evenly spaced, or kick [[DMA: direct memory access]]. [[The watchdog timer]] is the same counter in a protective job, and an RTOS keeps time with one too.

**Where it breaks.** The limits are arithmetic. Duty resolution is the timer clock divided by the PWM frequency: 20 kHz from 16 MHz gives 800 steps, under ten bits. Faster PWM means coarser control. A 16-bit counter at 16 MHz wraps every 4 ms, so long intervals need the divider or overflow counting. Change a period or compare value mid-cycle and you get one malformed pulse, unless the new value is latched at the wrap. A pulse shorter than one tick is invisible to capture. And PWM is only timing: the average it encodes appears only after a filter or the load's own inductance.

**Nearest thing you already know.** It is a metronome with adjustable marks on its swing. The analogy stops at who reads the marks: nobody watches, the match flips a pin or starts a conversion by itself, and the number of marks per swing is fixed by how fast the clock ticks.

## Notes

Mechanism and formula from the MSP430 Timer_A chapter and the Orin fan PWM description; the shadow-register (latching) point and the filter point in c3 are standard practice not spelled out in the cached text, so c3 and m1 are marked thin. The ST timer wiki could not be fetched.

## Sources

- [MSP430x2xx Family User's Guide (TI SLAU144K)](sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md)
- [Jetson Orin NX data sheet (Nvidia, Connect Tech mirror)](sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md)
- [Cortex-M for Beginners (ARM, 2016)](sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md)
