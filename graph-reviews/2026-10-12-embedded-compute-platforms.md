---
subject: embedded-compute-platforms
date: '2026-10-12'
trigger: add-subject
decisions:
- kind: concept
  what: microcontroller-as-a-system
  decision: approved
  note: The microcontroller as a system (component, solid)
- kind: concept
  what: hardware-abstraction-layers
  decision: approved
  note: 'Abstraction layers: hardware, boot, OS, application (principle, solid)'
- kind: concept
  what: power-performance-trade-off
  decision: approved
  note: Power versus performance (principle, solid)
- kind: concept
  what: mcu-clocks-and-pll
  decision: approved
  note: Clocks, oscillators and the PLL (mechanism, solid)
- kind: concept
  what: reset-and-boot-chain
  decision: approved
  note: Reset and the boot chain (mechanism, solid)
- kind: concept
  what: watchdog-timer
  decision: approved
  note: The watchdog timer (mechanism, thin)
- kind: concept
  what: interrupts-and-nvic
  decision: approved
  note: Interrupts and the NVIC (mechanism, solid)
- kind: concept
  what: dma
  decision: approved
  note: 'DMA: direct memory access (mechanism, solid)'
- kind: concept
  what: gpio-and-pin-multiplexing
  decision: approved
  note: GPIO and pin multiplexing (interface, solid)
- kind: concept
  what: timers-and-pwm
  decision: approved
  note: Timers and PWM (mechanism, solid)
- kind: concept
  what: adc-basics
  decision: approved
  note: ADC basics (mechanism, thin)
- kind: concept
  what: power-domains-and-sleep-modes
  decision: approved
  note: Power domains and sleep modes (mechanism, solid)
- kind: concept
  what: mpu-vs-mcu
  decision: approved
  note: Microprocessor and SoC versus microcontroller (definition, solid)
- kind: concept
  what: system-on-module
  decision: approved
  note: The system-on-module and its carrier board (component, solid)
- kind: concept
  what: power-sequencing-failures
  decision: approved
  note: Power sequencing failures (failure_mode, solid)
- kind: concept
  what: jetson-orin-nx-module
  decision: approved
  note: Nvidia Jetson Orin NX as a system-on-module (component, solid)
- kind: concept
  what: hailo-15h-and-npu-accelerators
  decision: approved
  note: Hailo-15H and neural-network accelerators (component, thin)
- kind: concept
  what: choosing-mcu-mpu-accelerator
  decision: approved
  note: Choosing between an MCU, an MPU or SoM, and an accelerator (trade_off, solid)
- kind: concept
  what: debug-and-bring-up
  decision: approved
  note: 'Debug and bring-up: JTAG, SWD, boundary scan and the serial console (tool, solid)'
- kind: link
  what: ec1 adc-basics part_of microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec2 adc-basics requires timers-and-pwm
  decision: approved
  note: within subject
- kind: link
  what: ec3 adc-basics requires mcu-clocks-and-pll
  decision: approved
  note: within subject
- kind: link
  what: ec4 adc-basics neighbour dma
  decision: approved
  note: within subject
- kind: link
  what: ec5 adc-basics neighbour gpio-and-pin-multiplexing
  decision: approved
  note: within subject
- kind: link
  what: ec6 adc-basics neighbour hailo-15h-and-npu-accelerators
  decision: approved
  note: within subject
- kind: link
  what: ec7 choosing-mcu-mpu-accelerator requires microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec8 choosing-mcu-mpu-accelerator requires mpu-vs-mcu
  decision: approved
  note: within subject
- kind: link
  what: ec9 choosing-mcu-mpu-accelerator requires jetson-orin-nx-module
  decision: approved
  note: within subject
- kind: link
  what: ec10 choosing-mcu-mpu-accelerator requires hailo-15h-and-npu-accelerators
  decision: approved
  note: within subject
- kind: link
  what: ec11 choosing-mcu-mpu-accelerator requires power-performance-trade-off
  decision: approved
  note: within subject
- kind: link
  what: ec12 choosing-mcu-mpu-accelerator neighbour system-on-module
  decision: approved
  note: within subject
- kind: link
  what: ec13 choosing-mcu-mpu-accelerator neighbour tcp-vs-udp-choice
  decision: approved
  note: cross-topic
- kind: link
  what: ec14 debug-and-bring-up requires microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec15 debug-and-bring-up requires reset-and-boot-chain
  decision: approved
  note: within subject
- kind: link
  what: ec16 debug-and-bring-up neighbour power-sequencing-failures
  decision: approved
  note: within subject
- kind: link
  what: ec17 debug-and-bring-up neighbour watchdog-timer
  decision: approved
  note: within subject
- kind: link
  what: ec18 debug-and-bring-up neighbour uart
  decision: approved
  note: cross-topic
- kind: link
  what: ec19 debug-and-bring-up neighbour usb-host-device-and-enumeration
  decision: approved
  note: cross-topic
- kind: link
  what: ec20 debug-and-bring-up neighbour physical-layer
  decision: approved
  note: cross-topic
- kind: link
  what: ec21 dma part_of microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec22 dma requires interrupts-and-nvic
  decision: approved
  note: within subject
- kind: link
  what: ec23 dma requires memory-hierarchy
  decision: approved
  note: cross-topic
- kind: link
  what: ec24 dma neighbour adc-basics
  decision: approved
  note: within subject
- kind: link
  what: ec25 dma neighbour power-domains-and-sleep-modes
  decision: approved
  note: within subject
- kind: link
  what: ec26 dma neighbour spi-bus
  decision: approved
  note: cross-topic
- kind: link
  what: ec27 dma neighbour uart
  decision: approved
  note: cross-topic
- kind: link
  what: ec28 gpio-and-pin-multiplexing part_of microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec29 gpio-and-pin-multiplexing requires microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec30 gpio-and-pin-multiplexing neighbour physical-layer
  decision: approved
  note: cross-topic
- kind: link
  what: ec31 gpio-and-pin-multiplexing neighbour i2c-bus
  decision: approved
  note: cross-topic
- kind: link
  what: ec32 gpio-and-pin-multiplexing neighbour power-sequencing-failures
  decision: approved
  note: within subject
- kind: link
  what: ec33 gpio-and-pin-multiplexing neighbour timers-and-pwm
  decision: approved
  note: within subject
- kind: link
  what: ec34 hailo-15h-and-npu-accelerators requires memory-hierarchy
  decision: approved
  note: cross-topic
- kind: link
  what: ec35 hailo-15h-and-npu-accelerators requires mpu-vs-mcu
  decision: approved
  note: within subject
- kind: link
  what: ec36 hailo-15h-and-npu-accelerators requires power-performance-trade-off
  decision: approved
  note: within subject
- kind: link
  what: ec37 hailo-15h-and-npu-accelerators neighbour jetson-orin-nx-module
  decision: approved
  note: within subject
- kind: link
  what: ec38 hailo-15h-and-npu-accelerators neighbour system-on-module
  decision: approved
  note: within subject
- kind: link
  what: ec39 hailo-15h-and-npu-accelerators neighbour adc-basics
  decision: approved
  note: within subject
- kind: link
  what: ec40 hailo-15h-and-npu-accelerators same_principle power-performance-trade-off (principle power-performance-trade-off)
  decision: approved
  note: within subject
- kind: link
  what: ec41 hardware-abstraction-layers requires layering-and-abstraction
  decision: approved
  note: cross-topic
- kind: link
  what: ec42 hardware-abstraction-layers neighbour service-protocol-interface
  decision: approved
  note: cross-topic
- kind: link
  what: ec43 hardware-abstraction-layers neighbour reset-and-boot-chain
  decision: approved
  note: within subject
- kind: link
  what: ec44 hardware-abstraction-layers neighbour mpu-vs-mcu
  decision: approved
  note: within subject
- kind: link
  what: ec45 hardware-abstraction-layers same_principle layering-and-abstraction (principle layering-and-abstraction)
  decision: approved
  note: cross-topic
- kind: link
  what: ec46 interrupts-and-nvic part_of microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec47 interrupts-and-nvic requires microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec48 interrupts-and-nvic neighbour dma
  decision: approved
  note: within subject
- kind: link
  what: ec49 interrupts-and-nvic neighbour timers-and-pwm
  decision: approved
  note: within subject
- kind: link
  what: ec50 interrupts-and-nvic neighbour power-domains-and-sleep-modes
  decision: approved
  note: within subject
- kind: link
  what: ec51 interrupts-and-nvic neighbour ports-and-demultiplexing
  decision: approved
  note: cross-topic
- kind: link
  what: ec52 interrupts-and-nvic neighbour bus-arbitration-as-distributed-priority
  decision: approved
  note: cross-topic
- kind: link
  what: ec53 jetson-orin-nx-module is_a system-on-module
  decision: approved
  note: within subject
- kind: link
  what: ec54 jetson-orin-nx-module requires system-on-module
  decision: approved
  note: within subject
- kind: link
  what: ec55 jetson-orin-nx-module requires hardware-abstraction-layers
  decision: approved
  note: within subject
- kind: link
  what: ec56 jetson-orin-nx-module requires power-performance-trade-off
  decision: approved
  note: within subject
- kind: link
  what: ec57 jetson-orin-nx-module neighbour hailo-15h-and-npu-accelerators
  decision: approved
  note: within subject
- kind: link
  what: ec58 jetson-orin-nx-module neighbour reset-and-boot-chain
  decision: approved
  note: within subject
- kind: link
  what: ec59 jetson-orin-nx-module neighbour power-sequencing-failures
  decision: approved
  note: within subject
- kind: link
  what: ec60 jetson-orin-nx-module neighbour ethernet-mac-phy-split
  decision: approved
  note: cross-topic
- kind: link
  what: ec61 jetson-orin-nx-module neighbour ethernet-magnetics-and-isolation
  decision: approved
  note: cross-topic
- kind: link
  what: ec62 jetson-orin-nx-module neighbour usb-host-device-and-enumeration
  decision: approved
  note: cross-topic
- kind: link
  what: ec63 jetson-orin-nx-module same_principle power-performance-trade-off (principle power-performance-trade-off)
  decision: approved
  note: within subject
- kind: link
  what: ec64 mcu-clocks-and-pll part_of microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec65 mcu-clocks-and-pll requires microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec66 mcu-clocks-and-pll neighbour timers-and-pwm
  decision: approved
  note: within subject
- kind: link
  what: ec67 mcu-clocks-and-pll neighbour power-domains-and-sleep-modes
  decision: approved
  note: within subject
- kind: link
  what: ec68 mcu-clocks-and-pll neighbour reset-and-boot-chain
  decision: approved
  note: within subject
- kind: link
  what: ec69 mcu-clocks-and-pll neighbour uart
  decision: approved
  note: cross-topic
- kind: link
  what: ec70 microcontroller-as-a-system requires memory-hierarchy
  decision: approved
  note: cross-topic
- kind: link
  what: ec71 microcontroller-as-a-system requires hardware-abstraction-layers
  decision: approved
  note: within subject
- kind: link
  what: ec72 microcontroller-as-a-system neighbour mpu-vs-mcu
  decision: approved
  note: within subject
- kind: link
  what: ec73 microcontroller-as-a-system neighbour serial-psram-for-microcontrollers
  decision: approved
  note: cross-topic
- kind: link
  what: ec74 microcontroller-as-a-system neighbour sram-6t-cell
  decision: approved
  note: cross-topic
- kind: link
  what: ec75 mpu-vs-mcu requires microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec76 mpu-vs-mcu requires memory-hierarchy
  decision: approved
  note: cross-topic
- kind: link
  what: ec77 mpu-vs-mcu requires hardware-abstraction-layers
  decision: approved
  note: within subject
- kind: link
  what: ec78 mpu-vs-mcu neighbour reset-and-boot-chain
  decision: approved
  note: within subject
- kind: link
  what: ec79 mpu-vs-mcu neighbour system-on-module
  decision: approved
  note: within subject
- kind: link
  what: ec80 mpu-vs-mcu neighbour ddr-signalling-and-training
  decision: approved
  note: cross-topic
- kind: link
  what: ec81 mpu-vs-mcu neighbour serial-psram-for-microcontrollers
  decision: approved
  note: cross-topic
- kind: link
  what: ec82 power-domains-and-sleep-modes part_of microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec83 power-domains-and-sleep-modes requires mcu-clocks-and-pll
  decision: approved
  note: within subject
- kind: link
  what: ec84 power-domains-and-sleep-modes requires interrupts-and-nvic
  decision: approved
  note: within subject
- kind: link
  what: ec85 power-domains-and-sleep-modes requires power-performance-trade-off
  decision: approved
  note: within subject
- kind: link
  what: ec86 power-domains-and-sleep-modes neighbour dma
  decision: approved
  note: within subject
- kind: link
  what: ec87 power-domains-and-sleep-modes neighbour gpio-and-pin-multiplexing
  decision: approved
  note: within subject
- kind: link
  what: ec88 power-domains-and-sleep-modes neighbour power-sequencing-failures
  decision: approved
  note: within subject
- kind: link
  what: ec89 power-domains-and-sleep-modes neighbour jetson-orin-nx-module
  decision: approved
  note: within subject
- kind: link
  what: ec90 power-domains-and-sleep-modes same_principle power-performance-trade-off (principle power-performance-trade-off)
  decision: approved
  note: within subject
- kind: link
  what: ec91 power-performance-trade-off requires mcu-clocks-and-pll
  decision: approved
  note: within subject
- kind: link
  what: ec92 power-performance-trade-off neighbour power-domains-and-sleep-modes
  decision: approved
  note: within subject
- kind: link
  what: ec93 power-performance-trade-off neighbour jetson-orin-nx-module
  decision: approved
  note: within subject
- kind: link
  what: ec94 power-performance-trade-off neighbour hailo-15h-and-npu-accelerators
  decision: approved
  note: within subject
- kind: link
  what: ec95 power-performance-trade-off neighbour bandwidth-efficiency-trade-off
  decision: approved
  note: cross-topic
- kind: link
  what: ec96 power-sequencing-failures part_of system-on-module
  decision: approved
  note: within subject
- kind: link
  what: ec97 power-sequencing-failures requires system-on-module
  decision: approved
  note: within subject
- kind: link
  what: ec98 power-sequencing-failures requires gpio-and-pin-multiplexing
  decision: approved
  note: within subject
- kind: link
  what: ec99 power-sequencing-failures neighbour reset-and-boot-chain
  decision: approved
  note: within subject
- kind: link
  what: ec100 power-sequencing-failures neighbour debug-and-bring-up
  decision: approved
  note: within subject
- kind: link
  what: ec101 power-sequencing-failures neighbour power-domains-and-sleep-modes
  decision: approved
  note: within subject
- kind: link
  what: ec102 reset-and-boot-chain part_of microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec103 reset-and-boot-chain requires microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec104 reset-and-boot-chain requires mcu-clocks-and-pll
  decision: approved
  note: within subject
- kind: link
  what: ec105 reset-and-boot-chain requires mpu-vs-mcu
  decision: approved
  note: within subject
- kind: link
  what: ec106 reset-and-boot-chain requires hardware-abstraction-layers
  decision: approved
  note: within subject
- kind: link
  what: ec107 reset-and-boot-chain neighbour watchdog-timer
  decision: approved
  note: within subject
- kind: link
  what: ec108 reset-and-boot-chain neighbour power-sequencing-failures
  decision: approved
  note: within subject
- kind: link
  what: ec109 reset-and-boot-chain neighbour debug-and-bring-up
  decision: approved
  note: within subject
- kind: link
  what: ec110 reset-and-boot-chain neighbour ddr-signalling-and-training
  decision: approved
  note: cross-topic
- kind: link
  what: ec111 reset-and-boot-chain same_principle hardware-abstraction-layers (principle hardware-abstraction-layers)
  decision: approved
  note: within subject
- kind: link
  what: ec112 system-on-module requires mpu-vs-mcu
  decision: approved
  note: within subject
- kind: link
  what: ec113 system-on-module causes power-sequencing-failures
  decision: approved
  note: within subject
- kind: link
  what: ec114 system-on-module neighbour physical-layer
  decision: approved
  note: cross-topic
- kind: link
  what: ec115 system-on-module neighbour differential-signalling
  decision: approved
  note: cross-topic
- kind: link
  what: ec116 system-on-module neighbour termination-as-impedance-matching
  decision: approved
  note: cross-topic
- kind: link
  what: ec117 system-on-module neighbour ethernet-magnetics-and-isolation
  decision: approved
  note: cross-topic
- kind: link
  what: ec118 system-on-module neighbour ddr-signalling-and-training
  decision: approved
  note: cross-topic
- kind: link
  what: ec119 system-on-module neighbour jetson-orin-nx-module
  decision: approved
  note: within subject
- kind: link
  what: ec120 timers-and-pwm part_of microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec121 timers-and-pwm requires mcu-clocks-and-pll
  decision: approved
  note: within subject
- kind: link
  what: ec122 timers-and-pwm requires interrupts-and-nvic
  decision: approved
  note: within subject
- kind: link
  what: ec123 timers-and-pwm neighbour adc-basics
  decision: approved
  note: within subject
- kind: link
  what: ec124 timers-and-pwm neighbour watchdog-timer
  decision: approved
  note: within subject
- kind: link
  what: ec125 timers-and-pwm neighbour gpio-and-pin-multiplexing
  decision: approved
  note: within subject
- kind: link
  what: ec126 watchdog-timer part_of microcontroller-as-a-system
  decision: approved
  note: within subject
- kind: link
  what: ec127 watchdog-timer requires timers-and-pwm
  decision: approved
  note: within subject
- kind: link
  what: ec128 watchdog-timer requires reset-and-boot-chain
  decision: approved
  note: within subject
- kind: link
  what: ec129 watchdog-timer neighbour mcu-clocks-and-pll
  decision: approved
  note: within subject
- kind: link
  what: ec130 watchdog-timer neighbour debug-and-bring-up
  decision: approved
  note: within subject
- kind: link
  what: ec131 layering-and-abstraction same_principle hardware-abstraction-layers (principle layering-and-abstraction)
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec132 memory-hierarchy neighbour microcontroller-as-a-system
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec133 memory-hierarchy neighbour hailo-15h-and-npu-accelerators
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec134 physical-layer neighbour gpio-and-pin-multiplexing
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec135 physical-layer neighbour system-on-module
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec136 physical-layer neighbour debug-and-bring-up
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec137 ports-and-demultiplexing neighbour interrupts-and-nvic
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec138 service-protocol-interface neighbour hardware-abstraction-layers
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec139 uart neighbour debug-and-bring-up
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec140 uart neighbour mcu-clocks-and-pll
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec141 uart neighbour dma
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec142 spi-bus neighbour dma
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec143 i2c-bus neighbour gpio-and-pin-multiplexing
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec144 ethernet-mac-phy-split neighbour jetson-orin-nx-module
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec145 ethernet-magnetics-and-isolation neighbour jetson-orin-nx-module
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec146 ethernet-magnetics-and-isolation neighbour system-on-module
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec147 usb-host-device-and-enumeration neighbour jetson-orin-nx-module
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec148 usb-host-device-and-enumeration neighbour debug-and-bring-up
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec149 differential-signalling neighbour system-on-module
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec150 termination-as-impedance-matching neighbour system-on-module
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec151 ddr-signalling-and-training neighbour reset-and-boot-chain
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec152 ddr-signalling-and-training neighbour system-on-module
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec153 ddr-signalling-and-training neighbour mpu-vs-mcu
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec154 serial-psram-for-microcontrollers neighbour microcontroller-as-a-system
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec155 serial-psram-for-microcontrollers neighbour mpu-vs-mcu
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec156 sram-6t-cell neighbour microcontroller-as-a-system
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec157 bandwidth-efficiency-trade-off neighbour power-performance-trade-off
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec158 tcp-vs-udp-choice neighbour choosing-mcu-mpu-accelerator
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: link
  what: ec159 bus-arbitration-as-distributed-priority neighbour interrupts-and-nvic
  decision: approved
  note: cross-topic; reverse link from an existing concept
- kind: merge
  what: memory-hierarchy (reused, not duplicated)
  decision: rejected
  note: 'No new memory-hierarchy concept was written: the task asked for one, but `concepts/memory-hierarchy.md` ("Memory
    hierarchy and the density-speed trade-off", memory-technologies, unconfirmed) already covers it, so four of this subject''s
    concepts (`microcontroller-as-a-system`, `dma`, `mpu-vs-mcu`, `hailo-15h-and-npu-accelerators`) `require` it and two reverse
    neighbour links are proposed from it. kept as the researcher recommended; blanket approval 2026-10-12'
- kind: merge
  what: hardware-abstraction-layers + layering-and-abstraction
  decision: rejected
  note: No merge recommended. kept as the researcher recommended; blanket approval 2026-10-12
- kind: merge
  what: power-performance-trade-off + power-domains-and-sleep-modes
  decision: rejected
  note: Keep separate (optional fold). kept as the researcher recommended; blanket approval 2026-10-12
- kind: merge
  what: power-performance-trade-off + bandwidth-efficiency-trade-off (rf-engineering)
  decision: rejected
  note: 'Not a merge: the RF concept is a different physical trade-off of the same shape. kept as the researcher recommended;
    blanket approval 2026-10-12'
- kind: merge
  what: system-on-module + jetson-orin-nx-module
  decision: rejected
  note: Keep separate. kept as the researcher recommended; blanket approval 2026-10-12
- kind: merge
  what: reset-and-boot-chain + watchdog-timer
  decision: rejected
  note: Keep separate. kept as the researcher recommended; blanket approval 2026-10-12
- kind: criteria
  what: watchdog-timer, adc-basics, hailo-15h-and-npu-accelerators marked thin
  decision: approved
  note: Each rests on one reachable primary (MSP430 guide; Hailo product page plus a secondary news article).
- kind: criteria
  what: interrupts-and-nvic neighbour bus-arbitration-as-distributed-priority (ec52)
  decision: approved
  note: A similarities-and-differences pair (central priority in the NVIC versus distributed priority on the CAN wire), not
    a shared mechanism.
added:
- adc-basics
- choosing-mcu-mpu-accelerator
- debug-and-bring-up
- dma
- gpio-and-pin-multiplexing
- hailo-15h-and-npu-accelerators
- hardware-abstraction-layers
- interrupts-and-nvic
- jetson-orin-nx-module
- mcu-clocks-and-pll
- microcontroller-as-a-system
- mpu-vs-mcu
- power-domains-and-sleep-modes
- power-performance-trade-off
- power-sequencing-failures
- reset-and-boot-chain
- system-on-module
- timers-and-pwm
- watchdog-timer
merged: []
relinked:
- l571
- l572
- l573
- l574
- l575
- l576
- l577
- l578
- l579
- l580
- l581
- l582
- l583
- l584
- l585
- l586
- l587
- l588
- l589
- l590
- l591
- l592
- l593
- l594
- l595
- l596
- l597
- l598
- l599
- l600
- l601
- l602
- l603
- l604
- l605
- l606
- l607
- l608
- l609
- l610
- l611
- l612
- l613
- l614
- l615
- l616
- l617
- l618
- l619
- l620
- l621
- l622
- l623
- l624
- l625
- l626
- l627
- l628
- l629
- l630
- l631
- l632
- l633
- l634
- l635
- l636
- l637
- l638
- l639
- l640
- l641
- l642
- l643
- l644
- l645
- l646
- l647
- l648
- l649
- l650
- l651
- l652
- l653
- l654
- l655
- l656
- l657
- l658
- l659
- l660
- l661
- l662
- l663
- l664
- l665
- l666
- l667
- l668
- l669
- l670
- l671
- l672
- l673
- l674
- l675
- l676
- l677
- l678
- l679
- l680
- l681
- l682
- l683
- l684
- l685
- l686
- l687
- l688
- l689
- l690
- l691
- l692
- l693
- l694
- l695
- l696
- l697
- l698
- l699
- l700
- l701
- l702
- l703
- l704
- l705
- l706
- l707
- l708
- l709
- l710
- l711
- l712
- l713
- l714
- l715
- l716
- l717
- l718
- l719
- l720
- l721
- l722
- l723
- l724
- l725
- l726
- l727
- l728
- l729
moved: []
cross_topic_links:
- l583
- l588
- l589
- l590
- l593
- l596
- l597
- l600
- l601
- l604
- l611
- l612
- l615
- l621
- l622
- l630
- l631
- l632
- l639
- l640
- l643
- l644
- l646
- l650
- l651
- l665
- l680
- l684
- l685
- l686
- l687
- l688
- l701
- l702
- l703
- l704
- l705
- l706
- l707
- l708
- l709
- l710
- l711
- l712
- l713
- l714
- l715
- l716
- l717
- l718
- l719
- l720
- l721
- l722
- l723
- l724
- l725
- l726
- l727
- l728
- l729
---

# Graph review: embedded-compute-platforms (2026-10-12, trigger: add-subject)

Researcher's re-check of the whole graph after proposing the embedded-compute-platforms subject. 19 new concepts, 159 proposed links of which 61 join this subject to another, 6 merge questions, 2 criteria notes. Every decision above is `deferred` until the user decides; the agent then flips the frontmatter entries and fills `added`, `merged`, `relinked`, `moved` and `cross_topic_links`. Full tables are in `inbox/proposal-embedded-compute-platforms.md`. At the time of the check the graph held 121 concept files, 102 confirmed (the other parallel subjects were approved while this one was being written) and 19 proposed here; this review only proposes links to those files and never edits them.

## Duplicates and merges

### memory-hierarchy (reused, not duplicated)

No new memory-hierarchy concept was written: the task asked for one, but `concepts/memory-hierarchy.md` ("Memory hierarchy and the density-speed trade-off", memory-technologies, unconfirmed) already covers it, so four of this subject's concepts (`microcontroller-as-a-system`, `dma`, `mpu-vs-mcu`, `hailo-15h-and-npu-accelerators`) `require` it and two reverse neighbour links are proposed from it. If the memory-technologies proposal is rejected or renamed, those four `requires` edges dangle and must be re-pointed; the agent should confirm `memory-hierarchy` before or together with this subject.

Decision: ______

### hardware-abstraction-layers + layering-and-abstraction

No merge recommended. The existing concept is the network principle from X.200 with RFC 3439's costs; the new one is the same principle on one machine (register map, boot, kernel, application) with the bare-metal collapse and the "kernel owns the hardware" rule as its own limits. They are linked `same_principle` in both directions. If the user wants fewer principle nodes, fold the new c1 to c3 into the existing concept as an embedded instance and keep the links.

Decision: ______

### power-performance-trade-off + power-domains-and-sleep-modes

Keep separate (optional fold). The principle carries the physics, the knobs and the two non-linearities (leakage floor, thermal ceiling) and is shared by the Jetson and Hailo concepts; the sleep-mode concept is the MCU mechanism with its own numbers and wake-up limits. Folding would push the mechanism past five points.

Decision: ______

### power-performance-trade-off + bandwidth-efficiency-trade-off (rf-engineering)

Not a merge: the RF concept is a different physical trade-off of the same shape. Proposed only as a `neighbour` pair (ec13 and the reverse ec157) so Compare mode can find the pattern.

Decision: ______

### system-on-module + jetson-orin-nx-module

Keep separate. The generic concept is the module-carrier contract (single supply, owned sequence, lanes, layout rules) sourced from Toradex and Nvidia together; the Orin concept is the worked instance with its numbers, power modes, thermal ladder and software stack. Merging would exceed five points and lose the Verdin-side evidence.

Decision: ______

### reset-and-boot-chain + watchdog-timer

Keep separate. The watchdog was folded out of a planned "reset sources" concept because it has its own problem statement (positive evidence of liveness), its own misconceptions and its own debug interaction; the boot chain covers MCU reset and the SoC stages together, which is already five points.

Decision: ______

## Concepts proposed

- **microcontroller-as-a-system** (The microcontroller as a system; component; solid): part of -; requires memory-hierarchy, hardware-abstraction-layers. Decision: ______
- **hardware-abstraction-layers** (Abstraction layers: hardware, boot, OS, application; principle; solid): part of -; requires layering-and-abstraction. Decision: ______
- **power-performance-trade-off** (Power versus performance; principle; solid): part of -; requires mcu-clocks-and-pll. Decision: ______
- **mcu-clocks-and-pll** (Clocks, oscillators and the PLL; mechanism; solid): part of microcontroller-as-a-system; requires microcontroller-as-a-system. Decision: ______
- **reset-and-boot-chain** (Reset and the boot chain; mechanism; solid): part of microcontroller-as-a-system; requires microcontroller-as-a-system, mcu-clocks-and-pll, mpu-vs-mcu, hardware-abstraction-layers. Decision: ______
- **watchdog-timer** (The watchdog timer; mechanism; thin): part of microcontroller-as-a-system; requires timers-and-pwm, reset-and-boot-chain. Decision: ______
- **interrupts-and-nvic** (Interrupts and the NVIC; mechanism; solid): part of microcontroller-as-a-system; requires microcontroller-as-a-system. Decision: ______
- **dma** (DMA: direct memory access; mechanism; solid): part of microcontroller-as-a-system; requires interrupts-and-nvic, memory-hierarchy. Decision: ______
- **gpio-and-pin-multiplexing** (GPIO and pin multiplexing; interface; solid): part of microcontroller-as-a-system; requires microcontroller-as-a-system. Decision: ______
- **timers-and-pwm** (Timers and PWM; mechanism; solid): part of microcontroller-as-a-system; requires mcu-clocks-and-pll, interrupts-and-nvic. Decision: ______
- **adc-basics** (ADC basics; mechanism; thin): part of microcontroller-as-a-system; requires timers-and-pwm, mcu-clocks-and-pll. Decision: ______
- **power-domains-and-sleep-modes** (Power domains and sleep modes; mechanism; solid): part of microcontroller-as-a-system; requires mcu-clocks-and-pll, interrupts-and-nvic, power-performance-trade-off. Decision: ______
- **mpu-vs-mcu** (Microprocessor and SoC versus microcontroller; definition; solid): part of -; requires microcontroller-as-a-system, memory-hierarchy, hardware-abstraction-layers. Decision: ______
- **system-on-module** (The system-on-module and its carrier board; component; solid): part of -; requires mpu-vs-mcu. Decision: ______
- **power-sequencing-failures** (Power sequencing failures; failure_mode; solid): part of system-on-module; requires system-on-module, gpio-and-pin-multiplexing. Decision: ______
- **jetson-orin-nx-module** (Nvidia Jetson Orin NX as a system-on-module; component; solid): part of -; requires system-on-module, hardware-abstraction-layers, power-performance-trade-off. Decision: ______
- **hailo-15h-and-npu-accelerators** (Hailo-15H and neural-network accelerators; component; thin): part of -; requires memory-hierarchy, mpu-vs-mcu, power-performance-trade-off. Decision: ______
- **choosing-mcu-mpu-accelerator** (Choosing between an MCU, an MPU or SoM, and an accelerator; trade_off; solid): part of -; requires microcontroller-as-a-system, mpu-vs-mcu, jetson-orin-nx-module, hailo-15h-and-npu-accelerators, power-performance-trade-off. Decision: ______
- **debug-and-bring-up** (Debug and bring-up: JTAG, SWD, boundary scan and the serial console; tool; solid): part of -; requires microcontroller-as-a-system, reset-and-boot-chain. Decision: ______

## Links in both directions

The new files carry 130 frontmatter links (`ec1`-`ec130`). The other direction, from existing concepts to new ones, is proposed as `ec131`-`ec159` without touching the existing files; if approved, the agent adds the corresponding wikilinks to the existing frontmatter (`neighbour` or `same_principle`; never `requires`, which would risk a cycle). Several of those existing concepts are themselves unconfirmed proposals from parallel subjects (memory-technologies, embedded-interfaces, rf-engineering); approving a reverse link into one of them should wait for that concept's own approval. Decision on the 29 reverse links as a block or individually: ______

## Cross-topic links

61 links join `embedded-compute-platforms` to `osi-model`, `internet-transport`, `memory-technologies`, `embedded-interfaces` and `rf-engineering`. The `same_principle` links name their principle: `layering-and-abstraction` (the embedded stack) and `power-performance-trade-off` (sleep modes, Jetson power modes, NPU efficiency).

| id | from | to | type (principle) | justification | decision |
| --- | --- | --- | --- | --- | --- |
| ec13 | choosing-mcu-mpu-accelerator | tcp-vs-udp-choice | neighbour | the same shape of decision one subject away: choose by what the application tolerates | ______ |
| ec18 | debug-and-bring-up | uart | neighbour | the serial console is the UART in its bring-up role | ______ |
| ec19 | debug-and-bring-up | usb-host-device-and-enumeration | neighbour | USB recovery mode makes the module a device | ______ |
| ec20 | debug-and-bring-up | physical-layer | neighbour | boundary scan tests the physical connections, not the protocols | ______ |
| ec23 | dma | memory-hierarchy | requires | DMA sees physical memory directly; caches are why coherency is a problem | ______ |
| ec26 | dma | spi-bus | neighbour | a synchronous serial stream is a classic DMA client | ______ |
| ec27 | dma | uart | neighbour | an asynchronous serial stream is a classic DMA client | ______ |
| ec30 | gpio-and-pin-multiplexing | physical-layer | neighbour | a pad's driver, receiver and pulls are the physical layer's electrical means at the chip boundary | ______ |
| ec31 | gpio-and-pin-multiplexing | i2c-bus | neighbour | the open-drain case of a pad | ______ |
| ec34 | hailo-15h-and-npu-accelerators | memory-hierarchy | requires | the no-DRAM dataflow argument is a hierarchy argument | ______ |
| ec41 | hardware-abstraction-layers | layering-and-abstraction | requires | the embedded stack is the OSI principle applied to one machine; the general principle comes first | ______ |
| ec42 | hardware-abstraction-layers | service-protocol-interface | neighbour | a driver or library API is an interface in the X.200 sense: the local means of reaching a service | ______ |
| ec45 | hardware-abstraction-layers | layering-and-abstraction | same_principle (layering-and-abstraction) | each layer provides a service using the one below and hides how; same rule, one machine instead of a network | ______ |
| ec51 | interrupts-and-nvic | ports-and-demultiplexing | neighbour | both dispatch an arriving event to one of many consumers by a small integer identifier | ______ |
| ec52 | interrupts-and-nvic | bus-arbitration-as-distributed-priority | neighbour | the NVIC arbitrates priority centrally; CAN does it on the wire; a similarities-and-differences pair | ______ |
| ec60 | jetson-orin-nx-module | ethernet-mac-phy-split | neighbour | MAC and PHY are on the module; only MDI pairs reach the carrier | ______ |
| ec61 | jetson-orin-nx-module | ethernet-magnetics-and-isolation | neighbour | the transformer at the GBE_MDI pins is the carrier's part | ______ |
| ec62 | jetson-orin-nx-module | usb-host-device-and-enumeration | neighbour | the module's USB ports; recovery mode makes the module a device | ______ |
| ec69 | mcu-clocks-and-pll | uart | neighbour | the baud-rate tolerance of an asynchronous link is what makes an RC clock too loose | ______ |
| ec70 | microcontroller-as-a-system | memory-hierarchy | requires | flash and SRAM on one die are the MCU's whole hierarchy; the trade-off explains why there is no DRAM | ______ |
| ec73 | microcontroller-as-a-system | serial-psram-for-microcontrollers | neighbour | the way an MCU gets megabytes without a DRAM channel | ______ |
| ec74 | microcontroller-as-a-system | sram-6t-cell | neighbour | on-chip SRAM is the MCU's working memory; the cell is why it is small | ______ |
| ec76 | mpu-vs-mcu | memory-hierarchy | requires | DRAM as the only route to gigabytes is the hierarchy argument | ______ |
| ec80 | mpu-vs-mcu | ddr-signalling-and-training | neighbour | what the DRAM controller drives | ______ |
| ec81 | mpu-vs-mcu | serial-psram-for-microcontrollers | neighbour | the MCU-side compromise for more RAM | ______ |
| ec95 | power-performance-trade-off | bandwidth-efficiency-trade-off | neighbour | the same shape of argument in the RF subject; a sibling trade-off, not the same mechanism | ______ |
| ec110 | reset-and-boot-chain | ddr-signalling-and-training | neighbour | the first loader's SDRAM initialisation is DDR training | ______ |
| ec114 | system-on-module | physical-layer | neighbour | the carrier board's job for every module lane is the physical layer's job: impedance-controlled pairs, coupling, connectors | ______ |
| ec115 | system-on-module | differential-signalling | neighbour | every high-speed module interface is a differential pair | ______ |
| ec116 | system-on-module | termination-as-impedance-matching | neighbour | the carrier's layout rules are termination and impedance rules | ______ |
| ec117 | system-on-module | ethernet-magnetics-and-isolation | neighbour | the transformer is the carrier's half of a module's Ethernet | ______ |
| ec118 | system-on-module | ddr-signalling-and-training | neighbour | DDR routing and training are why DRAM stays on the module | ______ |
| ec131 | layering-and-abstraction | hardware-abstraction-layers | same_principle (layering-and-abstraction) | the embedded stack (hardware, boot, OS, application) is the same principle applied to one machine | ______ |
| ec132 | memory-hierarchy | microcontroller-as-a-system | neighbour | the microcontroller is the degenerate hierarchy: flash and SRAM, usually no cache | ______ |
| ec133 | memory-hierarchy | hailo-15h-and-npu-accelerators | neighbour | an accelerator that keeps weights and activations on die is the hierarchy argument taken to its limit | ______ |
| ec134 | physical-layer | gpio-and-pin-multiplexing | neighbour | a pad is the physical layer's electrical means at the chip boundary | ______ |
| ec135 | physical-layer | system-on-module | neighbour | the carrier board's job for every module lane is the physical layer's job | ______ |
| ec136 | physical-layer | debug-and-bring-up | neighbour | boundary scan tests the physical connections between chips | ______ |
| ec137 | ports-and-demultiplexing | interrupts-and-nvic | neighbour | the vector table is the MCU's demultiplexer: a small integer selects the consumer of an event | ______ |
| ec138 | service-protocol-interface | hardware-abstraction-layers | neighbour | a driver API is an interface in the X.200 sense | ______ |
| ec139 | uart | debug-and-bring-up | neighbour | the serial console is the UART in its bring-up role | ______ |
| ec140 | uart | mcu-clocks-and-pll | neighbour | the UART's baud tolerance is why an RC clock may be too loose | ______ |
| ec141 | uart | dma | neighbour | a UART stream is a classic DMA client | ______ |
| ec142 | spi-bus | dma | neighbour | an SPI stream is a classic DMA client | ______ |
| ec143 | i2c-bus | gpio-and-pin-multiplexing | neighbour | open-drain pads with pull-ups are I2C's requirement at the pin | ______ |
| ec144 | ethernet-mac-phy-split | jetson-orin-nx-module | neighbour | the Orin NX puts MAC and PHY on the module; only MDI pairs reach the carrier | ______ |
| ec145 | ethernet-magnetics-and-isolation | jetson-orin-nx-module | neighbour | the transformer at the GBE_MDI pins is the carrier's part of the module's Ethernet | ______ |
| ec146 | ethernet-magnetics-and-isolation | system-on-module | neighbour | the carrier's half of a module's Ethernet | ______ |
| ec147 | usb-host-device-and-enumeration | jetson-orin-nx-module | neighbour | the module's USB ports; recovery mode makes it a device | ______ |
| ec148 | usb-host-device-and-enumeration | debug-and-bring-up | neighbour | USB recovery mode is a bring-up channel | ______ |
| ec149 | differential-signalling | system-on-module | neighbour | every high-speed module interface is a differential pair the carrier must route | ______ |
| ec150 | termination-as-impedance-matching | system-on-module | neighbour | the carrier's layout rules are termination and impedance rules | ______ |
| ec151 | ddr-signalling-and-training | reset-and-boot-chain | neighbour | the first loader's SDRAM initialisation is DDR training | ______ |
| ec152 | ddr-signalling-and-training | system-on-module | neighbour | DDR routing and training are why DRAM stays on the module | ______ |
| ec153 | ddr-signalling-and-training | mpu-vs-mcu | neighbour | what the MPU's DRAM controller drives | ______ |
| ec154 | serial-psram-for-microcontrollers | microcontroller-as-a-system | neighbour | how an MCU gets megabytes without a DRAM channel | ______ |
| ec155 | serial-psram-for-microcontrollers | mpu-vs-mcu | neighbour | the MCU-side compromise against going to an MPU | ______ |
| ec156 | sram-6t-cell | microcontroller-as-a-system | neighbour | on-chip SRAM is the MCU's working memory | ______ |
| ec157 | bandwidth-efficiency-trade-off | power-performance-trade-off | neighbour | the same shape of trade-off in the RF subject | ______ |
| ec158 | tcp-vs-udp-choice | choosing-mcu-mpu-accelerator | neighbour | the same shape of decision: pick by what the application tolerates | ______ |
| ec159 | bus-arbitration-as-distributed-priority | interrupts-and-nvic | neighbour | distributed priority on the wire versus central priority in the NVIC | ______ |

## Reclassifications and orphans

No existing concept needs to move. No orphan is created: every new concept has a resolving `requires` or `part_of`, and no existing concept loses a link. One dependency to watch: four new concepts `require` the unconfirmed `memory-hierarchy` from memory-technologies; if that proposal is rejected, re-point those edges (the obvious fallback is `sram-6t-cell` for the MCU and a new minimal hierarchy node). Decision: ______

## Criteria notes

### watchdog-timer, adc-basics, hailo-15h-and-npu-accelerators marked thin

Each rests on one reachable primary (MSP430 guide; Hailo product page plus a secondary news article). The ST wiki pages that would have given a second vendor view timed out on every attempt (see the proposal's unsourced list). Approve as thin, or defer until a second source is cached.

Decision: ______

### interrupts-and-nvic neighbour bus-arbitration-as-distributed-priority (ec52)

A similarities-and-differences pair (central priority in the NVIC versus distributed priority on the CAN wire), not a shared mechanism. Reject if the user prefers neighbour links to mean adjacency only.

Decision: ______

## Decisions (2026-10-12)

Applied under the user's blanket approval: every concept and every non-analogy link confirmed; merges and moves kept as the researcher recommended; analogy links kept as text in the concept files.
