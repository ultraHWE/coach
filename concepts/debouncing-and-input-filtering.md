---
slug: debouncing-and-input-filtering
name: "Debouncing, sampling and filtering: the software side of GPIO and ADC"
subjects: [embedded-firmware]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[GPIO and pin multiplexing]]", "[[ADC basics]]", "[[The tick, time bases and software timers]]"]
causes: []
neighbour: ["[[The interrupt service routine as a callback that preempts you mid-statement]]", "[[The state machine as the structure of event-driven firmware]]", "[[Low power in software: scheduler-driven sleep, wake sources and the duty-cycle arithmetic]]"]
same_principle: []
analogy:
  - target: "[[Debouncing a search box so that a request fires only after typing has paused]]"
    breaks_where: "the UI debounce delays one clean event stream to save requests; the firmware debounce reconstructs a clean event from a physically dirty signal in which a single press produces a burst of edges for milliseconds, and a wrong window either misses real presses or counts phantom ones"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the physical fact and why software must deal with it: 'when the contacts of any mechanical switch bang together they rebound a bit before settling', so one press produces a burst of edges, and Ganssle's measurements of eighteen switches found an average of about 1.5 ms of bouncing with a worst case of 6.2 ms on most and one that bounced for 157 ms on release, with sub-microsecond glitches that 'will occasionally pervert the debounce routine' if the pin is tied to an interrupt; the same situation recurs in analogue form, where an ADC reading of a slowly varying quantity carries noise that a single sample cannot distinguish from a real change, so both need a software filter with a time constant chosen from the signal's physics, not from guesswork."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/ganssle-debouncing.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a button does not go from off to on once, it chatters for a few milliseconds; the software has to wait until it has been steady long enough to count it'"
  - id: c2
    slot: mechanism
    text: "Explains the software designs and why sampling beats edges: a periodic sample from a timer at a rate faster than the bounce (every few milliseconds) feeds either a counter that must reach a threshold of consecutive agreeing samples before the state is accepted, or a shift register whose recent history must match a pattern, so the decision is made on evidence over a window longer than the worst bounce and a glitch of one sample is ignored; the ADC equivalent is averaging a block of samples or an exponential filter with a chosen weight, or a median to reject single spikes; edge interrupts, by contrast, fire on every bounce and every glitch, so a pin interrupt is used only to wake the system or to start a sampling window, never to count presses; and the debounced input is then an event handed to a state machine, with press, release and hold distinguished by timing."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/ganssle-debouncing.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the trade-offs and where each design fails: a longer window rejects longer bounces but adds latency a user can feel and can miss a fast double press, so the window is set from the measured bounce of the actual part, not from a rule of thumb ('identical switches were not particularly identical'); polling costs a periodic wake, which in a sleeping device is a power cost, so the usual compromise is an edge interrupt to wake and then timed sampling until the input is stable; averaging an ADC hides a real step change behind the filter's delay and a median of three cannot remove two consecutive spikes; a filter running at a tick that jitters or is delayed by higher-priority work changes its own time constant; and a switch that wipes rather than bounces, sitting in the undefined logic band for milliseconds, defeats any purely digital filter and needs hysteresis or a Schmitt input."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/ganssle-debouncing.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is the software half of [[GPIO and pin multiplexing]] and [[ADC basics]]; its sampling clock is [[The tick, time bases and software timers]]; its edge-to-wake pattern is [[The interrupt service routine as a callback that preempts you mid-statement]] used for the one thing an edge is good for; the events it produces feed [[The state machine as the structure of event-driven firmware]]; and its polling cost is one of the budget items in [[Low power in software: scheduler-driven sleep, wake sources and the duty-cycle arithmetic]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/ganssle-debouncing.md
    source_confidence: solid
  - id: m1
    text: "'an edge-triggered interrupt on the button pin is the right way to count presses'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/ganssle-debouncing.md
    source_confidence: solid
  - id: m2
    text: "'switches bounce for a few microseconds, so any delay of a millisecond or so is plenty'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/ganssle-debouncing.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A product counts button presses in a pin-change interrupt and users report double counts on one batch of units but not another, both using the same firmware. Explain what differs between the batches, why the interrupt design exposes it, and how you would redesign the input handling and choose its timing."
  - lens: what_if
    text: "If the sampling timer that drives a debounce routine were moved to a low-priority task that is sometimes delayed by 20 ms, what happens to the routine's effective window and what might the user see?"
  - lens: why_not
    text: "Why not debounce in hardware with a capacitor and resistor on every input, so that the firmware can trust its edges?"
---

# Debouncing, sampling and filtering: the software side of GPIO and ADC

**In one breath.** A button does not go from off to on once; it chatters for milliseconds. The software waits until the input has been steady long enough before it believes it.

**Why it exists.** When metal contacts bang together they bounce before settling, so one press is a burst of edges. Measured switches bounced about 1.5 ms on average, up to 6 ms on most parts, and one bounced for 157 ms on release, with sub-microsecond glitches mixed in. An analogue reading has the same problem in another form: one noisy sample looks just like a real change. Both need a filter whose time constant comes from the physics of the signal, not a guess.

**How it works.** A timer samples the pin every few milliseconds, faster than the bounce. Each sample feeds a counter that must see enough agreeing samples in a row, or a short history that must match a pattern. Only then does the state change. The decision rests on evidence over a window longer than the worst bounce, and a one-sample glitch is ignored. An ADC reading gets an average, an exponential filter or a median. The clean result goes to [[The state machine as the structure of event-driven firmware]] as an event, with press, release and hold told apart by timing. Edge interrupts fire on every bounce, so the pin interrupt only wakes the system or starts a sampling window; it never counts presses.

**Where it breaks.** A longer window rejects longer bounces but adds lag a user feels and can miss a quick double press. So set it from the measured bounce of your actual part; identical switches turn out not to be identical. Polling means a periodic wake, which costs power in a sleeping device, so the usual compromise is edge-to-wake, then timed sampling until stable. Averaging hides a real step behind delay. A median of three cannot remove two spikes in a row. A tick that jitters, or is delayed by higher-priority work, changes the filter's time constant. And a switch that wipes slowly through the undefined logic band beats any digital filter; it needs hysteresis or a Schmitt input.

**Nearest thing you already know.** It is debouncing a search box so a request fires only after typing pauses. The analogy stops at the signal: the UI delays a clean event stream to save requests, while firmware rebuilds a clean event from a dirty one, and a wrong window misses real presses or counts phantom ones.

## Notes

Solid for the bounce data and the edge-versus-sampling argument (Ganssle part 1). The specific counter and shift-register algorithms are in Ganssle's part 2, which was not cached, and the ADC filtering is general practice without a cached source.

## Sources

- [Ganssle: a guide to debouncing, part 1](sources/embedded-firmware/ganssle-debouncing.md)
