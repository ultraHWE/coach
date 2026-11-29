---
slug: user-space-kernel-space-and-system-calls
name: "User space and kernel space: the MMU boundary and system calls"
subjects: [embedded-linux]
kind: definition
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Microprocessor and SoC versus microcontroller]]"]
causes: []
neighbour: ["[[Firmware: a program with no operating system underneath]]", "[[Undefined behaviour with nothing underneath to catch it]]", "[[Embedded Linux against an RTOS: when you need an MMU, a filesystem and a network stack]]", "[[Abstraction layers: hardware, boot, OS, application]]"]
same_principle: ["[[The MPU as the only process isolation you get]]"]
analogy:
  - target: "[[A client calling a backend through a narrow, versioned API that never trusts its input]]"
    breaks_where: "the boundary is enforced by the CPU itself (privilege level and page permissions), not by a network; a crossing costs a CPU mode switch, not a network round trip; the server side shares the client's machine, so one bug in the kernel takes down every process at once; and this API is never versioned out: system calls and their behaviour are kept for as long as anything uses them"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem the split solves: many programs share one CPU, one memory and the same devices, so something privileged must 'Manage all the hardware resources: CPU, memory, I/O.' and 'Handle concurrent accesses and usage of hardware resources from different applications', for example one network interface used by many applications at once; that something is the kernel, applications ask it for services rather than touching hardware, and 'The main interface between the kernel and user space is the set of system calls', about 400 of them, normally reached through the C library rather than directly."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-kernel-intro-and-constraints.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'programs run in a locked room; the kernel holds the keys to the hardware and the memory, and a program has to ask it through a fixed set of requests'"
  - id: c2
    slot: mechanism
    text: "Explains how the boundary is enforced by the MMU: with virtual memory 'each and every memory access uses a virtual address', which the CPU translates through page tables, so each process sees only the pages mapped for it and the mapping carries permissions; virtual memory 'provides a mechanism for the protection and controlled sharing of data between processes', and kernel memory is mapped privileged, so user code cannot read or write it; a stray access becomes a fault the kernel handles (a signal to that one process) rather than silent corruption; on a processor without an MMU this does not exist ('The memory management for systems without an MMU is called nommu'), which is why the split needs an application processor."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/linux-mm-concepts.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains a system call as the one controlled door: 'The system call is the fundamental interface between an application and the Linux kernel.'; the C library wrapper is usually thin, 'doing little work other than copying arguments to the right registers', then executes the architecture's trap instruction (svc on arm64, with the call number in a register), which switches the CPU to privileged mode at a fixed kernel entry point; the kernel runs the request on behalf of the calling process, copies data across rather than trusting user pointers, and returns; failure comes back as 'a negative error number' that the wrapper turns into -1 and errno; devices are reached the same way, as files in /dev opened, read, written and controlled with ioctl."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/man-syscalls.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the trade-offs of the boundary: code in the kernel has 'No memory protection' and the kernel 'just dumps oops messages on the system console' when it touches an illegal address, so a driver bug can take down the whole system while the same bug in a process kills only that process; moving work out to user space buys safety ('Driver code can be killed and debugged. Cannot crash the kernel.') at the cost of access and latency ('Less straightforward to handle interrupts: increased latency.'), and moving it in buys direct access at the cost of risk; every crossing costs a mode switch, which is why hot paths batch work or map memory instead (performance gains 'thanks to the avoidance of system calls'); and the user-space side is stable ('Only new entries can be added') while the in-kernel API is not."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-kernel-intro-and-constraints.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: it needs the MMU that separates the application processor from the microcontroller in [[Microprocessor and SoC versus microcontroller]], and it is the main reason to choose Linux in [[Embedded Linux against an RTOS: when you need an MMU, a filesystem and a network stack]]; [[The MPU as the only process isolation you get]] is the same principle (hardware-enforced privilege and memory permissions) with a few regions instead of page tables; [[Firmware: a program with no operating system underneath]] and [[Undefined behaviour with nothing underneath to catch it]] are the world without it; above it sit [[Talking to hardware from user space: the GPIO character device, i2c-dev, spidev and IIO]], the non-preemptible system calls that [[PREEMPT_RT: bounded latency on Linux, measured with cyclictest, and when the hard loop stays on an MCU]] addresses, and the tools of [[Debugging on target: serial console, kernel log, gdbserver, ftrace and perf]], which each see one side of the boundary."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-kernel-intro-and-constraints.md
    source_confidence: solid
  - id: m1
    text: "'a kernel module is isolated from the rest of the kernel the way one process is isolated from another'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/kernel-hacking-guide.md
    source_confidence: solid
  - id: m2
    text: "'the C library does file and device I/O itself, so ordinary programs rarely enter the kernel'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/man-syscalls.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A data-logging process on an embedded Linux board dereferences a stale pointer and dies, and everything else keeps running. A week later an out-of-tree driver makes the same kind of mistake and the board resets. Explain why the same class of bug had such different consequences."
  - lens: what_if
    text: "If this application moved from a Linux SoC to a bare-metal Cortex-M microcontroller, what changes about what happens when it writes to a peripheral register?"
  - lens: why_not
    text: "Why does a Linux application read a sensor by opening a file and calling read(), instead of calling a function inside the sensor's driver directly?"
---

# User space and kernel space: the MMU boundary and system calls

**In one breath.** On Linux your program runs in a locked room. The kernel owns the hardware and the memory map, and the only way out of the room is a system call.

**Why it exists.** Many programs share one CPU, one memory and one set of devices. Something privileged has to referee: hand out memory, multiplex the network card between many sockets, keep one program from scribbling on another. That referee is the kernel. Programs ask it for services; they never touch the hardware themselves.

**How it works.** The MMU does the locking. Every address a program uses is virtual, translated through page tables the kernel owns, and each page carries permissions. Kernel pages are marked privileged, so user code cannot reach them. To get anything done, the C library loads a call number and arguments into registers and executes a trap instruction. The CPU switches to privileged mode at a fixed kernel entry point. The kernel does the work for that process, copies data across instead of trusting user pointers, and returns a result or an error. Devices are reached the same way, as files under /dev.

```mermaid
flowchart LR
  A[application] -->|calls| G[C library wrapper]
  G -->|number and args in registers, trap| E[kernel entry]
  E -->|dispatch| H[system call handler]
  H -->|driver call| D[driver and hardware]
  H -->|result or negative errno| G
  G -->|value, or -1 and errno| A
```

**Where it breaks.** The protection only covers user space. A bad pointer in a process kills that process. The same bug in a driver or module can take the whole board down. So moving code out of the kernel buys safety and costs latency and access. Every crossing also costs a mode switch, which is why hot paths batch work or map memory. Without an MMU there is no boundary at all.

**Nearest thing you already know.** It is a client calling a backend through a narrow API that never trusts its input. The analogy stops at the hardware: the CPU enforces this boundary, a call costs a mode switch rather than a network round trip, and a backend bug here crashes every client at once.

## Notes

The trap instruction and registers are per architecture (svc #0 with the number in w8 on arm64; swi on 32-bit ARM EABI; syscall on x86-64). The vDSO turns a few frequent calls such as gettimeofday into ordinary function calls. The MMU source is the kernel memory-management overview cached under embedded-compute-platforms.

## Sources

- [Bootlin, Linux kernel training: system calls, kernel constraints, user space drivers](sources/embedded-linux/bootlin-kernel-intro-and-constraints.md)
- [Linux kernel documentation: memory management concepts](sources/embedded-compute-platforms/linux-mm-concepts.md)
- [syscalls(2)](sources/embedded-linux/man-syscalls.md)
- [syscall(2)](sources/embedded-linux/man-syscall.md)
- [vdso(7)](sources/embedded-linux/man-vdso.md)
- [Unreliable Guide To Hacking The Linux Kernel](sources/embedded-linux/kernel-hacking-guide.md)
- [ioctl(2)](sources/embedded-linux/man-ioctl.md)
- [Linux kernel documentation: adding a new system call](sources/embedded-linux/kernel-adding-syscalls.md)
- [signal(7)](sources/embedded-linux/man-signal.md)
