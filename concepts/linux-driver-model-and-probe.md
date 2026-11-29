---
slug: linux-driver-model-and-probe
name: "The Linux driver model: buses, devices, drivers and probe matched by compatible string"
subjects: [embedded-linux]
kind: mechanism
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The device tree: describing hardware the kernel cannot discover]]", "[[Configuring the kernel: Kconfig, defconfig, built-in against loadable modules]]"]
causes: []
neighbour: ["[[Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven]]", "[[USB host and device roles, enumeration and descriptors]]", "[[Device tree overlays: carrier-board and add-on variants without rebuilding the base tree]]"]
same_principle: []
analogy:
  - target: "[[A dependency-injection container that matches providers to consumers by key and calls their constructors]]"
    breaks_where: "a container wires a fixed object graph once at start-up and fails loudly on a missing binding; the driver core matches in both directions at any time (a device appears, a module loads later), its constructor (probe) touches real hardware that may be absent or unpowered, a missing dependency is not an error but a deferral retried later, and a device whose compatible string matches nothing simply stays unbound with no error at all"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem the model solves: Linux runs on many platforms and must reuse drivers across them, so 'we want the same USB device driver to be usable on a x86 PC, or an ARM platform, even though the USB controllers used on these platforms are different', which needs device drivers separated from controller drivers and 'the hardware description separated from the drivers themselves'; and on an SoC most peripherals sit on memory-mapped buses that cannot be enumerated, so the kernel cannot discover them and must be told which exist (the device tree), while USB and PCI devices announce themselves with IDs."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-kernel-device-model.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the kernel keeps a list of devices and a list of drivers, and a matchmaker on each bus pairs them up by name and then tells the driver to start the device'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism on a device-tree system step by step: the model has three parts, a bus type, drivers registered on it, and devices; at boot the kernel walks the tree and registers a platform device for 'Top-level DT nodes with a compatible string' and for children of simple buses; 'Each Linux driver has a table of compatible strings', and when a node's string matches an entry 'the device is bound to that driver' and the core calls the driver's probe(); probe is responsible for 'Initializing the device, mapping I/O memory, registering the interrupt handlers' using the resources the tree described, and then for 'Registering the device to the proper kernel framework' (network, input, IIO), which is what makes it visible to user space; a bus controller's probe in turn registers its child nodes, so an I2C sensor becomes a device only once its I2C controller has probed."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-kernel-device-model.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains that matching runs in both directions and is visible in sysfs: registering a device walks the drivers ('When a new device is added, the bus’s list of drivers is iterated over to find one that supports it.'), and registering a driver, for example when its module is loaded minutes after boot, walks the devices that have none; on a match 'the driver’s probe callback is called', on success the device is registered with its class, and the core creates sysfs links between the device and its driver, so whether a node is bound can be read under /sys/bus/*/devices and /sys/bus/*/drivers."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-driver-model-binding.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains where binding stalls: probe may refuse a device and then 'should have released all resources it allocated', and when a resource from another driver (a clock, regulator, GPIO or PHY) is not there yet, a driver 'may return -EPROBE_DEFER if the driver depends on resources that are not yet available', after which the core puts the device on a deferred list and 'will try to call it again later' as other drivers probe; probe order is therefore not fixed, a driver should defer as early as possible, and a device whose compatible string matches no enabled driver (a typo, a driver left out of the configuration, a module never loaded) stays unbound without any error, so a silent missing device is usually a matching or configuration problem rather than a hardware one."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-driver-model-driver.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: the compatible strings, addresses and interrupts come from [[The device tree: describing hardware the kernel cannot discover]], and variants of it from [[Device tree overlays: carrier-board and add-on variants without rebuilding the base tree]]; which drivers exist at all, built in or as modules, is set by [[Configuring the kernel: Kconfig, defconfig, built-in against loadable modules]]; it is the Linux form of [[Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven]], with the pairing of driver and instance moved into a kernel core; discoverable buses such as [[USB host and device roles, enumeration and descriptors]] match by vendor and product ID instead of a tree; the frameworks a probe registers with are what [[Talking to hardware from user space: the GPIO character device, i2c-dev, spidev and IIO]] reaches; and out-of-tree drivers from [[The board support package: vendor kernel, bootloader and layer, and the cost of a vendor fork]] plug into the same model."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-kernel-device-model.md
    source_confidence: solid
  - id: m1
    text: "'the kernel scans the board at boot and finds the I2C sensors and SoC peripherals by itself'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/kernel-driver-model-platform.md
    source_confidence: solid
  - id: m2
    text: "'each driver probes exactly once at boot, in a fixed order'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/kernel-driver-model-driver.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "You add a temperature sensor on I2C to the device tree, rebuild and boot. The sensor never appears in /sys/class/hwmon, and the kernel log shows no error. Walk through every step between the device-tree node and a working device where this could have stopped."
  - lens: what_if
    text: "If a driver's probe needs a regulator supplied by a PMIC driver that has not probed yet, walk through what the kernel does with the first driver until the board settles."
  - lens: why_not
    text: "Why does the sensor's driver not simply try every address on the I2C bus at boot to find its chip, instead of waiting for a node in the device tree?"
---

# The Linux driver model: buses, devices, drivers and probe matched by compatible string

**In one breath.** Inside the kernel every bus keeps a list of devices and a list of drivers, and pairs them up. When a device's compatible string matches a driver's table, the kernel calls that driver's probe() to bring the hardware up.

**Why it exists.** The same USB or I2C driver has to work on a PC and on an ARM board with a different controller. So drivers are split from the controllers they talk through, and from the description of the board. On an SoC most peripherals cannot announce themselves. Something has to say they exist, and on embedded Linux that is [[The device tree: describing hardware the kernel cannot discover]].

**How it works.** At boot the kernel walks the tree and registers a platform device for each top-level node with a compatible string. Each driver carries a table of strings it supports. On a match, the core calls probe(). Probe maps the registers, requests the interrupt, then registers the device with a framework, such as network, input or IIO. That registration is what user space sees. A bus controller's probe registers its own children, so an I2C sensor appears only after its controller has probed. Matching also runs the other way: load a driver module late and it binds to waiting devices.

```mermaid
flowchart LR
  N[DT node with compatible] -->|of_platform_populate| P[platform device]
  T[driver match table] -->|registered on bus| B{bus core}
  P -->|registered on bus| B
  B -->|strings match| PR[driver probe]
  PR -->|resource missing| DF[deferred list]
  DF -->|retry later| PR
  PR -->|success| FW[framework: net, input, IIO]
  FW -->|exposes| U["/dev and /sys"]
```

**Where it breaks.** If probe needs a clock or regulator from a driver that has not probed yet, it returns a deferral and gets retried later, so probe order is not fixed. A node whose string matches nothing stays unbound and the log says nothing. A missing device is usually a typo, a driver left out of the config, or a module never loaded.

**Nearest thing you already know.** It is a dependency-injection container: providers registered by key, matched to consumers, constructors called with their dependencies. It stops there: matching runs both ways at any time, the constructor touches real hardware, a missing dependency means retry later rather than a start-up error, and an unmatched device fails silently.

## Notes

Platform devices are the DT case; USB and PCI devices are found by enumeration and matched by ID tables, and udev loads the module through the modalias that depmod extracts from each driver's device table. Bootlin's kernel slides suggest `CONFIG_DEBUG_DRIVER` when a device is not probed. No source conflicts.

## Sources

- [Bootlin, Linux kernel training: device model, compatible matching, probe](sources/embedded-linux/bootlin-kernel-device-model.md)
- [Linux kernel documentation: device model overview](sources/embedded-linux/kernel-driver-model-overview.md)
- [Linux kernel documentation: driver binding](sources/embedded-linux/kernel-driver-model-binding.md)
- [Linux kernel documentation: platform devices and drivers](sources/embedded-linux/kernel-driver-model-platform.md)
- [Linux kernel documentation: device drivers, probe and deferred probe](sources/embedded-linux/kernel-driver-model-driver.md)
- [Linux kernel documentation: Linux and the Devicetree](sources/embedded-linux/kernel-devicetree-usage-model.md)
- [Bootlin, Linux kernel training: kernel debugging](sources/embedded-linux/bootlin-kernel-debugging.md)
