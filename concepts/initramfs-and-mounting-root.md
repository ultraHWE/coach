---
slug: initramfs-and-mounting-root
name: "The initramfs and mounting the root filesystem: the first user space"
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
neighbour: ["[[Configuring the kernel: Kconfig, defconfig, built-in against loadable modules]]", "[[Verified boot on Linux: a signed chain from ROM to kernel, and dm-verity for the root filesystem]]", "[[Licence compliance in an image build: GPL obligations, manifests and what you ship]]"]
same_principle: []
analogy:
  - target: "[[A Kubernetes init container that prepares volumes before the main container starts]]"
    breaks_where: "an init container exits and the orchestrator then starts the main container as a new process; the initramfs /init never exits: it switches the root filesystem under itself and replaces itself with the real init in the same process, which stays PID 1, and if it fails there is no orchestrator to retry, only a kernel panic"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: the root filesystem holds mount and every other program, so the kernel must mount it on its own, yet 'finding and mounting the real root device is complex': 'Root partitions can span multiple devices (raid or separate journal).', 'They can be out on the network (requiring dhcp, setting a specific MAC address, logging into a server, etc).', 'They can be compressed, encrypted, copy-on-write, loopback mounted, strangely partitioned, and so on.'; and 'This kind of complexity (which inevitably includes policy) is rightly handled in userspace.', so the kernel needs a small user space that exists before the real root does, which is what the initramfs provides."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-ramfs-rootfs-initramfs.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the programs that know how to find and open the real disk live on that disk, so the kernel carries a tiny set of them in memory to do the job first'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism: the kernel always has a RAM filesystem as its root ('Rootfs is a special instance of ramfs (or tmpfs, if that’s enabled), which is always present in Linux systems.'); the initramfs is not a disk image but a cpio archive ('the new initramfs archive is a gzipped cpio archive'), either built in because 'the initramfs archive is linked into the linux kernel image' or loaded by the bootloader, after which the kernel will 'extract the external cpio archive into rootfs before trying to run /init'; if /init exists 'it executes it as PID 1', and 'this init process is responsible for bringing the system the rest of the way up, including locating and mounting the real root device (if any)'; because 'the init program from initramfs is not expected to return to the kernel', it mounts the real root, switches to it and execs the real init in its own place; if there is no /init, 'the kernel will fall through to the older code to locate and mount a root partition, then exec some variant of /sbin/init out of that'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-ramfs-rootfs-initramfs.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the direct path the kernel takes without an initramfs and the parameters that steer it: root= names the root device ('Usually this is a block device specifier of some kind,' with network and raw-flash forms such as '\"nfs\" and \"cifs\" for root on a network file' system, and mtd and ubi); rootfstype= will 'Set root filesystem type'; rootwait will 'Wait (indefinitely) for root device to show up.', which is 'Useful for devices that are detected asynchronously' such as SD and USB, and without which the mount can race the card; ro will 'Mount root device read-only on boot'; and init= and rdinit= choose the first program, one to 'Run specified binary instead of /sbin/init as init' and the other to 'Run specified binary instead of /init from the ramdisk,'; every driver on that path must be built into the kernel, since no module can be loaded before a filesystem exists."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-parameters-root-and-init.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains when an embedded system needs one and what it costs: desktop distributions rely on it ('This is always used on the kernel of desktop/server distributions to keep the kernel image size reasonable.') because their storage drivers are modules, whereas a board whose kernel has its eMMC and filesystem drivers built in can mount root= directly and skip it; it earns its place for encrypted, verified or network roots, for 'Fast booting of very small root filesystems.' where the whole system lives in RAM, or for early work such as a splash screen before the real root; it costs RAM, an archive to unpack and another image to build and update; a built-in archive carries a licence condition, 'WARNING: only binaries from GPLv2 compatible code are allowed to be included in the kernel binary using this technique.', so non-GPL code goes in an external one; and when nothing mounts the boot ends in 'Kernel panic - not syncing: VFS: Unable to mount root fs on unknown block(0,0)'."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-kernel-boot-and-root-filesystem.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph through what it needs and what it enables: it is the step of [[The embedded Linux boot sequence: ROM code, SPL, U-Boot, kernel, initramfs, init]] between the kernel and init, with its archive loaded by [[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]]; whether it is needed is decided by [[Configuring the kernel: Kconfig, defconfig, built-in against loadable modules]], since 'Unable to mount root FS' and 'init binary doesn’t exist on rootfs' usually mean a storage or filesystem driver that is neither built in nor loaded early; 'Binary exists but dependencies not available' and 'Make sure the binary’s architecture matches your hardware' are failures of [[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]]; the program it ends by starting is [[PID 1: systemd units, dependencies and restarts, or BusyBox init on a small system]]; the root it mounts is laid out by [[The root filesystem on flash: read-only root, overlayfs for state, and a filesystem per medium]] and is often checked by [[Verified boot on Linux: a signed chain from ROM to kernel, and dm-verity for the root filesystem]]; and what may be built into it is a question for [[Licence compliance in an image build: GPL obligations, manifests and what you ship]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-admin-guide-init.md
    source_confidence: solid
  - id: m1
    text: "'the initramfs is a disk image that the kernel mounts through a RAM block device'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/kernel-ramfs-rootfs-initramfs.md
    source_confidence: solid
  - id: m2
    text: "'the initramfs /init does its setup and returns, and the kernel then starts /sbin/init on the real root'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/kernel-ramfs-rootfs-initramfs.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A board boots fine from an SD card. After the root filesystem moves to an encrypted partition on eMMC, the kernel stops with a panic saying it cannot mount root. Explain why the change broke the boot and what has to run, and from where, before that partition can be mounted."
  - lens: what_if
    text: "If the kernel had the eMMC and ext4 drivers built in and the root partition were plain ext4, what would an early RAM filesystem still be good for, and what would keeping one cost you?"
  - lens: why_not
    text: "Why not put the code that unlocks encrypted partitions, assembles RAID sets and fetches a root filesystem over the network into the kernel itself, instead of handing that job to a program that runs from RAM?"
---

# The initramfs and mounting the root filesystem: the first user space

**In one breath.** The initramfs is a small archive of programs the kernel unpacks into RAM and runs as the first process. That program finds and mounts the real root filesystem, then hands over to the real init.

**Why it exists.** Everything that knows how to open a disk, including `mount` itself, lives on a filesystem. The kernel has to mount the first one alone. That is easy for a plain partition on built-in storage. It gets hard when root is encrypted, on RAID, on the network, or behind a driver that is a module. That work involves policy, so it belongs in user space.

**How it works.** The kernel always has an empty RAM filesystem as root. It unpacks the initramfs, a cpio archive built into the kernel or loaded by the bootloader, into it. If `/init` exists, it runs as PID 1: it loads modules, unlocks or assembles devices, mounts the real root, switches to it and replaces itself with the real init. Without `/init`, the kernel mounts the device named by `root=` itself, waiting for slow cards with `rootwait`, and starts `/sbin/init`.

```mermaid
flowchart TD
  K["kernel"] -->|unpacks cpio into RAM| R["rootfs in RAM"]
  R -->|checks| D{"/init present?"}
  D -->|yes, run as PID 1| I["/init"]
  I -->|load modules, unlock, mount| M["real root"]
  M -->|switch root, exec| S["real init on real root"]
  D -->|no, mount root=| S
```

**Where it breaks.** "Unable to mount root fs" usually means a storage or filesystem driver that is neither built in nor in the initramfs, or a card that appeared late. An initramfs costs RAM and boot time, and it is another image to build and update. Code linked into the kernel image this way must be GPL-compatible, so other code goes in an external archive. Many boards with built-in drivers skip it entirely.

**Nearest thing you already know.** It is a Kubernetes init container that prepares volumes before the main container starts. The analogy stops at the handoff: `/init` never exits, it swaps the root under itself and becomes the real init, and a failure gets no retry, only a panic.

## Notes

The older initrd was a filesystem image on a RAM block device and its program returned to the kernel; initramfs replaced both ideas. With nullfs as the true root in recent kernels, pivot_root works from the initramfs; switch_root is the usual tool.

## Sources

- [Linux kernel, ramfs, rootfs and initramfs](sources/embedded-linux/kernel-ramfs-rootfs-initramfs.md)
- [Linux kernel, kernel parameters (root and init entries)](sources/embedded-linux/kernel-parameters-root-and-init.md)
- [Linux kernel, explaining "No working init found"](sources/embedded-linux/kernel-admin-guide-init.md)
- [Linux kernel, using the initial RAM disk (initrd)](sources/embedded-linux/kernel-initrd.md)
- [Linux kernel, early userspace support](sources/embedded-linux/kernel-early-userspace-support.md)
- [Bootlin, booting the kernel and the root filesystem](sources/embedded-linux/bootlin-el-kernel-boot-and-root-filesystem.md)
