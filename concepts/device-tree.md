---
slug: device-tree
name: "The device tree: describing hardware the kernel cannot discover"
subjects: [embedded-linux]
kind: definition
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The embedded Linux boot sequence: ROM code, SPL, U-Boot, kernel, initramfs, init]]", "[[The memory map and memory-mapped registers as the API]]"]
causes: []
neighbour: ["[[GPIO and pin multiplexing]]", "[[USB host and device roles, enumeration and descriptors]]", "[[The system-on-module and its carrier board]]", "[[Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven]]"]
same_principle: []
analogy:
  - target: "[[A dependency-injection wiring file that tells generic code which instances exist and how they connect]]"
    breaks_where: "a DI container is owned by the application that reads it and fails loudly at start-up on a missing or mistyped binding; a device tree is written against bindings owned by another project, the compiler checks only its syntax, and a wrong address, interrupt or compatible string usually shows up as a driver that silently never binds"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: USB and PCI devices can be enumerated, but the UARTs, I2C and SPI controllers, Ethernet MACs and GPIO blocks inside an SoC sit at fixed addresses in the memory map with no protocol to announce themselves, and the sensors on an I2C bus cannot be found by asking; so something must tell the kernel what is there; this used to be C code, where 'Historically this has been implemented on embedded platforms by defining a set of static clock structures, platform_devices, and other data in the board support .c file', one file per board; the device tree replaces it with 'a description of hardware that is readable by an operating system so that the operating system doesn’t need to hard code details of the machine', which is what lets board support become data and makes 'it easier to support a wide range of hardware with a single kernel image'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-devicetree-usage-model.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a file that lists the parts soldered to the board, where they live in memory and what they are wired to, because the chip has no way to tell the kernel itself'"
  - id: c2
    slot: mechanism
    text: "Explains the format: a tree of nodes (devices or IP blocks) with properties, written as source and 'Processed by the Device Tree Compiler, dtc' into a binary blob; the compatible property is a list of strings 'From the most specific to the least specific' and is what is 'used by the operating system to find the appropriate driver for' the device; reg gives the 'base physical address and size of the memory-mapped registers.' for an on-chip block, or for a bus child its bus address ('I2C devices: address of the device on the I2C bus.'); interrupts, clocks, GPIOs and pin mux are references to other nodes; and it is split so that '.dtsi files are included files, while .dts files are final Device Trees': the SoC file declares every block with status disabled and the board file turns on what is wired up ('Enabled on a per-device basis in the board .dts'), because inclusion 'Allows an including file to override values specified by an included file'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-device-tree.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains what happens to it at boot: the bootloader loads the blob next to the kernel and passes its address, and 'In most cases, a DT will be the sole method of communicating data from firmware to the kernel', so the /chosen node also carries the command line and initrd location; the kernel first 'will use data in the DT to identify the specific machine' through the root compatible, later 'unflatten_device_tree() is called to convert the data into a more efficient runtime representation', and it creates platform devices, which 'roughly correspond to device nodes at the root of the tree and children of simple memory mapped bus nodes', plus I2C and SPI devices under their controllers; each driver then binds to the nodes whose compatible string it lists."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-devicetree-usage-model.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains where it bites: 'dtc only does syntax checking,' with 'no semantic validation', so a wrong address, interrupt or compatible string compiles cleanly and fails as a driver that never probes, unless the tree is checked against the YAML bindings ('YAML bindings allow to do semantic validation'); the rule is to 'Describe hardware (how the hardware is), not configuration (how I choose to use the' hardware, and in principle 'There should be no need to change the Device Tree when updating the OS', but 'Like all beautiful design principles, these principles are sometimes violated.', so in practice a tree is kept in step with the kernel it was written for; and the tree says nothing about how a device works inside, since 'The details of how a specific device/IP block is working is handled by code in device drivers'."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-device-tree.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects to the graph: its reg properties are the addresses of [[The memory map and memory-mapped registers as the API]]; it is handed over during [[The embedded Linux boot sequence: ROM code, SPL, U-Boot, kernel, initramfs, init]] by [[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]], which 'can adjust the DTB before passing it to the kernel'; it is consumed by [[The Linux driver model: buses, devices, drivers and probe matched by compatible string]]; its pin-control nodes set [[GPIO and pin multiplexing]]; the SoC-file and board-file split mirrors [[The system-on-module and its carrier board]], and variants of the board file are [[Device tree overlays: carrier-board and add-on variants without rebuilding the base tree]]; it ships as part of [[The board support package: vendor kernel, bootloader and layer, and the cost of a vendor fork]]; [[USB host and device roles, enumeration and descriptors]] is the case that needs no tree; and on a microcontroller the same knowledge lives in the board configuration of [[Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-device-tree.md
    source_confidence: solid
  - id: m1
    text: "'the device tree contains the drivers, or describes how each device works inside'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/bootlin-el-device-tree.md
    source_confidence: solid
  - id: m2
    text: "'the kernel probes the hardware at boot and writes the device tree from what it finds'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/kernel-devicetree-usage-model.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "On a new board revision a temperature sensor moves from I2C bus 1 to I2C bus 3. Nothing else changes, the kernel boots fine, but the sensor's driver never loads. Explain what the kernel knew about the sensor before and after the change, and what you would edit."
  - lens: what_if
    text: "If every peripheral inside the SoC could announce its identity and register address the way a USB device does, which parts of the hardware description would you still have to write by hand, and why?"
  - lens: why_not
    text: "Why not keep each board's hardware description in C files compiled into the kernel, as was done for years, instead of a separate data file?"
---

# The device tree: describing hardware the kernel cannot discover

**In one breath.** The device tree is a data file that tells the kernel what is on the board: which controllers, at which addresses, with which interrupts and pins, and what hangs off each bus. One kernel then runs on many boards.

**Why it exists.** USB and PCI devices announce themselves. The UART, the I2C controller and the Ethernet MAC inside an SoC do not; they sit at fixed addresses and say nothing. A sensor on I2C cannot be found by asking. For years each board had a C file listing all of this, which did not scale on ARM.

**How it works.** You write a tree of nodes in source form. The SoC file declares every block, disabled; the board file includes it and switches on what is actually wired up, with the I2C sensors under their bus. The compiler turns it into a blob of a few tens of kilobytes. The bootloader loads the blob next to the kernel and passes its address, with the command line in the `chosen` node. The kernel walks the tree, creates a device per enabled node, and binds each to the driver whose table lists its `compatible` string. That string, `reg` (the register address) and `status` do most of the work.

**Where it breaks.** The compiler checks only syntax. A wrong address or a typo in `compatible` builds fine and shows up as a driver that never probes. Run the schema checks against the bindings. The tree is meant to describe hardware, not choices, and to survive OS updates; in practice vendor trees track their kernel. It never says how a device works inside; that is the driver's job.

**Nearest thing you already know.** It is a dependency-injection wiring file: generic code, plus data saying which instances exist and how they connect. The analogy stops at failure: a DI container fails loudly at start-up on a bad binding, while a bad device tree usually just leaves a driver silently unbound.

## Notes

ACPI tables do the same job on x86 and some ARM64 servers. The tree format comes from Open Firmware, hence the `of_` prefix in kernel and U-Boot functions. U-Boot, Barebox, TF-A and Zephyr use device trees too; the kernel tree is the de facto home of the sources. The syntax-only check and the design rules (c4) come from Bootlin alone, hence thin.

## Sources

- [Linux kernel, Linux and the Devicetree](sources/embedded-linux/kernel-devicetree-usage-model.md)
- [Bootlin, describing non-discoverable hardware: the Device Tree](sources/embedded-linux/bootlin-el-device-tree.md)
- [Devicetree Specification, introduction](sources/embedded-linux/devicetree-spec-introduction.md)
- [Devicetree Specification, the devicetree](sources/embedded-linux/devicetree-spec-devicetree-basics.md)
