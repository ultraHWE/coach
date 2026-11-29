---
slug: stack-sizing-and-stack-overflow
name: "Stack sizing and stack overflow as silent corruption"
subjects: [embedded-firmware]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Startup: from the reset vector to main()]]", "[[No heap, or a bounded one: static allocation against fragmentation]]"]
causes: []
neighbour: ["[[The MPU as the only process isolation you get]]", "[[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]]", "[[Faults, asserts, reset causes and post-mortem without a console]]", "[[The interrupt service routine as a callback that preempts you mid-statement]]"]
same_principle: []
analogy:
  - target: "[[A thread's stack on a server, which the kernel grows on demand and guards with an unmapped page]]"
    breaks_where: "the server stack ends in a guard page that turns overflow into a segmentation fault; a microcontroller stack ends in whatever variable the linker placed next, so overflow overwrites it silently, and the symptom appears somewhere unrelated later"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why stacks are a budget on a microcontroller and what goes wrong when the budget is exceeded: the linker reserves a fixed region for the main stack (picolibc: 'the stack is placed at the end of RAM; the __stack_size value in the linker script specifies how much space to reserve'), and every RTOS task gets its own fixed-size stack when created, so the stack grows downward into whatever the linker placed below it, which is the heap or another task's stack or global data; the Cortex-M core implements 'a full descending stack' with no check, so an overflow does not fault, it overwrites, and FreeRTOS reports stack overflow as 'the second most common source of support requests'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'each task has a fixed-size stack you chose; if a call chain or a local array is bigger than you guessed it scribbles over the neighbour's memory and nobody tells you'"
  - id: c2
    slot: mechanism
    text: "Explains what consumes stack and why the worst case is hard to see: every call pushes a return address and saved registers, every local array lives there, and on Cortex-M each interrupt pushes an eight-word frame (or a 26-word one with floating-point state) onto whichever stack is active, so the deepest moment is the longest call chain plus the deepest interrupt nesting at that instant, which a normal run rarely reaches; interrupts use the main stack while an RTOS gives tasks the process stack (Arm: 'in Handler mode, the processor always uses the main stack'), so the main stack must cover the worst interrupt nesting on top of whatever runs on it; and printf, recursion and large stack-allocated structs are the usual culprits because their depth is not visible at the call site."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the detection methods and what each misses: FreeRTOS fills a task's stack with a known pattern at creation and uxTaskGetStackHighWaterMark reports 'the minimum amount of remaining stack space that has been available since the task started executing', which measures the deepest observed use, not the worst possible; its overflow check runs only at a context switch, by which time 'corruption may already have happened'; a guard region implemented with the MPU (Zephyr's hardware stack protection, 'a small write-protected memory management region must immediately precede the stack buffer') turns the first overflowing write into a fault but costs an MPU region and alignment; static analysis of the call graph gives a bound but not through function pointers or recursion; so the practice is to size generously, measure the high-water mark under stress, and leave a guard."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: the initial stack pointer is the first word loaded in [[Startup: from the reset vector to main()]] and the region is reserved by the same budget as [[No heap, or a bounded one: static allocation against fragmentation]]; each task in [[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]] brings its own stack and its own overflow; interrupt frames from [[The interrupt service routine as a callback that preempts you mid-statement]] land on the main stack; the only hardware that makes overflow visible is [[The MPU as the only process isolation you get]]; and when it is not visible, the symptom is one of the mysterious crashes investigated in [[Faults, asserts, reset causes and post-mortem without a console]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-user-mode-and-memory-protection.md
    source_confidence: solid
  - id: m1
    text: "'a stack overflow on a microcontroller produces a stack overflow error like on a desktop'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md
    source_confidence: solid
  - id: m2
    text: "'the high-water mark measured in testing is the worst case the stack will ever need'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A product passes a week of soak testing, then in the field a configuration structure occasionally turns to garbage, always shortly after a burst of network traffic that triggers logging from a low-priority task. Give two hypotheses that involve the stack and the single measurement that would confirm one of them."
  - lens: what_if
    text: "If interrupt handlers were given their own dedicated stack instead of sharing the main stack, which overflow risks would change for the main program, for the handlers and for the RAM budget?"
  - lens: why_not
    text: "Why not simply give every task a very large stack to be safe, given that overflow is so hard to detect?"
---

# Stack sizing and stack overflow as silent corruption

**In one breath.** Every stack on a microcontroller is a fixed size someone guessed. Go past it and nothing crashes; you just overwrite whatever sits next to it, and something unrelated breaks later.

**Why it exists.** The linker reserves a fixed region for the main stack, and an RTOS gives each task its own fixed stack at creation. The stack grows down into whatever the linker put below it: the heap, another task's stack, global data. The Cortex-M stack has no limit check. So an overflow does not fault, it overwrites. FreeRTOS lists stack overflow as its second most common support request.

**How it works.** Every call pushes a return address and saved registers. Every local array lives on the stack. Every interrupt pushes a frame of eight words, or far more with floating-point state, onto whichever stack is active. Interrupts always use the main stack, while an RTOS runs tasks on their own stacks. So the main stack must cover the worst interrupt nesting on top of its own use. The deepest moment is the longest call chain plus the deepest nesting at the same instant, which an ordinary run rarely reaches. printf, recursion and big structs on the stack are the usual culprits, because their depth is invisible at the call site.

**Where it breaks.** Each detection method misses something. Filling the stack with a pattern and reading the high-water mark tells you the deepest use you have seen, not the worst possible. The RTOS overflow check runs at a context switch, after the damage is done. A guard region from [[The MPU as the only process isolation you get]] turns the first bad write into a fault, but costs a region and alignment. Static analysis of the call graph gives a bound, but not through function pointers or recursion. So: size generously, measure the high-water mark under stress, and keep a guard. When none of that catches it, you end up in [[Faults, asserts, reset causes and post-mortem without a console]].

**Nearest thing you already know.** It is a thread's stack on a server, grown on demand and ending in an unmapped guard page. The analogy stops at the end of the region: the server's guard page turns overflow into a segfault, while the microcontroller's stack ends in a neighbour's variable.

## Notes

The stack reservation is from picolibc; the full-descending stack, the exception frame (eight words, or 26 with floating-point state) and the main stack in Handler mode from the Arm user guide; the high-water mark and overflow checking from the FreeRTOS kernel book; the MPU guard region from Zephyr's memory protection design.

## Sources

- [FreeRTOS Kernel Book: stack overflow, high-water mark](sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md)
- [Cortex-M4 Devices Generic User Guide: stacks, exception stack frame](sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md)
- [Zephyr: hardware stack overflow protection](sources/embedded-firmware/zephyr-user-mode-and-memory-protection.md)
- [picolibc: stack area](sources/embedded-firmware/gnu-ld-linker-scripts-and-picolibc-linking.md)
