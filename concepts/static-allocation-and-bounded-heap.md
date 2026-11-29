---
slug: static-allocation-and-bounded-heap
name: "No heap, or a bounded one: static allocation against fragmentation"
subjects: [embedded-firmware]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Firmware: a program with no operating system underneath]]", "[[The cross toolchain and the linker script as the placement of code and data]]"]
causes: []
neighbour: ["[[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]]", "[[Stack sizing and stack overflow as silent corruption]]", "[[Queues, semaphores, notifications and the ISR-safe API]]", "[[Determinism over throughput: worst-case execution time, deadlines and bounded resources]]"]
same_principle: []
analogy:
  - target: "[[A connection pool sized at startup instead of opening a connection per request]]"
    breaks_where: "a pool that is exhausted makes a request wait or fail visibly and the pool can be resized by configuration; a firmware heap that is exhausted or fragmented returns NULL to code that may not check it, and the budget cannot grow because there is physically no more RAM"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why the desktop habit of allocating on demand is the wrong default: a microcontroller has a few kilobytes to a few hundred kilobytes of RAM, no swap and no process that dies and returns its memory, so a program that runs for years must never need more than it had at the start; the FreeRTOS authors list the reasons the general-purpose malloc is unsuitable: it is not always available, large, 'rarely thread-safe', 'not deterministic; the amount of time taken to execute the functions will differ from call to call', it 'can suffer from fragmentation (where the heap has enough free memory but not in one usable contiguous block)', and it can let 'the heap space grow into memory used by other variables'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'there is no garbage collector and no spare memory, so you decide at build time what the program will ever own and never ask for more while it runs'"
  - id: c2
    slot: mechanism
    text: "Explains the two sides of the trade-off and how each is realised: static allocation puts every buffer, task stack and kernel object in .bss or .data so the linker knows the total and the startup code zeroes it, which 'is more deterministic, removes the need to handle memory allocation failures, and removes the risk of heap fragmentation', while dynamic allocation 'reduces design and planning effort, simplifies the API, and minimizes the RAM footprint' because objects that are never simultaneously alive can share space; the middle path is a bounded heap with a chosen allocator (FreeRTOS heap_1 allocates and never frees, heap_4 coalesces adjacent free blocks to limit fragmentation, heap_5 spans several RAM regions), used during initialisation and then left alone, or fixed-size block pools where the worst case is known."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains how fragmentation and exhaustion show up and why they are so hard to see: a device that allocates and frees variable-sized packets for weeks reaches a state where total free memory is ample but no single hole fits the next request, and the failure appears as a NULL from malloc at an arbitrary moment that no test on a fresh board reproduces; the correct response is to assert on allocation failure where allocation 'shouldn't fail' so that the device reboots and records why, rather than limping on with a NULL; and the cost of the static approach is RAM that sits idle for buffers that are rarely full, which on the smallest parts forces the designer back to pools or overlays."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is a consequence of [[Firmware: a program with no operating system underneath]]; the budget is reserved by [[The cross toolchain and the linker script as the placement of code and data]] (picolibc places the heap between the end of .bss and the reserved stack); the largest static objects in an RTOS system are the per-task stacks in [[RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling]] and the fixed-length, fixed-item-size queues of [[Queues, semaphores, notifications and the ISR-safe API]]; the stack's own version of the same budget is [[Stack sizing and stack overflow as silent corruption]]; and the whole choice is one instance of [[Determinism over throughput: worst-case execution time, deadlines and bounded resources]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/gnu-ld-linker-scripts-and-picolibc-linking.md
    source_confidence: solid
  - id: m1
    text: "'as long as every malloc has a matching free, a long-running firmware cannot run out of heap'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md
    source_confidence: solid
  - id: m2
    text: "'static allocation always uses less RAM than dynamic allocation'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A gateway that forwards variable-length messages runs for about three weeks and then stops forwarding, although a memory counter shows forty percent of the heap free. Explain what state the heap is probably in, why a fresh board never shows it, and what design change removes the failure rather than postponing it."
  - lens: what_if
    text: "If a firmware moved every allocation to initialisation time and never freed anything afterwards, which of malloc's problems would disappear, which would remain, and what would the team now have to know at build time?"
  - lens: why_not
    text: "Why not use a good general-purpose allocator with coalescing and accept the occasional allocation failure, as a server would?"
---

# No heap, or a bounded one: static allocation against fragmentation

**In one breath.** A device that runs for years should own all its memory from the first second. So you allocate everything statically, or use a small heap only at start-up, and never malloc on the fly.

**Why it exists.** A microcontroller has a few kilobytes to a few hundred kilobytes of RAM. There is no swap, and no process that dies and hands memory back. The general-purpose malloc is a bad fit: it is large, rarely thread-safe, takes a different time on every call, and can let the heap grow into other variables. Worst of all, it fragments. After weeks of allocating and freeing packets of different sizes, plenty of memory is free but no single hole fits the next request. You get a NULL at a random moment that no test on a fresh board reproduces.

**How it works.** The default is static allocation. Every buffer, task stack and kernel object lives in global data, placed by [[The cross toolchain and the linker script as the placement of code and data]] and zeroed at start-up. The linker knows the total. There are no allocation failures to handle and no fragmentation. Dynamic allocation has real advantages, less planning, a simpler API, and less RAM when objects are never alive at the same time. The middle path is a bounded heap with a chosen allocator. One kind only allocates and never frees; another merges neighbouring free blocks to limit fragmentation. You use it during initialisation and then leave it alone. Or you use fixed-size block pools, where the worst case is known.

**Where it breaks.** Static allocation costs RAM that sits idle for buffers that are rarely full. On the smallest parts that pushes you back to pools or to overlaying memory, and static is not always smaller than dynamic. Matching every malloc with a free does not save you from fragmentation. And where an allocation should never fail, assert on failure, so the device reboots and records why instead of limping on with a NULL; see [[Faults, asserts, reset causes and post-mortem without a console]].

**Nearest thing you already know.** It is a connection pool sized at start-up instead of a connection per request. The analogy stops at failure and growth: an exhausted pool makes a request wait or fail visibly and can be resized in config, while a fragmented firmware heap hands NULL to code that may not check it, and there is physically no more RAM.

## Notes

The reasons malloc is unsuitable, the static-versus-dynamic trade-off and the allocator behaviours (FreeRTOS heap_1 never frees, heap_4 coalesces, heap_5 spans several RAM regions) are quoted from the FreeRTOS kernel book; the heap placement between the end of zeroed data and the stack from picolibc; the assert-on-failure practice from Interrupt.

## Sources

- [FreeRTOS Kernel Book: heap memory management](sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md)
- [picolibc: stack and heap placement](sources/embedded-firmware/gnu-ld-linker-scripts-and-picolibc-linking.md)
- [Interrupt: asserts when malloc should not fail](sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md)
