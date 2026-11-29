---
slug: watchdog-as-software-contract
name: "The watchdog as a software contract: kick only from a health-checking loop"
subjects: [embedded-firmware]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The watchdog timer]]", "[[The superloop: polling and cooperative scheduling]]"]
causes: []
neighbour: ["[[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]]", "[[Faults, asserts, reset causes and post-mortem without a console]]", "[[Mutexes, priority inversion and priority inheritance]]", "[[Low power in software: scheduler-driven sleep, wake sources and the duty-cycle arithmetic]]", "[[Debugging real-time code: probe, breakpoints, trace and the cost of printf]]"]
same_principle: ["[[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]"]
analogy:
  - target: "[[A liveness probe that restarts a container when the health endpoint stops answering]]"
    breaks_where: "a health endpoint can be made to check the dependencies that matter, and a restart is cheap and logged; a watchdog kick is a single register write that any surviving thread can perform, so the contract has to be built in software to make the kick depend on every task's progress, and the reset wipes the evidence unless firmware saves it first"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what the hardware gives and what software must add: the counter resets the chip unless kicked, but it knows nothing about what the kick means, so the whole value of the watchdog lies in a software contract that the kick is performed only when the program has demonstrated that it is working; Ganssle's rule is 'don't assume that things are fine just because some loop or ISR runs often enough to tickle the watchdog timer', because 'the entire system might be hung, but one task still responds to interrupts', and a kick from a timer interrupt therefore proves nothing; Pathfinder's reset was a correct watchdog verdict on a system whose highest-priority task had stopped progressing while everything else ran."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/ganssle-watchdogs.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the hardware only sees the kick; the program has to promise that it kicks only after checking that every part of itself is still doing its job'"
  - id: c2
    slot: mechanism
    text: "Explains the pattern for a loop and for tasks: in a superloop the kick belongs at the end of the main loop, so every job has run, and Ganssle hardens it with a small state machine, a variable set to one constant at the top of the loop and advanced at checkpoints, so that the kick routine refuses unless the whole sequence ran in order and runaway code that jumps into the kick routine finds the wrong state; with an RTOS one task owns the watchdog and every other task increments its own entry in a table each pass, and the watchdog task, once a second or so, checks that each count is within a min and max 'reasonable' for that task, kicks only if all are, and zeroes the table; Interrupt's task watchdog registers a task when it begins a unit of work and unregisters it while it waits, so the timeout bounds work and not idleness, and a software watchdog set shorter than the hardware one fires first to capture a core dump of the stuck task before the real reset."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-watchdog-best-practices.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what the contract still cannot do and the operational rules: a reset repairs nothing if the fault recurs, so firmware must read the reset cause at boot, count watchdog resets in memory that survives reset, and degrade (safe mode, disable the feature, slower retries) rather than loop forever; the interval must cover the longest legitimate pause, a flash erase, a radio connection, a sleep period, which forces either a long interval or a watchdog clocked to run through sleep, since a device that must wake only to kick spends its power budget on the watchdog; under a debugger a halted core stops kicking, so the watchdog must be paused on halt or the session is unusable; and the hardware kick must never be reachable from an ISR or a library convenience, because a kick that any surviving piece of code can perform destroys the evidence the contract relies on."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-watchdog-best-practices.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is the software half of [[The watchdog timer]] and applies the detector of [[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]] to the program's own progress; the kick point is the end of [[The superloop: polling and cooperative scheduling]] or a monitor task among [[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]]; the hang it catches most famously is [[Mutexes, priority inversion and priority inheritance]]; the reset cause and crash record it needs are kept by [[Faults, asserts, reset causes and post-mortem without a console]]; its interval collides with the sleep periods of [[Low power in software: scheduler-driven sleep, wake sources and the duty-cycle arithmetic]]; and its behaviour under a halted core is a rule of [[Debugging real-time code: probe, breakpoints, trace and the cost of printf]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/ganssle-watchdogs.md
    source_confidence: solid
  - id: m1
    text: "'kicking the watchdog from a periodic timer interrupt is fine because the interrupt stops when the system crashes'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/ganssle-watchdogs.md
    source_confidence: solid
  - id: m2
    text: "'once the watchdog has reset the device the problem is handled; recording why is a debugging nicety'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/interrupt-watchdog-best-practices.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A gateway with six RTOS tasks kicks the watchdog from its highest-priority task, which runs every 100 ms. Customers report that the device sometimes stops forwarding data for hours but never resets. Explain why the watchdog is satisfied, and redesign the kick so that this failure would be caught, naming what each task would have to do."
  - lens: what_if
    text: "If a product's longest legitimate operation grew from 50 ms to 3 seconds because a new flash part needs longer erases, what are the options for the watchdog contract and what does each cost in detection time and in code?"
  - lens: why_not
    text: "Why not disable the watchdog in production, since a device that resets itself loses data and the logs show the resets anyway?"
---

# The watchdog as a software contract: kick only from a health-checking loop

**In one breath.** The watchdog resets the chip unless you kick it. It only means something if your code kicks it after proving every part of the program is still making progress.

**Why it exists.** The hardware has no idea what a kick means. All the value lies in a software rule: kick only when the program has shown it works. The whole system can be hung while one interrupt still fires, so a kick from a timer interrupt proves nothing. On Pathfinder the watchdog was right: the bus task had stopped progressing while everything else ran.

**How it works.** In [[The superloop: polling and cooperative scheduling]] the kick goes at the end of the loop, after every job has run. Ganssle hardens it with a tiny state machine: a variable set at the top of the loop and advanced at checkpoints. The kick routine refuses unless the whole sequence ran in order, so runaway code that jumps into it finds the wrong state. With an RTOS, one task owns the watchdog and every other task bumps its own counter each pass. The monitor kicks only if every count is in that task's reasonable range. A task can register when it starts work and unregister while it waits, so the timeout bounds work, not idleness. A shorter software watchdog can fire first to dump the stuck task before the real reset.

**Where it breaks.** A reset fixes nothing if the fault comes back. So read the reset cause at boot, count watchdog resets in memory that survives reset, and degrade, safe mode or the feature off, instead of looping forever; see [[Faults, asserts, reset causes and post-mortem without a console]]. The interval must cover the longest legitimate pause: a flash erase, a radio connection, a sleep. Otherwise the device wakes just to kick and burns its power budget. A debugger halting the core stops the kicks, so pause the watchdog on halt. And never make the kick reachable from an interrupt or a library helper; a kick anything can do destroys the evidence.

**Nearest thing you already know.** It is a liveness probe that restarts a container when the health endpoint stops answering. The analogy stops at the endpoint: a health check can test the dependencies that matter, while a kick is one register write any surviving thread can do, so the contract is yours to build, and the reset wipes the evidence unless firmware saves it first.

## Notes

The never-from-an-interrupt rule, the state-machine kick and the per-task count table are from Ganssle; the task watchdog, software watchdog, reboot reason and debugger behaviour from Interrupt's watchdog post; the Pathfinder detection from the Pathfinder account.

## Sources

- [Ganssle: great watchdog timers for embedded systems](sources/embedded-firmware/ganssle-watchdogs.md)
- [Interrupt: a guide to watchdog timers for embedded systems](sources/embedded-firmware/interrupt-watchdog-best-practices.md)
- [Mars Pathfinder priority inversion](sources/embedded-firmware/mars-pathfinder-priority-inversion.md)
