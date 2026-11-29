---
slug: u-boot
name: "U-Boot: the second-stage bootloader, its environment, boot scripts and network boot"
subjects: [embedded-linux]
kind: component
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The embedded Linux boot sequence: ROM code, SPL, U-Boot, kernel, initramfs, init]]"]
causes: []
neighbour: ["[[The device tree: describing hardware the kernel cannot discover]]", "[[Configuring the kernel: Kconfig, defconfig, built-in against loadable modules]]", "[[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]"]
same_principle: []
analogy:
  - target: "[[A container entrypoint script driven by environment variables]]"
    breaks_where: "a container sits on an operating system that survives a bad entrypoint and can be redeployed; U-Boot is the only thing running, nothing runs concurrently, you pick physical RAM addresses yourself, and a broken boot command saved to flash stops every later boot until someone gets to the serial console"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the job and why it needs a full program: a bootloader does 'Basic hardware initialization', loads the kernel from flash, storage or the network, possibly decompresses it and runs it, and most also offer a 'Shell with commands to load data from storage or network, inspect memory, perform' hardware tests; the first stage cannot do this because it must fit in SRAM, so the second stage carries the filesystem, storage and network drivers, and it is 'The first piece of code running by the processor that can be modified by us developers.'; U-Boot is 'The de-facto standard and most widely used' bootloader on embedded ARM, RISC-V and others, and very likely the one your SoC or module vendor ships."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-bootloaders-and-boot-sequence.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a small program with its own command prompt that knows how to read the SD card or the network, picks up Linux and its settings, and starts it'"
  - id: c2
    slot: mechanism
    text: "Explains the environment as runtime configuration: U-Boot keeps key/value variables 'which can be made persistent by saving to persistent storage, for example flash memory'; 'As long as you don’t save the environment, you are working with an in-memory copy', and 'In case the Flash area containing the environment is erased by accident, a default environment is provided.' from the binary; at power-up it waits bootdelay ('Delay before automatically running bootcmd.'), and bootcmd is 'The command that is run if the user does not enter the shell during the boot delay.', while bootargs holds the 'Command line arguments passed when booting an operating system or binary image', which is how the kernel command line (root=, console=) is set without rebuilding anything."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/u-boot-environment.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains scripts and network boot: 'Environment variables can contain small scripts', chaining commands with ; and testing results with if, and 'Scripts are executed using run <variable-name>', which is 'Useful to automate booting or upgrade processes'; boot commands take explicit RAM addresses because there is 'No built-in memory allocation mechanism', so a boot loads the kernel at one address and the device tree at another and calls bootz or booti with both; and for development the board can fetch both from a workstation by TFTP ('Use tftp <address> <filename> to load file contents to the specified RAM address', a protocol 'without authentication and over UDP') and mount its root filesystem over NFS, so a rebuilt kernel or program is tested by rebooting rather than reflashing."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-u-boot.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains why per-board boot scripts stop scaling and what replaced them: 'Traditionally U-Boot has relied on scripts to implement this feature.', and while they work 'they can be hard to understand and extend', partly because 'U-Boot has no native support for scanning devices'; standard boot instead walks boot devices and boot methods to find a bootflow, for example 'a file called extlinux/extlinux.conf' on a boot partition, and 'The bootflow is provided by the distro. It is not part of U-Boot.', with fallback because 'Typically the first available bootflow is selected and booted. If that fails, then the next one is tried.'; the remaining limits are that an editable environment lets anyone at the console change bootargs or bootcmd, so production boards lock it or verify what they boot, and a vendor fork of U-Boot lags upstream."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/u-boot-bootstd-overview.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: it is the second stage of [[The embedded Linux boot sequence: ROM code, SPL, U-Boot, kernel, initramfs, init]], built with a 'Configuration system based on kconfig from the Linux kernel' like [[Configuring the kernel: Kconfig, defconfig, built-in against loadable modules]]; it describes its own hardware with, and passes to Linux, [[The device tree: describing hardware the kernel cannot discover]] (the device tree is 'Initially mainly used by Linux, now also used by U-Boot, Barebox, TF-A, etc.'), and can apply [[Device tree overlays: carrier-board and add-on variants without rebuilding the base tree]] before boot; it loads the archive of [[The initramfs and mounting the root filesystem: the first user space]]; its environment holds the slot choice and boot counter of [[A/B system updates on Linux: SWUpdate, RAUC and Mender, the boot counter and rollback]]; it checks signed images in [[Verified boot on Linux: a signed chain from ROM to kernel, and dm-verity for the root filesystem]]; its prompt is reached over the console of [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]; and its microcontroller counterpart is [[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-u-boot.md
    source_confidence: solid
  - id: m1
    text: "'changing a variable with setenv at the prompt changes the boot configuration for every later boot'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/u-boot-environment.md
    source_confidence: solid
  - id: m2
    text: "'U-Boot is a small Linux that runs before the real one, with a Linux shell and the same drivers'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/bootlin-el-u-boot.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "During bring-up you want every power-up of the board to fetch the newest kernel and device tree from your laptop and to use a root filesystem that is a directory on the laptop. Describe what you would set in the bootloader, what has to run on the laptop, and why each piece is needed."
  - lens: what_if
    text: "If the flash area that holds the bootloader's saved settings were erased by accident, what would the board do on its next power-up, and why?"
  - lens: why_not
    text: "Why do distributions want the bootloader to discover a boot configuration file on the boot partition, rather than each board keeping its own hand-written boot script among its saved settings?"
---

# U-Boot: the second-stage bootloader, its environment, boot scripts and network boot

**In one breath.** U-Boot is the bootloader almost every embedded Linux board runs after the tiny first stage. It has a prompt on the serial port, reads SD cards, flash and the network, and starts Linux with a kernel, a device tree and a command line.

**Why it exists.** The first stage has to fit in SRAM, so it has no room for filesystems or networking. Something bigger has to find the kernel, maybe on a FAT partition or a TFTP server, and pass it the right settings. It is also the first code on the board you can change, so it becomes your bring-up and recovery tool.

**How it works.** Its behaviour lives in environment variables. `bootcmd` runs when nobody presses a key during `bootdelay`. `bootargs` becomes the kernel command line. Variables can hold small scripts you `run`. `setenv` only changes the copy in RAM; `saveenv` writes it to flash, and an erased area falls back to the built-in default. Boot commands take raw RAM addresses: load the kernel here, the device tree there, then `bootz` or `booti` with both. For development, fetch both over TFTP and mount root over NFS, so testing a new kernel is a reboot.

**Where it breaks.** Hand-written board scripts get long and fragile, which is why standard boot now scans devices for a distro's `extlinux.conf` and falls back to the next option. U-Boot is not an operating system: no multitasking, no memory allocator, and you must not load over its own code at the top of RAM. TFTP has no authentication. An editable environment lets anyone at the console change the command line, so production boards lock it or verify images. Vendor forks lag upstream.

**Nearest thing you already know.** It is a container entrypoint script driven by environment variables. The analogy stops at the floor: a container sits on an OS that survives a bad script, while U-Boot is the only thing running, and a broken `bootcmd` saved to flash stops every later boot until someone reaches the serial console.

## Notes

Distro boot scripts (distro_bootcmd) are the older form of standard boot; both read extlinux.conf. Environment storage varies by board: a fixed raw offset on MMC or NAND, a file on FAT or ext4, a UBI volume, or none. Falcon mode lets the SPL start Linux directly and skips U-Boot proper.

## Sources

- [Bootlin, bootloaders and firmware](sources/embedded-linux/bootlin-el-bootloaders-and-boot-sequence.md)
- [Bootlin, the U-Boot bootloader](sources/embedded-linux/bootlin-el-u-boot.md)
- [U-Boot, environment variables](sources/embedded-linux/u-boot-environment.md)
- [U-Boot, standard boot overview](sources/embedded-linux/u-boot-bootstd-overview.md)
- [U-Boot, source command](sources/embedded-linux/u-boot-cmd-source.md)
- [U-Boot, PXE boot and extlinux.conf](sources/embedded-linux/u-boot-pxe-and-extlinux.md)
