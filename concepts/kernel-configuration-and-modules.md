---
slug: kernel-configuration-and-modules
name: "Configuring the kernel: Kconfig, defconfig, built-in against loadable modules"
subjects: [embedded-linux]
kind: mechanism
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The embedded Linux boot sequence: ROM code, SPL, U-Boot, kernel, initramfs, init]]"]
causes: []
neighbour: ["[[The initramfs and mounting the root filesystem: the first user space]]", "[[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]]", "[[Verified boot on Linux: a signed chain from ROM to kernel, and dm-verity for the root filesystem]]"]
same_principle: []
analogy:
  - target: "[[Build-time feature flags with a dependency solver, and plugins loaded at run time]]"
    breaks_where: "a feature flag can usually be flipped at run time and a plugin runs against a stable SDK inside some sandbox; a Kconfig choice is frozen into the build, select forces symbols on without checking their own dependencies (a package solver would refuse), and a module is ABI-locked to the exact kernel it was built with and runs with full kernel privilege, so a bad module takes down the machine rather than one plugin"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why the kernel must be configured at all: the source tree carries thousands of drivers, filesystems and protocols, and 'Thousands of options are available, that are used to selectively compile parts of the kernel source code'; a board needs a small and specific subset, decided by its SoC and peripherals and by what the product must do; a desktop can start from the running kernel's configuration, but an embedded board starts from an in-tree default for its SoC family ('Default configurations stored in-tree as minimal configuration files'); building too much costs image size and boot time, building too little gives a board that does not boot or a peripheral with no driver."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-kernel-configuration-and-modules.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the kernel is a huge menu of drivers; at build time you pick what your board needs, either baked into the kernel file or as separate files loaded later'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism in order: Kconfig files declare each option with a type, and a tristate option is 'true (to include the feature in the kernel image) or module (to include the feature as a kernel module)' or off; dependencies are declared with depends on (the option stays hidden until its dependency is on) and select ('When A is enabled, B is enabled too'); the resolved result is the .config file of CONFIG_ lines, 'Typically not edited by hand' because the dependencies would not be re-resolved; the workflow is make <board>_defconfig, adjust with menuconfig, then make savedefconfig to store a minimal defconfig the team can reproduce; the build produces one kernel image plus .ko files, and modules_install (with INSTALL_MOD_PATH pointing at the target root filesystem) writes them under /lib/modules/<version>/ with modules.dep and modules.alias, which modprobe and udev use to load a module and its dependencies when a matching device appears."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-kernel-configuration-and-modules.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the built-in against module trade-off and its hard edge: the kernel image is the one file the bootloader loads, so built-in features 'are therefore available as soon as the kernel starts, at a time where no filesystem exists', while each module is a separate file, so 'access to a filesystem is mandatory to use modules'; the driver for the storage and filesystem holding root must therefore be built in or carried in an initramfs; modules buy a smaller image, faster boot and a load-test-unload development loop, but they are locked to their kernel ('A kernel module compiled against version X of kernel headers will not load in kernel version Y'), so modules ship and are rebuilt with the kernel, and a loaded module has full privilege over the machine ('No particular protection'), which is why signed-only modules or no module support at all are options."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-kernel-configuration-and-modules.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains how a configuration goes wrong in practice and the maintainable form: an option you asked for can silently disappear from the final .config because one of its dependencies is off, which a build system only reports if asked, as Yocto's check 'produces warnings for when a requested configuration does not appear in the final `.config` file'; a full .config copied forward to a newer kernel hides the new symbols and their defaults, so the durable form is a defconfig plus small fragments that record only the change ('the preferred approach is to determine the incremental change you want to make'), with configuration fragments using the same syntax as .config lines."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-kernel-dev-configuring.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: configuration decides what the kernel stage of [[The embedded Linux boot sequence: ROM code, SPL, U-Boot, kernel, initramfs, init]] can do before any user space exists; drivers left as modules that are needed for root have to ride in [[The initramfs and mounting the root filesystem: the first user space]]; the build is driven with ARCH and CROSS_COMPILE from [[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]]; the drivers it enables bind through [[The Linux driver model: buses, devices, drivers and probe matched by compatible string]]; a board's defconfig and fragments are part of [[The board support package: vendor kernel, bootloader and layer, and the cost of a vendor fork]]; [[PREEMPT_RT: bounded latency on Linux, measured with cyclictest, and when the hard loop stays on an MCU]] is one of its options; and module signing extends [[Verified boot on Linux: a signed chain from ROM to kernel, and dm-verity for the root filesystem]] past the kernel image to every module loaded later."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-kernel-configuration-and-modules.md
    source_confidence: solid
  - id: m1
    text: "'a driver built as a module can be used to mount the root filesystem it is stored on'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/bootlin-kernel-configuration-and-modules.md
    source_confidence: solid
  - id: m2
    text: "'a .ko module built for one kernel will load into any later kernel of the same architecture'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/kernel-stable-api-nonsense.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A new board boots its kernel, prints probe messages for every SoC peripheral, then stops with a message that it cannot mount the root filesystem on the eMMC. The eMMC host controller driver was configured as a module. Explain what is happening, and give the two ways out."
  - lens: what_if
    text: "If the team kept one full .config file in version control instead of a defconfig and a few fragments, what would go wrong when they move the product to the next kernel release?"
  - lens: why_not
    text: "Why not build every driver the board could ever need straight into the kernel image and drop loadable modules entirely?"
---

# Configuring the kernel: Kconfig, defconfig, built-in against loadable modules

**In one breath.** The kernel is a huge menu of drivers and features, and configuration picks your board's subset at build time. Each choice is off, built into the kernel image, or built as a module loaded later from the filesystem.

**Why it exists.** One source tree supports thousands of boards. Build everything and the image is big and slow to boot; build too little and the board never comes up, or a sensor has no driver. A desktop copies the running kernel's config. On a new board you start from the SoC vendor's defconfig and change it.

**How it works.** Kconfig files declare every option, its type and its dependencies. `depends on` hides an option until its parent is on; `select` forces another option on. You load a defconfig, adjust it in menuconfig, and the tools write the resolved result to `.config`. `make savedefconfig` stores the minimal version for the team. The build gives you one kernel image plus `.ko` files. Installing the modules into the target root filesystem also writes the dependency and alias tables that modprobe and udev use to load the right module when a device shows up.

```mermaid
flowchart LR
  K[Kconfig files] -->|options and deps| D[board defconfig]
  D -->|make defconfig, menuconfig| C[.config]
  C -->|make| I[kernel image]
  C -->|make| M[.ko modules]
  M -->|modules_install| L["/lib/modules on target"]
  L -->|modprobe, udev| R[running kernel]
```

**Where it breaks.** A module lives on a filesystem, so the driver for the disk holding root cannot be one, unless an initramfs brings it. A module only loads into the exact kernel it was built against, so it ships with that kernel. Once loaded it has full privilege; nothing isolates it. Edit `.config` by hand and an option can vanish because a dependency is off. Carry a full `.config` to a new kernel and you miss every new symbol.

**Nearest thing you already know.** Kconfig is build-time feature flags with a dependency solver, and modules are plugins loaded at run time. It stops there: the flags are frozen into the build, `select` ignores dependencies a package solver would enforce, and a module is not sandboxed or ABI-stable, so one bad module takes the whole machine down.

## Notes

The make targets (defconfig, savedefconfig, olddefconfig, localmodconfig) come from the kernel README and Bootlin; Yocto adds configuration fragments (`.cfg`) and `do_kernel_configcheck` on top. Module signing (`CONFIG_MODULE_SIG_FORCE`) and module versioning (`CONFIG_MODVERSIONS`) are separate options. No source conflicts.

## Sources

- [Bootlin, Linux kernel training: kernel configuration and modules](sources/embedded-linux/bootlin-kernel-configuration-and-modules.md)
- [Linux kernel documentation: Kconfig Language](sources/embedded-linux/kernel-kconfig-language.md)
- [Linux kernel documentation: configuration targets (kbuild/kconfig)](sources/embedded-linux/kernel-kconfig-tools.md)
- [Linux kernel README: configuring and compiling](sources/embedded-linux/kernel-admin-guide-readme.md)
- [Linux kernel documentation: Building External Modules](sources/embedded-linux/kernel-kbuild-external-modules.md)
- [Yocto kernel development manual: configuring the kernel](sources/embedded-linux/yocto-kernel-dev-configuring.md)
- [modprobe(8)](sources/embedded-linux/man-modprobe.md)
- [Linux kernel documentation: module signing](sources/embedded-linux/kernel-module-signing.md)
- [Linux kernel documentation: stable API nonsense](sources/embedded-linux/kernel-stable-api-nonsense.md)
- [Linux kernel documentation: initrd](sources/embedded-linux/kernel-initrd.md)
