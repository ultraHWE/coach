---
subject: embedded-compute-platforms
date: 2026-10-12
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: approved, note: "per-item decisions in 2026-10-12-embedded-compute-platforms.md"}
---

# Proposal: embedded-compute-platforms (Embedded compute platforms: microcontrollers, SoMs and edge AI hardware)

Researcher proposal, 2026-10-12. 19 concepts, 159 links (61 cross-topic), 18 cached sources under `sources/embedded-compute-platforms/`. Everything is `confirmed: false`; nothing is used for gating or scheduling until the user approves. No existing file under `concepts/` was modified; links from existing concepts to new ones live only in `inbox/links-embedded-compute-platforms.yaml`. The graph had 121 concept files at the time of writing because three other subjects (memory-technologies, embedded-interfaces, rf-engineering) were being proposed in parallel; this proposal reuses their unconfirmed `memory-hierarchy`, `uart`, `ethernet-mac-phy-split`, `ethernet-magnetics-and-isolation`, `usb-host-device-and-enumeration`, `ddr-signalling-and-training`, `serial-psram-for-microcontrollers`, `sram-6t-cell`, `i2c-bus`, `spi-bus`, `differential-signalling`, `termination-as-impedance-matching`, `bus-arbitration-as-distributed-priority` and `bandwidth-efficiency-trade-off` by exact name rather than duplicating them.

## Sources

18 sources were cached, three more than the fifteen asked for, because every ST, Microchip, ADI, Arrow and Mouser page timed out or was blocked, and the microcontroller material had to be assembled from one TI user guide, one ARM whitepaper, the Linux kernel's own documentation and two Wikipedia extracts instead of a single vendor wiki. Primary sources first; secondary ones are marked in each file's note.

| file | title |
| --- | --- |
| sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md | Cortex-M for Beginners: an overview of the ARM Cortex-M processor family and their advantages (Joseph Yiu, ARM, 2016) |
| sources/embedded-compute-platforms/cnx-software-hailo-15-specifications.md | Hailo-15 quad-core AI Vision processor delivers up to 20 TOPS for Smart Cameras (CNX Software, March 2023) |
| sources/embedded-compute-platforms/electronicdesign-neural-inferencing-misconceptions.md | Top Four Misconceptions About Neural Inferencing (Geoff Tate, Electronic Design, April 2019) |
| sources/embedded-compute-platforms/hailo-15h-product-page.md | Hailo-15H AI Vision Processor (Hailo product page) |
| sources/embedded-compute-platforms/hailo-8-product-page.md | Hailo-8 AI Accelerator for edge devices (Hailo product page) |
| sources/embedded-compute-platforms/hailo-why-tops-are-not-enough.md | Evaluating Edge AI Accelerator Performance: Why TOPS Are Not Enough (Hailo blog) |
| sources/embedded-compute-platforms/linux-mm-concepts.md | Concepts overview (memory management) - The Linux Kernel documentation |
| sources/embedded-compute-platforms/linux-pinctrl.md | PINCTRL (PIN CONTROL) subsystem - The Linux Kernel documentation |
| sources/embedded-compute-platforms/nvidia-jetpack.md | JetPack Software Stack for NVIDIA Jetson - NVIDIA Developer |
| sources/embedded-compute-platforms/nvidia-jetson-orin-boot-flow.md | Jetson AGX Orin, Orin NX and Orin Nano Boot Flow - NVIDIA Jetson Linux Developer Guide (r35.3.1, reStructuredText source) |
| sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md | NVIDIA Jetson Orin NX Series Modules Data Sheet (DS-10712-001, preliminary; Connect Tech mirror) |
| sources/embedded-compute-platforms/nvidia-jetson-power-and-thermal.md | Jetson Orin Nano Series, Jetson Orin NX Series and Jetson AGX Orin Series: Platform Power and Performance - NVIDIA Jetson Linux Developer Guide (r36.3) |
| sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md | MSP430x2xx Family User's Guide (TI SLAU144K, revised August 2022) |
| sources/embedded-compute-platforms/ti-slyy101-power-rail-sequencing.md | Simple power-rail sequencing solutions for complex multi-rail systems (TI SLYY101, July 2016) |
| sources/embedded-compute-platforms/toradex-verdin-carrier-board-design-guide.md | Verdin Carrier Board Design Guide (Toradex, document 108140, v1.2) |
| sources/embedded-compute-platforms/wikipedia-direct-memory-access.md | Wikipedia: Direct memory access |
| sources/embedded-compute-platforms/wikipedia-jtag.md | Wikipedia: JTAG (IEEE 1149.1 Standard Test Access Port and Boundary-Scan Architecture) |
| sources/embedded-compute-platforms/wikipedia-phase-locked-loop.md | Wikipedia: Phase-locked loop |

Also cited by name from other subjects' concept files: none; all criteria cite paths under `sources/embedded-compute-platforms/`.

## Concepts

| slug | name | kind | layer | is-a | part-of | source confidence | criteria (must_not) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| microcontroller-as-a-system | The microcontroller as a system | component | black_box | - | - | solid | 5 (2) |
| hardware-abstraction-layers | Abstraction layers: hardware, boot, OS, application | principle | black_box | - | - | solid | 4 (2) |
| power-performance-trade-off | Power versus performance | principle | black_box | - | - | solid | 4 (2) |
| mcu-clocks-and-pll | Clocks, oscillators and the PLL | mechanism | black_box | - | microcontroller-as-a-system | solid | 4 (2) |
| reset-and-boot-chain | Reset and the boot chain | mechanism | black_box | - | microcontroller-as-a-system | solid | 5 (2) |
| watchdog-timer | The watchdog timer | mechanism | black_box | - | microcontroller-as-a-system | thin | 4 (2) |
| interrupts-and-nvic | Interrupts and the NVIC | mechanism | black_box | - | microcontroller-as-a-system | solid | 4 (2) |
| dma | DMA: direct memory access | mechanism | black_box | - | microcontroller-as-a-system | solid | 4 (2) |
| gpio-and-pin-multiplexing | GPIO and pin multiplexing | interface | black_box | - | microcontroller-as-a-system | solid | 4 (2) |
| timers-and-pwm | Timers and PWM | mechanism | black_box | - | microcontroller-as-a-system | solid | 4 (2) |
| adc-basics | ADC basics | mechanism | black_box | - | microcontroller-as-a-system | thin | 4 (2) |
| power-domains-and-sleep-modes | Power domains and sleep modes | mechanism | black_box | - | microcontroller-as-a-system | solid | 4 (2) |
| mpu-vs-mcu | Microprocessor and SoC versus microcontroller | definition | black_box | - | - | solid | 4 (2) |
| system-on-module | The system-on-module and its carrier board | component | black_box | - | - | solid | 4 (2) |
| power-sequencing-failures | Power sequencing failures | failure_mode | black_box | - | system-on-module | solid | 4 (2) |
| jetson-orin-nx-module | Nvidia Jetson Orin NX as a system-on-module | component | black_box | system-on-module | - | solid | 5 (2) |
| hailo-15h-and-npu-accelerators | Hailo-15H and neural-network accelerators | component | black_box | - | - | thin | 5 (2) |
| choosing-mcu-mpu-accelerator | Choosing between an MCU, an MPU or SoM, and an accelerator | trade_off | black_box | - | - | solid | 4 (2) |
| debug-and-bring-up | Debug and bring-up: JTAG, SWD, boundary scan and the serial console | tool | black_box | - | - | solid | 5 (2) |

All 19 are `layer: black_box`, `state: unseen`, `subjects: [embedded-compute-platforms]`. Criteria sit in the four slots (problem, mechanism, limits, connection), at most five points plus at most two `must_not` entries phrased as the wrong belief; every criterion is a full sentence carrying the reasoning and the number where a number matters (interrupt latency in cycles, LPM currents, the ADC settling formula, the Orin NX lane counts and power modes, the 99/103/104.5/105 C thermal ladder, the 0.5 V and 1.5 ms sequencing rules, the Verdin 10 ms and 400 ms figures). Each concept has three sample prompts (scenario, what_if, why_not) checked against the quality gate: one idea, a definable complete answer, no key term given away, within the black-box layer. The `requires` graph including all 121 files' edges is acyclic (checked by script; every new `requires` edge points from a new concept to an existing or new one, never the reverse).

### How the subject hangs together

- Three principles frame it: `hardware-abstraction-layers` (requires the OSI `layering-and-abstraction`), `power-performance-trade-off` (requires the clock concept, since frequency and voltage are its knobs), and the reused `memory-hierarchy`.
- `microcontroller-as-a-system` is the hub of the MCU half: nine blocks are `part_of` it and `require` it or each other in a chain: clocks -> (timers, sleep modes, reset) ; interrupts -> (DMA, timers, sleep modes) ; timers -> (ADC, watchdog) ; reset -> (watchdog, debug).
- `mpu-vs-mcu` draws the line (DRAM, MMU, OS); `reset-and-boot-chain` covers both sides (reset vector on the MCU, BootROM to UEFI on Orin); `system-on-module` packages the MPU and `causes` `power-sequencing-failures`.
- `jetson-orin-nx-module` is `is_a` system-on-module and `hailo-15h-and-npu-accelerators` is the specialised alternative; `choosing-mcu-mpu-accelerator` requires all four options and the power principle; `debug-and-bring-up` requires the MCU and the boot chain and neighbours the failure modes.

## Links

159 proposed links in `inbox/links-embedded-compute-platforms.yaml` (ids `ec1`-`ec159`). `ec1`-`ec130` are the frontmatter links of the new files; `ec131`-`ec159` run from existing concepts to new ones (neighbour or same_principle only, never requires). Analogies carry no link entries because their targets are not concepts; each analogy sits in the concept frontmatter with its `breaks_where`.

| id | from | to | type (principle) | justification |
| --- | --- | --- | --- | --- |
| ec1 | adc-basics | microcontroller-as-a-system | part_of | a standard MCU peripheral |
| ec2 | adc-basics | timers-and-pwm | requires | triggered by a timer so samples are evenly spaced |
| ec3 | adc-basics | mcu-clocks-and-pll | requires | the conversion clock bounds throughput |
| ec4 | adc-basics | dma | neighbour | results are drained by DMA |
| ec5 | adc-basics | gpio-and-pin-multiplexing | neighbour | analog-mode pads with the digital receiver off |
| ec6 | adc-basics | hailo-15h-and-npu-accelerators | neighbour | the image sensor front end of a vision SoC is the same problem at megapixel rates |
| ec7 | choosing-mcu-mpu-accelerator | microcontroller-as-a-system | requires | one of the options |
| ec8 | choosing-mcu-mpu-accelerator | mpu-vs-mcu | requires | one of the options and the line between the first two |
| ec9 | choosing-mcu-mpu-accelerator | jetson-orin-nx-module | requires | the GPU-module option with its numbers |
| ec10 | choosing-mcu-mpu-accelerator | hailo-15h-and-npu-accelerators | requires | the NPU option with its numbers |
| ec11 | choosing-mcu-mpu-accelerator | power-performance-trade-off | requires | the axis the options are arranged along |
| ec12 | choosing-mcu-mpu-accelerator | system-on-module | neighbour | the packaging choice inside the MPU option |
| ec13 | choosing-mcu-mpu-accelerator | tcp-vs-udp-choice | neighbour | the same shape of decision one subject away: choose by what the application tolerates |
| ec14 | debug-and-bring-up | microcontroller-as-a-system | requires | the debug port reaches the core and the memory map |
| ec15 | debug-and-bring-up | reset-and-boot-chain | requires | bring-up is proving the chain stage by stage |
| ec16 | debug-and-bring-up | power-sequencing-failures | neighbour | the usual reason a debugger finds no target |
| ec17 | debug-and-bring-up | watchdog-timer | neighbour | resets a halted core unless frozen |
| ec18 | debug-and-bring-up | uart | neighbour | the serial console is the UART in its bring-up role |
| ec19 | debug-and-bring-up | usb-host-device-and-enumeration | neighbour | USB recovery mode makes the module a device |
| ec20 | debug-and-bring-up | physical-layer | neighbour | boundary scan tests the physical connections, not the protocols |
| ec21 | dma | microcontroller-as-a-system | part_of | a bus master inside the MCU |
| ec22 | dma | interrupts-and-nvic | requires | completion is signalled by interrupt, and the per-word interrupts DMA replaces must be understood first |
| ec23 | dma | memory-hierarchy | requires | DMA sees physical memory directly; caches are why coherency is a problem |
| ec24 | dma | adc-basics | neighbour | the converter is a classic DMA source |
| ec25 | dma | power-domains-and-sleep-modes | neighbour | DMA lets the core sleep while a buffer fills |
| ec26 | dma | spi-bus | neighbour | a synchronous serial stream is a classic DMA client |
| ec27 | dma | uart | neighbour | an asynchronous serial stream is a classic DMA client |
| ec28 | gpio-and-pin-multiplexing | microcontroller-as-a-system | part_of | the pads are the MCU's boundary |
| ec29 | gpio-and-pin-multiplexing | microcontroller-as-a-system | requires | the peripherals behind the multiplexer must be known |
| ec30 | gpio-and-pin-multiplexing | physical-layer | neighbour | a pad's driver, receiver and pulls are the physical layer's electrical means at the chip boundary |
| ec31 | gpio-and-pin-multiplexing | i2c-bus | neighbour | the open-drain case of a pad |
| ec32 | gpio-and-pin-multiplexing | power-sequencing-failures | neighbour | ESD diodes to the I/O rail are where backfeeding happens |
| ec33 | gpio-and-pin-multiplexing | timers-and-pwm | neighbour | PWM reaches the world only through the multiplexer |
| ec34 | hailo-15h-and-npu-accelerators | memory-hierarchy | requires | the no-DRAM dataflow argument is a hierarchy argument |
| ec35 | hailo-15h-and-npu-accelerators | mpu-vs-mcu | requires | the Hailo-15H is an SoC with A53 cores, MMU, Linux and DRAM |
| ec36 | hailo-15h-and-npu-accelerators | power-performance-trade-off | requires | specialisation buys TOPS per watt; the trade-off is the frame |
| ec37 | hailo-15h-and-npu-accelerators | jetson-orin-nx-module | neighbour | the general-purpose alternative |
| ec38 | hailo-15h-and-npu-accelerators | system-on-module | neighbour | as an accelerator it attaches by PCIe like any carrier peripheral |
| ec39 | hailo-15h-and-npu-accelerators | adc-basics | neighbour | the image sensor front end is the converter problem at scale |
| ec40 | hailo-15h-and-npu-accelerators | power-performance-trade-off | same_principle (power-performance-trade-off) | performance per watt by doing only inference |
| ec41 | hardware-abstraction-layers | layering-and-abstraction | requires | the embedded stack is the OSI principle applied to one machine; the general principle comes first |
| ec42 | hardware-abstraction-layers | service-protocol-interface | neighbour | a driver or library API is an interface in the X.200 sense: the local means of reaching a service |
| ec43 | hardware-abstraction-layers | reset-and-boot-chain | neighbour | the boot chain is the stack built in time order |
| ec44 | hardware-abstraction-layers | mpu-vs-mcu | neighbour | the MMU is what lets the OS layer exist |
| ec45 | hardware-abstraction-layers | layering-and-abstraction | same_principle (layering-and-abstraction) | each layer provides a service using the one below and hides how; same rule, one machine instead of a network |
| ec46 | interrupts-and-nvic | microcontroller-as-a-system | part_of | the NVIC is part of the core complex |
| ec47 | interrupts-and-nvic | microcontroller-as-a-system | requires | the memory map and bus are what the handler reaches |
| ec48 | interrupts-and-nvic | dma | neighbour | DMA exists to reduce how often the core is interrupted |
| ec49 | interrupts-and-nvic | timers-and-pwm | neighbour | timers are the commonest interrupt source |
| ec50 | interrupts-and-nvic | power-domains-and-sleep-modes | neighbour | an interrupt is how a sleeping core wakes |
| ec51 | interrupts-and-nvic | ports-and-demultiplexing | neighbour | both dispatch an arriving event to one of many consumers by a small integer identifier |
| ec52 | interrupts-and-nvic | bus-arbitration-as-distributed-priority | neighbour | the NVIC arbitrates priority centrally; CAN does it on the wire; a similarities-and-differences pair |
| ec53 | jetson-orin-nx-module | system-on-module | is_a | a system-on-module by construction |
| ec54 | jetson-orin-nx-module | system-on-module | requires | the module contract (single supply, owned sequence, lanes) is what the Orin instantiates |
| ec55 | jetson-orin-nx-module | hardware-abstraction-layers | requires | JetPack is a stack the application sits on |
| ec56 | jetson-orin-nx-module | power-performance-trade-off | requires | power modes and the thermal ladder are the trade-off in numbers |
| ec57 | jetson-orin-nx-module | hailo-15h-and-npu-accelerators | neighbour | the specialised alternative |
| ec58 | jetson-orin-nx-module | reset-and-boot-chain | neighbour | the Orin boot flow is the chain's instance |
| ec59 | jetson-orin-nx-module | power-sequencing-failures | neighbour | the bring-up risk; the 0.5 V and 1.5 ms rules |
| ec60 | jetson-orin-nx-module | ethernet-mac-phy-split | neighbour | MAC and PHY are on the module; only MDI pairs reach the carrier |
| ec61 | jetson-orin-nx-module | ethernet-magnetics-and-isolation | neighbour | the transformer at the GBE_MDI pins is the carrier's part |
| ec62 | jetson-orin-nx-module | usb-host-device-and-enumeration | neighbour | the module's USB ports; recovery mode makes the module a device |
| ec63 | jetson-orin-nx-module | power-performance-trade-off | same_principle (power-performance-trade-off) | TOPS per watt and nvpmodel budgets are the trade-off instantiated |
| ec64 | mcu-clocks-and-pll | microcontroller-as-a-system | part_of | the clock system is one of the MCU's blocks |
| ec65 | mcu-clocks-and-pll | microcontroller-as-a-system | requires | what is clocked (core, buses, peripherals) must be known before the tree makes sense |
| ec66 | mcu-clocks-and-pll | timers-and-pwm | neighbour | timers divide this clock |
| ec67 | mcu-clocks-and-pll | power-domains-and-sleep-modes | neighbour | a sleep mode is a set of oscillators left running |
| ec68 | mcu-clocks-and-pll | reset-and-boot-chain | neighbour | reset starts on the internal oscillator and switches later |
| ec69 | mcu-clocks-and-pll | uart | neighbour | the baud-rate tolerance of an asynchronous link is what makes an RC clock too loose |
| ec70 | microcontroller-as-a-system | memory-hierarchy | requires | flash and SRAM on one die are the MCU's whole hierarchy; the trade-off explains why there is no DRAM |
| ec71 | microcontroller-as-a-system | hardware-abstraction-layers | requires | the MCU is the case where the stack collapses to application-on-registers; one needs the stack to see what is missing |
| ec72 | microcontroller-as-a-system | mpu-vs-mcu | neighbour | the other side of the dividing line |
| ec73 | microcontroller-as-a-system | serial-psram-for-microcontrollers | neighbour | the way an MCU gets megabytes without a DRAM channel |
| ec74 | microcontroller-as-a-system | sram-6t-cell | neighbour | on-chip SRAM is the MCU's working memory; the cell is why it is small |
| ec75 | mpu-vs-mcu | microcontroller-as-a-system | requires | the distinction is drawn against the MCU |
| ec76 | mpu-vs-mcu | memory-hierarchy | requires | DRAM as the only route to gigabytes is the hierarchy argument |
| ec77 | mpu-vs-mcu | hardware-abstraction-layers | requires | the MMU is what makes an OS layer possible |
| ec78 | mpu-vs-mcu | reset-and-boot-chain | neighbour | external memory forces a staged boot |
| ec79 | mpu-vs-mcu | system-on-module | neighbour | the module packages the MPU with the DRAM and PMIC it forces |
| ec80 | mpu-vs-mcu | ddr-signalling-and-training | neighbour | what the DRAM controller drives |
| ec81 | mpu-vs-mcu | serial-psram-for-microcontrollers | neighbour | the MCU-side compromise for more RAM |
| ec82 | power-domains-and-sleep-modes | microcontroller-as-a-system | part_of | the MCU's power architecture |
| ec83 | power-domains-and-sleep-modes | mcu-clocks-and-pll | requires | a mode is defined by which oscillators stay running |
| ec84 | power-domains-and-sleep-modes | interrupts-and-nvic | requires | modes are left through an interrupt |
| ec85 | power-domains-and-sleep-modes | power-performance-trade-off | requires | race-to-sleep and the leakage floor are the principle's content |
| ec86 | power-domains-and-sleep-modes | dma | neighbour | data moves while the core sleeps |
| ec87 | power-domains-and-sleep-modes | gpio-and-pin-multiplexing | neighbour | what the pads do while asleep |
| ec88 | power-domains-and-sleep-modes | power-sequencing-failures | neighbour | carrier sleep rails are gated by the module's sleep signal |
| ec89 | power-domains-and-sleep-modes | jetson-orin-nx-module | neighbour | ON, SLEEP and OFF on the module are the same idea at system scale |
| ec90 | power-domains-and-sleep-modes | power-performance-trade-off | same_principle (power-performance-trade-off) | the MCU instance of the trade-off |
| ec91 | power-performance-trade-off | mcu-clocks-and-pll | requires | frequency and voltage are clock-system knobs; the trade-off is stated in terms of them |
| ec92 | power-performance-trade-off | power-domains-and-sleep-modes | neighbour | the MCU instance of the trade-off |
| ec93 | power-performance-trade-off | jetson-orin-nx-module | neighbour | the nvpmodel budgets and thermal ladder are the SoM instance |
| ec94 | power-performance-trade-off | hailo-15h-and-npu-accelerators | neighbour | performance per watt by specialisation is the accelerator instance |
| ec95 | power-performance-trade-off | bandwidth-efficiency-trade-off | neighbour | the same shape of argument in the RF subject; a sibling trade-off, not the same mechanism |
| ec96 | power-sequencing-failures | system-on-module | part_of | the failure mode of the module-carrier contract |
| ec97 | power-sequencing-failures | system-on-module | requires | the enable and reset handshake being violated must be understood first |
| ec98 | power-sequencing-failures | gpio-and-pin-multiplexing | requires | backfeeding happens through the pad's ESD diodes |
| ec99 | power-sequencing-failures | reset-and-boot-chain | neighbour | the sequence ends when reset is released |
| ec100 | power-sequencing-failures | debug-and-bring-up | neighbour | found with the scope before any debugger can attach |
| ec101 | power-sequencing-failures | power-domains-and-sleep-modes | neighbour | sleep rails on the carrier are part of the sequence |
| ec102 | reset-and-boot-chain | microcontroller-as-a-system | part_of | reset and startup code are part of the MCU as a system |
| ec103 | reset-and-boot-chain | microcontroller-as-a-system | requires | the reset vector, flash execute-in-place and SRAM layout are MCU facts |
| ec104 | reset-and-boot-chain | mcu-clocks-and-pll | requires | the core comes out of reset on the internal oscillator; switching to crystal and PLL is a boot step |
| ec105 | reset-and-boot-chain | mpu-vs-mcu | requires | external DRAM is why an SoC needs a multi-stage chain |
| ec106 | reset-and-boot-chain | hardware-abstraction-layers | requires | each stage is a layer initialising what the next needs |
| ec107 | reset-and-boot-chain | watchdog-timer | neighbour | a reset source and a boot-time hazard |
| ec108 | reset-and-boot-chain | power-sequencing-failures | neighbour | the sequence ends when reset is released; a bad sequence never gets there |
| ec109 | reset-and-boot-chain | debug-and-bring-up | neighbour | the console shows which stage died |
| ec110 | reset-and-boot-chain | ddr-signalling-and-training | neighbour | the first loader's SDRAM initialisation is DDR training |
| ec111 | reset-and-boot-chain | hardware-abstraction-layers | same_principle (hardware-abstraction-layers) | the boot chain is the abstraction stack built in time order |
| ec112 | system-on-module | mpu-vs-mcu | requires | the module exists because of the MPU's costs (DRAM, PMIC, rails) |
| ec113 | system-on-module | power-sequencing-failures | causes | the module-carrier contract is where sequencing failures arise |
| ec114 | system-on-module | physical-layer | neighbour | the carrier board's job for every module lane is the physical layer's job: impedance-controlled pairs, coupling, connectors |
| ec115 | system-on-module | differential-signalling | neighbour | every high-speed module interface is a differential pair |
| ec116 | system-on-module | termination-as-impedance-matching | neighbour | the carrier's layout rules are termination and impedance rules |
| ec117 | system-on-module | ethernet-magnetics-and-isolation | neighbour | the transformer is the carrier's half of a module's Ethernet |
| ec118 | system-on-module | ddr-signalling-and-training | neighbour | DDR routing and training are why DRAM stays on the module |
| ec119 | system-on-module | jetson-orin-nx-module | neighbour | the worked instance |
| ec120 | timers-and-pwm | microcontroller-as-a-system | part_of | a standard MCU peripheral |
| ec121 | timers-and-pwm | mcu-clocks-and-pll | requires | the counter counts a divided system clock |
| ec122 | timers-and-pwm | interrupts-and-nvic | requires | update and compare events are delivered as interrupts |
| ec123 | timers-and-pwm | adc-basics | neighbour | the timer triggers evenly spaced conversions |
| ec124 | timers-and-pwm | watchdog-timer | neighbour | a counter in a protective role |
| ec125 | timers-and-pwm | gpio-and-pin-multiplexing | neighbour | the output unit drives a pad |
| ec126 | watchdog-timer | microcontroller-as-a-system | part_of | a standard MCU peripheral |
| ec127 | watchdog-timer | timers-and-pwm | requires | it is a counter; the counter and interval idea comes first |
| ec128 | watchdog-timer | reset-and-boot-chain | requires | its expiry is a reset source and it is active at startup |
| ec129 | watchdog-timer | mcu-clocks-and-pll | neighbour | its interval depends on the clock source; halt before changing it |
| ec130 | watchdog-timer | debug-and-bring-up | neighbour | a halted core stops kicking; the watchdog must be frozen under a debugger |
| ec131 | layering-and-abstraction | hardware-abstraction-layers | same_principle (layering-and-abstraction) | the embedded stack (hardware, boot, OS, application) is the same principle applied to one machine |
| ec132 | memory-hierarchy | microcontroller-as-a-system | neighbour | the microcontroller is the degenerate hierarchy: flash and SRAM, usually no cache |
| ec133 | memory-hierarchy | hailo-15h-and-npu-accelerators | neighbour | an accelerator that keeps weights and activations on die is the hierarchy argument taken to its limit |
| ec134 | physical-layer | gpio-and-pin-multiplexing | neighbour | a pad is the physical layer's electrical means at the chip boundary |
| ec135 | physical-layer | system-on-module | neighbour | the carrier board's job for every module lane is the physical layer's job |
| ec136 | physical-layer | debug-and-bring-up | neighbour | boundary scan tests the physical connections between chips |
| ec137 | ports-and-demultiplexing | interrupts-and-nvic | neighbour | the vector table is the MCU's demultiplexer: a small integer selects the consumer of an event |
| ec138 | service-protocol-interface | hardware-abstraction-layers | neighbour | a driver API is an interface in the X.200 sense |
| ec139 | uart | debug-and-bring-up | neighbour | the serial console is the UART in its bring-up role |
| ec140 | uart | mcu-clocks-and-pll | neighbour | the UART's baud tolerance is why an RC clock may be too loose |
| ec141 | uart | dma | neighbour | a UART stream is a classic DMA client |
| ec142 | spi-bus | dma | neighbour | an SPI stream is a classic DMA client |
| ec143 | i2c-bus | gpio-and-pin-multiplexing | neighbour | open-drain pads with pull-ups are I2C's requirement at the pin |
| ec144 | ethernet-mac-phy-split | jetson-orin-nx-module | neighbour | the Orin NX puts MAC and PHY on the module; only MDI pairs reach the carrier |
| ec145 | ethernet-magnetics-and-isolation | jetson-orin-nx-module | neighbour | the transformer at the GBE_MDI pins is the carrier's part of the module's Ethernet |
| ec146 | ethernet-magnetics-and-isolation | system-on-module | neighbour | the carrier's half of a module's Ethernet |
| ec147 | usb-host-device-and-enumeration | jetson-orin-nx-module | neighbour | the module's USB ports; recovery mode makes it a device |
| ec148 | usb-host-device-and-enumeration | debug-and-bring-up | neighbour | USB recovery mode is a bring-up channel |
| ec149 | differential-signalling | system-on-module | neighbour | every high-speed module interface is a differential pair the carrier must route |
| ec150 | termination-as-impedance-matching | system-on-module | neighbour | the carrier's layout rules are termination and impedance rules |
| ec151 | ddr-signalling-and-training | reset-and-boot-chain | neighbour | the first loader's SDRAM initialisation is DDR training |
| ec152 | ddr-signalling-and-training | system-on-module | neighbour | DDR routing and training are why DRAM stays on the module |
| ec153 | ddr-signalling-and-training | mpu-vs-mcu | neighbour | what the MPU's DRAM controller drives |
| ec154 | serial-psram-for-microcontrollers | microcontroller-as-a-system | neighbour | how an MCU gets megabytes without a DRAM channel |
| ec155 | serial-psram-for-microcontrollers | mpu-vs-mcu | neighbour | the MCU-side compromise against going to an MPU |
| ec156 | sram-6t-cell | microcontroller-as-a-system | neighbour | on-chip SRAM is the MCU's working memory |
| ec157 | bandwidth-efficiency-trade-off | power-performance-trade-off | neighbour | the same shape of trade-off in the RF subject |
| ec158 | tcp-vs-udp-choice | choosing-mcu-mpu-accelerator | neighbour | the same shape of decision: pick by what the application tolerates |
| ec159 | bus-arbitration-as-distributed-priority | interrupts-and-nvic | neighbour | distributed priority on the wire versus central priority in the NVIC |

## Cross-topic links

61 links join `embedded-compute-platforms` to another subject. The `same_principle` links name their principle: `layering-and-abstraction` (the embedded stack) and `power-performance-trade-off` (sleep modes, Jetson power modes, NPU efficiency). The rest are the dependencies the task asked for: a pad's electrics and the carrier board's lanes to the `physical-layer`; the serial console to `uart`; the Orin's on-module MAC and PHY to `ethernet-mac-phy-split` with the transformer on the carrier to `ethernet-magnetics-and-isolation`; USB ports and recovery mode to `usb-host-device-and-enumeration`; the first loader's DRAM training to `ddr-signalling-and-training`; DMA clients to `spi-bus` and `uart`; open-drain pads to `i2c-bus`; the vector table to `ports-and-demultiplexing` as a demultiplexing cousin; the platform choice to `tcp-vs-udp-choice` as the same shape of decision.

| id | from | to | type (principle) | justification |
| --- | --- | --- | --- | --- |
| ec13 | choosing-mcu-mpu-accelerator | tcp-vs-udp-choice | neighbour | the same shape of decision one subject away: choose by what the application tolerates |
| ec18 | debug-and-bring-up | uart | neighbour | the serial console is the UART in its bring-up role |
| ec19 | debug-and-bring-up | usb-host-device-and-enumeration | neighbour | USB recovery mode makes the module a device |
| ec20 | debug-and-bring-up | physical-layer | neighbour | boundary scan tests the physical connections, not the protocols |
| ec23 | dma | memory-hierarchy | requires | DMA sees physical memory directly; caches are why coherency is a problem |
| ec26 | dma | spi-bus | neighbour | a synchronous serial stream is a classic DMA client |
| ec27 | dma | uart | neighbour | an asynchronous serial stream is a classic DMA client |
| ec30 | gpio-and-pin-multiplexing | physical-layer | neighbour | a pad's driver, receiver and pulls are the physical layer's electrical means at the chip boundary |
| ec31 | gpio-and-pin-multiplexing | i2c-bus | neighbour | the open-drain case of a pad |
| ec34 | hailo-15h-and-npu-accelerators | memory-hierarchy | requires | the no-DRAM dataflow argument is a hierarchy argument |
| ec41 | hardware-abstraction-layers | layering-and-abstraction | requires | the embedded stack is the OSI principle applied to one machine; the general principle comes first |
| ec42 | hardware-abstraction-layers | service-protocol-interface | neighbour | a driver or library API is an interface in the X.200 sense: the local means of reaching a service |
| ec45 | hardware-abstraction-layers | layering-and-abstraction | same_principle (layering-and-abstraction) | each layer provides a service using the one below and hides how; same rule, one machine instead of a network |
| ec51 | interrupts-and-nvic | ports-and-demultiplexing | neighbour | both dispatch an arriving event to one of many consumers by a small integer identifier |
| ec52 | interrupts-and-nvic | bus-arbitration-as-distributed-priority | neighbour | the NVIC arbitrates priority centrally; CAN does it on the wire; a similarities-and-differences pair |
| ec60 | jetson-orin-nx-module | ethernet-mac-phy-split | neighbour | MAC and PHY are on the module; only MDI pairs reach the carrier |
| ec61 | jetson-orin-nx-module | ethernet-magnetics-and-isolation | neighbour | the transformer at the GBE_MDI pins is the carrier's part |
| ec62 | jetson-orin-nx-module | usb-host-device-and-enumeration | neighbour | the module's USB ports; recovery mode makes the module a device |
| ec69 | mcu-clocks-and-pll | uart | neighbour | the baud-rate tolerance of an asynchronous link is what makes an RC clock too loose |
| ec70 | microcontroller-as-a-system | memory-hierarchy | requires | flash and SRAM on one die are the MCU's whole hierarchy; the trade-off explains why there is no DRAM |
| ec73 | microcontroller-as-a-system | serial-psram-for-microcontrollers | neighbour | the way an MCU gets megabytes without a DRAM channel |
| ec74 | microcontroller-as-a-system | sram-6t-cell | neighbour | on-chip SRAM is the MCU's working memory; the cell is why it is small |
| ec76 | mpu-vs-mcu | memory-hierarchy | requires | DRAM as the only route to gigabytes is the hierarchy argument |
| ec80 | mpu-vs-mcu | ddr-signalling-and-training | neighbour | what the DRAM controller drives |
| ec81 | mpu-vs-mcu | serial-psram-for-microcontrollers | neighbour | the MCU-side compromise for more RAM |
| ec95 | power-performance-trade-off | bandwidth-efficiency-trade-off | neighbour | the same shape of argument in the RF subject; a sibling trade-off, not the same mechanism |
| ec110 | reset-and-boot-chain | ddr-signalling-and-training | neighbour | the first loader's SDRAM initialisation is DDR training |
| ec114 | system-on-module | physical-layer | neighbour | the carrier board's job for every module lane is the physical layer's job: impedance-controlled pairs, coupling, connectors |
| ec115 | system-on-module | differential-signalling | neighbour | every high-speed module interface is a differential pair |
| ec116 | system-on-module | termination-as-impedance-matching | neighbour | the carrier's layout rules are termination and impedance rules |
| ec117 | system-on-module | ethernet-magnetics-and-isolation | neighbour | the transformer is the carrier's half of a module's Ethernet |
| ec118 | system-on-module | ddr-signalling-and-training | neighbour | DDR routing and training are why DRAM stays on the module |
| ec131 | layering-and-abstraction | hardware-abstraction-layers | same_principle (layering-and-abstraction) | the embedded stack (hardware, boot, OS, application) is the same principle applied to one machine |
| ec132 | memory-hierarchy | microcontroller-as-a-system | neighbour | the microcontroller is the degenerate hierarchy: flash and SRAM, usually no cache |
| ec133 | memory-hierarchy | hailo-15h-and-npu-accelerators | neighbour | an accelerator that keeps weights and activations on die is the hierarchy argument taken to its limit |
| ec134 | physical-layer | gpio-and-pin-multiplexing | neighbour | a pad is the physical layer's electrical means at the chip boundary |
| ec135 | physical-layer | system-on-module | neighbour | the carrier board's job for every module lane is the physical layer's job |
| ec136 | physical-layer | debug-and-bring-up | neighbour | boundary scan tests the physical connections between chips |
| ec137 | ports-and-demultiplexing | interrupts-and-nvic | neighbour | the vector table is the MCU's demultiplexer: a small integer selects the consumer of an event |
| ec138 | service-protocol-interface | hardware-abstraction-layers | neighbour | a driver API is an interface in the X.200 sense |
| ec139 | uart | debug-and-bring-up | neighbour | the serial console is the UART in its bring-up role |
| ec140 | uart | mcu-clocks-and-pll | neighbour | the UART's baud tolerance is why an RC clock may be too loose |
| ec141 | uart | dma | neighbour | a UART stream is a classic DMA client |
| ec142 | spi-bus | dma | neighbour | an SPI stream is a classic DMA client |
| ec143 | i2c-bus | gpio-and-pin-multiplexing | neighbour | open-drain pads with pull-ups are I2C's requirement at the pin |
| ec144 | ethernet-mac-phy-split | jetson-orin-nx-module | neighbour | the Orin NX puts MAC and PHY on the module; only MDI pairs reach the carrier |
| ec145 | ethernet-magnetics-and-isolation | jetson-orin-nx-module | neighbour | the transformer at the GBE_MDI pins is the carrier's part of the module's Ethernet |
| ec146 | ethernet-magnetics-and-isolation | system-on-module | neighbour | the carrier's half of a module's Ethernet |
| ec147 | usb-host-device-and-enumeration | jetson-orin-nx-module | neighbour | the module's USB ports; recovery mode makes it a device |
| ec148 | usb-host-device-and-enumeration | debug-and-bring-up | neighbour | USB recovery mode is a bring-up channel |
| ec149 | differential-signalling | system-on-module | neighbour | every high-speed module interface is a differential pair the carrier must route |
| ec150 | termination-as-impedance-matching | system-on-module | neighbour | the carrier's layout rules are termination and impedance rules |
| ec151 | ddr-signalling-and-training | reset-and-boot-chain | neighbour | the first loader's SDRAM initialisation is DDR training |
| ec152 | ddr-signalling-and-training | system-on-module | neighbour | DDR routing and training are why DRAM stays on the module |
| ec153 | ddr-signalling-and-training | mpu-vs-mcu | neighbour | what the MPU's DRAM controller drives |
| ec154 | serial-psram-for-microcontrollers | microcontroller-as-a-system | neighbour | how an MCU gets megabytes without a DRAM channel |
| ec155 | serial-psram-for-microcontrollers | mpu-vs-mcu | neighbour | the MCU-side compromise against going to an MPU |
| ec156 | sram-6t-cell | microcontroller-as-a-system | neighbour | on-chip SRAM is the MCU's working memory |
| ec157 | bandwidth-efficiency-trade-off | power-performance-trade-off | neighbour | the same shape of trade-off in the RF subject |
| ec158 | tcp-vs-udp-choice | choosing-mcu-mpu-accelerator | neighbour | the same shape of decision: pick by what the application tolerates |
| ec159 | bus-arbitration-as-distributed-priority | interrupts-and-nvic | neighbour | distributed priority on the wire versus central priority in the NVIC |

## What could not be sourced well

- **ST wiki pages** (Getting started with GPIO, DMA, PWR, WDG, ADC, TIM, RCC; STM32 MPU boot chain overview): timed out on three attempts via the fetcher and via curl (wiki.st.com and st.com unreachable from this host). Consequence: the watchdog, ADC and timer concepts rest on the MSP430 guide alone and are marked thin where TI does not state the point (windowed watchdogs, shadowed compare registers, anti-aliasing are left out of the criteria).
- **Microchip "Differences between MCU and MPU development"**: found, unreachable. Its claims as summarised in search agree with the ARM, Linux and Nvidia sources used.
- **ADI AN-1311 / Analog Dialogue "Complex power supply sequencing"** and **TI SLVA073**: unreachable (analog.com) or fetched as unparseable binary before the local extractor was set up (SLVA073 was extracted but not cached, as SLYY101 covers the same ground). ADI's "core and analog before I/O" versus TI's "I/O before core for some devices" disagreement is noted in the sequencing concept's body; the concept states that the device data sheet decides rather than asserting one order.
- **Nvidia Jetson Orin NX data sheet v1.7 (Arrow mirror)** and **Thermal Design Guide TDG-11127-001 (Mouser)**: blocked. The cached data sheet is the Connect Tech mirror of a preliminary revision; its figures agree with Nvidia's product page (fetched, not cached) and the r36.3 developer guide. Thermal thresholds come from the developer guide's thermal specification table, not from the design guide, so TDP per mode and heatsink guidance are absent.
- **Hailo-15H product brief and datasheet**: behind the developer zone. Interface and ISP figures are from the launch coverage on CNX Software (secondary); the concept is marked thin for that reason. A third-party research page claiming 40 TOPS and PCIe Gen4 for the Hailo-15H contradicts Hailo's 20 TOPS and Gen3 x4 and was not cached; the vendor figures are used.
- **Toradex Layout Design Guide** (impedance and length-matching numbers), **SMARC / COM Express specifications**: not fetched (403 / unreachable). The SoM concept cites the Verdin carrier guide's rules without the numeric layout limits.
- **ARM developer documentation** (Cortex-M3 exception entry): JavaScript-rendered, returned only a title. The 2016 ARM whitepaper substitutes; tail-chaining and late-arrival are not covered.
- **The C V-squared f law**: the sources show the direction and the numbers (MSP430 current per MHz and versus supply, Jetson DVFS) but none states the law, so criterion c1 of `power-performance-trade-off` is marked thin.
- **Cache coherency with DMA** and **boundary scan**: Wikipedia only (the Linux DMA-API guide was fetched but not cached for space); marked thin on those criteria.

## Merges and reclassifications suggested

### memory-hierarchy (reused, not duplicated)

No new memory-hierarchy concept was written: the task asked for one, but `concepts/memory-hierarchy.md` ("Memory hierarchy and the density-speed trade-off", memory-technologies, unconfirmed) already covers it, so four of this subject's concepts (`microcontroller-as-a-system`, `dma`, `mpu-vs-mcu`, `hailo-15h-and-npu-accelerators`) `require` it and two reverse neighbour links are proposed from it. If the memory-technologies proposal is rejected or renamed, those four `requires` edges dangle and must be re-pointed; the agent should confirm `memory-hierarchy` before or together with this subject.

### hardware-abstraction-layers + layering-and-abstraction

No merge recommended. The existing concept is the network principle from X.200 with RFC 3439's costs; the new one is the same principle on one machine (register map, boot, kernel, application) with the bare-metal collapse and the "kernel owns the hardware" rule as its own limits. They are linked `same_principle` in both directions. If the user wants fewer principle nodes, fold the new c1 to c3 into the existing concept as an embedded instance and keep the links.

### power-performance-trade-off + power-domains-and-sleep-modes

Keep separate (optional fold). The principle carries the physics, the knobs and the two non-linearities (leakage floor, thermal ceiling) and is shared by the Jetson and Hailo concepts; the sleep-mode concept is the MCU mechanism with its own numbers and wake-up limits. Folding would push the mechanism past five points.

### power-performance-trade-off + bandwidth-efficiency-trade-off (rf-engineering)

Not a merge: the RF concept is a different physical trade-off of the same shape. Proposed only as a `neighbour` pair (ec13 and the reverse ec157) so Compare mode can find the pattern.

### system-on-module + jetson-orin-nx-module

Keep separate. The generic concept is the module-carrier contract (single supply, owned sequence, lanes, layout rules) sourced from Toradex and Nvidia together; the Orin concept is the worked instance with its numbers, power modes, thermal ladder and software stack. Merging would exceed five points and lose the Verdin-side evidence.

### reset-and-boot-chain + watchdog-timer

Keep separate. The watchdog was folded out of a planned "reset sources" concept because it has its own problem statement (positive evidence of liveness), its own misconceptions and its own debug interaction; the boot chain covers MCU reset and the SoC stages together, which is already five points.

### Criteria notes

- **watchdog-timer, adc-basics, hailo-15h-and-npu-accelerators marked thin**: Each rests on one reachable primary (MSP430 guide; Hailo product page plus a secondary news article). The ST wiki pages that would have given a second vendor view timed out on every attempt (see the proposal's unsourced list). Approve as thin, or defer until a second source is cached.
- **interrupts-and-nvic neighbour bus-arbitration-as-distributed-priority (ec52)**: A similarities-and-differences pair (central priority in the NVIC versus distributed priority on the CAN wire), not a shared mechanism. Reject if the user prefers neighbour links to mean adjacency only.

### Orphans

None among the new concepts: every one has at least one `requires` or `part_of` that resolves to a file. No existing concept becomes an orphan by this proposal.

