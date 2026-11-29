---
subject: embedded-firmware
date: '2026-10-13'
trigger: add-subject
decisions:
- kind: concept
  what: firmware-without-an-os
  decision: approved
  note: 'Firmware: a program with no operating system underneath (definition, solid)'
- kind: concept
  what: memory-map-and-memory-mapped-registers
  decision: approved
  note: The memory map and memory-mapped registers as the API (interface, solid)
- kind: concept
  what: cross-toolchain-and-linker-script
  decision: approved
  note: The cross toolchain and the linker script as the placement of code and data (tool, solid)
- kind: concept
  what: startup-from-reset-vector-to-main
  decision: approved
  note: 'Startup: from the reset vector to main() (mechanism, solid)'
- kind: concept
  what: volatile-and-memory-barriers
  decision: approved
  note: volatile, compiler reordering and memory barriers (mechanism, solid)
- kind: concept
  what: undefined-behaviour-with-nothing-underneath
  decision: approved
  note: Undefined behaviour with nothing underneath to catch it (failure_mode, solid)
- kind: concept
  what: static-allocation-and-bounded-heap
  decision: approved
  note: 'No heap, or a bounded one: static allocation against fragmentation (trade_off, solid)'
- kind: concept
  what: stack-sizing-and-stack-overflow
  decision: approved
  note: Stack sizing and stack overflow as silent corruption (failure_mode, solid)
- kind: concept
  what: superloop
  decision: approved
  note: 'The superloop: polling and cooperative scheduling (design_pattern, solid)'
- kind: concept
  what: isr-as-preempting-callback
  decision: approved
  note: The interrupt service routine as a callback that preempts you mid-statement (mechanism, solid)
- kind: concept
  what: isr-main-race-and-critical-sections
  decision: approved
  note: 'The ISR-to-main race: atomicity, critical sections and disabling interrupts (failure_mode, solid)'
- kind: concept
  what: rtos-tasks-and-priority-scheduling
  decision: approved
  note: 'RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling (mechanism, solid)'
- kind: concept
  what: tick-time-bases-and-software-timers
  decision: approved
  note: The tick, time bases and software timers (mechanism, solid)
- kind: concept
  what: superloop-versus-rtos
  decision: approved
  note: 'Superloop or RTOS: when the kernel pays for itself (trade_off, solid)'
- kind: concept
  what: queues-semaphores-and-isr-safe-api
  decision: approved
  note: Queues, semaphores, notifications and the ISR-safe API (mechanism, solid)
- kind: concept
  what: mutex-priority-inversion-and-inheritance
  decision: approved
  note: Mutexes, priority inversion and priority inheritance (failure_mode, solid)
- kind: concept
  what: determinism-wcet-and-bounded-resources
  decision: approved
  note: 'Determinism over throughput: worst-case execution time, deadlines and bounded resources (principle, solid)'
- kind: concept
  what: state-machine-for-event-driven-firmware
  decision: approved
  note: The state machine as the structure of event-driven firmware (design_pattern, solid)
- kind: concept
  what: hierarchical-state-machines-and-active-objects
  decision: approved
  note: Hierarchical state machines and the active object (design_pattern, solid)
- kind: concept
  what: drivers-and-the-hal
  decision: approved
  note: 'Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven (design_pattern, solid)'
- kind: concept
  what: mpu-as-process-isolation
  decision: approved
  note: The MPU as the only process isolation you get (mechanism, solid)
- kind: concept
  what: flash-settings-wear-and-power-loss
  decision: approved
  note: 'Storing settings in flash: write granularity, wear and power loss (mechanism, solid)'
- kind: concept
  what: low-power-firmware-and-duty-cycle
  decision: approved
  note: 'Low power in software: scheduler-driven sleep, wake sources and the duty-cycle arithmetic (mechanism, solid)'
- kind: concept
  what: bootloader-image-slots-and-update
  decision: approved
  note: 'The bootloader as the deploy pipeline: image slots, signatures, update and rollback (mechanism, solid)'
- kind: concept
  what: watchdog-as-software-contract
  decision: approved
  note: 'The watchdog as a software contract: kick only from a health-checking loop (design_pattern, solid)'
- kind: concept
  what: faults-asserts-and-post-mortem
  decision: approved
  note: Faults, asserts, reset causes and post-mortem without a console (mechanism, solid)
- kind: concept
  what: debugging-real-time-code
  decision: approved
  note: 'Debugging real-time code: probe, breakpoints, trace and the cost of printf (tool, solid)'
- kind: concept
  what: testing-firmware-off-and-on-target
  decision: approved
  note: 'Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI (design_pattern, solid)'
- kind: concept
  what: debouncing-and-input-filtering
  decision: approved
  note: 'Debouncing, sampling and filtering: the software side of GPIO and ADC (mechanism, solid)'
- kind: concept
  what: device-security-basics
  decision: approved
  note: 'Device security basics: attack surface, secure boot, debug-port locking and secrets in flash (definition, thin)'
- kind: link
  what: ef1 bootloader-image-slots-and-update requires startup-from-reset-vector-to-main
  decision: approved
  note: within subject
- kind: link
  what: ef2 bootloader-image-slots-and-update requires reset-and-boot-chain
  decision: approved
  note: cross-topic
- kind: link
  what: ef3 bootloader-image-slots-and-update requires flash-settings-wear-and-power-loss
  decision: approved
  note: within subject
- kind: link
  what: ef4 bootloader-image-slots-and-update neighbour device-security-basics
  decision: approved
  note: within subject
- kind: link
  what: ef5 bootloader-image-slots-and-update neighbour debug-and-bring-up
  decision: approved
  note: cross-topic
- kind: link
  what: ef6 bootloader-image-slots-and-update neighbour watchdog-as-software-contract
  decision: approved
  note: within subject
- kind: link
  what: ef7 bootloader-image-slots-and-update neighbour cross-toolchain-and-linker-script
  decision: approved
  note: within subject
- kind: link
  what: ef8 cross-toolchain-and-linker-script requires memory-map-and-memory-mapped-registers
  decision: approved
  note: within subject
- kind: link
  what: ef9 cross-toolchain-and-linker-script neighbour debug-and-bring-up
  decision: approved
  note: cross-topic
- kind: link
  what: ef10 cross-toolchain-and-linker-script neighbour startup-from-reset-vector-to-main
  decision: approved
  note: within subject
- kind: link
  what: ef11 cross-toolchain-and-linker-script neighbour static-allocation-and-bounded-heap
  decision: approved
  note: within subject
- kind: link
  what: ef12 cross-toolchain-and-linker-script neighbour testing-firmware-off-and-on-target
  decision: approved
  note: within subject
- kind: link
  what: ef13 debouncing-and-input-filtering requires gpio-and-pin-multiplexing
  decision: approved
  note: cross-topic
- kind: link
  what: ef14 debouncing-and-input-filtering requires adc-basics
  decision: approved
  note: cross-topic
- kind: link
  what: ef15 debouncing-and-input-filtering requires tick-time-bases-and-software-timers
  decision: approved
  note: within subject
- kind: link
  what: ef16 debouncing-and-input-filtering neighbour isr-as-preempting-callback
  decision: approved
  note: within subject
- kind: link
  what: ef17 debouncing-and-input-filtering neighbour state-machine-for-event-driven-firmware
  decision: approved
  note: within subject
- kind: link
  what: ef18 debouncing-and-input-filtering neighbour low-power-firmware-and-duty-cycle
  decision: approved
  note: within subject
- kind: link
  what: ef19 debugging-real-time-code requires debug-and-bring-up
  decision: approved
  note: cross-topic
- kind: link
  what: ef20 debugging-real-time-code requires isr-as-preempting-callback
  decision: approved
  note: within subject
- kind: link
  what: ef21 debugging-real-time-code neighbour faults-asserts-and-post-mortem
  decision: approved
  note: within subject
- kind: link
  what: ef22 debugging-real-time-code neighbour testing-firmware-off-and-on-target
  decision: approved
  note: within subject
- kind: link
  what: ef23 debugging-real-time-code neighbour uart
  decision: approved
  note: cross-topic
- kind: link
  what: ef24 debugging-real-time-code neighbour watchdog-as-software-contract
  decision: approved
  note: within subject
- kind: link
  what: ef25 debugging-real-time-code neighbour determinism-wcet-and-bounded-resources
  decision: approved
  note: within subject
- kind: link
  what: ef26 determinism-wcet-and-bounded-resources requires rtos-tasks-and-priority-scheduling
  decision: approved
  note: within subject
- kind: link
  what: ef27 determinism-wcet-and-bounded-resources requires isr-as-preempting-callback
  decision: approved
  note: within subject
- kind: link
  what: ef28 determinism-wcet-and-bounded-resources requires tick-time-bases-and-software-timers
  decision: approved
  note: within subject
- kind: link
  what: ef29 determinism-wcet-and-bounded-resources neighbour mutex-priority-inversion-and-inheritance
  decision: approved
  note: within subject
- kind: link
  what: ef30 determinism-wcet-and-bounded-resources neighbour static-allocation-and-bounded-heap
  decision: approved
  note: within subject
- kind: link
  what: ef31 determinism-wcet-and-bounded-resources neighbour hierarchical-state-machines-and-active-objects
  decision: approved
  note: within subject
- kind: link
  what: ef32 determinism-wcet-and-bounded-resources neighbour debugging-real-time-code
  decision: approved
  note: within subject
- kind: link
  what: ef33 determinism-wcet-and-bounded-resources same_principle budget-and-margin-principle
  decision: approved
  note: cross-topic
- kind: link
  what: ef34 device-security-basics requires bootloader-image-slots-and-update
  decision: approved
  note: within subject
- kind: link
  what: ef35 device-security-basics requires debugging-real-time-code
  decision: approved
  note: within subject
- kind: link
  what: ef36 device-security-basics neighbour mpu-as-process-isolation
  decision: approved
  note: within subject
- kind: link
  what: ef37 device-security-basics neighbour debug-and-bring-up
  decision: approved
  note: cross-topic
- kind: link
  what: ef38 device-security-basics neighbour flash-settings-wear-and-power-loss
  decision: approved
  note: within subject
- kind: link
  what: ef39 drivers-and-the-hal requires memory-map-and-memory-mapped-registers
  decision: approved
  note: within subject
- kind: link
  what: ef40 drivers-and-the-hal requires isr-as-preempting-callback
  decision: approved
  note: within subject
- kind: link
  what: ef41 drivers-and-the-hal requires dma
  decision: approved
  note: cross-topic
- kind: link
  what: ef42 drivers-and-the-hal requires hardware-abstraction-layers
  decision: approved
  note: cross-topic
- kind: link
  what: ef43 drivers-and-the-hal neighbour uart
  decision: approved
  note: cross-topic
- kind: link
  what: ef44 drivers-and-the-hal neighbour spi-bus
  decision: approved
  note: cross-topic
- kind: link
  what: ef45 drivers-and-the-hal neighbour i2c-bus
  decision: approved
  note: cross-topic
- kind: link
  what: ef46 drivers-and-the-hal neighbour queues-semaphores-and-isr-safe-api
  decision: approved
  note: within subject
- kind: link
  what: ef47 drivers-and-the-hal neighbour state-machine-for-event-driven-firmware
  decision: approved
  note: within subject
- kind: link
  what: ef48 drivers-and-the-hal neighbour testing-firmware-off-and-on-target
  decision: approved
  note: within subject
- kind: link
  what: ef49 drivers-and-the-hal same_principle hardware-abstraction-layers
  decision: approved
  note: cross-topic
- kind: link
  what: ef50 faults-asserts-and-post-mortem requires undefined-behaviour-with-nothing-underneath
  decision: approved
  note: within subject
- kind: link
  what: ef51 faults-asserts-and-post-mortem requires startup-from-reset-vector-to-main
  decision: approved
  note: within subject
- kind: link
  what: ef52 faults-asserts-and-post-mortem requires isr-as-preempting-callback
  decision: approved
  note: within subject
- kind: link
  what: ef53 faults-asserts-and-post-mortem neighbour watchdog-as-software-contract
  decision: approved
  note: within subject
- kind: link
  what: ef54 faults-asserts-and-post-mortem neighbour debugging-real-time-code
  decision: approved
  note: within subject
- kind: link
  what: ef55 faults-asserts-and-post-mortem neighbour mpu-as-process-isolation
  decision: approved
  note: within subject
- kind: link
  what: ef56 faults-asserts-and-post-mortem neighbour flash-settings-wear-and-power-loss
  decision: approved
  note: within subject
- kind: link
  what: ef57 firmware-without-an-os requires microcontroller-as-a-system
  decision: approved
  note: cross-topic
- kind: link
  what: ef58 firmware-without-an-os requires hardware-abstraction-layers
  decision: approved
  note: cross-topic
- kind: link
  what: ef59 firmware-without-an-os neighbour mpu-vs-mcu
  decision: approved
  note: cross-topic
- kind: link
  what: ef60 firmware-without-an-os neighbour memory-map-and-memory-mapped-registers
  decision: approved
  note: within subject
- kind: link
  what: ef61 firmware-without-an-os neighbour superloop
  decision: approved
  note: within subject
- kind: link
  what: ef62 firmware-without-an-os neighbour undefined-behaviour-with-nothing-underneath
  decision: approved
  note: within subject
- kind: link
  what: ef63 flash-settings-wear-and-power-loss requires memory-map-and-memory-mapped-registers
  decision: approved
  note: within subject
- kind: link
  what: ef64 flash-settings-wear-and-power-loss neighbour bootloader-image-slots-and-update
  decision: approved
  note: within subject
- kind: link
  what: ef65 flash-settings-wear-and-power-loss neighbour memory-hierarchy
  decision: approved
  note: cross-topic
- kind: link
  what: ef66 flash-settings-wear-and-power-loss neighbour faults-asserts-and-post-mortem
  decision: approved
  note: within subject
- kind: link
  what: ef67 flash-settings-wear-and-power-loss neighbour error-check-matched-to-the-error-model
  decision: approved
  note: cross-topic
- kind: link
  what: ef68 flash-settings-wear-and-power-loss same_principle error-check-matched-to-the-error-model
  decision: approved
  note: cross-topic
- kind: link
  what: ef69 hierarchical-state-machines-and-active-objects requires state-machine-for-event-driven-firmware
  decision: approved
  note: within subject
- kind: link
  what: ef70 hierarchical-state-machines-and-active-objects requires queues-semaphores-and-isr-safe-api
  decision: approved
  note: within subject
- kind: link
  what: ef71 hierarchical-state-machines-and-active-objects neighbour determinism-wcet-and-bounded-resources
  decision: approved
  note: within subject
- kind: link
  what: ef72 hierarchical-state-machines-and-active-objects neighbour mutex-priority-inversion-and-inheritance
  decision: approved
  note: within subject
- kind: link
  what: ef73 hierarchical-state-machines-and-active-objects neighbour superloop-versus-rtos
  decision: approved
  note: within subject
- kind: link
  what: ef74 hierarchical-state-machines-and-active-objects neighbour rtos-tasks-and-priority-scheduling
  decision: approved
  note: within subject
- kind: link
  what: ef75 isr-as-preempting-callback requires interrupts-and-nvic
  decision: approved
  note: cross-topic
- kind: link
  what: ef76 isr-as-preempting-callback requires startup-from-reset-vector-to-main
  decision: approved
  note: within subject
- kind: link
  what: ef77 isr-as-preempting-callback requires volatile-and-memory-barriers
  decision: approved
  note: within subject
- kind: link
  what: ef78 isr-as-preempting-callback neighbour superloop
  decision: approved
  note: within subject
- kind: link
  what: ef79 isr-as-preempting-callback neighbour isr-main-race-and-critical-sections
  decision: approved
  note: within subject
- kind: link
  what: ef80 isr-as-preempting-callback neighbour queues-semaphores-and-isr-safe-api
  decision: approved
  note: within subject
- kind: link
  what: ef81 isr-as-preempting-callback neighbour stack-sizing-and-stack-overflow
  decision: approved
  note: within subject
- kind: link
  what: ef82 isr-as-preempting-callback neighbour debouncing-and-input-filtering
  decision: approved
  note: within subject
- kind: link
  what: ef83 isr-main-race-and-critical-sections requires isr-as-preempting-callback
  decision: approved
  note: within subject
- kind: link
  what: ef84 isr-main-race-and-critical-sections requires volatile-and-memory-barriers
  decision: approved
  note: within subject
- kind: link
  what: ef85 isr-main-race-and-critical-sections neighbour queues-semaphores-and-isr-safe-api
  decision: approved
  note: within subject
- kind: link
  what: ef86 isr-main-race-and-critical-sections neighbour mutex-priority-inversion-and-inheritance
  decision: approved
  note: within subject
- kind: link
  what: ef87 isr-main-race-and-critical-sections neighbour superloop
  decision: approved
  note: within subject
- kind: link
  what: ef88 low-power-firmware-and-duty-cycle requires power-domains-and-sleep-modes
  decision: approved
  note: cross-topic
- kind: link
  what: ef89 low-power-firmware-and-duty-cycle requires tick-time-bases-and-software-timers
  decision: approved
  note: within subject
- kind: link
  what: ef90 low-power-firmware-and-duty-cycle requires isr-as-preempting-callback
  decision: approved
  note: within subject
- kind: link
  what: ef91 low-power-firmware-and-duty-cycle neighbour watchdog-as-software-contract
  decision: approved
  note: within subject
- kind: link
  what: ef92 low-power-firmware-and-duty-cycle neighbour superloop-versus-rtos
  decision: approved
  note: within subject
- kind: link
  what: ef93 low-power-firmware-and-duty-cycle neighbour mcu-clocks-and-pll
  decision: approved
  note: cross-topic
- kind: link
  what: ef94 low-power-firmware-and-duty-cycle neighbour drivers-and-the-hal
  decision: approved
  note: within subject
- kind: link
  what: ef95 low-power-firmware-and-duty-cycle same_principle power-performance-trade-off
  decision: approved
  note: cross-topic
- kind: link
  what: ef96 memory-map-and-memory-mapped-registers requires firmware-without-an-os
  decision: approved
  note: within subject
- kind: link
  what: ef97 memory-map-and-memory-mapped-registers requires microcontroller-as-a-system
  decision: approved
  note: cross-topic
- kind: link
  what: ef98 memory-map-and-memory-mapped-registers neighbour gpio-and-pin-multiplexing
  decision: approved
  note: cross-topic
- kind: link
  what: ef99 memory-map-and-memory-mapped-registers neighbour memory-hierarchy
  decision: approved
  note: cross-topic
- kind: link
  what: ef100 memory-map-and-memory-mapped-registers neighbour sram-6t-cell
  decision: approved
  note: cross-topic
- kind: link
  what: ef101 memory-map-and-memory-mapped-registers neighbour volatile-and-memory-barriers
  decision: approved
  note: within subject
- kind: link
  what: ef102 memory-map-and-memory-mapped-registers neighbour cross-toolchain-and-linker-script
  decision: approved
  note: within subject
- kind: link
  what: ef103 mpu-as-process-isolation requires memory-map-and-memory-mapped-registers
  decision: approved
  note: within subject
- kind: link
  what: ef104 mpu-as-process-isolation requires stack-sizing-and-stack-overflow
  decision: approved
  note: within subject
- kind: link
  what: ef105 mpu-as-process-isolation neighbour faults-asserts-and-post-mortem
  decision: approved
  note: within subject
- kind: link
  what: ef106 mpu-as-process-isolation neighbour device-security-basics
  decision: approved
  note: within subject
- kind: link
  what: ef107 mpu-as-process-isolation neighbour mpu-vs-mcu
  decision: approved
  note: cross-topic
- kind: link
  what: ef108 mpu-as-process-isolation neighbour rtos-tasks-and-priority-scheduling
  decision: approved
  note: within subject
- kind: link
  what: ef109 mutex-priority-inversion-and-inheritance requires queues-semaphores-and-isr-safe-api
  decision: approved
  note: within subject
- kind: link
  what: ef110 mutex-priority-inversion-and-inheritance neighbour watchdog-as-software-contract
  decision: approved
  note: within subject
- kind: link
  what: ef111 mutex-priority-inversion-and-inheritance neighbour determinism-wcet-and-bounded-resources
  decision: approved
  note: within subject
- kind: link
  what: ef112 mutex-priority-inversion-and-inheritance neighbour hierarchical-state-machines-and-active-objects
  decision: approved
  note: within subject
- kind: link
  what: ef113 mutex-priority-inversion-and-inheritance neighbour isr-main-race-and-critical-sections
  decision: approved
  note: within subject
- kind: link
  what: ef114 queues-semaphores-and-isr-safe-api requires rtos-tasks-and-priority-scheduling
  decision: approved
  note: within subject
- kind: link
  what: ef115 queues-semaphores-and-isr-safe-api requires isr-main-race-and-critical-sections
  decision: approved
  note: within subject
- kind: link
  what: ef116 queues-semaphores-and-isr-safe-api neighbour mutex-priority-inversion-and-inheritance
  decision: approved
  note: within subject
- kind: link
  what: ef117 queues-semaphores-and-isr-safe-api neighbour hierarchical-state-machines-and-active-objects
  decision: approved
  note: within subject
- kind: link
  what: ef118 queues-semaphores-and-isr-safe-api neighbour interrupts-and-nvic
  decision: approved
  note: cross-topic
- kind: link
  what: ef119 queues-semaphores-and-isr-safe-api neighbour drivers-and-the-hal
  decision: approved
  note: within subject
- kind: link
  what: ef120 rtos-tasks-and-priority-scheduling requires superloop
  decision: approved
  note: within subject
- kind: link
  what: ef121 rtos-tasks-and-priority-scheduling requires isr-as-preempting-callback
  decision: approved
  note: within subject
- kind: link
  what: ef122 rtos-tasks-and-priority-scheduling requires stack-sizing-and-stack-overflow
  decision: approved
  note: within subject
- kind: link
  what: ef123 rtos-tasks-and-priority-scheduling neighbour tick-time-bases-and-software-timers
  decision: approved
  note: within subject
- kind: link
  what: ef124 rtos-tasks-and-priority-scheduling neighbour queues-semaphores-and-isr-safe-api
  decision: approved
  note: within subject
- kind: link
  what: ef125 rtos-tasks-and-priority-scheduling neighbour mutex-priority-inversion-and-inheritance
  decision: approved
  note: within subject
- kind: link
  what: ef126 rtos-tasks-and-priority-scheduling neighbour superloop-versus-rtos
  decision: approved
  note: within subject
- kind: link
  what: ef127 rtos-tasks-and-priority-scheduling neighbour static-allocation-and-bounded-heap
  decision: approved
  note: within subject
- kind: link
  what: ef128 stack-sizing-and-stack-overflow requires startup-from-reset-vector-to-main
  decision: approved
  note: within subject
- kind: link
  what: ef129 stack-sizing-and-stack-overflow requires static-allocation-and-bounded-heap
  decision: approved
  note: within subject
- kind: link
  what: ef130 stack-sizing-and-stack-overflow neighbour mpu-as-process-isolation
  decision: approved
  note: within subject
- kind: link
  what: ef131 stack-sizing-and-stack-overflow neighbour rtos-tasks-and-priority-scheduling
  decision: approved
  note: within subject
- kind: link
  what: ef132 stack-sizing-and-stack-overflow neighbour faults-asserts-and-post-mortem
  decision: approved
  note: within subject
- kind: link
  what: ef133 stack-sizing-and-stack-overflow neighbour isr-as-preempting-callback
  decision: approved
  note: within subject
- kind: link
  what: ef134 startup-from-reset-vector-to-main requires reset-and-boot-chain
  decision: approved
  note: cross-topic
- kind: link
  what: ef135 startup-from-reset-vector-to-main requires memory-map-and-memory-mapped-registers
  decision: approved
  note: within subject
- kind: link
  what: ef136 startup-from-reset-vector-to-main requires cross-toolchain-and-linker-script
  decision: approved
  note: within subject
- kind: link
  what: ef137 startup-from-reset-vector-to-main neighbour watchdog-timer
  decision: approved
  note: cross-topic
- kind: link
  what: ef138 startup-from-reset-vector-to-main neighbour mcu-clocks-and-pll
  decision: approved
  note: cross-topic
- kind: link
  what: ef139 startup-from-reset-vector-to-main neighbour bootloader-image-slots-and-update
  decision: approved
  note: within subject
- kind: link
  what: ef140 startup-from-reset-vector-to-main neighbour stack-sizing-and-stack-overflow
  decision: approved
  note: within subject
- kind: link
  what: ef141 state-machine-for-event-driven-firmware requires superloop
  decision: approved
  note: within subject
- kind: link
  what: ef142 state-machine-for-event-driven-firmware neighbour hierarchical-state-machines-and-active-objects
  decision: approved
  note: within subject
- kind: link
  what: ef143 state-machine-for-event-driven-firmware neighbour drivers-and-the-hal
  decision: approved
  note: within subject
- kind: link
  what: ef144 state-machine-for-event-driven-firmware neighbour watchdog-as-software-contract
  decision: approved
  note: within subject
- kind: link
  what: ef145 state-machine-for-event-driven-firmware neighbour testing-firmware-off-and-on-target
  decision: approved
  note: within subject
- kind: link
  what: ef146 static-allocation-and-bounded-heap requires firmware-without-an-os
  decision: approved
  note: within subject
- kind: link
  what: ef147 static-allocation-and-bounded-heap requires cross-toolchain-and-linker-script
  decision: approved
  note: within subject
- kind: link
  what: ef148 static-allocation-and-bounded-heap neighbour rtos-tasks-and-priority-scheduling
  decision: approved
  note: within subject
- kind: link
  what: ef149 static-allocation-and-bounded-heap neighbour stack-sizing-and-stack-overflow
  decision: approved
  note: within subject
- kind: link
  what: ef150 static-allocation-and-bounded-heap neighbour queues-semaphores-and-isr-safe-api
  decision: approved
  note: within subject
- kind: link
  what: ef151 static-allocation-and-bounded-heap neighbour determinism-wcet-and-bounded-resources
  decision: approved
  note: within subject
- kind: link
  what: ef152 superloop-versus-rtos requires superloop
  decision: approved
  note: within subject
- kind: link
  what: ef153 superloop-versus-rtos requires rtos-tasks-and-priority-scheduling
  decision: approved
  note: within subject
- kind: link
  what: ef154 superloop-versus-rtos neighbour choosing-mcu-mpu-accelerator
  decision: approved
  note: cross-topic
- kind: link
  what: ef155 superloop-versus-rtos neighbour hierarchical-state-machines-and-active-objects
  decision: approved
  note: within subject
- kind: link
  what: ef156 superloop-versus-rtos neighbour mutex-priority-inversion-and-inheritance
  decision: approved
  note: within subject
- kind: link
  what: ef157 superloop-versus-rtos neighbour low-power-firmware-and-duty-cycle
  decision: approved
  note: within subject
- kind: link
  what: ef158 superloop requires firmware-without-an-os
  decision: approved
  note: within subject
- kind: link
  what: ef159 superloop neighbour state-machine-for-event-driven-firmware
  decision: approved
  note: within subject
- kind: link
  what: ef160 superloop neighbour isr-as-preempting-callback
  decision: approved
  note: within subject
- kind: link
  what: ef161 superloop neighbour superloop-versus-rtos
  decision: approved
  note: within subject
- kind: link
  what: ef162 superloop neighbour head-of-line-blocking
  decision: approved
  note: cross-topic
- kind: link
  what: ef163 superloop neighbour watchdog-as-software-contract
  decision: approved
  note: within subject
- kind: link
  what: ef164 testing-firmware-off-and-on-target requires drivers-and-the-hal
  decision: approved
  note: within subject
- kind: link
  what: ef165 testing-firmware-off-and-on-target requires cross-toolchain-and-linker-script
  decision: approved
  note: within subject
- kind: link
  what: ef166 testing-firmware-off-and-on-target neighbour debugging-real-time-code
  decision: approved
  note: within subject
- kind: link
  what: ef167 testing-firmware-off-and-on-target neighbour state-machine-for-event-driven-firmware
  decision: approved
  note: within subject
- kind: link
  what: ef168 testing-firmware-off-and-on-target neighbour undefined-behaviour-with-nothing-underneath
  decision: approved
  note: within subject
- kind: link
  what: ef169 testing-firmware-off-and-on-target neighbour debug-and-bring-up
  decision: approved
  note: cross-topic
- kind: link
  what: ef170 tick-time-bases-and-software-timers requires rtos-tasks-and-priority-scheduling
  decision: approved
  note: within subject
- kind: link
  what: ef171 tick-time-bases-and-software-timers requires timers-and-pwm
  decision: approved
  note: cross-topic
- kind: link
  what: ef172 tick-time-bases-and-software-timers neighbour low-power-firmware-and-duty-cycle
  decision: approved
  note: within subject
- kind: link
  what: ef173 tick-time-bases-and-software-timers neighbour determinism-wcet-and-bounded-resources
  decision: approved
  note: within subject
- kind: link
  what: ef174 tick-time-bases-and-software-timers neighbour debouncing-and-input-filtering
  decision: approved
  note: within subject
- kind: link
  what: ef175 tick-time-bases-and-software-timers neighbour mcu-clocks-and-pll
  decision: approved
  note: cross-topic
- kind: link
  what: ef176 undefined-behaviour-with-nothing-underneath requires firmware-without-an-os
  decision: approved
  note: within subject
- kind: link
  what: ef177 undefined-behaviour-with-nothing-underneath neighbour faults-asserts-and-post-mortem
  decision: approved
  note: within subject
- kind: link
  what: ef178 undefined-behaviour-with-nothing-underneath neighbour volatile-and-memory-barriers
  decision: approved
  note: within subject
- kind: link
  what: ef179 undefined-behaviour-with-nothing-underneath neighbour stack-sizing-and-stack-overflow
  decision: approved
  note: within subject
- kind: link
  what: ef180 undefined-behaviour-with-nothing-underneath neighbour testing-firmware-off-and-on-target
  decision: approved
  note: within subject
- kind: link
  what: ef181 volatile-and-memory-barriers requires memory-map-and-memory-mapped-registers
  decision: approved
  note: within subject
- kind: link
  what: ef182 volatile-and-memory-barriers neighbour isr-as-preempting-callback
  decision: approved
  note: within subject
- kind: link
  what: ef183 volatile-and-memory-barriers neighbour isr-main-race-and-critical-sections
  decision: approved
  note: within subject
- kind: link
  what: ef184 volatile-and-memory-barriers neighbour undefined-behaviour-with-nothing-underneath
  decision: approved
  note: within subject
- kind: link
  what: ef185 watchdog-as-software-contract requires watchdog-timer
  decision: approved
  note: cross-topic
- kind: link
  what: ef186 watchdog-as-software-contract requires superloop
  decision: approved
  note: within subject
- kind: link
  what: ef187 watchdog-as-software-contract neighbour rtos-tasks-and-priority-scheduling
  decision: approved
  note: within subject
- kind: link
  what: ef188 watchdog-as-software-contract neighbour faults-asserts-and-post-mortem
  decision: approved
  note: within subject
- kind: link
  what: ef189 watchdog-as-software-contract neighbour mutex-priority-inversion-and-inheritance
  decision: approved
  note: within subject
- kind: link
  what: ef190 watchdog-as-software-contract neighbour low-power-firmware-and-duty-cycle
  decision: approved
  note: within subject
- kind: link
  what: ef191 watchdog-as-software-contract neighbour debugging-real-time-code
  decision: approved
  note: within subject
- kind: link
  what: ef192 watchdog-as-software-contract same_principle timeout-as-the-failure-detector
  decision: approved
  note: cross-topic
- kind: link
  what: ef193 microcontroller-as-a-system neighbour firmware-without-an-os
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef194 microcontroller-as-a-system neighbour memory-map-and-memory-mapped-registers
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef195 hardware-abstraction-layers same_principle drivers-and-the-hal
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef196 hardware-abstraction-layers neighbour firmware-without-an-os
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef197 interrupts-and-nvic neighbour isr-as-preempting-callback
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef198 interrupts-and-nvic neighbour queues-semaphores-and-isr-safe-api
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef199 reset-and-boot-chain neighbour startup-from-reset-vector-to-main
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef200 reset-and-boot-chain neighbour bootloader-image-slots-and-update
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef201 watchdog-timer neighbour watchdog-as-software-contract
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef202 timeout-as-the-failure-detector same_principle watchdog-as-software-contract
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef203 timers-and-pwm neighbour tick-time-bases-and-software-timers
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef204 dma neighbour drivers-and-the-hal
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef205 gpio-and-pin-multiplexing neighbour debouncing-and-input-filtering
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef206 adc-basics neighbour debouncing-and-input-filtering
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef207 mcu-clocks-and-pll neighbour low-power-firmware-and-duty-cycle
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef208 power-domains-and-sleep-modes neighbour low-power-firmware-and-duty-cycle
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef209 power-performance-trade-off same_principle low-power-firmware-and-duty-cycle
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef210 debug-and-bring-up neighbour debugging-real-time-code
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef211 debug-and-bring-up neighbour testing-firmware-off-and-on-target
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef212 debug-and-bring-up neighbour device-security-basics
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef213 mpu-vs-mcu neighbour firmware-without-an-os
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef214 mpu-vs-mcu neighbour mpu-as-process-isolation
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef215 choosing-mcu-mpu-accelerator neighbour superloop-versus-rtos
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef216 uart neighbour debugging-real-time-code
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef217 uart neighbour drivers-and-the-hal
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef218 spi-bus neighbour drivers-and-the-hal
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef219 i2c-bus neighbour drivers-and-the-hal
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef220 memory-hierarchy neighbour memory-map-and-memory-mapped-registers
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef221 memory-hierarchy neighbour flash-settings-wear-and-power-loss
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef222 error-check-matched-to-the-error-model same_principle flash-settings-wear-and-power-loss
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef223 budget-and-margin-principle same_principle determinism-wcet-and-bounded-resources
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: link
  what: ef224 head-of-line-blocking neighbour superloop
  decision: approved
  note: cross-topic; reverse link from an existing concept (add the wikilink to its frontmatter if approved)
- kind: merge
  what: interrupts-and-nvic + isr-as-preempting-callback
  decision: rejected
  note: keep separate; optional trim of the new c2 to the EXC_RETURN and plain-C points kept as the researcher recommended;
    blanket approval 2026-10-13
- kind: merge
  what: dma + drivers-and-the-hal
  decision: rejected
  note: keep separate; the cache rule is met twice on purpose, as hardware fact and as driver discipline kept as the researcher
    recommended; blanket approval 2026-10-13
- kind: merge
  what: reset-and-boot-chain + startup-from-reset-vector-to-main + bootloader-image-slots-and-update
  decision: rejected
  note: keep separate; the existing concept stays the overview of MCU and SoC boot kept as the researcher recommended; blanket
    approval 2026-10-13
- kind: merge
  what: watchdog-timer + watchdog-as-software-contract
  decision: rejected
  note: keep separate; hardware mechanism versus the software contract that gives the kick meaning kept as the researcher
    recommended; blanket approval 2026-10-13
- kind: merge
  what: power-domains-and-sleep-modes + low-power-firmware-and-duty-cycle
  decision: rejected
  note: keep separate; hardware modes versus scheduler-driven entry and the duty-cycle arithmetic kept as the researcher recommended;
    blanket approval 2026-10-13
- kind: merge
  what: flash-settings-wear-and-power-loss and a missing memory-technologies flash concept
  decision: rejected
  note: no flash or cache concept exists in memory-technologies; re-point the requires edge if one is added later kept as
    the researcher recommended; blanket approval 2026-10-13
- kind: criteria
  what: device-security-basics marked thin
  decision: approved
  note: debug-port locking rests on a fetch-tool summary of the Nordic specification and secret storage on general practice;
    approve as thin or defer until a product-specification page is cached
- kind: criteria
  what: drivers-and-the-hal c3/m2 and undefined-behaviour-with-nothing-underneath c3 marked thin
  decision: approved
  note: cache rules cited from an ST community post because AN4839 timed out; MISRA C cited from a Wikipedia summary because
    barrgroup.com could not be cached
added:
- bootloader-image-slots-and-update
- cross-toolchain-and-linker-script
- debouncing-and-input-filtering
- debugging-real-time-code
- determinism-wcet-and-bounded-resources
- device-security-basics
- drivers-and-the-hal
- faults-asserts-and-post-mortem
- firmware-without-an-os
- flash-settings-wear-and-power-loss
- hierarchical-state-machines-and-active-objects
- isr-as-preempting-callback
- isr-main-race-and-critical-sections
- low-power-firmware-and-duty-cycle
- memory-map-and-memory-mapped-registers
- mpu-as-process-isolation
- mutex-priority-inversion-and-inheritance
- queues-semaphores-and-isr-safe-api
- rtos-tasks-and-priority-scheduling
- stack-sizing-and-stack-overflow
- startup-from-reset-vector-to-main
- state-machine-for-event-driven-firmware
- static-allocation-and-bounded-heap
- superloop-versus-rtos
- superloop
- testing-firmware-off-and-on-target
- tick-time-bases-and-software-timers
- undefined-behaviour-with-nothing-underneath
- volatile-and-memory-barriers
- watchdog-as-software-contract
merged: []
relinked:
- l1681
- l1682
- l1683
- l1684
- l1685
- l1686
- l1687
- l1688
- l1689
- l1690
- l1691
- l1692
- l1693
- l1694
- l1695
- l1696
- l1697
- l1698
- l1699
- l1700
- l1701
- l1702
- l1703
- l1704
- l1705
- l1706
- l1707
- l1708
- l1709
- l1710
- l1711
- l1712
- l1713
- l1714
- l1715
- l1716
- l1717
- l1718
- l1719
- l1720
- l1721
- l1722
- l1723
- l1724
- l1725
- l1726
- l1727
- l1728
- l1729
- l1730
- l1731
- l1732
- l1733
- l1734
- l1735
- l1736
- l1737
- l1738
- l1739
- l1740
- l1741
- l1742
- l1743
- l1744
- l1745
- l1746
- l1747
- l1748
- l1749
- l1750
- l1751
- l1752
- l1753
- l1754
- l1755
- l1756
- l1757
- l1758
- l1759
- l1760
- l1761
- l1762
- l1763
- l1764
- l1765
- l1766
- l1767
- l1768
- l1769
- l1770
- l1771
- l1772
- l1773
- l1774
- l1775
- l1776
- l1777
- l1778
- l1779
- l1780
- l1781
- l1782
- l1783
- l1784
- l1785
- l1786
- l1787
- l1788
- l1789
- l1790
- l1791
- l1792
- l1793
- l1794
- l1795
- l1796
- l1797
- l1798
- l1799
- l1800
- l1801
- l1802
- l1803
- l1804
- l1805
- l1806
- l1807
- l1808
- l1809
- l1810
- l1811
- l1812
- l1813
- l1814
- l1815
- l1816
- l1817
- l1818
- l1819
- l1820
- l1821
- l1822
- l1823
- l1824
- l1825
- l1826
- l1827
- l1828
- l1829
- l1830
- l1831
- l1832
- l1833
- l1834
- l1835
- l1836
- l1837
- l1838
- l1839
- l1840
- l1841
- l1842
- l1843
- l1844
- l1845
- l1846
- l1847
- l1848
- l1849
- l1850
- l1851
- l1852
- l1853
- l1854
- l1855
- l1856
- l1857
- l1858
- l1859
- l1860
- l1861
- l1862
- l1863
- l1864
- l1865
- l1866
- l1867
- l1868
- l1869
- l1870
- l1871
- l1872
- l1873
- l1874
- l1875
- l1876
- l1877
- l1878
- l1879
- l1880
- l1881
- l1882
- l1883
- l1884
- l1885
- l1886
- l1887
- l1888
- l1889
- l1890
- l1891
- l1892
- l1893
- l1894
- l1895
- l1896
- l1897
- l1898
- l1899
- l1900
- l1901
- l1902
- l1903
- l1904
moved: []
cross_topic_links:
- l1682
- l1685
- l1689
- l1693
- l1694
- l1699
- l1703
- l1713
- l1717
- l1721
- l1722
- l1723
- l1724
- l1725
- l1729
- l1737
- l1738
- l1739
- l1745
- l1747
- l1748
- l1755
- l1768
- l1773
- l1775
- l1777
- l1778
- l1779
- l1780
- l1787
- l1798
- l1814
- l1817
- l1818
- l1834
- l1842
- l1849
- l1851
- l1855
- l1865
- l1872
- l1873
- l1874
- l1875
- l1876
- l1877
- l1878
- l1879
- l1880
- l1881
- l1882
- l1883
- l1884
- l1885
- l1886
- l1887
- l1888
- l1889
- l1890
- l1891
- l1892
- l1893
- l1894
- l1895
- l1896
- l1897
- l1898
- l1899
- l1900
- l1901
- l1902
- l1903
- l1904
---

# Graph review: embedded-firmware (2026-10-13, add-subject)

Researcher's whole-graph review after proposing the embedded-firmware subject: 30 concepts, 224 links (73 cross-topic), six merge questions (all 'keep separate' or 'nothing to merge yet'), two criteria notes. Every decision above is `deferred`; the agent flips each once the user has decided and then fills `added`, `merged`, `relinked`, `moved` and `cross_topic_links`. The full tables are in `inbox/proposal-embedded-firmware.md`; the links are in `inbox/links-embedded-firmware.yaml`.

## Duplicates and merges

### interrupts-and-nvic + isr-as-preempting-callback

keep separate; optional trim of the new c2 to the EXC_RETURN and plain-C points.

Decision: ______

### dma + drivers-and-the-hal

keep separate; the cache rule is met twice on purpose, as hardware fact and as driver discipline.

Decision: ______

### reset-and-boot-chain + startup-from-reset-vector-to-main + bootloader-image-slots-and-update

keep separate; the existing concept stays the overview of MCU and SoC boot.

Decision: ______

### watchdog-timer + watchdog-as-software-contract

keep separate; hardware mechanism versus the software contract that gives the kick meaning.

Decision: ______

### power-domains-and-sleep-modes + low-power-firmware-and-duty-cycle

keep separate; hardware modes versus scheduler-driven entry and the duty-cycle arithmetic.

Decision: ______

### flash-settings-wear-and-power-loss and a missing memory-technologies flash concept

no flash or cache concept exists in memory-technologies; re-point the requires edge if one is added later.

Decision: ______

## Concepts proposed

- **firmware-without-an-os** (Firmware: a program with no operating system underneath; definition; solid): part of -; requires microcontroller-as-a-system, hardware-abstraction-layers. Decision: ______
- **memory-map-and-memory-mapped-registers** (The memory map and memory-mapped registers as the API; interface; solid): part of -; requires firmware-without-an-os, microcontroller-as-a-system. Decision: ______
- **cross-toolchain-and-linker-script** (The cross toolchain and the linker script as the placement of code and data; tool; solid): part of -; requires memory-map-and-memory-mapped-registers. Decision: ______
- **startup-from-reset-vector-to-main** (Startup: from the reset vector to main(); mechanism; solid): part of -; requires reset-and-boot-chain, memory-map-and-memory-mapped-registers, cross-toolchain-and-linker-script. Decision: ______
- **volatile-and-memory-barriers** (volatile, compiler reordering and memory barriers; mechanism; solid): part of -; requires memory-map-and-memory-mapped-registers. Decision: ______
- **undefined-behaviour-with-nothing-underneath** (Undefined behaviour with nothing underneath to catch it; failure_mode; solid): part of -; requires firmware-without-an-os. Decision: ______
- **static-allocation-and-bounded-heap** (No heap, or a bounded one: static allocation against fragmentation; trade_off; solid): part of -; requires firmware-without-an-os, cross-toolchain-and-linker-script. Decision: ______
- **stack-sizing-and-stack-overflow** (Stack sizing and stack overflow as silent corruption; failure_mode; solid): part of -; requires startup-from-reset-vector-to-main, static-allocation-and-bounded-heap. Decision: ______
- **superloop** (The superloop: polling and cooperative scheduling; design_pattern; solid): part of -; requires firmware-without-an-os. Decision: ______
- **isr-as-preempting-callback** (The interrupt service routine as a callback that preempts you mid-statement; mechanism; solid): part of -; requires interrupts-and-nvic, startup-from-reset-vector-to-main, volatile-and-memory-barriers. Decision: ______
- **isr-main-race-and-critical-sections** (The ISR-to-main race: atomicity, critical sections and disabling interrupts; failure_mode; solid): part of -; requires isr-as-preempting-callback, volatile-and-memory-barriers. Decision: ______
- **rtos-tasks-and-priority-scheduling** (RTOS tasks: fixed stacks, fixed priorities and preemptive scheduling; mechanism; solid): part of -; requires superloop, isr-as-preempting-callback, stack-sizing-and-stack-overflow. Decision: ______
- **tick-time-bases-and-software-timers** (The tick, time bases and software timers; mechanism; solid): part of -; requires rtos-tasks-and-priority-scheduling, timers-and-pwm. Decision: ______
- **superloop-versus-rtos** (Superloop or RTOS: when the kernel pays for itself; trade_off; solid): part of -; requires superloop, rtos-tasks-and-priority-scheduling. Decision: ______
- **queues-semaphores-and-isr-safe-api** (Queues, semaphores, notifications and the ISR-safe API; mechanism; solid): part of -; requires rtos-tasks-and-priority-scheduling, isr-main-race-and-critical-sections. Decision: ______
- **mutex-priority-inversion-and-inheritance** (Mutexes, priority inversion and priority inheritance; failure_mode; solid): part of -; requires queues-semaphores-and-isr-safe-api. Decision: ______
- **determinism-wcet-and-bounded-resources** (Determinism over throughput: worst-case execution time, deadlines and bounded resources; principle; solid): part of -; requires rtos-tasks-and-priority-scheduling, isr-as-preempting-callback, tick-time-bases-and-software-timers. Decision: ______
- **state-machine-for-event-driven-firmware** (The state machine as the structure of event-driven firmware; design_pattern; solid): part of -; requires superloop. Decision: ______
- **hierarchical-state-machines-and-active-objects** (Hierarchical state machines and the active object; design_pattern; solid): part of -; requires state-machine-for-event-driven-firmware, queues-semaphores-and-isr-safe-api. Decision: ______
- **drivers-and-the-hal** (Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven; design_pattern; solid): part of -; requires memory-map-and-memory-mapped-registers, isr-as-preempting-callback, dma, hardware-abstraction-layers. Decision: ______
- **mpu-as-process-isolation** (The MPU as the only process isolation you get; mechanism; solid): part of -; requires memory-map-and-memory-mapped-registers, stack-sizing-and-stack-overflow. Decision: ______
- **flash-settings-wear-and-power-loss** (Storing settings in flash: write granularity, wear and power loss; mechanism; solid): part of -; requires memory-map-and-memory-mapped-registers. Decision: ______
- **low-power-firmware-and-duty-cycle** (Low power in software: scheduler-driven sleep, wake sources and the duty-cycle arithmetic; mechanism; solid): part of -; requires power-domains-and-sleep-modes, tick-time-bases-and-software-timers, isr-as-preempting-callback. Decision: ______
- **bootloader-image-slots-and-update** (The bootloader as the deploy pipeline: image slots, signatures, update and rollback; mechanism; solid): part of -; requires startup-from-reset-vector-to-main, reset-and-boot-chain, flash-settings-wear-and-power-loss. Decision: ______
- **watchdog-as-software-contract** (The watchdog as a software contract: kick only from a health-checking loop; design_pattern; solid): part of -; requires watchdog-timer, superloop. Decision: ______
- **faults-asserts-and-post-mortem** (Faults, asserts, reset causes and post-mortem without a console; mechanism; solid): part of -; requires undefined-behaviour-with-nothing-underneath, startup-from-reset-vector-to-main, isr-as-preempting-callback. Decision: ______
- **debugging-real-time-code** (Debugging real-time code: probe, breakpoints, trace and the cost of printf; tool; solid): part of -; requires debug-and-bring-up, isr-as-preempting-callback. Decision: ______
- **testing-firmware-off-and-on-target** (Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI; design_pattern; solid): part of -; requires drivers-and-the-hal, cross-toolchain-and-linker-script. Decision: ______
- **debouncing-and-input-filtering** (Debouncing, sampling and filtering: the software side of GPIO and ADC; mechanism; solid): part of -; requires gpio-and-pin-multiplexing, adc-basics, tick-time-bases-and-software-timers. Decision: ______
- **device-security-basics** (Device security basics: attack surface, secure boot, debug-port locking and secrets in flash; definition; thin): part of -; requires bootloader-image-slots-and-update, debugging-real-time-code. Decision: ______

## Links in both directions

The new files carry 192 frontmatter links (`ef1` to `ef192`). The other direction, from existing concepts to new ones, is proposed as `ef193` to `ef224` without touching the existing files; if approved, the agent adds the corresponding wikilinks to the existing frontmatter (`neighbour` or `same_principle`; never `requires`, which would risk a cycle). The `requires` graph (confirmed links plus every concept's frontmatter plus these proposals) has no cycle. Decision on the 32 reverse links as a block or individually: ______

## Cross-topic links

73 links cross subjects, listed per subject in the proposal. The `same_principle` ones:

- ef33: determinism-wcet-and-bounded-resources -> budget-and-margin-principle (principle budget-and-margin-principle): worst-case time plus interference subtracted from the deadline, with margin, is the budget principle with time as the quantity. Decision: ______
- ef49: drivers-and-the-hal -> hardware-abstraction-layers (principle hardware-abstraction-layers): the firmware's driver/HAL/application stack is the abstraction-layer principle applied inside one chip. Decision: ______
- ef68: flash-settings-wear-and-power-loss -> error-check-matched-to-the-error-model (principle error-check-matched-to-the-error-model): NVS's metadata CRC is chosen to catch exactly the medium's failure, the write cut off by power loss. Decision: ______
- ef95: low-power-firmware-and-duty-cycle -> power-performance-trade-off (principle power-performance-trade-off): duty-cycling is the software face of trading performance for power. Decision: ______
- ef192: watchdog-as-software-contract -> timeout-as-the-failure-detector (principle timeout-as-the-failure-detector): the kick is positive evidence of liveness arriving on time, applied to the program's own progress. Decision: ______
- ef195: hardware-abstraction-layers -> drivers-and-the-hal (principle hardware-abstraction-layers): the driver/HAL/application stack is the layering principle inside firmware. Decision: ______
- ef202: timeout-as-the-failure-detector -> watchdog-as-software-contract (principle timeout-as-the-failure-detector): the kick-only-after-checking rule is the detector applied to the program's own progress. Decision: ______
- ef209: power-performance-trade-off -> low-power-firmware-and-duty-cycle (principle power-performance-trade-off): duty-cycling is the software face of the trade-off. Decision: ______
- ef222: error-check-matched-to-the-error-model -> flash-settings-wear-and-power-loss (principle error-check-matched-to-the-error-model): a CRC chosen to detect the torn write is a check matched to its medium's failure. Decision: ______
- ef223: budget-and-margin-principle -> determinism-wcet-and-bounded-resources (principle budget-and-margin-principle): the timing budget: worst case plus interference subtracted from the deadline. Decision: ______

## Reclassifications and orphans

No existing concept needs to move. No orphan is created: every new concept has at least one resolving `requires`, and no existing concept loses a link. The parallel `ros2-and-autonomy` proposal was not linked to; if both are approved, a later review should look for `same_principle` pairs between its executors and callbacks and this subject's active objects and ISR-safe APIs. Decision: ______

## Criteria notes

### device-security-basics marked thin

debug-port locking rests on a fetch-tool summary of the Nordic specification and secret storage on general practice; approve as thin or defer until a product-specification page is cached.

Decision: ______

### drivers-and-the-hal c3/m2 and undefined-behaviour-with-nothing-underneath c3 marked thin

cache rules cited from an ST community post because AN4839 timed out; MISRA C cited from a Wikipedia summary because barrgroup.com could not be cached.

Decision: ______

## Decisions ({DATE})

Applied under the user's blanket approval: every concept and every non-analogy link confirmed; merges and moves kept as the researcher recommended; analogy links kept as text in the concept files.
