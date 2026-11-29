---
subject: embedded-linux
date: '2026-10-18'
trigger: add-subject
decisions:
- kind: concept
  what: ab-system-updates-on-linux
  decision: deferred
  note: 'A/B system updates on Linux: SWUpdate, RAUC and Mender, the boot counter
    and rollback (mechanism, solid)'
- kind: concept
  what: bitbake-recipes-and-tasks
  decision: deferred
  note: 'BitBake recipes and tasks: the dependency graph from fetch to package (mechanism,
    solid)'
- kind: concept
  what: board-support-package
  decision: deferred
  note: 'The board support package: vendor kernel, bootloader and layer, and the cost
    of a vendor fork (definition, solid)'
- kind: concept
  what: build-the-distribution-from-source
  decision: deferred
  note: 'Build the distribution, do not install one: why embedded Linux images are
    built from source (principle, solid)'
- kind: concept
  what: buildroot
  decision: deferred
  note: 'Buildroot: a Makefile-driven image builder that rebuilds everything (tool,
    solid)'
- kind: concept
  what: cross-compilation-toolchain-and-sysroot
  decision: deferred
  note: 'Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination
    (mechanism, solid)'
- kind: concept
  what: debugging-embedded-linux
  decision: deferred
  note: 'Debugging on target: serial console, kernel log, gdbserver, ftrace and perf
    (tool, solid)'
- kind: concept
  what: device-tree
  decision: deferred
  note: 'The device tree: describing hardware the kernel cannot discover (definition,
    solid)'
- kind: concept
  what: device-tree-overlays
  decision: deferred
  note: 'Device tree overlays: carrier-board and add-on variants without rebuilding
    the base tree (mechanism, solid)'
- kind: concept
  what: embedded-linux-boot-sequence
  decision: deferred
  note: 'The embedded Linux boot sequence: ROM code, SPL, U-Boot, kernel, initramfs,
    init (mechanism, solid)'
- kind: concept
  what: hardware-from-user-space
  decision: deferred
  note: 'Talking to hardware from user space: the GPIO character device, i2c-dev,
    spidev and IIO (interface, solid)'
- kind: concept
  what: initramfs-and-mounting-root
  decision: deferred
  note: 'The initramfs and mounting the root filesystem: the first user space (mechanism,
    solid)'
- kind: concept
  what: kernel-configuration-and-modules
  decision: deferred
  note: 'Configuring the kernel: Kconfig, defconfig, built-in against loadable modules
    (mechanism, solid)'
- kind: concept
  what: licence-compliance-in-image-builds
  decision: deferred
  note: 'Licence compliance in an image build: GPL obligations, manifests and what
    you ship (trade_off, solid)'
- kind: concept
  what: linux-driver-model-and-probe
  decision: deferred
  note: 'The Linux driver model: buses, devices, drivers and probe matched by compatible
    string (mechanism, solid)'
- kind: concept
  what: linux-vs-rtos-on-a-device
  decision: deferred
  note: 'Embedded Linux against an RTOS: when you need an MMU, a filesystem and a
    network stack (trade_off, solid)'
- kind: concept
  what: machine-distro-and-image
  decision: deferred
  note: 'MACHINE, DISTRO and image recipes: the three axes of a Yocto build (mechanism,
    solid)'
- kind: concept
  what: pid-1-systemd-or-busybox-init
  decision: deferred
  note: 'PID 1: systemd units, dependencies and restarts, or BusyBox init on a small
    system (component, solid)'
- kind: concept
  what: preempt-rt-and-latency
  decision: deferred
  note: 'PREEMPT_RT: bounded latency on Linux, measured with cyclictest, and when
    the hard loop stays on an MCU (trade_off, solid)'
- kind: concept
  what: read-only-root-and-writable-state
  decision: deferred
  note: 'The root filesystem on flash: read-only root, overlayfs for state, and a
    filesystem per medium (design_pattern, solid)'
- kind: concept
  what: shared-state-cache-and-reproducible-builds
  decision: deferred
  note: 'The shared state cache: task signatures, rebuild avoidance and reproducible
    builds (mechanism, solid)'
- kind: concept
  what: u-boot
  decision: deferred
  note: 'U-Boot: the second-stage bootloader, its environment, boot scripts and network
    boot (component, solid)'
- kind: concept
  what: user-space-kernel-space-and-system-calls
  decision: deferred
  note: 'User space and kernel space: the MMU boundary and system calls (definition,
    solid)'
- kind: concept
  what: verified-boot-and-dm-verity
  decision: deferred
  note: 'Verified boot on Linux: a signed chain from ROM to kernel, and dm-verity
    for the root filesystem (mechanism, solid)'
- kind: concept
  what: yocto-layers-and-bbappend
  decision: deferred
  note: 'Yocto layers and bbappend files: changing a recipe without forking it (mechanism,
    solid)'
- kind: concept
  what: yocto-poky-and-openembedded
  decision: deferred
  note: 'The Yocto Project, OpenEmbedded and Poky: what each name refers to (definition,
    solid)'
- kind: concept
  what: yocto-sdk-and-devtool
  decision: deferred
  note: 'The Yocto SDK and devtool: building applications against the image without
    the whole build (tool, solid)'
- kind: link
  what: linux-vs-rtos-on-a-device requires mpu-vs-mcu
  decision: deferred
  note: Linux needs the MMU and external DRAM that separate an MPU or SoC from a microcontroller;
    the trade-off cannot be stated without that hardware line
- kind: link
  what: linux-vs-rtos-on-a-device requires superloop-versus-rtos
  decision: deferred
  note: 'the step below: when an RTOS pays for itself over a superloop is the baseline
    this decision extends upward to a full operating system'
- kind: link
  what: linux-vs-rtos-on-a-device neighbour choosing-mcu-mpu-accelerator
  decision: deferred
  note: the hardware side of the same decision; this concept is the software side
    (which operating system, and what it costs to run it)
- kind: link
  what: firmware-without-an-os neighbour linux-vs-rtos-on-a-device
  decision: deferred
  note: 'reverse link: the far end of the same spectrum, no OS at all, against an
    RTOS or a full Linux'
- kind: link
  what: mpu-as-process-isolation neighbour linux-vs-rtos-on-a-device
  decision: deferred
  note: 'reverse link: the MPU is the partial isolation a microcontroller gets; its
    limits are one reason a product moves to Linux and an MMU'
- kind: link
  what: embedded-linux-boot-sequence requires reset-and-boot-chain
  decision: deferred
  note: the generic staged boot from reset; this concept is its Linux-class instance
    with ROM code, SPL, U-Boot, kernel, initramfs and init
- kind: link
  what: embedded-linux-boot-sequence neighbour ddr-signalling-and-training
  decision: deferred
  note: the first stage (SPL or TF-A BL2) exists to initialise and train the DRAM
    before anything as large as U-Boot or a kernel can be loaded
- kind: link
  what: embedded-linux-boot-sequence neighbour debug-and-bring-up
  decision: deferred
  note: the serial console is how you see which stage of the sequence stopped; each
    stage fails with its own signature there
- kind: link
  what: embedded-linux-boot-sequence same_principle hardware-abstraction-layers
  decision: deferred
  note: 'each stage brings up exactly the layer the next one needs: hardware, boot,
    OS and application built in time order'
- kind: link
  what: reset-and-boot-chain neighbour embedded-linux-boot-sequence
  decision: deferred
  note: 'reverse link: the MPU chain described there (ROM, first loader, DRAM, second
    loader) continues into U-Boot, the kernel, an initramfs and init on a Linux board'
- kind: link
  what: startup-from-reset-vector-to-main neighbour embedded-linux-boot-sequence
  decision: deferred
  note: 'reverse link: on a microcontroller startup is the whole boot; on a Linux
    SoC the same jobs are spread over ROM code, SPL, U-Boot and the kernel'
- kind: link
  what: u-boot neighbour debug-and-bring-up
  decision: deferred
  note: the U-Boot prompt on the serial console is the first interactive bring-up
    and recovery tool on a Linux board
- kind: link
  what: bootloader-image-slots-and-update neighbour u-boot
  decision: deferred
  note: 'reverse link: the microcontroller bootloader and its Linux-class counterpart
    both choose and start an image, but U-Boot loads an operating system with a device
    tree and a command line'
- kind: link
  what: device-tree requires memory-map-and-memory-mapped-registers
  decision: deferred
  note: reg properties are register base addresses in the memory map; the tree is
    a description of that map and what is wired to it
- kind: link
  what: device-tree neighbour gpio-and-pin-multiplexing
  decision: deferred
  note: on a Linux board the pin multiplexing is set from pin-control nodes in the
    device tree
- kind: link
  what: device-tree neighbour usb-host-device-and-enumeration
  decision: deferred
  note: USB enumeration is the discoverable case that needs no device tree entry per
    device, the contrast that defines what the tree is for
- kind: link
  what: device-tree neighbour system-on-module
  decision: deferred
  note: the SoC include file and board file split of a device tree mirrors the module
    and carrier board split
- kind: link
  what: device-tree neighbour drivers-and-the-hal
  decision: deferred
  note: on a microcontroller the same knowledge (which peripheral, at which address,
    on which pins) lives in the HAL board configuration code
- kind: link
  what: device-tree-overlays neighbour system-on-module
  decision: deferred
  note: overlays are how one module's base tree serves many carrier boards and add-ons
- kind: link
  what: device-tree-overlays neighbour gpio-and-pin-multiplexing
  decision: deferred
  note: most connector and add-on overlays exist to set the pin mux of a header and
    enable the controller behind it
- kind: link
  what: pid-1-systemd-or-busybox-init neighbour watchdog-timer
  decision: deferred
  note: systemd as PID 1 opens and pings the hardware watchdog (RuntimeWatchdogSec=),
    so a hung init resets the board
- kind: link
  what: pid-1-systemd-or-busybox-init neighbour launch-files-namespaces-and-remapping
  decision: deferred
  note: ROS 2 launch starts and supervises a system of processes, the same job one
    level above the init system
- kind: link
  what: pid-1-systemd-or-busybox-init same_principle timeout-as-the-failure-detector
  decision: deferred
  note: WatchdogSec= declares a service dead when its keep-alive ping is late; liveness
    is proved only by evidence arriving on time
- kind: link
  what: watchdog-as-software-contract neighbour pid-1-systemd-or-busybox-init
  decision: deferred
  note: 'reverse link: systemd WatchdogSec= applies the same contract to each service
    on Linux, so only a healthy loop should send the keep-alive'
- kind: link
  what: lifecycle-nodes-and-bringup-order neighbour pid-1-systemd-or-busybox-init
  decision: deferred
  note: 'reverse link: bringup order inside a ROS 2 system and start order of services
    under systemd are the same problem, solved by reporting readiness rather than
    assuming it'
- kind: link
  what: linux-driver-model-and-probe neighbour drivers-and-the-hal
  decision: deferred
  note: the same driver-over-registers idea; Linux moves the pairing of driver and
    device instance into a kernel core that calls probe
- kind: link
  what: linux-driver-model-and-probe neighbour usb-host-device-and-enumeration
  decision: deferred
  note: discoverable buses enumerate their devices and match drivers by vendor and
    product ID instead of a device tree
- kind: link
  what: user-space-kernel-space-and-system-calls requires mpu-vs-mcu
  decision: deferred
  note: the boundary needs the MMU that application processors have and microcontrollers
    lack
- kind: link
  what: user-space-kernel-space-and-system-calls same_principle mpu-as-process-isolation
  decision: deferred
  note: both contain faulty code with hardware-enforced privilege levels and memory
    permissions; the MPU with a few fixed regions in one address space, the MMU with
    per-process page tables (no principle conce
- kind: link
  what: user-space-kernel-space-and-system-calls neighbour firmware-without-an-os
  decision: deferred
  note: 'the contrast case: one program, one address space and no privileged referee
    between code and hardware'
- kind: link
  what: user-space-kernel-space-and-system-calls neighbour undefined-behaviour-with-nothing-underneath
  decision: deferred
  note: in Linux user space a wild pointer faults and kills one process; with nothing
    underneath the same bug corrupts silently
- kind: link
  what: user-space-kernel-space-and-system-calls neighbour hardware-abstraction-layers
  decision: deferred
  note: the OS and application layers of that map are separated here by a hardware-enforced
    boundary crossed only by system calls
- kind: link
  what: hardware-from-user-space neighbour gpio-and-pin-multiplexing
  decision: deferred
  note: the GPIO character device drives these lines from a program; pin muxing must
    already route the pin to the GPIO function
- kind: link
  what: hardware-from-user-space neighbour i2c-bus
  decision: deferred
  note: i2c-dev hands the I2C bus to a program, which then owns the chip's addressing
    and register protocol
- kind: link
  what: hardware-from-user-space neighbour spi-bus
  decision: deferred
  note: spidev hands SPI transfers to a program; SPI has no acknowledge, so a missing
    chip reads as garbage rather than an error
- kind: link
  what: hardware-from-user-space neighbour adc-basics
  decision: deferred
  note: IIO is how ADCs and other converters appear to Linux applications, as channel
    readings in sysfs or a buffered character device
- kind: link
  what: preempt-rt-and-latency requires real-time-against-best-effort-and-the-latency-budget
  decision: deferred
  note: it applies the bounded-not-fast definition of real-time, and the latency budget,
    to the Linux kernel
- kind: link
  what: preempt-rt-and-latency requires determinism-wcet-and-bounded-resources
  decision: deferred
  note: explains why the maximum latency is the number that matters and why a measured
    maximum is not a worst-case bound
- kind: link
  what: preempt-rt-and-latency neighbour mutex-priority-inversion-and-inheritance
  decision: deferred
  note: PREEMPT_RT implements spinlock_t on rtmutex, building priority inheritance
    into the kernel's own locks
- kind: link
  what: preempt-rt-and-latency neighbour rtos-tasks-and-priority-scheduling
  decision: deferred
  note: SCHED_FIFO priorities on a PREEMPT_RT kernel play the role of fixed RTOS task
    priorities, with a far larger kernel underneath
- kind: link
  what: board-support-package neighbour system-on-module
  decision: deferred
  note: the module vendor ships the BSP; the carrier board's differences are device-tree
    changes on top of it
- kind: link
  what: board-support-package neighbour jetson-orin-nx-module
  decision: deferred
  note: 'Jetson Linux is this module''s BSP: kernel, UEFI bootloader, drivers, flashing
    tools and a sample root filesystem'
- kind: link
  what: debugging-embedded-linux requires debug-and-bring-up
  decision: deferred
  note: the serial console wiring and the JTAG path below Linux are the fallback when
    the kernel cannot report
- kind: link
  what: debugging-embedded-linux neighbour debugging-real-time-code
  decision: deferred
  note: the same problem of observation changing timing, on a microcontroller with
    a probe instead of gdbserver
- kind: link
  what: debugging-embedded-linux neighbour faults-asserts-and-post-mortem
  decision: deferred
  note: core dumps and oops logs are the Linux post-mortem, where an MCU has fault
    records and reset causes
- kind: link
  what: debugging-embedded-linux neighbour uart
  decision: deferred
  note: the serial console is a UART at a fixed baud rate, and logging over it costs
    real time
- kind: link
  what: drivers-and-the-hal neighbour linux-driver-model-and-probe
  decision: deferred
  note: on Linux the driver splits into a bus-matched device driver whose probe the
    kernel calls with the device's resources
- kind: link
  what: usb-host-device-and-enumeration neighbour linux-driver-model-and-probe
  decision: deferred
  note: on Linux enumeration feeds the driver core, which matches USB drivers by ID
    table and calls their probe
- kind: link
  what: mpu-vs-mcu neighbour user-space-kernel-space-and-system-calls
  decision: deferred
  note: the MMU that separates an MPU from an MCU is what makes Linux's user/kernel
    split possible
- kind: link
  what: mpu-as-process-isolation same_principle user-space-kernel-space-and-system-calls
  decision: deferred
  note: hardware-enforced privilege and memory permissions containing faulty code;
    regions in one address space here, per-process page tables there
- kind: link
  what: firmware-without-an-os neighbour user-space-kernel-space-and-system-calls
  decision: deferred
  note: what changes when an operating system with an MMU sits underneath the program
- kind: link
  what: gpio-and-pin-multiplexing neighbour hardware-from-user-space
  decision: deferred
  note: how GPIO lines are requested and driven from a Linux program through the character
    device
- kind: link
  what: i2c-bus neighbour hardware-from-user-space
  decision: deferred
  note: how a Linux program reaches an I2C chip without a kernel driver, through i2c-dev
- kind: link
  what: spi-bus neighbour hardware-from-user-space
  decision: deferred
  note: how a Linux program drives SPI transfers without a kernel driver, through
    spidev
- kind: link
  what: adc-basics neighbour hardware-from-user-space
  decision: deferred
  note: on Linux an ADC with a driver appears as IIO channels that applications read
- kind: link
  what: sensors-drivers-and-sensor-msgs neighbour hardware-from-user-space
  decision: deferred
  note: ROS 2 driver nodes on Linux read their sensors through IIO, i2c-dev, spidev
    or GPIO character devices
- kind: link
  what: real-time-against-best-effort-and-the-latency-budget neighbour preempt-rt-and-latency
  decision: deferred
  note: PREEMPT_RT is how a Linux node bounds the kernel's share of that latency budget
- kind: link
  what: determinism-wcet-and-bounded-resources neighbour preempt-rt-and-latency
  decision: deferred
  note: Linux's attempt at bounded latency, measured with cyclictest rather than proven
- kind: link
  what: mutex-priority-inversion-and-inheritance neighbour preempt-rt-and-latency
  decision: deferred
  note: PREEMPT_RT's rtmutex applies priority inheritance to the Linux kernel's own
    locks
- kind: link
  what: system-on-module neighbour board-support-package
  decision: deferred
  note: a module comes with its vendor's BSP; the carrier board adds device-tree changes
    on top
- kind: link
  what: jetson-orin-nx-module neighbour board-support-package
  decision: deferred
  note: Jetson Linux is this module's board support package
- kind: link
  what: debug-and-bring-up neighbour debugging-embedded-linux
  decision: deferred
  note: once Linux runs, debugging moves from the probe to the serial console, the
    kernel log and gdbserver
- kind: link
  what: debugging-real-time-code neighbour debugging-embedded-linux
  decision: deferred
  note: 'the Linux counterpart: gdbserver, core dumps, ftrace and perf in place of
    a debug probe and trace port'
- kind: link
  what: faults-asserts-and-post-mortem neighbour debugging-embedded-linux
  decision: deferred
  note: on Linux the post-mortem is a core dump or an oops in the kernel log
- kind: link
  what: cross-compilation-toolchain-and-sysroot requires cross-toolchain-and-linker-script
  decision: deferred
  note: the Linux cross toolchain is the same host-builds-for-target idea as the firmware
    toolchain, extended with a C library, kernel headers and a sysroot in place of
    a memory map
- kind: link
  what: build-the-distribution-from-source neighbour packages-colcon-testing-and-distributions
  decision: deferred
  note: a ROS 2 distribution pinned to one Ubuntu release is the binary-distribution
    choice that this principle weighs against building the image
- kind: link
  what: jetson-orin-nx-module neighbour build-the-distribution-from-source
  decision: deferred
  note: JetPack ships an Ubuntu-based binary distribution for the module, the common
    counter-example to building the device image from source
- kind: link
  what: yocto-layers-and-bbappend neighbour packages-colcon-testing-and-distributions
  decision: deferred
  note: a colcon overlay workspace whose packages override the underlay's is the same
    stacking-with-precedence idea as layer priority
- kind: link
  what: machine-distro-and-image same_principle hardware-abstraction-layers
  decision: deferred
  note: board description, operating-system policy and application content are kept
    as separately changeable layers, the hardware/OS/application split applied to
    build configuration
- kind: link
  what: read-only-root-and-writable-state requires flash-settings-wear-and-power-loss
  decision: deferred
  note: the writable data partition has the same erase, wear and power-loss problems
    as settings in microcontroller flash
- kind: link
  what: ab-system-updates-on-linux requires bootloader-image-slots-and-update
  decision: deferred
  note: the same slots, signature check, test boot and revert as the microcontroller
    bootloader, scaled up to whole Linux systems
- kind: link
  what: ab-system-updates-on-linux same_principle commit-only-after-proof
  decision: deferred
  note: the new slot is tried with a bounded number of attempts and only marked good
    after the system has come up; until then the old slot stays the fallback
- kind: link
  what: ab-system-updates-on-linux neighbour fleet-updates-rollback-and-schema-evolution
  decision: deferred
  note: 'the fleet view of the same A/B mechanism: staged rollout across devices and
    data that must stay compatible between versions'
- kind: link
  what: ab-system-updates-on-linux neighbour watchdog-as-software-contract
  decision: deferred
  note: the boot counter only advances on a reboot, so a new release that hangs is
    caught only by a watchdog that forces one
- kind: link
  what: verified-boot-and-dm-verity requires device-security-basics
  decision: deferred
  note: the threat model (attacker owns the device) and the fused root key come from
    device security basics
- kind: link
  what: verified-boot-and-dm-verity neighbour bootloader-image-slots-and-update
  decision: deferred
  note: the microcontroller bootloader's signature check against a built-in key is
    the same idea at the scale of one image
- kind: link
  what: reset-and-boot-chain neighbour verified-boot-and-dm-verity
  decision: deferred
  note: the boot chain's rule that each stage verifies the next is what verified boot
    makes explicit on Linux, extended past the kernel to the root filesystem
- kind: link
  what: flash-settings-wear-and-power-loss neighbour ab-system-updates-on-linux
  decision: deferred
  note: the slot order and boot counter are small settings in flash that must survive
    a power cut mid-write, which is why U-Boot keeps a redundant environment
- kind: link
  what: error-check-matched-to-the-error-model neighbour verified-boot-and-dm-verity
  decision: deferred
  note: 'dm-verity pairs a cryptographic hash tree against deliberate tampering with
    Reed-Solomon error correction against flash bit errors: two checks for two error
    models'
- kind: link
  what: packages-colcon-testing-and-distributions neighbour yocto-sdk-and-devtool
  decision: deferred
  note: building your packages against a prebuilt, sourced underlay is the same move
    as building an application against the image's SDK sysroot
- kind: link
  what: testing-firmware-off-and-on-target neighbour yocto-sdk-and-devtool
  decision: deferred
  note: the SDK's QEMU and devtool deploy-target are the embedded Linux forms of testing
    in a simulator and on a real board
added:
- ab-system-updates-on-linux
- bitbake-recipes-and-tasks
- board-support-package
- build-the-distribution-from-source
- buildroot
- cross-compilation-toolchain-and-sysroot
- debugging-embedded-linux
- device-tree
- device-tree-overlays
- embedded-linux-boot-sequence
- hardware-from-user-space
- initramfs-and-mounting-root
- kernel-configuration-and-modules
- licence-compliance-in-image-builds
- linux-driver-model-and-probe
- linux-vs-rtos-on-a-device
- machine-distro-and-image
- pid-1-systemd-or-busybox-init
- preempt-rt-and-latency
- read-only-root-and-writable-state
- shared-state-cache-and-reproducible-builds
- u-boot
- user-space-kernel-space-and-system-calls
- verified-boot-and-dm-verity
- yocto-layers-and-bbappend
- yocto-poky-and-openembedded
- yocto-sdk-and-devtool
---

# Graph review: embedded-linux added

27 new concepts; 81 links join them to the existing subjects (boot chain, bootloader slots, cross toolchain, watchdog, fleet updates, device security, real-time). Every decision is deferred until you approve on the Proposals page.

Follow-ups worth a graph review later: reverse links from older concepts are in the links file; their frontmatter is unchanged (a revision per concept would be needed to show them in the concept's own file).
