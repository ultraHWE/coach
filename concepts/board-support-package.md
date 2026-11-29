---
slug: board-support-package
name: "The board support package: vendor kernel, bootloader and layer, and the cost of a vendor fork"
subjects: [embedded-linux]
kind: definition
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]]", "[[The device tree: describing hardware the kernel cannot discover]]", "[[Configuring the kernel: Kconfig, defconfig, built-in against loadable modules]]"]
causes: []
neighbour: ["[[The system-on-module and its carrier board]]", "[[Nvidia Jetson Orin NX as a system-on-module]]", "[[Yocto layers and bbappend files: changing a recipe without forking it]]", "[[MACHINE, DISTRO and image recipes: the three axes of a Yocto build]]", "[[Licence compliance in an image build: GPL obligations, manifests and what you ship]]"]
same_principle: []
analogy:
  - target: "[[A vendor's fork of an open-source framework that adds support for their platform]]"
    breaks_where: "a framework fork can usually be dropped for upstream once upstream catches up, and its security fixes can be cherry-picked from a stable public history; a vendor kernel fork often carries the only drivers for the SoC's own blocks, sits many releases behind, stops receiving updates when the vendor moves on, and its pieces (bootloader, device tree, DDR settings) live in the device's flash and must match the board, so leaving it means porting drivers, not changing a dependency version"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what a BSP is and the gap it fills: a generic kernel, bootloader and distribution do not know the board (which SoC and DDR, which PMIC, what is wired to which pin), and the board support package is 'a collection of information that defines how to support a particular hardware device', which includes 'any essential bootloader, kernel and device tree configuration, along with any additional hardware drivers required'; it is the layer between a generic Linux software stack and a board that boots, normally supplied by the SoC or module vendor, while the product team does system integration on top."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-bsp-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the vendor's kit that makes Linux boot on their board: a bootloader, a kernel with the right drivers, the board description, and the recipes that build them'"
  - id: c2
    slot: mechanism
    text: "Explains what a BSP is made of and how a build consumes it: a bootloader (often a vendor fork of U-Boot with its SPL and DDR settings) and its configuration, a kernel tree (vendor fork or mainline) with a defconfig and device trees, firmware blobs, flashing tools, and in Yocto a BSP layer named meta-<vendor>; inside the layer 'The machine files bind together all the information contained elsewhere in the BSP', setting 'the kernel package to use (PREFERRED_PROVIDER of virtual/kernel)', the device trees to build ('The names of the generated Linux kernel device trees'), the U-Boot build target ('Specifies the value passed on the make command line when building a U-Boot image') and the serial console; selecting MACHINE selects all of it, and board-specific changes to another layer's recipe go in a bbappend instead of an edit."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-bsp-guide.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the cost of a vendor fork: chip vendors ship kernels 'Focusing on hardware support first' that 'Can have a very important delta with mainline Linux', are 'Useful in early phases only when mainline hasn't caught up yet' and are 'Suitable for PoC, not suitable for products on the long term as usually no updates are provided to these kernels'; because the in-kernel API keeps changing, every move to a newer kernel means forward-porting the vendor's drivers, so products stay on an old fork that misses stable and long-term security fixes, and 'Getting stuck with a deprecated system with broken software that cannot be updated has a real cost in the end'."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-kernel-intro-and-constraints.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains how to keep the cost down and why the fork happens anyway: the vendor kernel is often the only one with drivers for new SoC blocks (GPU, NPU, camera pipeline) when a product starts, so it is used; the cost is bounded by choosing silicon whose support is already upstream, keeping your own changes in your own layer rather than in the vendor's tree, and upstreaming drivers, because 'keeping code separate (“out of tree”) is a false economy': 'any out-of-tree code requires constant upkeep if it is to work with new kernels', whereas 'code which has been merged into the mainline has significantly lower maintenance costs', and in review 'Often review finds severe bugs and security problems.'"
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-process-intro-mainline.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: a BSP is built from [[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]], [[The device tree: describing hardware the kernel cannot discover]] and a kernel configured per [[Configuring the kernel: Kconfig, defconfig, built-in against loadable modules]]; for [[The system-on-module and its carrier board]] the module vendor ships the BSP and the carrier's differences are mostly device-tree changes or [[Device tree overlays: carrier-board and add-on variants without rebuilding the base tree]]; [[Nvidia Jetson Orin NX as a system-on-module]] is the worked example, since 'Jetson Linux Driver Package is the board support package for Jetson.' and bundles kernel, UEFI bootloader, drivers, flashing tools and a sample root filesystem; in Yocto it arrives as a layer per [[Yocto layers and bbappend files: changing a recipe without forking it]] selected by [[MACHINE, DISTRO and image recipes: the three axes of a Yocto build]]; its out-of-tree drivers bind through [[The Linux driver model: buses, devices, drivers and probe matched by compatible string]]; and what it ships under the GPL is covered by [[Licence compliance in an image build: GPL obligations, manifests and what you ship]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/nvidia-jetson-linux.md
    source_confidence: solid
  - id: m1
    text: "'a vendor BSP kernel keeps receiving security fixes for as long as the chip is on sale'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/bootlin-kernel-intro-and-constraints.md
    source_confidence: solid
  - id: m2
    text: "'once the board boots on the vendor BSP, moving to a newer kernel is just a rebuild'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/kernel-stable-api-nonsense.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Three years after launch, a security advisory requires a kernel fix that is in the current long-term kernel. Your product runs the SoC vendor's kernel fork, several major versions behind and no longer updated. Lay out what it takes to ship the fix, and why it costs that much."
  - lens: what_if
    text: "If your carrier board moves the Ethernet PHY to a different address and adds a second CAN transceiver, which parts of the board support package change, and which stay exactly as the module vendor shipped them?"
  - lens: why_not
    text: "Why not just edit the vendor's kernel recipe and device tree in place inside their layer, since you already have it checked out?"
---

# The board support package: vendor kernel, bootloader and layer, and the cost of a vendor fork

**In one breath.** The BSP is the vendor's kit that makes Linux boot on their board: a bootloader, a kernel with the right drivers, the device tree, firmware, and the build recipes that glue them together. It gets you running in a day and can cost you years if it is a fork.

**Why it exists.** A generic kernel does not know your board. It does not know which DDR is fitted, which PMIC powers what, or which pin goes where. Somebody has to supply those answers before anything boots, and that is usually the SoC or module vendor. Your team then integrates the product on top.

**How it works.** The BSP ships a bootloader with its memory setup, a kernel tree with a defconfig and device trees, firmware blobs and flashing tools. In Yocto it arrives as a layer named meta-something. Its machine file ties it together: which kernel recipe, which device trees, which U-Boot target, which serial console. Set MACHINE and you get all of it. Your own changes go in your own layer as bbappends, never as edits to theirs.

**Where it breaks.** Vendor kernels chase hardware support first and drift far from mainline. When the vendor moves on, updates stop. Because the kernel's internal API changes every release, moving to a newer kernel means porting their drivers, so products stay on an old fork and miss security fixes. You cannot always avoid the fork; new GPU or NPU blocks often have no mainline driver yet. You can pick silicon that is upstream, keep your changes separate, and upstream your own drivers.

**Nearest thing you already know.** It is a vendor's fork of an open-source framework that adds their platform. It stops there: a framework fork is usually easy to drop, while a kernel fork often holds the only drivers for the chip, stops getting fixes, and lives in flash on every device you shipped.

## Notes

Jetson Linux (L4T) is Nvidia's BSP for Jetson, currently kernel 6.8 with an Ubuntu 24.04 sample root filesystem; Nvidia's page points to the community OE4T Yocto recipes for it. Bootlin defines the embedded Linux work as BSP development, system integration and application development. The Yocto BSP guide describes structure, not policy; the cost-of-fork argument comes from Bootlin and the kernel process documents.

## Sources

- [Yocto Project BSP Developer's Guide](sources/embedded-linux/yocto-bsp-guide.md)
- [Bootlin, Linux kernel training: kernel sources and vendor kernels](sources/embedded-linux/bootlin-kernel-intro-and-constraints.md)
- [Bootlin, Embedded Linux training: choosing hardware, BSP development, out-of-tree drivers](sources/embedded-linux/bootlin-el-bsp-drivers-and-user-space-interfaces.md)
- [Linux kernel documentation: the importance of getting code into the mainline](sources/embedded-linux/kernel-process-intro-mainline.md)
- [Linux kernel documentation: stable API nonsense](sources/embedded-linux/kernel-stable-api-nonsense.md)
- [NVIDIA: Jetson Linux](sources/embedded-linux/nvidia-jetson-linux.md)
