---
slug: adc-basics
name: "ADC basics"
subjects: [embedded-compute-platforms]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: ["[[The microcontroller as a system]]"]
requires: ["[[Timers and PWM]]", "[[Clocks, oscillators and the PLL]]"]
causes: []
neighbour: ["[[DMA: direct memory access]]", "[[GPIO and pin multiplexing]]", "[[Hailo-15H and neural-network accelerators]]"]
same_principle: []
analogy:
  - target: "[[Weighing with a balance and a set of binary weights]]"
    breaks_where: "the balance assumes the object sits still on the pan; the converter copies the input onto a capacitor first, and if the source cannot charge that capacitor in time the thing being weighed is already wrong"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what the converter must do and what decides whether it can: the world is analog and the controller digital, so a voltage must become a code; the number of codes (2 to the N for N bits) and the rate in samples per second set what firmware can see, but the converter only measures correctly if the signal is presented properly: settled onto its sampling capacitor and compared against a quiet, accurate reference, so the input network and the reference are part of the converter's accuracy, not separate concerns."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it turns a voltage into a number by comparing it against a known reference, and the number is only as good as the reference and as the time the input is given to settle'"
  - id: c2
    slot: mechanism
    text: "Explains a successive-approximation converter as a black box: a switch connects the input to a sampling capacitor for the sampling time, then opens, and a binary search compares the held voltage against a converter-internal DAC driven from the reference, one bit per clock, so N bits take about N conversion clocks; the code is the input over the reference times 2 to the N; conversions start from software or a timer so samples fall at precise instants, channels share one converter through a multiplexer in single, repeated or sequence modes, and a data-transfer or DMA engine stores results without the CPU (MSP430 ADC10: 10-bit SAR above 200 ksps, on-chip 1.5 or 2.5 V reference, Timer_A trigger)."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the input-settling limit with the datasheet model: during sampling the input looks like the source resistance plus the internal multiplexer resistance charging the sampling capacitor, and the capacitor must reach within half a least-significant bit, so the sampling time must exceed (R_source plus R_internal) times ln(2 to the N+1) times C_sample; with the MSP430's 2 kilohm and 27 pF a 10 kilohm source needs more than 2.47 microseconds for 10 bits, so a high-impedance sensor needs a longer sample window or a buffer or the reading droops; reference noise and drift bound accuracy below the resolution, so 10 bits of resolution is not 10 bits of accuracy; and the conversion clock bounds throughput."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is triggered by [[Timers and PWM]] so that samples are evenly spaced, drained by [[DMA: direct memory access]], signalled through [[Interrupts and the NVIC]], clocked from [[Clocks, oscillators and the PLL]], its inputs are analog-mode pads of [[GPIO and pin multiplexing]] with the digital receiver disabled, and on a vision SoC such as [[Hailo-15H and neural-network accelerators]] the image sensor's own converters feed the ISP with the same settling and reference concerns at megapixel rates."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: thin
  - id: m1
    text: "a 12-bit converter gives 12-bit accurate readings regardless of what drives it"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: m2
    text: "a shorter sampling time always means a faster and equally good conversion"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A thermistor divider built from 100 kilohm resistors reads correctly on the bench, but reads low and noisy once the firmware raises the sample rate. Explain what is happening at the converter's input, and give two fixes."
  - lens: what_if
    text: "If the reference voltage drifted by one percent with temperature, how would the readings change, and which parts of the system would and would not notice?"
  - lens: why_not
    text: "Why not sample as fast as the converter allows and average in software, instead of configuring long sample times?"
---

# ADC basics

**In one breath.** The ADC turns a pin voltage into a number by comparing it against a reference. The number is only as good as that reference and as the time you give the input to settle.

**Why it exists.** Sensors speak in volts and firmware speaks in integers. Something has to sit between them and say "this voltage is 612 out of 1024". How many codes you get and how many samples per second you get decide what the firmware can see at all. But the converter only measures what is presented to it, so the circuit driving the pin and the reference are part of its accuracy, not someone else's problem.

**How it works.** A successive-approximation converter does it in two steps. First a switch connects the input to a small sampling capacitor for the sampling window, then opens, so the converter holds a frozen copy. Then it runs a binary search: compare the held voltage against an internal DAC fed from the reference, keep or drop one bit, move to the next. One bit per clock, so ten bits take about ten conversion clocks. The code comes out as the input over the reference, scaled to the resolution. A timer from [[Timers and PWM]] starts each conversion so samples land evenly spaced, the conversion clock comes from [[Clocks, oscillators and the PLL]], several pins share one converter through a multiplexer, and [[DMA: direct memory access]] carries results away without waking the core.

**Where it breaks.** The input has to charge that capacitor to within half a code before the switch opens. The source resistance plus the internal switch resistance form an RC with the capacitor, and the datasheet gives the minimum sampling time from it. A high-impedance sensor with a short window reads low and drifts; the fix is a longer window or a buffer amplifier. The reference is the other trap: every code is a fraction of it, so its noise and drift cap accuracy below the resolution. Ten bits of resolution is not ten bits of accuracy.

**Nearest thing you already know.** It is a balance with a set of binary weights: try the biggest, keep it or take it off, then the next. The analogy stops at the pan: the balance assumes the object sits still, while the converter weighs a copy, and if the source could not charge that copy in time you weighed the wrong thing.

## Notes

Source confidence is thin: the only cached primary is the MSP430 ADC10 chapter (the ST ADC wiki could not be fetched), though its settling formula and figures are exact. Anti-aliasing and oversampling are left out of the criteria for lack of a cached source and belong to an opened layer.

## Sources

- [MSP430x2xx Family User's Guide (TI SLAU144K)](sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md)
