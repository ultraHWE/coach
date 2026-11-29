---
slug: determinism-wcet-and-bounded-resources
name: "Determinism over throughput: worst-case execution time, deadlines and bounded resources"
subjects: [embedded-firmware]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]]", "[[The interrupt service routine as a callback that preempts you mid-statement]]", "[[The tick, time bases and software timers]]"]
causes: []
neighbour: ["[[Mutexes, priority inversion and priority inheritance]]", "[[No heap, or a bounded one: static allocation against fragmentation]]", "[[Hierarchical state machines and the active object]]", "[[Debugging real-time code: probe, breakpoints, trace and the cost of printf]]"]
same_principle: ["[[The budget and the margin: subtract every known loss from what is available, and design to what remains]]"]
analogy:
  - target: "[[A latency SLO such as p99 under 200 ms]]"
    breaks_where: "a percentile tolerates a tail by definition and is measured on traffic that already happened; a hard deadline tolerates no tail at all, so the quantity that matters is the worst case over every possible execution, which measurement systematically underestimates and only analysis of all paths can bound"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the principle and why embedded work inverts the server's priorities: a control loop, a motor commutation, a bus protocol with a response window, fail when a result is late, not when it is slow on average, so the quantity that matters is the worst-case execution time of each piece of work plus the worst-case interference from everything that can preempt it, and the design goal is that this bound fits inside the deadline with margin; throughput, average latency and the p99 that a service is tuned for say nothing about the one execution that misses, which is why Wilhelm et al. open with 'hard real-time systems need to satisfy stringent timing constraints' and 'upper bounds on the execution times are needed to show the satisfaction of these constraints'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/wilhelm-wcet-survey.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'it is not how fast it usually is, it is whether it can ever be too late, and one late result is a failure'"
  - id: c2
    slot: mechanism
    text: "Explains why 'it usually finishes in time' is not a guarantee and how a bound is actually obtained: measuring end-to-end times over test cases 'will in general overestimate the BCET and underestimate the WCET and so are not safe for hard real-time systems', because the worst input, the worst cache state and the worst coincidence of interrupts were not in the test set; a safe bound comes only from 'methods that consider all possible execution times', which abstract the program and hardware and so overestimate, trading precision for safety; in practice firmware gets its bound by construction, bounded loops, no recursion, no allocation, short critical sections, known interrupt nesting, and then measures with a cycle counter under worst-case load to check the construction, with the response time of a task being its own worst case plus the worst case of every higher-priority task and interrupt that can run in the window."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/wilhelm-wcet-survey.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where determinism is spent and what it costs: every mechanism that improves the average, caches, branch prediction, malloc, priority inheritance, a daemon task, a long critical section, widens the gap between the typical and the worst case and makes the worst case harder to bound ('the hardware has reached a complexity which is extremely hard to model'); so a deterministic design often runs slower on average, reserves RAM it rarely uses, pins work to fixed periods and separates time-critical work (short, high priority, bounded, measured) from best-effort work (logging, a display, a shell) that runs at low priority and may be late without consequence; and the separation only holds if the best-effort work never holds a resource the critical work needs, which is the lesson of Pathfinder."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is the reason behind the fixed priorities of [[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]], the short handlers of [[The interrupt service routine as a callback that preempts you mid-statement]], the fixed budgets of [[No heap, or a bounded one: static allocation against fragmentation]], and the choice between tick-resolution and hardware timing in [[The tick, time bases and software timers]]; its enemies are the unbounded delays of [[Mutexes, priority inversion and priority inheritance]]; its measuring instrument is the cycle counter and trace of [[Debugging real-time code: probe, breakpoints, trace and the cost of printf]]; the run-to-completion step of [[Hierarchical state machines and the active object]] is its unit of analysis; and it is the same principle as [[The budget and the margin: subtract every known loss from what is available, and design to what remains]], with time as the quantity budgeted."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/samek-state-machines-and-active-objects.md
    source_confidence: solid
  - id: m1
    text: "'if a task finished within its deadline in a week of testing, its worst-case execution time is known'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/wilhelm-wcet-survey.md
    source_confidence: solid
  - id: m2
    text: "'a faster processor is the way to make a late task meet its deadline'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/wilhelm-wcet-survey.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A motor controller's 1 kHz loop has measured at 300 microseconds worst case over a month, with a 1 ms deadline, yet a customer reports a stall once a week. The same device runs a file-system task at lower priority that occasionally erases a flash sector. Explain how the loop could miss despite the measurement, and what in the design violates the separation the principle demands."
  - lens: what_if
    text: "If a microcontroller with no cache were replaced by a faster one with a cache and branch predictor, what happens to the average execution time, the worst-case bound and the confidence in the bound, and why might the slower part be the better choice?"
  - lens: why_not
    text: "Why not size everything for the measured p99.9 plus a safety factor, as a service team would, instead of reasoning about the worst case over all paths?"
---

# Determinism over throughput: worst-case execution time, deadlines and bounded resources

**In one breath.** In firmware, late is wrong. What you design for is the slowest possible run of each job, not the average, and you make sure even that fits the deadline with room to spare.

**Why it exists.** A control loop, a motor commutation step or a bus reply with a response window fails when one result is late. Being fast on average does not help. Throughput, mean latency and p99 say nothing about the one run that misses. So the number that matters is the worst-case execution time of each job plus the worst interference from everything that can preempt it.

**How it works.** You cannot get that number by testing. Timing test runs underestimates the worst case, because the worst input, the worst cache state and the worst pile-up of interrupts were never in the test set. A safe bound only comes from reasoning over every possible path, which overestimates on purpose. In practice firmware earns its bound by construction: bounded loops, no recursion, no allocation after start-up, short critical sections, known interrupt nesting. Then you measure with a cycle counter under worst-case load to check the construction. A task's response time is its own worst case plus that of every higher-priority task and interrupt that can run in the window.

**Where it breaks.** Everything that improves the average, caches, branch prediction, malloc, priority inheritance, a long critical section, widens the gap to the worst case and makes it harder to bound. So a deterministic design often runs slower on average and reserves RAM it rarely touches. It splits time-critical work (short, high priority, measured) from best-effort work like logging or a display, which may be late without harm. That split only holds if the best-effort side never holds a resource the critical side needs; that is the Pathfinder lesson behind [[Mutexes, priority inversion and priority inheritance]]. A faster chip is not the fix for a late task either.

**Nearest thing you already know.** It is like a latency objective such as p99 under 200 ms. The analogy stops at the tail: a percentile tolerates one by definition and is measured on traffic that already happened, while a hard deadline tolerates none, across every execution that could ever happen.

## Notes

Solid for the worst-case definitions and the measurement-versus-analysis argument (Wilhelm et al.), the priority and determinism trade-offs (FreeRTOS), and run-to-completion as the unit of analysis (Samek). The time-critical versus best-effort split is the researcher's synthesis of the Pathfinder lesson and the RTOS guidance.

## Sources

- [Wilhelm et al.: the worst-case execution-time problem](sources/embedded-firmware/wilhelm-wcet-survey.md)
- [FreeRTOS Kernel Book: task priorities and worst-case execution time](sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md)
- [Samek: run-to-completion](sources/embedded-firmware/samek-state-machines-and-active-objects.md)
- [Mars Pathfinder priority inversion](sources/embedded-firmware/mars-pathfinder-priority-inversion.md)
