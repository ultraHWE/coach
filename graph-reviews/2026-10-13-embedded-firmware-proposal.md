---
subject: embedded-firmware
date: 2026-10-13
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: approved, note: "per-item decisions in 2026-10-13-embedded-firmware.md"}
---

# Proposal: embedded-firmware (Embedded firmware: bare metal, RTOS, state machines and the discipline of software that runs on a microcontroller)

Researcher proposal, 2026-10-13, for a software engineer with ten years of backend and front-end work and no embedded experience. 30 concepts, 224 links (192 from the new files' frontmatter, 32 proposed in the other direction from existing concepts; 73 cross-topic), 31 cached sources under `sources/embedded-firmware/`. Everything is `confirmed: false`; nothing is used for gating or scheduling until the user approves. No existing file under `concepts/` was modified; the reverse links live only in `inbox/links-embedded-firmware.yaml`. The hardware side of the subject is reused from `embedded-compute-platforms` (the microcontroller, interrupts and the NVIC, timers, DMA, GPIO, ADC, clocks, reset, sleep modes, the watchdog, debug and bring-up, abstraction layers, MCU versus MPU) and the buses from `embedded-interfaces`; none was duplicated. The parallel `ros2-and-autonomy` proposal was not linked to.

Every concept body says in a sentence what the nearest software-engineering idea is and where the mapping breaks, and carries the same mapping as an `analogy` entry with `breaks_where`. Analogy targets are not concepts, so they appear in the frontmatter only and not in the links file. Every criterion is a full sentence with the reasoning, in the four slots (problem, mechanism, limits, connection), at most five points plus at most two `must_not` entries quoted as the wrong belief; every concept has three sample prompts (scenario, what-if, why-not) checked against the quality gate (one idea, a definable complete answer, mapped to the criteria, within the black-box layer, not yes/no, no key term given away).

## Sources

31 sources were cached, above the twenty asked for, because the FreeRTOS, Zephyr and Interrupt material had to be split by topic to keep each file citable and because several primary pages were unreachable and needed a substitute (see 'What could not be sourced well'). Primary first: Arm (via the Keil mirror), the C11 draft, the GCC manual, the FreeRTOS kernel book, Zephyr, GNU ld and picolibc, MCUboot, ESP-IDF, Samek's own documentation, the Pathfinder account, the WCET survey; then the Interrupt (Memfault) and Embedded Artistry blogs, Jack Ganssle's reports, one ST community post and two fetch-tool summaries (Wikipedia MISRA C, Nordic APPROTECT) that are marked thin wherever they are the only source.

| file | title |
| --- | --- |
| sources/embedded-firmware/arm-cortex-m4-generic-user-guide.md | Cortex-M4 Devices Generic User Guide (ARM DUI 0553A, 2010; Keil mirror of the Arm PDF) |
| sources/embedded-firmware/embedded-artistry-newlib-startup.md | Embedded Artistry: Exploring Startup Implementations: Newlib (ARM) (Phillip Johnston, 2019) |
| sources/embedded-firmware/espressif-esp-idf-ota.md | ESP-IDF Programming Guide: Over The Air Updates (OTA): OTA data partition, app rollback (pending-verify, confirmation, aborted), anti-rollback with the secure version counter, secure boot and flash encryption interaction |
| sources/embedded-firmware/freertos-kernel-book-developer-support-and-troubleshooting.md | FreeRTOS Kernel Book: chapter 12 Developer Support (configASSERT, run-time statistics, trace hooks) and chapter 13 Troubleshooting (interrupt priorities, stack overflow, printf, other common sources of error) |
| sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md | Mastering the FreeRTOS Real Time Kernel (FreeRTOS Kernel Book, Richard Barry et al.): chapter 3 Heap Memory Management and chapter 4 Task Management |
| sources/embedded-firmware/freertos-kernel-book-interrupts-and-resources.md | FreeRTOS Kernel Book: chapter 7 Interrupt Management and chapter 8 Resource Management (critical sections, mutexes, priority inversion and inheritance, deadlock, gatekeeper tasks) |
| sources/embedded-firmware/freertos-kernel-book-queues-timers-events-notifications.md | FreeRTOS Kernel Book: chapter 5 Queue Management, chapter 6 Software Timer Management, chapter 9 Event Groups, chapter 10 Task Notifications |
| sources/embedded-firmware/ganssle-debouncing.md | Jack Ganssle: A Guide to Debouncing, or How to Debounce a Contact in Two Easy Pages (part 1: the problem and the measured data, 2004, rev. 2014) |
| sources/embedded-firmware/ganssle-ultra-low-power.md | Jack Ganssle: Designing Ultra-Low Power Systems (special report, rev. 2019) |
| sources/embedded-firmware/ganssle-watchdogs.md | Jack Ganssle: Great Watchdog Timers for Embedded Systems (2011, updated 2016) |
| sources/embedded-firmware/gcc-manual-volatiles.md | Using the GNU Compiler Collection: 6.10 When is a Volatile Object Accessed? |
| sources/embedded-firmware/gnu-ld-linker-scripts-and-picolibc-linking.md | GNU ld manual: Linker Scripts (3, 3.1 basic concepts: sections, VMA and LMA; 3.3 simple example; 3.6.8.2 output section LMA with the ROM-to-RAM copy loop; 3.7 MEMORY command), and picolibc doc/linking.md (memory regions, section placement, initialised data copied from flash, stack and heap placement) |
| sources/embedded-firmware/interrupt-cortex-m-exceptions-and-context-switching.md | Interrupt (Memfault): A Practical guide to ARM Cortex-M Exception Handling (Chris Coleman, 2019) and ARM Cortex-M RTOS Context Switching (2019) |
| sources/embedded-firmware/interrupt-faults-mpu-asserts-noinit.md | Interrupt (Memfault): How to debug a HardFault on an ARM Cortex-M MCU (2019), Fix Bugs and Secure Firmware with the MPU (2019), Using Asserts in Embedded Systems (2019), How to implement and use .noinit RAM (2021) |
| sources/embedded-firmware/interrupt-firmware-update-and-code-signing.md | Interrupt (Memfault): Device Firmware Update Cookbook (Francois Baldassari, 2020) and Secure firmware updates with code signing (2020) |
| sources/embedded-firmware/interrupt-unit-testing-profiling-debug-interfaces.md | Interrupt (Memfault): Embedded C/C++ Unit Testing Basics (Tyler Hoffman, 2019), Profiling Firmware on Cortex-M (2020, ITM, SWO and the DWT cycle counter), A Deep Dive into ARM Cortex-M Debug Interfaces (2019) |
| sources/embedded-firmware/interrupt-watchdog-best-practices.md | Interrupt (Memfault): A Guide to Watchdog Timers for Embedded Systems (Chris Coleman, 2020) |
| sources/embedded-firmware/interrupt-zero-to-main-and-bootloader.md | Interrupt (Memfault): From Zero to main(): Bare metal C (Francois Baldassari, 2019) and From Zero to main(): How to Write a Bootloader from Scratch (2019) |
| sources/embedded-firmware/iso-c11-n1570-excerpts.md | ISO/IEC 9899:201x Committee Draft N1570 (C11): 3.4.3 undefined behavior, 5.1.2.3 program execution, 6.2.5 unsigned wrap-around, 6.5 exceptional conditions, 6.7.3 type qualifiers (volatile) |
| sources/embedded-firmware/mars-pathfinder-priority-inversion.md | Mike Jones: What really happened on Mars Rover Pathfinder (1997 account of David Wilner's RTSS keynote; mirrored by Cornell CS 614) |
| sources/embedded-firmware/mcuboot-design.md | MCUboot: Bootloader design (image format and TLVs, flash map, image slots, swap using scratch, boot swap types test/permanent/revert, image trailer, high-level operation, image swapping, swap status and reset recovery, integrity check, security and signature verification) |
| sources/embedded-firmware/nordic-nrf52840-approtect.md | Nordic Semiconductor nRF52840 Product Specification: Debug and trace, access port protection (APPROTECT) (extracted summary) |
| sources/embedded-firmware/samek-state-machines-and-active-objects.md | Miro Samek (Quantum Leaps): A Crash Course in UML State Machines (application note, parts 1 and 2 excerpts), Key Concept: Active Object (state-machine.com/active-object), Key Concept: Finite State Machine (state-machine.com/fsm) |
| sources/embedded-firmware/st-community-dma-cache-coherence.md | STMicroelectronics community: Maintaining CPU data cache coherence for DMA buffers (Piranha, 2022; summary of ST and Arm forum threads) |
| sources/embedded-firmware/wikipedia-misra-c.md | Wikipedia: MISRA C (extracted summary) |
| sources/embedded-firmware/wilhelm-wcet-survey.md | Wilhelm et al.: The Worst-Case Execution-Time Problem: Overview of Methods and Survey of Tools (ACM TECS, 2008; author-hosted PDF) |
| sources/embedded-firmware/zephyr-kernel-sync-interrupts-workqueues-timers.md | Zephyr Project documentation: Interrupts, Mutexes (priority inheritance), Semaphores, Workqueue Threads, Timers |
| sources/embedded-firmware/zephyr-kernel-threads-and-scheduling.md | Zephyr Project documentation: Kernel Services, Threads and Scheduling (and CPU idling) |
| sources/embedded-firmware/zephyr-power-management-and-flash-storage.md | Zephyr Project documentation: System Power Management (idle, power states, residency policy, wake-up events), Non-Volatile Storage (NVS, flash wear arithmetic) and Flash map |
| sources/embedded-firmware/zephyr-testing-native-sim-coredump-tfm.md | Zephyr Project documentation: Test Framework (Ztest), the native_sim board (running Zephyr as a host executable), Core Dump, and the Trusted Firmware-M overview (PSA root of trust, secure boot) |
| sources/embedded-firmware/zephyr-user-mode-and-memory-protection.md | Zephyr Project documentation: User Mode overview (threat model, design goals) and Memory Protection Design (MPU regions, hardware stack overflow, thread stacks, memory domains) |

## Concepts

| slug | name | kind | layer | is-a | part-of | requires | confidence | criteria (must_not) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| firmware-without-an-os | Firmware: a program with no operating system underneath | definition | black_box | - | - | microcontroller-as-a-system, hardware-abstraction-layers | solid | 4 (2) |
| memory-map-and-memory-mapped-registers | The memory map and memory-mapped registers as the API | interface | black_box | - | - | firmware-without-an-os, microcontroller-as-a-system | solid | 4 (2) |
| cross-toolchain-and-linker-script | The cross toolchain and the linker script as the placement of code and data | tool | black_box | - | - | memory-map-and-memory-mapped-registers | solid | 4 (2) |
| startup-from-reset-vector-to-main | Startup: from the reset vector to main() | mechanism | black_box | - | - | reset-and-boot-chain, memory-map-and-memory-mapped-registers, cross-toolchain-and-linker-script | solid | 4 (2) |
| volatile-and-memory-barriers | volatile, compiler reordering and memory barriers | mechanism | black_box | - | - | memory-map-and-memory-mapped-registers | solid | 4 (2) |
| undefined-behaviour-with-nothing-underneath | Undefined behaviour with nothing underneath to catch it | failure_mode | black_box | - | - | firmware-without-an-os | solid | 4 (2) |
| static-allocation-and-bounded-heap | No heap, or a bounded one: static allocation against fragmentation | trade_off | black_box | - | - | firmware-without-an-os, cross-toolchain-and-linker-script | solid | 4 (2) |
| stack-sizing-and-stack-overflow | Stack sizing and stack overflow as silent corruption | failure_mode | black_box | - | - | startup-from-reset-vector-to-main, static-allocation-and-bounded-heap | solid | 4 (2) |
| superloop | The superloop: polling and cooperative scheduling | design_pattern | black_box | - | - | firmware-without-an-os | solid | 4 (2) |
| isr-as-preempting-callback | The interrupt service routine as a callback that preempts you mid-statement | mechanism | black_box | - | - | interrupts-and-nvic, startup-from-reset-vector-to-main, volatile-and-memory-barriers | solid | 4 (2) |
| isr-main-race-and-critical-sections | The ISR-to-main race: atomicity, critical sections and disabling interrupts | failure_mode | black_box | - | - | isr-as-preempting-callback, volatile-and-memory-barriers | solid | 4 (2) |
| rtos-tasks-and-priority-scheduling | RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling | mechanism | black_box | - | - | superloop, isr-as-preempting-callback, stack-sizing-and-stack-overflow | solid | 4 (2) |
| tick-time-bases-and-software-timers | The tick, time bases and software timers | mechanism | black_box | - | - | rtos-tasks-and-priority-scheduling, timers-and-pwm | solid | 4 (2) |
| superloop-versus-rtos | Superloop or RTOS: when the kernel pays for itself | trade_off | black_box | - | - | superloop, rtos-tasks-and-priority-scheduling | solid | 4 (2) |
| queues-semaphores-and-isr-safe-api | Queues, semaphores, notifications and the ISR-safe API | mechanism | black_box | - | - | rtos-tasks-and-priority-scheduling, isr-main-race-and-critical-sections | solid | 4 (2) |
| mutex-priority-inversion-and-inheritance | Mutexes, priority inversion and priority inheritance | failure_mode | black_box | - | - | queues-semaphores-and-isr-safe-api | solid | 4 (2) |
| determinism-wcet-and-bounded-resources | Determinism over throughput: worst-case execution time, deadlines and bounded resources | principle | black_box | - | - | rtos-tasks-and-priority-scheduling, isr-as-preempting-callback, tick-time-bases-and-software-timers | solid | 4 (2) |
| state-machine-for-event-driven-firmware | The state machine as the structure of event-driven firmware | design_pattern | black_box | - | - | superloop | solid | 4 (2) |
| hierarchical-state-machines-and-active-objects | Hierarchical state machines and the active object | design_pattern | black_box | - | - | state-machine-for-event-driven-firmware, queues-semaphores-and-isr-safe-api | solid | 4 (2) |
| drivers-and-the-hal | Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven | design_pattern | black_box | - | - | memory-map-and-memory-mapped-registers, isr-as-preempting-callback, dma, hardware-abstraction-layers | solid | 4 (2) |
| mpu-as-process-isolation | The MPU as the only process isolation you get | mechanism | black_box | - | - | memory-map-and-memory-mapped-registers, stack-sizing-and-stack-overflow | solid | 4 (2) |
| flash-settings-wear-and-power-loss | Storing settings in flash: write granularity, wear and power loss | mechanism | black_box | - | - | memory-map-and-memory-mapped-registers | solid | 4 (2) |
| low-power-firmware-and-duty-cycle | Low power in software: scheduler-driven sleep, wake sources and the duty-cycle arithmetic | mechanism | black_box | - | - | power-domains-and-sleep-modes, tick-time-bases-and-software-timers, isr-as-preempting-callback | solid | 4 (2) |
| bootloader-image-slots-and-update | The bootloader as the deploy pipeline: image slots, signatures, update and rollback | mechanism | black_box | - | - | startup-from-reset-vector-to-main, reset-and-boot-chain, flash-settings-wear-and-power-loss | solid | 4 (2) |
| watchdog-as-software-contract | The watchdog as a software contract: kick only from a health-checking loop | design_pattern | black_box | - | - | watchdog-timer, superloop | solid | 4 (2) |
| faults-asserts-and-post-mortem | Faults, asserts, reset causes and post-mortem without a console | mechanism | black_box | - | - | undefined-behaviour-with-nothing-underneath, startup-from-reset-vector-to-main, isr-as-preempting-callback | solid | 4 (2) |
| debugging-real-time-code | Debugging real-time code: probe, breakpoints, trace and the cost of printf | tool | black_box | - | - | debug-and-bring-up, isr-as-preempting-callback | solid | 4 (2) |
| testing-firmware-off-and-on-target | Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI | design_pattern | black_box | - | - | drivers-and-the-hal, cross-toolchain-and-linker-script | solid | 4 (2) |
| debouncing-and-input-filtering | Debouncing, sampling and filtering: the software side of GPIO and ADC | mechanism | black_box | - | - | gpio-and-pin-multiplexing, adc-basics, tick-time-bases-and-software-timers | solid | 4 (2) |
| device-security-basics | Device security basics: attack surface, secure boot, debug-port locking and secrets in flash | definition | black_box | - | - | bootloader-image-slots-and-update, debugging-real-time-code | thin | 4 (2) |

Kinds: `definition` for what firmware is, the memory map as interface, and security basics; `mechanism` for startup, volatile and barriers, tasks, the tick, kernel objects, drivers' modes, the MPU, flash storage, low power, the bootloader, faults; `design_pattern` for the superloop, the state machine, the active object, drivers and the HAL, the watchdog contract, testing; `failure_mode` for undefined behaviour, stack overflow, the ISR-to-main race, priority inversion; `trade_off` for static allocation and superloop-versus-RTOS; `tool` for the toolchain and real-time debugging; `principle` for determinism and bounded resources (linked `same_principle` to the budget-and-margin principle). All thirty are `layer: black_box`, `state: unseen`.

## Links

Forward links from the new concepts' frontmatter (`ef1` to `ef192`), then the reverse links proposed from existing concepts (`ef193` to `ef224`, `neighbour` or `same_principle` only, never `requires`). The `requires` graph was checked for cycles with the confirmed links, every concept's frontmatter and these proposals together: none.

| id | from | to | type | justification | cross-topic |
| --- | --- | --- | --- | --- | --- |
| ef1 | bootloader-image-slots-and-update | startup-from-reset-vector-to-main | requires | the bootloader runs the reset-to-main sequence itself and then repeats the SP/PC load for the application |  |
| ef2 | bootloader-image-slots-and-update | reset-and-boot-chain | requires | it is the software stage of the boot chain: hardware delivers the core to the bootloader's reset vector | yes |
| ef3 | bootloader-image-slots-and-update | flash-settings-wear-and-power-loss | requires | slots, trailers and swap status are flash records that must survive power loss mid-write |  |
| ef4 | bootloader-image-slots-and-update | device-security-basics | neighbour | the signature check in the bootloader is the root of the device's secure boot |  |
| ef5 | bootloader-image-slots-and-update | debug-and-bring-up | neighbour | in development the probe bypasses the bootloader and writes the application directly | yes |
| ef6 | bootloader-image-slots-and-update | watchdog-as-software-contract | neighbour | an image that confirms itself and then hangs is caught only by the watchdog contract |  |
| ef7 | bootloader-image-slots-and-update | cross-toolchain-and-linker-script | neighbour | bootloader and application are two link scripts sharing one memory map |  |
| ef8 | cross-toolchain-and-linker-script | memory-map-and-memory-mapped-registers | requires | the MEMORY command is the chip's memory map written down for the linker |  |
| ef9 | cross-toolchain-and-linker-script | debug-and-bring-up | neighbour | the binary the linker produces is loaded through the probe described there | yes |
| ef10 | cross-toolchain-and-linker-script | startup-from-reset-vector-to-main | neighbour | the symbols the script exports are consumed by the startup copy and zero loops |  |
| ef11 | cross-toolchain-and-linker-script | static-allocation-and-bounded-heap | neighbour | the stack and heap reservations in the script are the fixed memory budget |  |
| ef12 | cross-toolchain-and-linker-script | testing-firmware-off-and-on-target | neighbour | a host build is a second configuration of the same toolchain with integer widths matched |  |
| ef13 | debouncing-and-input-filtering | gpio-and-pin-multiplexing | requires | the pin whose bouncing input is filtered is a GPIO input | yes |
| ef14 | debouncing-and-input-filtering | adc-basics | requires | the analogue filtering half operates on ADC samples and their noise | yes |
| ef15 | debouncing-and-input-filtering | tick-time-bases-and-software-timers | requires | the sampling window is driven by a periodic timer or tick |  |
| ef16 | debouncing-and-input-filtering | isr-as-preempting-callback | neighbour | an edge interrupt fires on every bounce, so it is used only to wake or start a window |  |
| ef17 | debouncing-and-input-filtering | state-machine-for-event-driven-firmware | neighbour | the debounced press, release and hold are events handed to a state machine |  |
| ef18 | debouncing-and-input-filtering | low-power-firmware-and-duty-cycle | neighbour | periodic polling of inputs is a wake-up cost in the duty-cycle budget |  |
| ef19 | debugging-real-time-code | debug-and-bring-up | requires | the probe, SWD/JTAG and the serial console are the hardware this concept uses | yes |
| ef20 | debugging-real-time-code | isr-as-preempting-callback | requires | the exception timeline captured by ITM and the halt rules presuppose how interrupts preempt |  |
| ef21 | debugging-real-time-code | faults-asserts-and-post-mortem | neighbour | the live-debugger view of the same registers the fault handler saves |  |
| ef22 | debugging-real-time-code | testing-firmware-off-and-on-target | neighbour | bugs the debugger cannot reach on target are pushed to host tests |  |
| ef23 | debugging-real-time-code | uart | neighbour | the serial console used for printf is a UART and its baud rate sets printf's cost | yes |
| ef24 | debugging-real-time-code | watchdog-as-software-contract | neighbour | a halted core stops kicking, so the watchdog must be paused under the debugger |  |
| ef25 | debugging-real-time-code | determinism-wcet-and-bounded-resources | neighbour | the cycle counter and trace are how execution time is measured against its bound |  |
| ef26 | determinism-wcet-and-bounded-resources | rtos-tasks-and-priority-scheduling | requires | response time is a task's own worst case plus interference from higher-priority tasks |  |
| ef27 | determinism-wcet-and-bounded-resources | isr-as-preempting-callback | requires | interrupt latency and handler length are terms in every worst-case bound |  |
| ef28 | determinism-wcet-and-bounded-resources | tick-time-bases-and-software-timers | requires | a deadline is stated against a time base whose resolution bounds what can be promised |  |
| ef29 | determinism-wcet-and-bounded-resources | mutex-priority-inversion-and-inheritance | neighbour | inversion is the classic unbounded delay that breaks a timing analysis |  |
| ef30 | determinism-wcet-and-bounded-resources | static-allocation-and-bounded-heap | neighbour | bounded memory is the same principle applied to RAM instead of time |  |
| ef31 | determinism-wcet-and-bounded-resources | hierarchical-state-machines-and-active-objects | neighbour | the run-to-completion step is the unit whose worst case is analysed |  |
| ef32 | determinism-wcet-and-bounded-resources | debugging-real-time-code | neighbour | measured with the cycle counter and trace described there |  |
| ef33 | determinism-wcet-and-bounded-resources | budget-and-margin-principle | same_principle | worst-case time plus interference subtracted from the deadline, with margin, is the budget principle with time as the quantity (principle: budget-and-margin-principle) | yes |
| ef34 | device-security-basics | bootloader-image-slots-and-update | requires | secure boot is the verifying path of the bootloader |  |
| ef35 | device-security-basics | debugging-real-time-code | requires | the port that is locked in production is the debug port used for debugging |  |
| ef36 | device-security-basics | mpu-as-process-isolation | neighbour | sandboxing untrusted code and read-only flash use the MPU |  |
| ef37 | device-security-basics | debug-and-bring-up | neighbour | the debug access port whose protection is a security control | yes |
| ef38 | device-security-basics | flash-settings-wear-and-power-loss | neighbour | keys and security counters are stored in flash under the same rules |  |
| ef39 | drivers-and-the-hal | memory-map-and-memory-mapped-registers | requires | a driver is functions over memory-mapped register stores |  |
| ef40 | drivers-and-the-hal | isr-as-preempting-callback | requires | an interrupt-driven driver is a state machine advanced by its ISR |  |
| ef41 | drivers-and-the-hal | dma | requires | DMA-driven I/O is the third driver mode and brings the coherency rules | yes |
| ef42 | drivers-and-the-hal | hardware-abstraction-layers | requires | driver, HAL and application are the layers named in that concept | yes |
| ef43 | drivers-and-the-hal | uart | neighbour | the UART is the first peripheral most drivers are written for | yes |
| ef44 | drivers-and-the-hal | spi-bus | neighbour | SPI transfers are a common DMA-driven driver case | yes |
| ef45 | drivers-and-the-hal | i2c-bus | neighbour | I2C drivers are the usual blocking-with-timeout case | yes |
| ef46 | drivers-and-the-hal | queues-semaphores-and-isr-safe-api | neighbour | a driver's completion becomes a give or a send to the waiting task |  |
| ef47 | drivers-and-the-hal | state-machine-for-event-driven-firmware | neighbour | a non-blocking driver is an instance of the state-machine pattern |  |
| ef48 | drivers-and-the-hal | testing-firmware-off-and-on-target | neighbour | the register boundary is where a fake is inserted for host tests |  |
| ef49 | drivers-and-the-hal | hardware-abstraction-layers | same_principle | the firmware's driver/HAL/application stack is the abstraction-layer principle applied inside one chip (principle: hardware-abstraction-layers) | yes |
| ef50 | faults-asserts-and-post-mortem | undefined-behaviour-with-nothing-underneath | requires | faults are the visible fraction of undefined behaviour |  |
| ef51 | faults-asserts-and-post-mortem | startup-from-reset-vector-to-main | requires | the .noinit region and the reset-cause read are part of the startup sequence |  |
| ef52 | faults-asserts-and-post-mortem | isr-as-preempting-callback | requires | a fault handler is an exception with the same stacked frame |  |
| ef53 | faults-asserts-and-post-mortem | watchdog-as-software-contract | neighbour | the watchdog reset is one of the causes read at boot and needs the same record |  |
| ef54 | faults-asserts-and-post-mortem | debugging-real-time-code | neighbour | the same registers inspected live under a debugger |  |
| ef55 | faults-asserts-and-post-mortem | mpu-as-process-isolation | neighbour | the MemManage fault that makes a stack overflow visible comes from the MPU |  |
| ef56 | faults-asserts-and-post-mortem | flash-settings-wear-and-power-loss | neighbour | a crash record written to flash uses the same store and hazards |  |
| ef57 | firmware-without-an-os | microcontroller-as-a-system | requires | firmware is the software layer of the microcontroller system | yes |
| ef58 | firmware-without-an-os | hardware-abstraction-layers | requires | firmware occupies the boot, OS and application layers by itself | yes |
| ef59 | firmware-without-an-os | mpu-vs-mcu | neighbour | the MCU-versus-MPU line is exactly the firmware-versus-Linux line | yes |
| ef60 | firmware-without-an-os | memory-map-and-memory-mapped-registers | neighbour | the first consequence of no OS: peripherals are addresses |  |
| ef61 | firmware-without-an-os | superloop | neighbour | the simplest structure for a program that is the whole machine |  |
| ef62 | firmware-without-an-os | undefined-behaviour-with-nothing-underneath | neighbour | the first failure consequence of no OS underneath |  |
| ef63 | flash-settings-wear-and-power-loss | memory-map-and-memory-mapped-registers | requires | flash is a region of the memory map with its own write and erase rules |  |
| ef64 | flash-settings-wear-and-power-loss | bootloader-image-slots-and-update | neighbour | image slots and swap status obey the same append-and-erase discipline |  |
| ef65 | flash-settings-wear-and-power-loss | memory-hierarchy | neighbour | flash's erase economics are the density-versus-speed trade-off at the non-volatile end | yes |
| ef66 | flash-settings-wear-and-power-loss | faults-asserts-and-post-mortem | neighbour | crash records saved to flash use this store |  |
| ef67 | flash-settings-wear-and-power-loss | error-check-matched-to-the-error-model | neighbour | the metadata CRC that marks a complete write is a check matched to the torn-write failure | yes |
| ef68 | flash-settings-wear-and-power-loss | error-check-matched-to-the-error-model | same_principle | NVS's metadata CRC is chosen to catch exactly the medium's failure, the write cut off by power loss (principle: error-check-matched-to-the-error-model) | yes |
| ef69 | hierarchical-state-machines-and-active-objects | state-machine-for-event-driven-firmware | requires | nesting and the mailbox extend the flat state machine |  |
| ef70 | hierarchical-state-machines-and-active-objects | queues-semaphores-and-isr-safe-api | requires | the active object's event queue is built from the kernel's queue |  |
| ef71 | hierarchical-state-machines-and-active-objects | determinism-wcet-and-bounded-resources | neighbour | its run-to-completion step is the unit of timing analysis |  |
| ef72 | hierarchical-state-machines-and-active-objects | mutex-priority-inversion-and-inheritance | neighbour | shared-nothing is the structural answer to inversion and deadlock |  |
| ef73 | hierarchical-state-machines-and-active-objects | superloop-versus-rtos | neighbour | the third option in the superloop-or-kernel decision |  |
| ef74 | hierarchical-state-machines-and-active-objects | rtos-tasks-and-priority-scheduling | neighbour | each active object is one task with its own stack and priority |  |
| ef75 | isr-as-preempting-callback | interrupts-and-nvic | requires | the controller, priority registers and enables are the hardware side of the ISR | yes |
| ef76 | isr-as-preempting-callback | startup-from-reset-vector-to-main | requires | the vector table the core jumps through is set up at startup |  |
| ef77 | isr-as-preempting-callback | volatile-and-memory-barriers | requires | data shared with the interrupted code must be volatile and the source cleared with a barrier |  |
| ef78 | isr-as-preempting-callback | superloop | neighbour | the superloop depends on ISRs to capture events it would poll too late |  |
| ef79 | isr-as-preempting-callback | isr-main-race-and-critical-sections | neighbour | the race that follows from sharing an address space with the interrupted code |  |
| ef80 | isr-as-preempting-callback | queues-semaphores-and-isr-safe-api | neighbour | the work an ISR defers goes through the ISR-safe API |  |
| ef81 | isr-as-preempting-callback | stack-sizing-and-stack-overflow | neighbour | the exception frame lands on the main stack counted there |  |
| ef82 | isr-as-preempting-callback | debouncing-and-input-filtering | neighbour | a bouncing input fires the ISR repeatedly, which debouncing handles |  |
| ef83 | isr-main-race-and-critical-sections | isr-as-preempting-callback | requires | the race exists because the ISR interrupts between any two instructions |  |
| ef84 | isr-main-race-and-critical-sections | volatile-and-memory-barriers | requires | the section only protects accesses the compiler actually performs |  |
| ef85 | isr-main-race-and-critical-sections | queues-semaphores-and-isr-safe-api | neighbour | passing data instead of sharing it avoids most instances |  |
| ef86 | isr-main-race-and-critical-sections | mutex-priority-inversion-and-inheritance | neighbour | the task-to-task version of the problem, where both sides can wait |  |
| ef87 | isr-main-race-and-critical-sections | superloop | neighbour | the flag set by an ISR and cleared by the loop is the canonical shared object |  |
| ef88 | low-power-firmware-and-duty-cycle | power-domains-and-sleep-modes | requires | the states the scheduler enters are the hardware sleep modes | yes |
| ef89 | low-power-firmware-and-duty-cycle | tick-time-bases-and-software-timers | requires | tickless idle suspends the tick and programs a one-shot timer for the next deadline |  |
| ef90 | low-power-firmware-and-duty-cycle | isr-as-preempting-callback | requires | the wake source is an interrupt and the idle race is between a check and that interrupt |  |
| ef91 | low-power-firmware-and-duty-cycle | watchdog-as-software-contract | neighbour | a watchdog that must be kicked more often than the device wakes forces wake-ups |  |
| ef92 | low-power-firmware-and-duty-cycle | superloop-versus-rtos | neighbour | the kernel's idle hook is one argument for accepting a kernel |  |
| ef93 | low-power-firmware-and-duty-cycle | mcu-clocks-and-pll | neighbour | the clocks stopped in sleep and the oscillator start-up cost on wake | yes |
| ef94 | low-power-firmware-and-duty-cycle | drivers-and-the-hal | neighbour | drivers must suspend and resume their peripherals around sleep |  |
| ef95 | low-power-firmware-and-duty-cycle | power-performance-trade-off | same_principle | duty-cycling is the software face of trading performance for power (principle: power-performance-trade-off) | yes |
| ef96 | memory-map-and-memory-mapped-registers | firmware-without-an-os | requires | peripherals are addresses because there is no OS to offer device files |  |
| ef97 | memory-map-and-memory-mapped-registers | microcontroller-as-a-system | requires | the map is the software view of the chip's SRAM, flash and peripheral blocks | yes |
| ef98 | memory-map-and-memory-mapped-registers | gpio-and-pin-multiplexing | neighbour | GPIO is the simplest register API: direction, output and input registers | yes |
| ef99 | memory-map-and-memory-mapped-registers | memory-hierarchy | neighbour | the regions of the map are the levels of the hierarchy present on the chip | yes |
| ef100 | memory-map-and-memory-mapped-registers | sram-6t-cell | neighbour | the SRAM region of the map is made of these cells | yes |
| ef101 | memory-map-and-memory-mapped-registers | volatile-and-memory-barriers | neighbour | the correct way to touch the map from C |  |
| ef102 | memory-map-and-memory-mapped-registers | cross-toolchain-and-linker-script | neighbour | the same map written as MEMORY regions |  |
| ef103 | mpu-as-process-isolation | memory-map-and-memory-mapped-registers | requires | the MPU attaches permissions to regions of the memory map |  |
| ef104 | mpu-as-process-isolation | stack-sizing-and-stack-overflow | requires | its most valuable use is the guard that makes stack overflow visible |  |
| ef105 | mpu-as-process-isolation | faults-asserts-and-post-mortem | neighbour | the MemManage fault it raises is handled there |  |
| ef106 | mpu-as-process-isolation | device-security-basics | neighbour | sandboxing and read-only flash are security uses of the MPU |  |
| ef107 | mpu-as-process-isolation | mpu-vs-mcu | neighbour | the absence of an MMU is the hardware fact behind the MCU/MPU distinction | yes |
| ef108 | mpu-as-process-isolation | rtos-tasks-and-priority-scheduling | neighbour | regions are reprogrammed on each task switch when user mode is on |  |
| ef109 | mutex-priority-inversion-and-inheritance | queues-semaphores-and-isr-safe-api | requires | a mutex is the kernel object with an owner, defined against the other objects |  |
| ef110 | mutex-priority-inversion-and-inheritance | watchdog-as-software-contract | neighbour | Pathfinder's inversion was detected by a task watchdog |  |
| ef111 | mutex-priority-inversion-and-inheritance | determinism-wcet-and-bounded-resources | neighbour | bounded-but-unanalysable delay is the enemy of determinism |  |
| ef112 | mutex-priority-inversion-and-inheritance | hierarchical-state-machines-and-active-objects | neighbour | the gatekeeper that avoids inversion is one active object |  |
| ef113 | mutex-priority-inversion-and-inheritance | isr-main-race-and-critical-sections | neighbour | why a mutex has no ISR-safe variant |  |
| ef114 | queues-semaphores-and-isr-safe-api | rtos-tasks-and-priority-scheduling | requires | the objects' blocking side is a task state |  |
| ef115 | queues-semaphores-and-isr-safe-api | isr-main-race-and-critical-sections | requires | they replace the hand-written flags of the ISR-to-main race |  |
| ef116 | queues-semaphores-and-isr-safe-api | mutex-priority-inversion-and-inheritance | neighbour | the exclusive-access object with different rules |  |
| ef117 | queues-semaphores-and-isr-safe-api | hierarchical-state-machines-and-active-objects | neighbour | a queue feeding one run-to-completion task is an active object |  |
| ef118 | queues-semaphores-and-isr-safe-api | interrupts-and-nvic | neighbour | the kernel's priority ceiling is a software rule over the NVIC priorities | yes |
| ef119 | queues-semaphores-and-isr-safe-api | drivers-and-the-hal | neighbour | a driver's completion callback becomes a give or a send |  |
| ef120 | rtos-tasks-and-priority-scheduling | superloop | requires | the kernel is the step beyond the superloop and is explained against it |  |
| ef121 | rtos-tasks-and-priority-scheduling | isr-as-preempting-callback | requires | the context switch is an exception (PendSV) using the hardware stack frame |  |
| ef122 | rtos-tasks-and-priority-scheduling | stack-sizing-and-stack-overflow | requires | each task carries its own fixed stack and its own overflow budget |  |
| ef123 | rtos-tasks-and-priority-scheduling | tick-time-bases-and-software-timers | neighbour | the time the kernel keeps |  |
| ef124 | rtos-tasks-and-priority-scheduling | queues-semaphores-and-isr-safe-api | neighbour | how tasks talk |  |
| ef125 | rtos-tasks-and-priority-scheduling | mutex-priority-inversion-and-inheritance | neighbour | how tasks share, and the failure fixed priorities bring |  |
| ef126 | rtos-tasks-and-priority-scheduling | superloop-versus-rtos | neighbour | the decision whether to pay for the kernel |  |
| ef127 | rtos-tasks-and-priority-scheduling | static-allocation-and-bounded-heap | neighbour | task stacks and control blocks are the largest static objects |  |
| ef128 | stack-sizing-and-stack-overflow | startup-from-reset-vector-to-main | requires | the initial stack pointer is the first word loaded at reset |  |
| ef129 | stack-sizing-and-stack-overflow | static-allocation-and-bounded-heap | requires | the stack region is reserved by the same fixed budget |  |
| ef130 | stack-sizing-and-stack-overflow | mpu-as-process-isolation | neighbour | the only hardware that makes overflow visible |  |
| ef131 | stack-sizing-and-stack-overflow | rtos-tasks-and-priority-scheduling | neighbour | a stack per task multiplies the sizing problem |  |
| ef132 | stack-sizing-and-stack-overflow | faults-asserts-and-post-mortem | neighbour | the mysterious crash an invisible overflow produces |  |
| ef133 | stack-sizing-and-stack-overflow | isr-as-preempting-callback | neighbour | interrupt frames land on the main stack |  |
| ef134 | startup-from-reset-vector-to-main | reset-and-boot-chain | requires | the hardware boot chain delivers the core to word 1 of the vector table; this concept is what follows | yes |
| ef135 | startup-from-reset-vector-to-main | memory-map-and-memory-mapped-registers | requires | the copy from flash to RAM is a move between regions of the map |  |
| ef136 | startup-from-reset-vector-to-main | cross-toolchain-and-linker-script | requires | the addresses copied between come from the linker's symbols |  |
| ef137 | startup-from-reset-vector-to-main | watchdog-timer | neighbour | a watchdog active from reset must be serviced before main on some parts | yes |
| ef138 | startup-from-reset-vector-to-main | mcu-clocks-and-pll | neighbour | SystemInit configures the clock tree before main | yes |
| ef139 | startup-from-reset-vector-to-main | bootloader-image-slots-and-update | neighbour | a bootloader runs this sequence first and then repeats the jump |  |
| ef140 | startup-from-reset-vector-to-main | stack-sizing-and-stack-overflow | neighbour | the stack pointer loaded here sets the main stack budget |  |
| ef141 | state-machine-for-event-driven-firmware | superloop | requires | the state machine is how each superloop job is kept non-blocking |  |
| ef142 | state-machine-for-event-driven-firmware | hierarchical-state-machines-and-active-objects | neighbour | its extension with nesting, a queue and a thread |  |
| ef143 | state-machine-for-event-driven-firmware | drivers-and-the-hal | neighbour | a driver is one instance of the pattern |  |
| ef144 | state-machine-for-event-driven-firmware | watchdog-as-software-contract | neighbour | Ganssle's checkpointed kick is a small state machine |  |
| ef145 | state-machine-for-event-driven-firmware | testing-firmware-off-and-on-target | neighbour | dispatch as a pure function of state and event is the most testable code |  |
| ef146 | static-allocation-and-bounded-heap | firmware-without-an-os | requires | no process dies and gives memory back; the budget is fixed because nothing is underneath |  |
| ef147 | static-allocation-and-bounded-heap | cross-toolchain-and-linker-script | requires | the heap and stack budget is reserved by the linker script |  |
| ef148 | static-allocation-and-bounded-heap | rtos-tasks-and-priority-scheduling | neighbour | per-task stacks are the largest static objects in an RTOS system |  |
| ef149 | static-allocation-and-bounded-heap | stack-sizing-and-stack-overflow | neighbour | the stack's own version of the same budget |  |
| ef150 | static-allocation-and-bounded-heap | queues-semaphores-and-isr-safe-api | neighbour | queues are fixed-length, fixed-item-size storage sized at creation |  |
| ef151 | static-allocation-and-bounded-heap | determinism-wcet-and-bounded-resources | neighbour | bounded memory is one instance of bounded resources |  |
| ef152 | superloop-versus-rtos | superloop | requires | one side of the decision |  |
| ef153 | superloop-versus-rtos | rtos-tasks-and-priority-scheduling | requires | the other side of the decision |  |
| ef154 | superloop-versus-rtos | choosing-mcu-mpu-accelerator | neighbour | one level below the platform choice; 'you need Linux' makes this question moot | yes |
| ef155 | superloop-versus-rtos | hierarchical-state-machines-and-active-objects | neighbour | the third option between loop and kernel |  |
| ef156 | superloop-versus-rtos | mutex-priority-inversion-and-inheritance | neighbour | the kernel's new failure modes weigh against it |  |
| ef157 | superloop-versus-rtos | low-power-firmware-and-duty-cycle | neighbour | the idle hook is one argument for the kernel |  |
| ef158 | superloop | firmware-without-an-os | requires | the simplest program structure once nothing sits underneath |  |
| ef159 | superloop | state-machine-for-event-driven-firmware | neighbour | how its jobs are kept non-blocking |  |
| ef160 | superloop | isr-as-preempting-callback | neighbour | ISRs capture the events the loop would poll too late |  |
| ef161 | superloop | superloop-versus-rtos | neighbour | its replacement is weighed there |  |
| ef162 | superloop | head-of-line-blocking | neighbour | one slow job delaying every other job's turn is head-of-line blocking with the loop as the queue | yes |
| ef163 | superloop | watchdog-as-software-contract | neighbour | the end of the loop is the right place for the kick |  |
| ef164 | testing-firmware-off-and-on-target | drivers-and-the-hal | requires | the register boundary of the driver is the seam where fakes go |  |
| ef165 | testing-firmware-off-and-on-target | cross-toolchain-and-linker-script | requires | the host build is a second toolchain configuration of the same code |  |
| ef166 | testing-firmware-off-and-on-target | debugging-real-time-code | neighbour | what cannot be tested off target is handed to the debugger |  |
| ef167 | testing-firmware-off-and-on-target | state-machine-for-event-driven-firmware | neighbour | the most testable code in the firmware |  |
| ef168 | testing-firmware-off-and-on-target | undefined-behaviour-with-nothing-underneath | neighbour | host sanitizers catch what the target hides |  |
| ef169 | testing-firmware-off-and-on-target | debug-and-bring-up | neighbour | a hardware-in-the-loop rack is bring-up automated | yes |
| ef170 | tick-time-bases-and-software-timers | rtos-tasks-and-priority-scheduling | requires | the tick is the kernel's clock for delays, timeouts and time slicing |  |
| ef171 | tick-time-bases-and-software-timers | timers-and-pwm | requires | the tick and every hardware time base are timer peripherals | yes |
| ef172 | tick-time-bases-and-software-timers | low-power-firmware-and-duty-cycle | neighbour | stopping the tick while idle is tickless operation |  |
| ef173 | tick-time-bases-and-software-timers | determinism-wcet-and-bounded-resources | neighbour | tick resolution versus a guaranteed deadline |  |
| ef174 | tick-time-bases-and-software-timers | debouncing-and-input-filtering | neighbour | a periodic sampling timer is the debounce clock |  |
| ef175 | tick-time-bases-and-software-timers | mcu-clocks-and-pll | neighbour | the tick is derived from the core clock tree | yes |
| ef176 | undefined-behaviour-with-nothing-underneath | firmware-without-an-os | requires | the consequence of nothing underneath to convert UB into a crash |  |
| ef177 | undefined-behaviour-with-nothing-underneath | faults-asserts-and-post-mortem | neighbour | the only hardware that makes some UB visible |  |
| ef178 | undefined-behaviour-with-nothing-underneath | volatile-and-memory-barriers | neighbour | a torn update behind volatile is a data race, which is UB |  |
| ef179 | undefined-behaviour-with-nothing-underneath | stack-sizing-and-stack-overflow | neighbour | the silent overwrite is UB's commonest instance |  |
| ef180 | undefined-behaviour-with-nothing-underneath | testing-firmware-off-and-on-target | neighbour | the cheapest place to catch it is the host build |  |
| ef181 | volatile-and-memory-barriers | memory-map-and-memory-mapped-registers | requires | volatile exists to reach memory-mapped registers correctly from C |  |
| ef182 | volatile-and-memory-barriers | isr-as-preempting-callback | neighbour | half of the discipline for data shared with an ISR |  |
| ef183 | volatile-and-memory-barriers | isr-main-race-and-critical-sections | neighbour | the other half, atomicity, lives there |  |
| ef184 | volatile-and-memory-barriers | undefined-behaviour-with-nothing-underneath | neighbour | volatile does not make an update atomic; a race is still UB |  |
| ef185 | watchdog-as-software-contract | watchdog-timer | requires | the software half of the hardware watchdog | yes |
| ef186 | watchdog-as-software-contract | superloop | requires | the kick belongs at the end of the loop that proves the whole program ran |  |
| ef187 | watchdog-as-software-contract | rtos-tasks-and-priority-scheduling | neighbour | with a kernel one monitor task owns the kick and checks every task |  |
| ef188 | watchdog-as-software-contract | faults-asserts-and-post-mortem | neighbour | the reset cause and crash record it needs are kept there |  |
| ef189 | watchdog-as-software-contract | mutex-priority-inversion-and-inheritance | neighbour | the hang it most famously caught |  |
| ef190 | watchdog-as-software-contract | low-power-firmware-and-duty-cycle | neighbour | the interval collides with sleep periods |  |
| ef191 | watchdog-as-software-contract | debugging-real-time-code | neighbour | behaviour under a halted core |  |
| ef192 | watchdog-as-software-contract | timeout-as-the-failure-detector | same_principle | the kick is positive evidence of liveness arriving on time, applied to the program's own progress (principle: timeout-as-the-failure-detector) | yes |
| ef193 | microcontroller-as-a-system | firmware-without-an-os | neighbour | the software that runs on the system described there | yes |
| ef194 | microcontroller-as-a-system | memory-map-and-memory-mapped-registers | neighbour | the chip's blocks seen as addresses by its firmware | yes |
| ef195 | hardware-abstraction-layers | drivers-and-the-hal | same_principle | the driver/HAL/application stack is the layering principle inside firmware (principle: hardware-abstraction-layers) | yes |
| ef196 | hardware-abstraction-layers | firmware-without-an-os | neighbour | firmware is the boot, OS and application layers in one program | yes |
| ef197 | interrupts-and-nvic | isr-as-preempting-callback | neighbour | the software side of the interrupt: the handler as a preempting callback | yes |
| ef198 | interrupts-and-nvic | queues-semaphores-and-isr-safe-api | neighbour | the kernel's priority ceiling is a rule over the NVIC's priorities | yes |
| ef199 | reset-and-boot-chain | startup-from-reset-vector-to-main | neighbour | what the firmware does after the hardware delivers the core to the reset vector | yes |
| ef200 | reset-and-boot-chain | bootloader-image-slots-and-update | neighbour | the bootloader is the software stage of the boot chain on a microcontroller | yes |
| ef201 | watchdog-timer | watchdog-as-software-contract | neighbour | the software contract that gives the hardware kick its meaning | yes |
| ef202 | timeout-as-the-failure-detector | watchdog-as-software-contract | same_principle | the kick-only-after-checking rule is the detector applied to the program's own progress (principle: timeout-as-the-failure-detector) | yes |
| ef203 | timers-and-pwm | tick-time-bases-and-software-timers | neighbour | the RTOS tick and software timers are built on these counters | yes |
| ef204 | dma | drivers-and-the-hal | neighbour | DMA-driven I/O and its cache-coherency rules live in the driver | yes |
| ef205 | gpio-and-pin-multiplexing | debouncing-and-input-filtering | neighbour | the software that cleans a GPIO input | yes |
| ef206 | adc-basics | debouncing-and-input-filtering | neighbour | the software filtering of ADC samples | yes |
| ef207 | mcu-clocks-and-pll | low-power-firmware-and-duty-cycle | neighbour | clocks stopped in sleep and oscillator start-up on wake are the firmware's concern | yes |
| ef208 | power-domains-and-sleep-modes | low-power-firmware-and-duty-cycle | neighbour | how firmware drives the sleep modes from the scheduler | yes |
| ef209 | power-performance-trade-off | low-power-firmware-and-duty-cycle | same_principle | duty-cycling is the software face of the trade-off (principle: power-performance-trade-off) | yes |
| ef210 | debug-and-bring-up | debugging-real-time-code | neighbour | the software use of the probe and console for live debugging | yes |
| ef211 | debug-and-bring-up | testing-firmware-off-and-on-target | neighbour | hardware-in-the-loop is bring-up automated under CI | yes |
| ef212 | debug-and-bring-up | device-security-basics | neighbour | locking the debug port is a production security control | yes |
| ef213 | mpu-vs-mcu | firmware-without-an-os | neighbour | the firmware side of the microcontroller-versus-microprocessor line | yes |
| ef214 | mpu-vs-mcu | mpu-as-process-isolation | neighbour | an MPU is the isolation an MCU has in place of an MMU | yes |
| ef215 | choosing-mcu-mpu-accelerator | superloop-versus-rtos | neighbour | the next decision down once an MCU is chosen | yes |
| ef216 | uart | debugging-real-time-code | neighbour | the console behind printf and the baud rate behind its cost | yes |
| ef217 | uart | drivers-and-the-hal | neighbour | the first peripheral most drivers are written for | yes |
| ef218 | spi-bus | drivers-and-the-hal | neighbour | a common DMA-driven driver case | yes |
| ef219 | i2c-bus | drivers-and-the-hal | neighbour | a common blocking-with-timeout driver case | yes |
| ef220 | memory-hierarchy | memory-map-and-memory-mapped-registers | neighbour | the hierarchy's levels as regions of the firmware's address space | yes |
| ef221 | memory-hierarchy | flash-settings-wear-and-power-loss | neighbour | flash's erase economics at the non-volatile end of the hierarchy | yes |
| ef222 | error-check-matched-to-the-error-model | flash-settings-wear-and-power-loss | same_principle | a CRC chosen to detect the torn write is a check matched to its medium's failure (principle: error-check-matched-to-the-error-model) | yes |
| ef223 | budget-and-margin-principle | determinism-wcet-and-bounded-resources | same_principle | the timing budget: worst case plus interference subtracted from the deadline (principle: budget-and-margin-principle) | yes |
| ef224 | head-of-line-blocking | superloop | neighbour | the superloop's one-slow-job failure is head-of-line blocking with the loop as the single queue | yes |

## Cross-topic links

73 of the 224 links join embedded-firmware to another subject. Grouped by the other subject:

### embedded-compute-platforms

- ef2: bootloader-image-slots-and-update -> reset-and-boot-chain (requires): it is the software stage of the boot chain: hardware delivers the core to the bootloader's reset vector
- ef5: bootloader-image-slots-and-update -> debug-and-bring-up (neighbour): in development the probe bypasses the bootloader and writes the application directly
- ef9: cross-toolchain-and-linker-script -> debug-and-bring-up (neighbour): the binary the linker produces is loaded through the probe described there
- ef13: debouncing-and-input-filtering -> gpio-and-pin-multiplexing (requires): the pin whose bouncing input is filtered is a GPIO input
- ef14: debouncing-and-input-filtering -> adc-basics (requires): the analogue filtering half operates on ADC samples and their noise
- ef19: debugging-real-time-code -> debug-and-bring-up (requires): the probe, SWD/JTAG and the serial console are the hardware this concept uses
- ef37: device-security-basics -> debug-and-bring-up (neighbour): the debug access port whose protection is a security control
- ef41: drivers-and-the-hal -> dma (requires): DMA-driven I/O is the third driver mode and brings the coherency rules
- ef42: drivers-and-the-hal -> hardware-abstraction-layers (requires): driver, HAL and application are the layers named in that concept
- ef49: drivers-and-the-hal -> hardware-abstraction-layers (same_principle): the firmware's driver/HAL/application stack is the abstraction-layer principle applied inside one chip
- ef57: firmware-without-an-os -> microcontroller-as-a-system (requires): firmware is the software layer of the microcontroller system
- ef58: firmware-without-an-os -> hardware-abstraction-layers (requires): firmware occupies the boot, OS and application layers by itself
- ef59: firmware-without-an-os -> mpu-vs-mcu (neighbour): the MCU-versus-MPU line is exactly the firmware-versus-Linux line
- ef75: isr-as-preempting-callback -> interrupts-and-nvic (requires): the controller, priority registers and enables are the hardware side of the ISR
- ef88: low-power-firmware-and-duty-cycle -> power-domains-and-sleep-modes (requires): the states the scheduler enters are the hardware sleep modes
- ef93: low-power-firmware-and-duty-cycle -> mcu-clocks-and-pll (neighbour): the clocks stopped in sleep and the oscillator start-up cost on wake
- ef95: low-power-firmware-and-duty-cycle -> power-performance-trade-off (same_principle): duty-cycling is the software face of trading performance for power
- ef97: memory-map-and-memory-mapped-registers -> microcontroller-as-a-system (requires): the map is the software view of the chip's SRAM, flash and peripheral blocks
- ef98: memory-map-and-memory-mapped-registers -> gpio-and-pin-multiplexing (neighbour): GPIO is the simplest register API: direction, output and input registers
- ef107: mpu-as-process-isolation -> mpu-vs-mcu (neighbour): the absence of an MMU is the hardware fact behind the MCU/MPU distinction
- ef118: queues-semaphores-and-isr-safe-api -> interrupts-and-nvic (neighbour): the kernel's priority ceiling is a software rule over the NVIC priorities
- ef134: startup-from-reset-vector-to-main -> reset-and-boot-chain (requires): the hardware boot chain delivers the core to word 1 of the vector table; this concept is what follows
- ef137: startup-from-reset-vector-to-main -> watchdog-timer (neighbour): a watchdog active from reset must be serviced before main on some parts
- ef138: startup-from-reset-vector-to-main -> mcu-clocks-and-pll (neighbour): SystemInit configures the clock tree before main
- ef154: superloop-versus-rtos -> choosing-mcu-mpu-accelerator (neighbour): one level below the platform choice; 'you need Linux' makes this question moot
- ef169: testing-firmware-off-and-on-target -> debug-and-bring-up (neighbour): a hardware-in-the-loop rack is bring-up automated
- ef171: tick-time-bases-and-software-timers -> timers-and-pwm (requires): the tick and every hardware time base are timer peripherals
- ef175: tick-time-bases-and-software-timers -> mcu-clocks-and-pll (neighbour): the tick is derived from the core clock tree
- ef185: watchdog-as-software-contract -> watchdog-timer (requires): the software half of the hardware watchdog
- ef192: watchdog-as-software-contract -> timeout-as-the-failure-detector (same_principle): the kick is positive evidence of liveness arriving on time, applied to the program's own progress
- ef193: microcontroller-as-a-system -> firmware-without-an-os (neighbour): the software that runs on the system described there
- ef194: microcontroller-as-a-system -> memory-map-and-memory-mapped-registers (neighbour): the chip's blocks seen as addresses by its firmware
- ef195: hardware-abstraction-layers -> drivers-and-the-hal (same_principle): the driver/HAL/application stack is the layering principle inside firmware
- ef196: hardware-abstraction-layers -> firmware-without-an-os (neighbour): firmware is the boot, OS and application layers in one program
- ef197: interrupts-and-nvic -> isr-as-preempting-callback (neighbour): the software side of the interrupt: the handler as a preempting callback
- ef198: interrupts-and-nvic -> queues-semaphores-and-isr-safe-api (neighbour): the kernel's priority ceiling is a rule over the NVIC's priorities
- ef199: reset-and-boot-chain -> startup-from-reset-vector-to-main (neighbour): what the firmware does after the hardware delivers the core to the reset vector
- ef200: reset-and-boot-chain -> bootloader-image-slots-and-update (neighbour): the bootloader is the software stage of the boot chain on a microcontroller
- ef201: watchdog-timer -> watchdog-as-software-contract (neighbour): the software contract that gives the hardware kick its meaning
- ef202: timeout-as-the-failure-detector -> watchdog-as-software-contract (same_principle): the kick-only-after-checking rule is the detector applied to the program's own progress
- ef203: timers-and-pwm -> tick-time-bases-and-software-timers (neighbour): the RTOS tick and software timers are built on these counters
- ef204: dma -> drivers-and-the-hal (neighbour): DMA-driven I/O and its cache-coherency rules live in the driver
- ef205: gpio-and-pin-multiplexing -> debouncing-and-input-filtering (neighbour): the software that cleans a GPIO input
- ef206: adc-basics -> debouncing-and-input-filtering (neighbour): the software filtering of ADC samples
- ef207: mcu-clocks-and-pll -> low-power-firmware-and-duty-cycle (neighbour): clocks stopped in sleep and oscillator start-up on wake are the firmware's concern
- ef208: power-domains-and-sleep-modes -> low-power-firmware-and-duty-cycle (neighbour): how firmware drives the sleep modes from the scheduler
- ef209: power-performance-trade-off -> low-power-firmware-and-duty-cycle (same_principle): duty-cycling is the software face of the trade-off
- ef210: debug-and-bring-up -> debugging-real-time-code (neighbour): the software use of the probe and console for live debugging
- ef211: debug-and-bring-up -> testing-firmware-off-and-on-target (neighbour): hardware-in-the-loop is bring-up automated under CI
- ef212: debug-and-bring-up -> device-security-basics (neighbour): locking the debug port is a production security control
- ef213: mpu-vs-mcu -> firmware-without-an-os (neighbour): the firmware side of the microcontroller-versus-microprocessor line
- ef214: mpu-vs-mcu -> mpu-as-process-isolation (neighbour): an MPU is the isolation an MCU has in place of an MMU
- ef215: choosing-mcu-mpu-accelerator -> superloop-versus-rtos (neighbour): the next decision down once an MCU is chosen

### embedded-interfaces

- ef23: debugging-real-time-code -> uart (neighbour): the serial console used for printf is a UART and its baud rate sets printf's cost
- ef43: drivers-and-the-hal -> uart (neighbour): the UART is the first peripheral most drivers are written for
- ef44: drivers-and-the-hal -> spi-bus (neighbour): SPI transfers are a common DMA-driven driver case
- ef45: drivers-and-the-hal -> i2c-bus (neighbour): I2C drivers are the usual blocking-with-timeout case
- ef67: flash-settings-wear-and-power-loss -> error-check-matched-to-the-error-model (neighbour): the metadata CRC that marks a complete write is a check matched to the torn-write failure
- ef68: flash-settings-wear-and-power-loss -> error-check-matched-to-the-error-model (same_principle): NVS's metadata CRC is chosen to catch exactly the medium's failure, the write cut off by power loss
- ef192: watchdog-as-software-contract -> timeout-as-the-failure-detector (same_principle): the kick is positive evidence of liveness arriving on time, applied to the program's own progress
- ef202: timeout-as-the-failure-detector -> watchdog-as-software-contract (same_principle): the kick-only-after-checking rule is the detector applied to the program's own progress
- ef216: uart -> debugging-real-time-code (neighbour): the console behind printf and the baud rate behind its cost
- ef217: uart -> drivers-and-the-hal (neighbour): the first peripheral most drivers are written for
- ef218: spi-bus -> drivers-and-the-hal (neighbour): a common DMA-driven driver case
- ef219: i2c-bus -> drivers-and-the-hal (neighbour): a common blocking-with-timeout driver case
- ef222: error-check-matched-to-the-error-model -> flash-settings-wear-and-power-loss (same_principle): a CRC chosen to detect the torn write is a check matched to its medium's failure

### high-speed-digital-design

- ef33: determinism-wcet-and-bounded-resources -> budget-and-margin-principle (same_principle): worst-case time plus interference subtracted from the deadline, with margin, is the budget principle with time as the quantity
- ef67: flash-settings-wear-and-power-loss -> error-check-matched-to-the-error-model (neighbour): the metadata CRC that marks a complete write is a check matched to the torn-write failure
- ef68: flash-settings-wear-and-power-loss -> error-check-matched-to-the-error-model (same_principle): NVS's metadata CRC is chosen to catch exactly the medium's failure, the write cut off by power loss
- ef222: error-check-matched-to-the-error-model -> flash-settings-wear-and-power-loss (same_principle): a CRC chosen to detect the torn write is a check matched to its medium's failure
- ef223: budget-and-margin-principle -> determinism-wcet-and-bounded-resources (same_principle): the timing budget: worst case plus interference subtracted from the deadline

### internet-transport

- ef67: flash-settings-wear-and-power-loss -> error-check-matched-to-the-error-model (neighbour): the metadata CRC that marks a complete write is a check matched to the torn-write failure
- ef68: flash-settings-wear-and-power-loss -> error-check-matched-to-the-error-model (same_principle): NVS's metadata CRC is chosen to catch exactly the medium's failure, the write cut off by power loss
- ef162: superloop -> head-of-line-blocking (neighbour): one slow job delaying every other job's turn is head-of-line blocking with the loop as the queue
- ef192: watchdog-as-software-contract -> timeout-as-the-failure-detector (same_principle): the kick is positive evidence of liveness arriving on time, applied to the program's own progress
- ef202: timeout-as-the-failure-detector -> watchdog-as-software-contract (same_principle): the kick-only-after-checking rule is the detector applied to the program's own progress
- ef222: error-check-matched-to-the-error-model -> flash-settings-wear-and-power-loss (same_principle): a CRC chosen to detect the torn write is a check matched to its medium's failure
- ef224: head-of-line-blocking -> superloop (neighbour): the superloop's one-slow-job failure is head-of-line blocking with the loop as the single queue

### memory-technologies

- ef65: flash-settings-wear-and-power-loss -> memory-hierarchy (neighbour): flash's erase economics are the density-versus-speed trade-off at the non-volatile end
- ef67: flash-settings-wear-and-power-loss -> error-check-matched-to-the-error-model (neighbour): the metadata CRC that marks a complete write is a check matched to the torn-write failure
- ef68: flash-settings-wear-and-power-loss -> error-check-matched-to-the-error-model (same_principle): NVS's metadata CRC is chosen to catch exactly the medium's failure, the write cut off by power loss
- ef99: memory-map-and-memory-mapped-registers -> memory-hierarchy (neighbour): the regions of the map are the levels of the hierarchy present on the chip
- ef100: memory-map-and-memory-mapped-registers -> sram-6t-cell (neighbour): the SRAM region of the map is made of these cells
- ef220: memory-hierarchy -> memory-map-and-memory-mapped-registers (neighbour): the hierarchy's levels as regions of the firmware's address space
- ef221: memory-hierarchy -> flash-settings-wear-and-power-loss (neighbour): flash's erase economics at the non-volatile end of the hierarchy
- ef222: error-check-matched-to-the-error-model -> flash-settings-wear-and-power-loss (same_principle): a CRC chosen to detect the torn write is a check matched to its medium's failure

### pcb-layout

- ef33: determinism-wcet-and-bounded-resources -> budget-and-margin-principle (same_principle): worst-case time plus interference subtracted from the deadline, with margin, is the budget principle with time as the quantity
- ef223: budget-and-margin-principle -> determinism-wcet-and-bounded-resources (same_principle): the timing budget: worst case plus interference subtracted from the deadline

### power-electronics-and-protection

- ef33: determinism-wcet-and-bounded-resources -> budget-and-margin-principle (same_principle): worst-case time plus interference subtracted from the deadline, with margin, is the budget principle with time as the quantity
- ef223: budget-and-margin-principle -> determinism-wcet-and-bounded-resources (same_principle): the timing budget: worst case plus interference subtracted from the deadline

### rf-engineering

- ef33: determinism-wcet-and-bounded-resources -> budget-and-margin-principle (same_principle): worst-case time plus interference subtracted from the deadline, with margin, is the budget principle with time as the quantity
- ef223: budget-and-margin-principle -> determinism-wcet-and-bounded-resources (same_principle): the timing budget: worst case plus interference subtracted from the deadline

The five `same_principle` pairs are the ones that matter for Compare mode: the watchdog contract and `timeout-as-the-failure-detector` (positive evidence of liveness on time, applied to the program's own progress); determinism and `budget-and-margin-principle` (time budgeted against a deadline with margin); the flash journal's CRC and `error-check-matched-to-the-error-model` (a check chosen for the torn write); low-power firmware and `power-performance-trade-off`; and drivers/HAL and `hardware-abstraction-layers`. `superloop` to `head-of-line-blocking` (internet-transport) is proposed as a neighbour pair only: the same phenomenon with the loop as the single queue, not a named principle.

## What could not be sourced well

- **Arm's own pages.** developer.arm.com and support.arm.com returned HTTP 403 to every automated fetch, including the Cortex-M4 generic user guide and application note DAI0321 on memory barriers. The user guide was cached from Keil's mirror of the same PDF (primary, identical text); the barrier application note was not, so the interrupt-flag re-entry example in `volatile-and-memory-barriers` is stated from the user guide's general ordering rule and marked in the Notes.
- **FreeRTOS website.** Every freertos.org page renders by JavaScript and yielded no text. The FreeRTOS Kernel Book (the same authors, CC BY-SA markdown on GitHub) was cached instead and is a better primary; the tickless-idle page specifically was not reachable, so tickless idle rests on the book's mention of `configUSE_TICKLESS_IDLE` and Zephyr's power-management page.
- **ST application notes** AN4839 (level 1 cache and DMA) and AN4838 (MPU) timed out on every fetch. The cache rules are cited from an ST community post that summarises them and cites Arm; `drivers-and-the-hal` c3 and m2 are marked thin for that reason.
- **BARR-C coding standard.** barrgroup.com renders by JavaScript. MISRA C is cited from a fetch-tool summary of Wikipedia (marked thin); `undefined-behaviour-with-nothing-underneath` c3 is thin for that reason.
- **Nordic APPROTECT.** The product-specification page sits behind a JavaScript challenge; the cached file is the fetch tool's extract with its quoted sentences, marked thin, and `device-security-basics` is thin overall.
- **Wikipedia** blocked direct fetches under the robot policy; only the MISRA C summary was kept.
- **Jack Ganssle's debouncing part 2** (the code) and his stack and hard-fault articles returned the site's missing page; part 1 (the measured data) is cached and the counter and shift-register algorithms in `debouncing-and-input-filtering` are described generically.
- **No flash or cache concept exists in `memory-technologies`.** The task named the memory subject's flash and cache concepts for reuse, but the graph holds only SRAM, DRAM, PSRAM and DDR nodes; `flash-settings-wear-and-power-loss` therefore requires the memory map and neighbours `memory-hierarchy`, and a future memory-technologies concept on the flash cell and erase economics would be a natural prerequisite to re-point to.
- **Vendor startup-code application notes** (ST, NXP, TI, Microchip) were not fetched; startup is sourced from Arm's reset pseudo-code via Interrupt, the newlib walk-through and picolibc, which agree.

## Merges and reclassifications suggested

No existing concept duplicates a new one; the five pairs below overlap at their edges and are proposed as **keep separate** with a criteria note, so that the hardware concept stays the hardware's and the new concept the software's. Decisions are recorded in `graph-reviews/2026-10-13-embedded-firmware.md`.

1. **interrupts-and-nvic + isr-as-preempting-callback.** The existing c2 already describes acceptance (eight registers pushed, vector fetch, VTOR). The new c2 repeats the frame and adds EXC_RETURN, Handler mode, tail-chaining cycle counts and the fact that the handler is plain C because the hardware follows the calling standard. Keep separate (hardware mechanism versus software contract); if the user wants less overlap, trim the new c2 to the EXC_RETURN and plain-C points and let the frame be the prerequisite's.
2. **dma + drivers-and-the-hal.** The existing c3 states the cache clean/invalidate rule; the new c3 adds the before-and-after invalidate, cache-line alignment and the non-cacheable MPU alternative at the driver level. Keep separate; the overlap is deliberate because the learner meets the rule twice, once as hardware fact and once as driver discipline.
3. **reset-and-boot-chain + startup-from-reset-vector-to-main + bootloader-image-slots-and-update.** The existing c2 summarises the MCU startup (copy data, zero bss) in one clause and c4 covers the SoC chain of trust; the two new concepts open the MCU side (startup code, then the MCU bootloader with slots and rollback). Keep separate; the existing concept stays the five-point overview of both platforms.
4. **watchdog-timer + watchdog-as-software-contract.** The existing c3 and m2 already say a kick from a timer interrupt proves nothing; the new concept is the design pattern that follows (state-machine kick, per-task counts, task and software watchdogs, reset-cause handling). Keep separate; the existing concept is hardware and thin, the new one is the software discipline with two further sources.
5. **power-domains-and-sleep-modes + low-power-firmware-and-duty-cycle.** Hardware modes and their wake costs versus the scheduler-driven entry, wake sources and the average-current arithmetic. Keep separate.

No reclassification of an existing concept is proposed. No orphan is created: every new concept has at least one `requires` that resolves (most have two or three), and no existing concept loses a link.

## Suggested learning order for the software engineer

Five passes, each buildable on the last; the first two can be done before touching an RTOS.

1. **What the machine is (foundations).** `firmware-without-an-os` -> `memory-map-and-memory-mapped-registers` -> `cross-toolchain-and-linker-script` -> `startup-from-reset-vector-to-main`. The learner can now explain how a program with no OS gets to main and why peripherals are addresses.
2. **The C discipline.** `volatile-and-memory-barriers` -> `undefined-behaviour-with-nothing-underneath` -> `static-allocation-and-bounded-heap` -> `stack-sizing-and-stack-overflow`. The four habits that differ most from garbage-collected work.
3. **Events without a kernel.** `superloop` -> `isr-as-preempting-callback` -> `isr-main-race-and-critical-sections` -> `state-machine-for-event-driven-firmware` -> `debouncing-and-input-filtering` -> `drivers-and-the-hal`. This pass covers most interview questions about interrupts and is complete without an RTOS.
4. **The kernel.** `rtos-tasks-and-priority-scheduling` -> `tick-time-bases-and-software-timers` -> `queues-semaphores-and-isr-safe-api` -> `mutex-priority-inversion-and-inheritance` -> `superloop-versus-rtos` -> `hierarchical-state-machines-and-active-objects` -> `determinism-wcet-and-bounded-resources`. Pathfinder is the anchor story; determinism is the principle that ties the pass together.
5. **Running in the field.** `watchdog-as-software-contract` -> `faults-asserts-and-post-mortem` -> `debugging-real-time-code` -> `testing-firmware-off-and-on-target` -> `flash-settings-wear-and-power-loss` -> `bootloader-image-slots-and-update` -> `low-power-firmware-and-duty-cycle` -> `mpu-as-process-isolation` -> `device-security-basics`.

The existing hardware concepts should be reviewed just before the pass that needs them: `microcontroller-as-a-system` and `hardware-abstraction-layers` before pass 1; `interrupts-and-nvic` before pass 3; `timers-and-pwm` before pass 4; `watchdog-timer`, `debug-and-bring-up`, `power-domains-and-sleep-modes` and `reset-and-boot-chain` before pass 5.
