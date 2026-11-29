---
slug: embedded-linux-boot-sequence
name: "The embedded Linux boot sequence: ROM code, SPL, U-Boot, kernel, initramfs, init"
subjects: [embedded-linux]
kind: mechanism
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Reset and the boot chain]]"]
causes: []
neighbour: ["[[DDR signalling: strobe, double data rate and training]]", "[[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]"]
same_principle: ["[[Abstraction layers: hardware, boot, OS, application]]"]
analogy:
  - target: "[[A web page that loads a tiny shell, then a loader, then the app bundle with its config]]"
    breaks_where: "on a board each stage must first create the memory the next stage will live in (the DRAM does not work until a stage trains it), the first stage is burned into the chip and cannot be fixed, a failed stage shows no error page at all, and the handoff passes a hardware description and a command line by memory address rather than over the network"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why the boot is a relay rather than one loader: the only code present at reset is the ROM code, which is written by the SoC vendor and 'Cannot be changed or updated', and which is 'Responsible for finding a suitable bootloader, loading it and running it' from a well-defined place on flash, SD, eMMC or USB; it 'Generally runs with the external RAM not initialized, so it can only load the bootloader into' internal SRAM, so there is a 'Limited size of the bootloader, due to the size of the SRAM', which 'Forces the boot process to be split in two steps': a small first stage that fits in SRAM and brings up DRAM, and a large second stage that runs from DRAM and can understand filesystems and networks."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-bootloaders-and-boot-sequence.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the chip starts with a tiny fixed program that can only load another tiny program, which wakes up the main memory so a bigger loader can bring in Linux'"
  - id: c2
    slot: mechanism
    text: "Explains the bootloader half in the order it runs, in U-Boot terms: an optional TPL does 'Very early init, as tiny as possible.'; the SPL, the 'Secondary program loader.', 'Sets up SDRAM and loads U-Boot proper.' (on many ARMv8 parts it first starts the secure-world firmware, 'Launching BL31 of ARM Trusted Firmware which invokes main U-Boot as BL33'); and 'U-Boot proper, containing the command line and boot logic.' then finds the kernel, the device tree blob and an optional initramfs on storage or the network and loads them into DRAM; each stage exists because the one before could not hold or reach what it needs."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/u-boot-spl.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the handoff to Linux and what the kernel does with it: besides the kernel image 'U-Boot should also pass a DTB to the kernel', starting it with 'Start the kernel with boot[z|i] X - Y', and before jumping it stores the kernel command line 'of bootargs in the chosen section of the Device Tree'; the kernel 'Initializes hardware devices and kernel subsystems', then either 'Mounts the root filesystem indicated by root=' and 'Starts the init application, /sbin/init by default', or, with an initramfs, 'Extracts the initramfs archive to the file cache' and runs /init, which 'Loads drivers needed to access the final root filesystem' and 'Mounts the root filesystem and switches to it (switch_root)' before the real init takes over as the first process."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-kernel-boot-and-root-filesystem.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Uses the sequence to localise a failure from what the serial console shows: no output at all points at the ROM, the boot medium or the first stage (DRAM bring-up is the usual suspect on a new board); a bootloader prompt that hangs after starting the kernel points at the image, the device tree or the console= setting; 'Kernel panic - not syncing: VFS: Unable to mount root fs on unknown block(0,0)' means the root device named by root= was not found, often a missing storage driver or a card detected too late without rootwait (as in 'Example: console=ttyS0 root=/dev/mmcblk0p2 rootwait'); and a root that mounts but has no usable init ends the same way, since 'If none of this works, the kernel panics and the boot process is stopped.'"
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-kernel-boot-and-root-filesystem.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: it is the Linux-class instance of [[Reset and the boot chain]] and [[Abstraction layers: hardware, boot, OS, application]] built in time order; the first stage exists to run [[DDR signalling: strobe, double data rate and training]]; the second stage is [[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]]; the hardware description it hands over is [[The device tree: describing hardware the kernel cannot discover]]; the last two steps are [[The initramfs and mounting the root filesystem: the first user space]] and [[PID 1: systemd units, dependencies and restarts, or BusyBox init on a small system]]; signing each stage is [[Verified boot on Linux: a signed chain from ROM to kernel, and dm-verity for the root filesystem]]; and the console of [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]] is how you see which stage died, while the ROM recovery mode is 'allowing to flash a board with no bootloader or a broken one'."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-bootloaders-and-boot-sequence.md
    source_confidence: solid
  - id: m1
    text: "'U-Boot keeps running underneath Linux and provides services to it after boot'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/bootlin-el-bootloaders-and-boot-sequence.md
    source_confidence: solid
  - id: m2
    text: "'the bootloader only has to copy the kernel into memory; the kernel finds its hardware and its root filesystem on its own'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/bootlin-el-kernel-boot-and-root-filesystem.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A new carrier board for a vendor's module prints the first-stage loader's banner on the serial console and then nothing more; the same SD card boots on the vendor's own carrier. Say which stages have run, which have not, and what the stage that stalled was trying to do."
  - lens: what_if
    text: "If the kernel had every storage and filesystem driver it needs built in, and you dropped the early RAM-based filesystem, which step of the sequence would go away, and what would the kernel then have to be told, and by whom?"
  - lens: why_not
    text: "Why does a board need a second bootloader at all, when the code in the SoC's ROM can already read the SD card and the kernel can already drive it?"
---

# The embedded Linux boot sequence: ROM code, SPL, U-Boot, kernel, initramfs, init

**In one breath.** A Linux board boots as a relay: ROM code, a tiny first loader, U-Boot, the kernel, maybe an initramfs, then init. Each runner exists because the one before could not carry what comes next.

**Why it exists.** At reset only the vendor's ROM code is there, and you cannot change it. It knows how to fetch one small loader from a fixed spot on SD, eMMC or flash. The DRAM is not working yet, so that loader must fit in the small on-chip SRAM. Nothing as big as a kernel can be loaded until something brings up the main memory.

**How it works.** The ROM loads the SPL into SRAM. The SPL trains the DRAM and loads U-Boot into it, on many ARM parts via the secure firmware. U-Boot has drivers for filesystems and networks. It loads the kernel and the device tree, writes the command line into the tree, and jumps. The kernel brings up its drivers and either mounts the root named by `root=` or unpacks an initramfs whose `/init` mounts the real root and switches to it. Then init starts everything else.

```mermaid
flowchart LR
  ROM["ROM code"] -->|loads into SRAM| SPL["SPL"]
  SPL -->|brings up DRAM, loads| UB["U-Boot"]
  UB -->|kernel + DTB + bootargs| K["Linux kernel"]
  K -->|unpacks, runs /init| IR["initramfs"]
  IR -->|mounts real root, switch_root| INIT["init as PID 1"]
  K -.->|no initramfs: mounts root=| INIT
```

**Where it breaks.** Each failure has its own look on the console of [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]. Silence means the ROM, the boot medium or DRAM bring-up. A hang right after U-Boot hands over usually means the wrong device tree or console. "Unable to mount root fs" means the root device was not found, often a missing driver or an SD card that appears late without `rootwait`. No usable init also ends in a panic.

**Nearest thing you already know.** It is a web page that loads a tiny shell, then a loader, then the app bundle with its config. The analogy stops at memory: on a board each stage must first create the RAM the next one lives in, the first stage is burned into the chip, and a failure shows no error page at all.

## Notes

Vendor variants differ in the middle: STM32MP1 uses TF-A as the first stage, i.MX6 can let the ROM configure DDR from a header, TI AM62 runs the first stage on an R5 core with separate security firmware. Secure-world firmware (TF-A, OP-TEE) stays resident after Linux starts; U-Boot does not.

## Sources

- [Bootlin, bootloaders and firmware](sources/embedded-linux/bootlin-el-bootloaders-and-boot-sequence.md)
- [U-Boot, generic xPL framework and boot phases](sources/embedded-linux/u-boot-spl.md)
- [Bootlin, booting the kernel and the root filesystem](sources/embedded-linux/bootlin-el-kernel-boot-and-root-filesystem.md)
- [Linux kernel, booting ARM Linux](sources/embedded-linux/kernel-arm-booting.md)
- [Linux kernel, booting AArch64 Linux](sources/embedded-linux/kernel-arm64-booting.md)
- [U-Boot, TI AM62 boot flow](sources/embedded-linux/u-boot-board-ti-am62x.md)
- [U-Boot, STM32MP1 boot chains](sources/embedded-linux/u-boot-board-st-stm32mp1.md)
