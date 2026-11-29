---
slug: uart
name: "UART: asynchronous framing on an agreed baud rate"
subjects: [embedded-interfaces]
kind: interface
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Clocking, framing and addressing on serial links]]"]
causes: []
neighbour: ["[[SPI: the four-wire synchronous bus]]", "[[RS-232 and RS-485: electrical layers under the UART]]", "[[I2C: the open-drain two-wire bus]]"]
same_principle: []
analogy:
  - target: "[[Two drummers who agree a tempo beforehand and restart the count on every downbeat]]"
    breaks_where: "drummers hear each other continuously and correct; a UART receiver gets one edge per frame and must trust its own clock for the next nine or ten bits"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the problem a UART solves and the deal it makes: two devices want to exchange bytes over one wire per direction with no clock wire, so they agree a bit rate in advance and the receiver must work out from the signal alone when each bit is valid; the whole design is about recovering timing from a single edge and surviving the inevitable mismatch between two independent clocks."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'no clock wire, so both sides agree the speed, and every byte starts with a bit that tells the receiver when to start counting'"
  - id: c2
    slot: mechanism
    text: "Explains the frame and the receiver mechanism: the line idles high; a start bit pulls it low; 5 to 9 data bits follow (usually 8), then an optional parity bit and one or two stop bits that return it high; the receiver runs a clock 16 times the bit rate, detects the falling edge of the start bit, resets its counter, confirms the line is still low 8 counts later (so a noise spike is rejected), and then samples every 16 counts at the centre of each bit, often three times at counts 7, 8 and 9 with a majority vote."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Can derive the baud tolerance: because the receiver re-synchronises on every start bit, error does not accumulate past a frame, and the worst-case sample is the stop bit at 16 x 9.5 = 152 counts; allowing the sample to drift within the middle 75 percent of a bit on a clean link gives plus or minus 5 counts after the 1-count synchronisation uncertainty, so 5/152 = 3.3 percent total mismatch (2 percent on a slow-edged link), to be shared between the two ends, which is why a 0.5 percent ceramic resonator at each end is enough and a wrongly synthesised baud divisor is not."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains what the frame can and cannot detect and why the link is point to point: the stop bit is sampled too, and a low there is reported as a framing error, which is how a wrong baud rate or a break shows up; a parity bit catches an odd number of flipped bits and nothing else; and because there is no address and no shared-line driver discipline, a bare UART joins exactly two devices, with multi-drop needing driver-enable control at the electrical layer (RS-485) and an addressing protocol above the UART."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Places it in the graph: it is the asynchronous answer in [[Clocking, framing and addressing on serial links]], the opposite choice from [[SPI: the four-wire synchronous bus]] and [[I2C: the open-drain two-wire bus]]; the UART itself defines only logic levels and timing, so the voltages, distances and the multi-drop question belong to [[RS-232 and RS-485: electrical layers under the UART]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md
    source_confidence: solid
  - id: m1
    text: "a UART receiver needs a clock accurate to a fraction of a percent because timing error accumulates over the whole message"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md
    source_confidence: solid
  - id: m2
    text: "the UART defines the RS-232 voltage levels"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A logger receives clean text from one board but from a second, otherwise identical board it gets occasional framing errors on long lines of output only. Explain what the two boards most likely differ in and why the errors cluster where they do."
  - lens: what_if
    text: "If frames carried 32 data bits instead of 8, what would happen to the clock accuracy both ends need, and by roughly how much?"
  - lens: why_not
    text: "Why does the receiver sample in the middle of each bit rather than right after the edge it just detected?"
---

# UART: asynchronous framing on an agreed baud rate

**In one breath.** A UART is the plain serial port: no clock wire, both sides agree the baud rate up front, and the receiver re-syncs on the start bit of every byte.

**Why it exists.** Two devices want to swap bytes over one wire each way, with no clock wire between them. So they agree a bit rate in advance. The receiver then has to work out, from the signal alone, when each bit is valid. The whole design is about recovering timing from one edge and surviving the mismatch between two independent clocks.

**How it works.** The line idles high. A start bit pulls it low. Then come the data bits, usually 8, an optional parity bit, and one or two stop bits that bring the line back high. The receiver runs a clock 16 times faster than the bit rate. It spots the falling edge of the start bit and resets its counter. Half a bit later it checks the line is still low, so a noise spike does not start a frame. From then on it samples every 16 counts, in the middle of each bit, often three times with a majority vote.

**Where it breaks.** Because it re-syncs on every start bit, timing error never builds up past one frame. You do not need a fraction-of-a-percent clock. The worst sample is the stop bit, nine and a half bits in. Keep that sample inside the middle of the bit and the two ends together can be about 3.3 percent apart on a clean link, 2 percent on a slow-edged one. So a cheap resonator at each end is fine, and a badly rounded baud divisor is not. A low stop bit is reported as a framing error, which is how a wrong baud rate or a break shows up. Parity catches an odd number of flipped bits and nothing else. With no address and no rule about who drives the line, a bare UART joins exactly two devices.

**Nearest thing you already know.** Two drummers who agree a tempo beforehand and restart the count on every downbeat. The edge: drummers hear each other all the time and correct; a receiver gets one edge per frame and must trust its own clock for the next nine or ten bits. It is the asynchronous answer in [[Clocking, framing and addressing on serial links]], the opposite of [[SPI: the four-wire synchronous bus]] and [[I2C: the open-drain two-wire bus]], and it defines only logic levels and timing; voltages, distance and multi-drop belong to [[RS-232 and RS-485: electrical layers under the UART]].

## Notes

The point-to-point statement is inferred from AN2141 and the RS-485 guide's requirement that only one driver be enabled at a time; no cached source states it in so many words, so c4 is marked thin. Frame: 5 to 9 data bits. Numbers from Maxim AN2141: start confirmed 8 counts after the edge, samples at counts 7, 8 and 9, worst case at 16 x 9.5 = 152 counts, 5/152 = 3.3 percent total mismatch shared between the ends.

## Sources

- [Maxim AN2141: Determining Clock Accuracy Requirements for UART Communications](sources/embedded-interfaces/maxim-an2141-uart-clock-accuracy.md)
- [TI SLLA272D: The RS-485 Design Guide](sources/embedded-interfaces/ti-slla272-rs485-design-guide.md)
