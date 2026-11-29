---
slug: isr-as-preempting-callback
name: "The interrupt service routine as a callback that preempts you mid-statement"
subjects: [embedded-firmware]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Interrupts and the NVIC]]", "[[Startup: from the reset vector to main()]]", "[[volatile, compiler reordering and memory barriers]]"]
causes: []
neighbour: ["[[The superloop: polling and cooperative scheduling]]", "[[The ISR-to-main race: atomicity, critical sections and disabling interrupts]]", "[[Queues, semaphores, notifications and the ISR-safe API]]", "[[Stack sizing and stack overflow as silent corruption]]", "[[Debouncing, sampling and filtering: the software side of GPIO and ADC]]"]
same_principle: []
analogy:
  - target: "[[A callback registered with an event emitter]]"
    breaks_where: "an emitter's callback runs when the loop gets to it, after the current function has returned; an ISR runs the moment the hardware asserts the line, between any two instructions of whatever was executing, on the same core, and cannot wait for anything the interrupted code holds"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why interrupts exist and what the software contract is: polling a peripheral wastes the core and notices events late, so the hardware signals the core directly and the core stops what it is doing and runs a function whose address sits in the vector table; FreeRTOS draws the line that matters for software: 'the priority of a task is assigned in software' and chosen by a scheduler, whereas 'an interrupt service routine is a hardware feature because the hardware controls which interrupt service routine will run, and when', so 'the lowest priority interrupt will interrupt the highest priority task, and there is no way for a task to pre-empt an ISR'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a function the hardware calls for you, right now, in the middle of whatever line you were on, and your code only resumes when it returns'"
  - id: c2
    slot: mechanism
    text: "Explains what the core does so that an ordinary C function can be the handler: on entry it pushes the caller-saved registers r0 to r3, r12, lr, pc and xPSR as an eight-word frame onto the current stack, fetches the handler address from the vector table in parallel, loads a special EXC_RETURN value into lr and switches to Handler mode on the main stack; the handler is plain C because the hardware has already followed the procedure call standard; returning through EXC_RETURN pops the frame and resumes the interrupted instruction stream; a pending exception at exit is tail-chained without the pop and push (Interrupt: 12 cycles to enter, 6 to chain on a Cortex-M3), and a higher-priority exception arriving during entry is taken late-arriving without redoing the stacking."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains latency, jitter and why the handler must be short: the time from the hardware event to the first handler instruction is the entry cost plus whatever currently masks the interrupt (a critical section, a higher or equal priority handler still running), so latency has a floor set by the core and a ceiling set by the longest masked region or handler in the system, and jitter is the difference; every instruction in a handler adds to the latency of every lower-priority interrupt and to the time no task can run, so the rule is to capture the event, clear the source, hand the work to a flag, queue or task, and leave (Zephyr: 'an ISR should execute quickly to ensure predictable system operation'); a handler must never block or wait, because nothing it could wait for can run until it returns; and a handler that does not clear its interrupt source, or clears it as its last write without a barrier, re-enters immediately."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-kernel-sync-interrupts-workqueues-timers.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: the hardware side, the controller, priority registers and enable bits, is [[Interrupts and the NVIC]]; the table it jumps through is set up in [[Startup: from the reset vector to main()]]; data it shares with the interrupted code needs [[volatile, compiler reordering and memory barriers]] and the atomicity rules of [[The ISR-to-main race: atomicity, critical sections and disabling interrupts]]; the work it defers goes through [[Queues, semaphores, notifications and the ISR-safe API]]; its stack frame lands on the main stack counted in [[Stack sizing and stack overflow as silent corruption]]; and a noisy input that fires it repeatedly is the problem handled in [[Debouncing, sampling and filtering: the software side of GPIO and ADC]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-cortex-m-exceptions-and-context-switching.md
    source_confidence: solid
  - id: m1
    text: "'an interrupt handler runs after the current function finishes, like a callback on an event loop'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
  - id: m2
    text: "'a high-priority RTOS task can preempt a low-priority interrupt handler'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A UART receive handler parses each incoming line fully and writes the result to a log in flash before returning. A timer-driven motor control loop on the same device has started to stutter when lines arrive. Explain the chain from the handler's length to the stutter and what the handler should do instead."
  - lens: what_if
    text: "If the core did not push any registers automatically on interrupt entry, what would the handler have to do before and after its first line of C, and what would that change about latency?"
  - lens: why_not
    text: "Why not let a handler wait on a mutex that the main code holds, since the handler clearly needs the shared data?"
---

# The interrupt service routine as a callback that preempts you mid-statement

**In one breath.** An interrupt handler is a callback the hardware calls between any two instructions of whatever you were running. Get in, note what happened, hand the work off, get out.

**Why it exists.** Polling a peripheral wastes the core and notices events late. So the hardware signals the core directly, and the core drops what it is doing to run a function whose address sits in the vector table. The key point for software: task priorities are set by a scheduler, but the hardware decides when a handler runs. The lowest-priority interrupt preempts the highest-priority task, and no task can ever preempt a handler.

**How it works.** The line goes up. The core pushes eight registers onto the current stack and fetches the handler address at the same time. It puts a special return value in the link register and switches to the main stack. Your handler is plain C, because the hardware has already followed the calling convention. Returning through that special value pops the frame, and the interrupted code carries on as if nothing happened. If another interrupt is pending at exit, the core chains straight into it without the pop and push, and a higher-priority one arriving during entry is taken without redoing the stacking.

**Where it breaks.** Latency is the entry cost plus whatever is masking the interrupt: a critical section, or another handler at equal or higher priority. Its ceiling is set by the longest masked region in the whole system, and jitter is the spread. Every instruction in your handler delays every lower-priority handler and every task. So capture the event, clear the source, pass the work to a flag, queue or task, and leave. Never block: nothing you could wait for can run until you return. And if you do not clear the source, or clear it as your last write with no barrier, the handler fires again immediately. Shared data needs the rules in [[The ISR-to-main race: atomicity, critical sections and disabling interrupts]].

**Nearest thing you already know.** It is a callback registered with an event emitter. The analogy stops at timing: an emitter's callback runs after the current function returns, while a handler runs the instant the line is asserted, in the middle of a statement, on the same core, and cannot wait for anything the interrupted code holds.

## Notes

Entry, stacking, the return value, tail-chaining and late arrival come from the Arm user guide and the Interrupt exception post (12 cycles to enter and 6 to chain on a Cortex-M3); the task-versus-handler priority rule from the FreeRTOS kernel book; the keep-it-short and offload guidance from Zephyr.

## Sources

- [Cortex-M4 Devices Generic User Guide: exception entry and return](sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md)
- [Interrupt: a practical guide to Cortex-M exception handling](sources/embedded-firmware/interrupt-cortex-m-exceptions-and-context-switching.md)
- [FreeRTOS Kernel Book: interrupt management](sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md)
- [Zephyr: interrupts, offloading ISR work](sources/embedded-firmware/zephyr-kernel-sync-interrupts-workqueues-timers.md)
