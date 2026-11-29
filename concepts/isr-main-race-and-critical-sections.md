---
slug: isr-main-race-and-critical-sections
name: "The ISR-to-main race: atomicity, critical sections and disabling interrupts"
subjects: [embedded-firmware]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The interrupt service routine as a callback that preempts you mid-statement]]", "[[volatile, compiler reordering and memory barriers]]"]
causes: []
neighbour: ["[[Queues, semaphores, notifications and the ISR-safe API]]", "[[Mutexes, priority inversion and priority inheritance]]", "[[The superloop: polling and cooperative scheduling]]"]
same_principle: []
analogy:
  - target: "[[A data race between two threads on shared state]]"
    breaks_where: "between threads either side can be made to wait, so a lock works; between an ISR and the code it interrupted only one side can wait, the handler can never block on the main code, so the only lock available is to keep the handler from running at all, by masking the interrupt for the few instructions that must not be split"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the race and why it is not the thread race the learner knows: main code reads a shared counter, buffer index or multi-byte value, an interrupt fires between two of its instructions and modifies the same object, and main continues with a half-old, half-new picture; it looks like a threading bug but the usual cure fails, because the handler cannot wait for a lock the interrupted code holds (it would wait forever, since the holder cannot run until the handler returns), and volatile only ensures the accesses happen, not that they are indivisible; FreeRTOS states the goal as ensuring 'once a task starts to access a shared resource that is not re-entrant and not thread-safe, the same task has exclusive access to the resource until the resource has been returned to a consistent state'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the interrupt can land between any two machine instructions of your line of C, so a read-modify-write or a 32-bit value on a small chip can be torn, and the handler cannot be asked to wait'"
  - id: c2
    slot: mechanism
    text: "Explains what is and is not atomic and how a critical section works: on Cortex-M an aligned 32-bit load or store is a single instruction and cannot be split, but a read-modify-write (counter++, a register bit set), any 64-bit value and any multi-word structure are several instructions and can be; on an 8-bit core even a 16-bit value is two accesses; the basic critical section therefore disables interrupts around the few instructions that must not be split, either all of them (PRIMASK) or those up to a chosen priority (BASEPRI, which is what FreeRTOS's taskENTER_CRITICAL does so that higher-priority, non-kernel interrupts stay live), with nesting tracked by a count so an inner section does not re-enable interrupts for an outer one; and the multi-reader pattern that avoids the lock altogether is a single-producer single-consumer ring buffer where each side writes only its own index."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the cost and the traps: every cycle with interrupts masked adds directly to the latency of every interrupt, so FreeRTOS warns that 'basic critical sections must be kept very short, otherwise they will adversely affect interrupt response times', and Zephyr that 'a thread is not allowed to sleep while holding an IRQ lock'; masking only a priority band means a handler above the band can still interrupt the section and so 'those interrupts are not permitted to call FreeRTOS API functions'; an interrupt whose priority is left at the default, highest, level on Cortex-M silently falls outside the kernel's masked band and corrupts kernel data, which FreeRTOS names 'the number one cause of support requests'; and a critical section protects against the ISR but not against a DMA controller writing the same buffer, which needs a different discipline."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is the direct consequence of [[The interrupt service routine as a callback that preempts you mid-statement]] sharing an address space with the code it interrupts; it needs [[volatile, compiler reordering and memory barriers]] so the compiler actually performs the accesses the section protects; the way to avoid most instances is to pass data instead of sharing it, through [[Queues, semaphores, notifications and the ISR-safe API]]; the task-to-task version of the same problem, where both sides can wait, is solved by [[Mutexes, priority inversion and priority inheritance]]; and in a [[The superloop: polling and cooperative scheduling]] design the flag the handler sets and the loop clears is the canonical shared object."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-kernel-sync-interrupts-workqueues-timers.md
    source_confidence: solid
  - id: m1
    text: "'a mutex is the right way to protect data shared between an interrupt handler and the main code'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md
    source_confidence: solid
  - id: m2
    text: "'incrementing a volatile counter is atomic because volatile forces a single access'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/gcc-manual-volatiles.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A packet counter incremented in a receive interrupt and decremented in the main loop occasionally drifts by one on a device that otherwise works. The variable is declared volatile. Walk through the instruction-level interleaving that produces the drift and the smallest change that removes it."
  - lens: what_if
    text: "If a design disabled all interrupts for the whole of a 2 ms flash write to protect a shared buffer, what would happen to a UART receiving at 115200 baud during that time, and what alternative protects the buffer without that effect?"
  - lens: why_not
    text: "Why not give interrupt handlers the ability to wait on a lock, since the hardware could in principle suspend the handler and resume the interrupted code?"
---

# The ISR-to-main race: atomicity, critical sections and disabling interrupts

**In one breath.** If a handler and your main code touch the same data, the handler can land halfway through your update. You cannot lock against it; you can only stop it from running for a few instructions.

**Why it exists.** Main code reads a counter, a buffer index or a multi-byte value. An interrupt fires between two of its instructions and changes the same thing. Main carries on with a picture that is half old, half new. It looks like a threading bug, but the threading fix fails. The handler cannot wait on a lock the interrupted code holds: the holder cannot run until the handler returns, so it would wait forever. And volatile makes sure the accesses happen, not that they are indivisible.

**How it works.** First know what can tear. On Cortex-M an aligned 32-bit load or store is one instruction and cannot be split. But counter++ is a read, a modify and a write, so it can. So can any 64-bit value or multi-word structure; on an 8-bit core even a 16-bit value is two accesses. The fix is a critical section: mask interrupts around the few instructions that must not be split. You can mask all of them, or only those up to a chosen priority, which is what FreeRTOS does so urgent non-kernel interrupts stay live. A nesting count stops an inner section from unmasking an outer one. Better still, avoid sharing: a single-producer single-consumer ring buffer where each side writes only its own index needs no lock.

**Where it breaks.** Every masked cycle adds straight to every interrupt's latency, so keep sections tiny, and never sleep holding one. If you mask only a priority band, handlers above it can still interrupt and must not call the kernel. An interrupt left at its default priority, the highest on Cortex-M, falls outside the kernel's band and corrupts kernel data; FreeRTOS calls this its number one support request. And masking interrupts does nothing against a DMA controller writing the same buffer. Between tasks, where both sides can wait, use [[Mutexes, priority inversion and priority inheritance]]; between a handler and a task, prefer [[Queues, semaphores, notifications and the ISR-safe API]].

**Nearest thing you already know.** It is a data race between two threads. The analogy stops at who can wait: between threads either side can block, so a lock works, while between a handler and main only main can, so the handler has to be held off rather than queued.

## Notes

Critical-section semantics, the priority band and the support-request remark are quoted from the FreeRTOS kernel book; the no-sleep-under-IRQ-lock rule from Zephyr; the limits of volatile from the GCC manual. The single-producer single-consumer ring buffer is standard practice without a cached source.

## Sources

- [FreeRTOS Kernel Book: resource management, critical sections](sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md)
- [FreeRTOS Kernel Book: troubleshooting, interrupt priorities](sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md)
- [Zephyr: interrupts, preventing interruptions](sources/embedded-firmware/zephyr-kernel-sync-interrupts-workqueues-timers.md)
- [GCC manual: volatiles](sources/embedded-firmware/gcc-manual-volatiles.md)
