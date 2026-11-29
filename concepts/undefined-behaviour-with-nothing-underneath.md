---
slug: undefined-behaviour-with-nothing-underneath
name: "Undefined behaviour with nothing underneath to catch it"
subjects: [embedded-firmware]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Firmware: a program with no operating system underneath]]"]
causes: []
neighbour: ["[[Faults, asserts, reset causes and post-mortem without a console]]", "[[volatile, compiler reordering and memory barriers]]", "[[Stack sizing and stack overflow as silent corruption]]", "[[Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI]]"]
same_principle: []
analogy:
  - target: "[[An unchecked exception in a managed language]]"
    breaks_where: "the managed runtime defines what happens (a thrown exception, a stack trace, a dead thread) and guarantees the rest of the process is intact; C's undefined behaviour imposes no requirements at all, the compiler may have assumed it cannot happen and deleted the code that would have noticed, and the hardware will keep executing whatever the corrupted state points at"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what undefined behaviour is and why it is worse on a microcontroller: the standard defines it as behaviour 'for which this International Standard imposes no requirements', ranging 'from ignoring the situation completely with unpredictable results' to terminating with a diagnostic, and gives signed integer overflow as its example; on a hosted system the operating system often converts the consequence into a crash with a stack trace, but on a bare microcontroller there is no process to kill, so an out-of-bounds write lands in a neighbour's data, a null dereference reads the vector table at address zero and returns a plausible number, and the program carries on with corrupted state until something unrelated fails."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/iso-c11-n1570-excerpts.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'in C some mistakes are not errors, they are permission for anything to happen, and on a microcontroller anything usually means silently wrong rather than crash'"
  - id: c2
    slot: mechanism
    text: "Explains the two mechanisms by which the damage spreads: first the compiler, which may assume undefined behaviour never occurs and optimise on that assumption, so an overflow check written as 'if (x + 1 < x)' on a signed int can be deleted and a loop bound can be miscomputed; second the hardware, which on Cortex-M has no address translation, so the address space is flat and any pointer value is a valid-looking load or store, with only a few regions (unmapped addresses, execute-never memory, an MPU region if configured) producing a BusFault, MemManage or UsageFault, and the rest succeeding silently; the integer rules add their own trap, since unsigned arithmetic wraps by definition ('reduced modulo the number that is one greater than the largest value') while signed overflow is undefined, and promotions can turn an 8-bit or 16-bit operation into an int one the programmer did not intend."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/iso-c11-n1570-excerpts.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the discipline that answers it and its cost: fixed-width types (int16_t, uint32_t) instead of int so that sizes do not vary by compiler, explicit casts at every narrowing, no recursion and bounded loops so that stack and time are bounded, no malloc after initialisation, and asserts that stay in production builds because 'in the event of inconsistent behavior or memory corruption, crashing the device is often the safest thing you could do'; coding standards such as MISRA C turn these into mandatory, required and advisory rules with a documented deviation process, at the price of verbosity and a static-analysis tool in the pipeline; and sanitizers and unit tests on the host (UBSan, ASan in a native build) catch what the target never would."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/wikipedia-misra-c.md
    source_confidence: thin
  - id: c4
    slot: connection
    text: "Connects to the graph: it is the direct consequence of [[Firmware: a program with no operating system underneath]]; its most common instances are the silent overwrite in [[Stack sizing and stack overflow as silent corruption]] and the torn update behind [[volatile, compiler reordering and memory barriers]]; the only hardware that converts some of it into a visible event is the fault machinery in [[Faults, asserts, reset causes and post-mortem without a console]]; and the cheapest place to catch it is the host build in [[Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md
    source_confidence: solid
  - id: m1
    text: "'signed and unsigned overflow both just wrap around in C'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/iso-c11-n1570-excerpts.md
    source_confidence: solid
  - id: m2
    text: "'asserts should be compiled out of production firmware because a crash is worse than carrying on'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A device misbehaves only after running for about 49 days, and the code uses a millisecond tick counter to compute elapsed time with a subtraction and a comparison. Give two hypotheses, one about integer types and one about where the result is used, and the check that separates them."
  - lens: what_if
    text: "If a microcontroller had a memory management unit and a kernel that mapped the first page as inaccessible, which of the firmware's undefined-behaviour bugs would become visible crashes and which would stay silent?"
  - lens: why_not
    text: "Why not write firmware in a language with bounds checks and a garbage collector and avoid this whole class of problem?"
---

# Undefined behaviour with nothing underneath to catch it

**In one breath.** In C, some bugs mean anything can happen. On a server the OS usually turns that into a crash you can see; on a microcontroller the program just keeps running on corrupted state.

**Why it exists.** The C standard says undefined behaviour carries no requirements at all. The result can be anything from silently ignoring it with unpredictable results to stopping with a message; its own example is signed integer overflow. On a hosted system, the operating system often catches the consequence and gives you a crash and a stack trace. A bare microcontroller has no process to kill. An out-of-bounds write lands in a neighbour's data. A null dereference reads the vector table at address zero and returns a plausible number. The program carries on until something unrelated fails.

**How it works.** Two things spread the damage. First the compiler: it may assume undefined behaviour never happens and optimise on that basis. A signed overflow check written as "x + 1 < x" can be deleted outright, and a loop bound can come out wrong. Second the hardware: Cortex-M has no address translation, so almost any pointer value is a valid-looking load or store. Only a few regions, unmapped addresses, execute-never memory, an MPU region if you set one up, raise a fault; the rest succeed silently. The integer rules add a trap of their own. Unsigned arithmetic wraps by definition; signed overflow is undefined. And promotions can quietly turn an 8-bit or 16-bit operation into an int one.

**Where it breaks.** There is no safety net, so the answer is discipline. Use fixed-width types instead of int. Cast explicitly at every narrowing. No recursion, bounded loops, no malloc after start-up. Keep asserts in production, because crashing on corruption is often the safest move; see [[Faults, asserts, reset causes and post-mortem without a console]]. Coding standards such as MISRA C turn this into mandatory, required and advisory rules with a documented deviation process, at the price of verbosity and a static analyser in the pipeline. Sanitizers on a host build catch what the target never will, in [[Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI]].

**Nearest thing you already know.** It is like an unchecked exception in a managed language. The analogy stops at definition: the runtime defines what happens and keeps the rest of the process intact, while C defines nothing, the compiler may have removed the code that would have noticed, and the hardware keeps running whatever the corrupted state points at.

## Notes

The standard's definitions are from the C11 draft (N1570, clauses 3.4.3, 6.2.5 and 6.5) and the fault behaviour from Interrupt and Arm. The coding-standard point (c3) is thin: MISRA C is cited through a Wikipedia summary and the BARR-C site could not be cached.

## Sources

- [ISO C11 draft N1570: 3.4.3, 6.2.5, 6.5](sources/embedded-firmware/iso-c11-n1570-excerpts.md)
- [Interrupt: faults, MPU, asserts](sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md)
- [Wikipedia: MISRA C (summary)](sources/embedded-firmware/wikipedia-misra-c.md)
- [Zephyr: native_sim with ASan and UBSan](sources/embedded-firmware/zephyr-testing-native-sim-coredump-tfm.md)
