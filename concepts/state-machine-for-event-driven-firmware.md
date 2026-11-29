---
slug: state-machine-for-event-driven-firmware
name: "The state machine as the structure of event-driven firmware"
subjects: [embedded-firmware]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The superloop: polling and cooperative scheduling]]"]
causes: []
neighbour: ["[[Hierarchical state machines and the active object]]", "[[Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven]]", "[[The watchdog as a software contract: kick only from a health-checking loop]]", "[[Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI]]"]
same_principle: []
analogy:
  - target: "[[A reducer in a front-end store: (state, action) to new state, with no I/O inside]]"
    breaks_where: "the reducer's actions come from a dispatcher that queues them and the UI framework guarantees one at a time; in firmware the events come from interrupts and polls, the author must build the queue or the flag discipline, and a transition's actions drive hardware whose completion arrives later as another event"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem the pattern solves and why flags rot: a device's correct reaction to an event depends on what has happened before (a button means start when idle, stop when running, nothing while charging), and the naive design keeps that history in a growing set of boolean flags tested in nested conditionals, which Samek describes as code 'riddled with a disproportionate amount of convoluted conditional logic that programmers call spaghetti code'; every new event or mode multiplies the paths, and in firmware there is no framework to impose order, so the structure has to be chosen deliberately."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/samek-state-machines-and-active-objects.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'instead of twelve flags, keep one variable that says which situation you are in, and a table of what each event does in each situation'"
  - id: c2
    slot: mechanism
    text: "Explains what a state is and how the machine runs: 'states are equivalence classes of past histories of a system, all of which are equivalent in the sense that the future behavior of the system given any of these past histories will be identical', so the state variable is the minimum relevant history; the machine is the set of states plus transitions, and the program becomes a dispatch of (current state, event) to an action and a next state, as a switch, a table or a function pointer per state; it runs to completion, processing 'each event before it can start processing the next event', so no event interleaves with another's handling and the machine is never observed between states; and hardware operations that take time are started by an action and completed by a later event (a transfer-done interrupt, a timeout), which is what makes the pattern the natural non-blocking shape for a superloop job or a driver."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/samek-state-machines-and-active-objects.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where the flat machine strains and the rules that keep it honest: a flat machine repeats itself, because an event handled the same way in several states (an error, a power-off, a cancel) must be written in each, which is the repetition hierarchical states remove; a machine whose events are not queued can lose one that arrives while another is being handled, so the event source is either a flag that is set and cleared atomically or a real queue; guard conditions with side effects make transitions depend on evaluation order, so guards must be pure; and 'the responsiveness of a state machine is determined by its longest RTC step', so a long action inside a transition is the same slow job that breaks the superloop."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/samek-state-machines-and-active-objects.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is how each job of [[The superloop: polling and cooperative scheduling]] is kept non-blocking; its extension with nested states and its own queue and thread is [[Hierarchical state machines and the active object]]; a peripheral driver is one of its instances in [[Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven]]; Ganssle's watchdog kick that only fires after a sequence of checkpoints is a small state machine in [[The watchdog as a software contract: kick only from a health-checking loop]]; and because dispatch is a pure function of state and event, it is the most testable code in the firmware in [[Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/ganssle-watchdogs.md
    source_confidence: solid
  - id: m1
    text: "'a state machine is a formal technique for protocol parsers; ordinary device logic is clearer as if/else on flags'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/samek-state-machines-and-active-objects.md
    source_confidence: solid
  - id: m2
    text: "'an action inside a transition may wait for the hardware to finish, since the machine is in a defined state'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/samek-state-machines-and-active-objects.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A charger's firmware has grown to nine boolean flags and a 400-line function that decides what a button press does. A new requirement, that a fault must stop charging from any mode, needs the same code in six places. Describe how you would restructure it, what the states and events would be, and what the fault handling becomes."
  - lens: what_if
    text: "If a state machine's events were delivered directly from interrupt handlers by calling the dispatch function, instead of through a flag or queue, what could go wrong and under what conditions?"
  - lens: why_not
    text: "Why not model the device's behaviour as a set of threads, each blocking on the thing it waits for, which reads as straight-line code?"
---

# The state machine as the structure of event-driven firmware

**In one breath.** Instead of a pile of flags and nested ifs, you name the states the device can be in and write, for each state and event, what to do and where to go next.

**Why it exists.** What a device should do with an event depends on what happened before. A button means start when idle, stop when running, nothing while charging. The naive way to remember history is a growing set of boolean flags tested in nested conditionals. Every new event or mode multiplies the paths, until you have spaghetti nobody can reason about. Firmware has no framework to impose order, so you choose the structure on purpose.

**How it works.** A state is the minimum history that matters: all the pasts that lead to the same future. The machine is the states plus the transitions between them. Your code becomes one dispatch: take the current state and the event, run an action, move to the next state. You can write it as a switch, a table or one function per state. It runs to completion, one event at a time, so events never interleave and nobody sees the machine between states. Hardware that takes time is started by an action and finished by a later event, such as a transfer-done interrupt or a timeout. That is why it is the natural non-blocking shape for a job in [[The superloop: polling and cooperative scheduling]], and for a driver.

**Where it breaks.** A flat machine repeats itself. An event handled the same way in several states, an error, a power-off, a cancel, has to be written in each; [[Hierarchical state machines and the active object]] removes that. Without a queue, an event that arrives during another one's handling can be lost, so use a flag set and cleared atomically, or a real queue. Guard conditions with side effects make transitions depend on evaluation order, so keep guards pure. And the machine is only as responsive as its longest step: a slow action inside a transition is the same slow job that breaks a superloop.

**Nearest thing you already know.** It is a reducer in a front-end store: state plus action gives new state, with no I/O inside. The analogy stops at the plumbing: the store's dispatcher queues actions and guarantees one at a time, while in firmware events come from interrupts and polls, you build the queue, and actions drive hardware whose completion comes back later as another event.

## Notes

The spaghetti-code diagnosis, the definition of state, run-to-completion and the longest-step limit are quoted from Samek's crash course and FSM page; the watchdog kick as a small state machine from Ganssle. The reducer analogy is the researcher's. Because dispatch is a pure function of state and event, it is the most testable code in the firmware.

## Sources

- [Samek: a crash course in UML state machines; FSM key concept](sources/embedded-firmware/samek-state-machines-and-active-objects.md)
- [Ganssle: great watchdog timers](sources/embedded-firmware/ganssle-watchdogs.md)
