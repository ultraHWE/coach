---
slug: debugging-embedded-linux
name: "Debugging on target: serial console, kernel log, gdbserver, ftrace and perf"
subjects: [embedded-linux]
kind: tool
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[User space and kernel space: the MMU boundary and system calls]]", "[[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]"]
causes: []
neighbour: ["[[Debugging real-time code: probe, breakpoints, trace and the cost of printf]]", "[[Faults, asserts, reset causes and post-mortem without a console]]", "[[UART: asynchronous framing on an agreed baud rate]]", "[[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]]"]
same_principle: []
analogy:
  - target: "[[Observability for a remote service: console logs, a remote debugger attached to a container, and tracing and profiling in production]]"
    breaks_where: "a cloud service ships its logs over a network that is up before the service starts and runs on machines with spare CPU; on a board the network may not exist yet, the serial line is the only channel during boot, the host debugger needs exact copies of the target's unstripped binaries and libraries, a kernel crash takes the debugging session down with it, and tracing or a breakpoint changes the timing of a small CPU enough to hide the bug or trip a watchdog"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why debugging an embedded Linux target is different: the board has no screen and often no network during boot, storage is small, and so 'binaries are stripped, without debug_info' and 'embedding the gdb program on embedded targets is rarely desirable'; the work is therefore split across a link, with the heavy tools and the symbols on the host and only small agents on the target ('Remote debugging is preferred'), and the serial console is the one channel that works from the first bootloader line onward."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-application-debugging.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the board is too small and too blind to debug itself, so you watch its serial port and drive the debugger from your laptop, keeping the symbols there'"
  - id: c2
    slot: mechanism
    text: "Explains the kernel side: the kernel writes every message into a ring buffer ('All the messages, regardless of their priority, are stored in the kernel log ring buffer'), read with dmesg, and 'Messages with a priority lower than the loglevel also appear on the console' named by console=, usually a UART; pr_debug and dev_dbg messages can be switched on per file or module at run time with dynamic debug 'by writing commands to /proc/dynamic_debug/control'; if the kernel dies 'before the tty layer, serial driver and serial console are properly registered', earlycon or earlyprintk gives output from the first instructions; an oops with symbol names needs KALLSYMS and debug info to decode; and kgdb lets 'The execution of the kernel' be 'fully controlled by gdb from another machine, connected through a serial line.'; printing itself costs time, since logs are slow at 115200 baud."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-kernel-debugging.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the user-space side: the target runs gdbserver ('gdbserver is used on the target system (only 400 KB on arm).') to start a program or attach to a running one, and the host runs the cross gdb with the unstripped binary, points it at the target's libraries with set sysroot, and connects with target remote over TCP or serial; for crashes that happen without a debugger attached, 'Use ulimit -c unlimited in the shell starting the application' (or set core_pattern) so Linux writes a core file, 'a snapshot of the whole process memory at the moment of the crash', which the host gdb opens next to the matching binary; and strace shows every system call a process makes, which 'Allows to see what any of your processes is doing' without any symbols."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-application-debugging.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains tracing and profiling and their costs: ftrace is built into the kernel, 'Traces events, defined within the kernel code, in per-cpu buffers', can trace any kernel function, and has 'Negligible overhead when tracing is not enabled at run-time', with latency tracers for scheduling delays; perf samples hardware counters and tracepoints and is 'Very versatile, but tied to the kernel version', so it must be built from the same kernel source as the target; the limits are that every observer perturbs timing on a small CPU (most debug options 'introduce latencies due to heavy logging'), a breakpoint stops a process long enough for peers, watchdogs and timeouts to react, and a kernel crash ends the session that was watching it."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-preempt-rt-slides.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: below it is [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]], the wiring of the console and the JTAG path for when the kernel never starts, over [[UART: asynchronous framing on an agreed baud rate]]; [[User space and kernel space: the MMU boundary and system calls]] decides which tool sees what (strace at the system call boundary, gdbserver inside one process, ftrace and kgdb in the kernel); the host gdb needs the sysroot from [[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]]; a device that never appears is a [[The Linux driver model: buses, devices, drivers and probe matched by compatible string]] question ('If your device is not probed, try enabling CONFIG_DEBUG_DRIVER'); the latency tracers serve [[PREEMPT_RT: bounded latency on Linux, measured with cyclictest, and when the hard loop stays on an MCU]]; and the printf cost and post-mortem ideas are shared with [[Debugging real-time code: probe, breakpoints, trace and the cost of printf]] and [[Faults, asserts, reset causes and post-mortem without a console]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-kernel-debugging.md
    source_confidence: solid
  - id: m1
    text: "'to debug an application on the target you need full gdb and unstripped binaries installed on the target'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/gdb-manual-gdbserver.md
    source_confidence: solid
  - id: m2
    text: "'if the serial console shows nothing after the bootloader hands over, the kernel never started'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/bootlin-kernel-debugging.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "After a kernel update the board prints the bootloader's last line on the serial console, then nothing, and the network never comes up. In the order you would try them, how would you find out whether the kernel is running and where it stops?"
  - lens: what_if
    text: "If the service you are debugging crashes only after hours in the field, where nobody can keep a debugger attached, what would you set up on the device and on your workstation so you can find the crashing line afterwards?"
  - lens: why_not
    text: "Why not put full gdb and debug-symbol builds of every library into the production image, so engineers can debug in place on any unit?"
---

# Debugging on target: serial console, kernel log, gdbserver, ftrace and perf

**In one breath.** You debug an embedded Linux board from your workstation: the serial console and the kernel log tell you what the kernel is doing, gdbserver lets your host debugger drive a process on the board, and ftrace and perf show where time goes.

**Why it exists.** The board has no screen, often no network during boot, and too little storage for debug symbols or a full debugger. So the heavy tools and the symbols stay on the host, and small agents run on the target. The serial console is the one channel that works from the first bootloader line onward.

**How it works.** The kernel keeps every message in a ring buffer you read with dmesg, and prints the important ones to the console you named on the command line. Dynamic debug turns on a driver's debug messages at run time. If the kernel dies before its serial driver loads, earlycon gives output anyway. For an application, gdbserver on the board starts or attaches to the process; gdb on the host loads the unstripped binary and the target's libraries and connects over TCP or serial. A crash with nobody attached leaves a core file you open later on the host. strace shows every system call a process makes.

```mermaid
flowchart LR
  K[kernel] -->|printk| RB[ring buffer]
  RB -->|dmesg| SH[shell on board]
  RB -->|console=| U[UART]
  U -->|serial cable| T[host terminal]
  GDB[host gdb with symbols] -->|TCP or serial| GS[gdbserver]
  GS -->|starts or attaches| P[process]
  K -->|tracefs| FT[ftrace, perf data]
  FT -->|copy to host| A[analysis]
```

**Where it breaks.** Every observer changes timing. Logging at 115200 baud is slow, a breakpoint stalls a process long enough for a watchdog to fire, and debug options add latency. perf has to match the exact kernel. A kernel crash kills the session that was watching it, so you keep the serial console, or JTAG, as the last resort.

**Nearest thing you already know.** It is observability for a remote service: console logs, a remote debugger attached to a container, tracing and profiling. It stops at the network: here the network may not be up, the serial line is the only channel during boot, and your debugger needs exact copies of the target's binaries.

## Notes

Bootlin quotes gdbserver at about 400 KB on ARM against 2.4 MB for gdb on x86. Core dump location and size are set by core_pattern and RLIMIT_CORE; systemd may take over core_pattern. kgdb and JTAG cover the kernel itself; the oops-decoding workflow is in the kernel's bug-hunting guide.

## Sources

- [Bootlin, Embedded Linux training: GDB, remote debugging, coredumps, strace, ftrace, perf](sources/embedded-linux/bootlin-el-application-debugging.md)
- [Bootlin, Linux kernel training: kernel debugging](sources/embedded-linux/bootlin-kernel-debugging.md)
- [Bootlin, Understanding Linux real-time with PREEMPT_RT (ftrace, perf, debug options)](sources/embedded-linux/bootlin-preempt-rt-slides.md)
- [Debugging with GDB: gdbserver](sources/embedded-linux/gdb-manual-gdbserver.md)
- [Linux kernel documentation: ftrace](sources/embedded-linux/kernel-ftrace.md)
- [perf wiki](sources/embedded-linux/perf-wiki.md)
- [Linux kernel documentation: serial console](sources/embedded-linux/kernel-serial-console.md)
- [core(5)](sources/embedded-linux/man-core.md)
- [Linux kernel documentation: bug hunting](sources/embedded-linux/kernel-bug-hunting.md)
