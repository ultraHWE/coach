---
slug: read-only-root-and-writable-state
name: "The root filesystem on flash: read-only root, overlayfs for state, and a filesystem per medium"
subjects: [embedded-linux]
kind: design_pattern
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The initramfs and mounting the root filesystem: the first user space]]", "[[Storing settings in flash: write granularity, wear and power loss]]"]
causes: []
neighbour: ["[[PID 1: systemd units, dependencies and restarts, or BusyBox init on a small system]]"]
same_principle: []
analogy:
  - target: "[[An immutable container image with a mounted volume for state and configuration from the environment]]"
    breaks_where: "a container's volume sits on storage you never think about and its configuration is injected by the orchestrator; on a device the volume is a flash partition that wears out and can lose power mid-write, /etc must be overlaid before init starts, the filesystem type has to match whether the flash is raw NAND or an eMMC, and a file copied up into the overlay silently hides the newer version an update ships"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: an image-based update 'will replace all the files in a filesystem, thereby deleting any new or changed files that had been placed there', so 'to be updatable, a filesystem needs to be stateless' and everything the device changes (Mender lists 'network parameters, user configuration changes') has to live on a separate partition; a root filesystem that is never written also cannot be left half-written by a power cut, is bit-for-bit the same on every device running a release, and can be verified, none of which holds for a root that services write into at will."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/mender-introduction.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the system part is a sealed image that updates replace whole, and everything the device has to remember lives on a separate partition so the swap does not wipe it'"
  - id: c2
    slot: mechanism
    text: "Explains how the pattern is built: the read-only-rootfs image feature makes the image read-only, and since nothing may modify it on first boot, every package post-install script must succeed when the image is created, the build checking this so that 'the build fails rather than the target device fails later during its initial boot'; runtime writes go to tmpfs locations such as '/tmp or /var/run'; persistent state goes to a data partition, and where an application insists on writing under the root, the overlayfs class mounts a writable directory from that partition over the read-only path (OVERLAYFS_WRITABLE_PATHS), which keeps the base read-only 'when your update mechanism overwrites the whole root filesystem' while application data survives; /etc needs special handling because init depends on it, so overlayfs-etc supplies 'a custom init script that mounts /etc before launching the actual init program'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-read-only-rootfs-and-overlayfs.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains what the overlay does underneath, because its failure modes follow from it: it combines a lower and an upper tree, 'The lower filesystem does not need to be writable', a name present in both shows the upper object, and directories are merged; opening a lower file for writing first copies it to the upper tree (copy_up), and deletions are recorded as whiteouts 'In order to support rm and rmdir without changing the lower filesystem'; so after an update replaces the lower tree, any file that was ever copied up keeps hiding the new version of that file, which is how stale configuration survives an upgrade, and offline changes to the lower tree are only safe while certain overlay features are unused; durability is also weaker than on a plain filesystem, since by default overlayfs 'does not explicitly call fsync(2) on copied up directories'."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-overlayfs.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the filesystem-per-medium rule: raw NAND or NOR is not a block device, its eraseblocks 'wear-out and become bad' after a limited number of erase cycles, and bad ones 'are not hidden and should be dealt with in software', so it needs UBI, which does 'wear-leveling and bad eraseblock handling', with UBIFS for writable data or a compressed read-only filesystem such as SquashFS for the root, and the simple mtdblock block emulation is 'a very bad idea' for writing; an eMMC or SD card is the opposite case, because its controller runs a flash translation layer and presents a block device, so 'UBIFS does not work on MMC cards and the like' and a block filesystem such as ext4 is used instead, but that layer is a 'black box' and the UBIFS authors report devices that 'corrupt and lose data if power is cut during writing', so power-cut testing of the actual part belongs in the design."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/mtd-raw-flash-vs-ftl.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: the root is mounted by [[The initramfs and mounting the root filesystem: the first user space]], and the /etc overlay must be in place between that moment and the start of init, because init 'already requires /etc to be mounted'; the other overlays are mount units ordered by [[PID 1: systemd units, dependencies and restarts, or BusyBox init on a small system]], the overlayfs class providing a helper service an application unit can require; the data partition inherits every concern of [[Storing settings in flash: write granularity, wear and power loss]]; a stateless root is what lets [[A/B system updates on Linux: SWUpdate, RAUC and Mender, the boot counter and rollback]] replace the image whole; and only a root that is never written can be checked block by block by [[Verified boot on Linux: a signed chain from ROM to kernel, and dm-verity for the root filesystem]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-read-only-rootfs-and-overlayfs.md
    source_confidence: solid
  - id: m1
    text: "'a read-only root filesystem means the device cannot keep settings or logs'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/yocto-read-only-rootfs-and-overlayfs.md
    source_confidence: solid
  - id: m2
    text: "'UBIFS is the right choice on an eMMC, because it is a filesystem designed for flash'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/mtd-raw-flash-vs-ftl.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "After an over-the-air update replaces the root filesystem image, one device boots the new release but keeps an old network setting that the new release changed, while devices that nobody ever reconfigured by hand pick up the new value. What is going on?"
  - lens: what_if
    text: "If the next board revision replaces the raw NAND chip with an eMMC, what do you change in the storage layout and the filesystems, and why?"
  - lens: why_not
    text: "Why not leave the root filesystem writable and simply make sure every service syncs its files and the device always shuts down cleanly?"
---

# The root filesystem on flash: read-only root, overlayfs for state, and a filesystem per medium

**In one breath.** Ship the operating system as a read-only image and put everything the device writes somewhere else: tmpfs for scratch, a data partition for what must survive, overlays where a path has to look writable. Then pick the filesystem that suits the flash underneath.

**Why it exists.** An image update replaces the whole root, so anything the device wrote there is lost. To be updatable, the root must hold no state. A root nobody writes also cannot be half-written by a power cut, is identical across the fleet, and can be verified. Flash wears out and corrupts on power loss, so you want few writes, all in one known place.

**How it works.** The build makes the image read-only and runs every package's install script at build time; if one needs the device, the build fails instead of the first boot. Scratch files go to tmpfs. Persistent data gets its own partition. Where software insists on writing under the root, an overlay mounts a writable upper directory over the read-only lower one: reads fall through, the first write copies the file up, deletes leave markers. /etc is special because init needs it, so a small script overlays it after [[The initramfs and mounting the root filesystem: the first user space]] and before init starts. The other overlays are ordinary mount units for [[PID 1: systemd units, dependencies and restarts, or BusyBox init on a small system]].

```mermaid
flowchart TB
  RO[Read-only root image] -->|lower layer| OV[Overlay mount]
  DATA[Data partition] -->|upper layer| OV
  OV -->|merged view| APP[Applications see /etc and /var/lib]
  APP -->|first write copies the file up| DATA
  APP -->|scratch writes| TMP[tmpfs: /tmp and /run]
  UPD[Image update] -->|replaces| RO
```

**Where it breaks.** Some packages assume a writable root and fail at run time. A file copied up to the overlay hides the version a later update ships, so stale configuration survives the upgrade. The data partition still has every problem of [[Storing settings in flash: write granularity, wear and power loss]]. And the filesystem must match the medium: raw NAND has bad blocks and wear the software must handle, so it wants UBI with UBIFS, or SquashFS read-only. An eMMC hides all that behind its controller and takes ext4, but you cannot see inside it, so test it with power cuts.

**Nearest thing you already know.** It is an immutable container image with a volume for state. The analogy stops at the disk: a container's volume sits on storage you never think about, while here the volume wears out, loses power mid-write, and an overlay copy can silently shadow a newer file.

## Notes

Yocto: `IMAGE_FEATURES += "read-only-rootfs"`, the `overlayfs` class (`OVERLAYFS_MOUNT_POINT`, `OVERLAYFS_WRITABLE_PATHS`, systemd mount units) and the `overlayfs-etc` image feature, which by default renames `/sbin/init` and so rules out package management on the target. The UBIFS authors' notes on eMMC power-cut behaviour date from 2009; RAUC's current integration guide still recommends eMMC over raw NAND for normal volumes because NAND bugs surface late.

## Sources

- [Mender: Introduction, robust operating system updates](sources/embedded-linux/mender-introduction.md)
- [Yocto: read-only root filesystem; overlayfs and overlayfs-etc classes](sources/embedded-linux/yocto-read-only-rootfs-and-overlayfs.md)
- [Linux kernel: Overlay Filesystem](sources/embedded-linux/kernel-overlayfs.md)
- [Linux MTD: flash against block devices; UBIFS, raw flash against FTL devices](sources/embedded-linux/mtd-raw-flash-vs-ftl.md)
- [RAUC: basics and integration (partitioning advice)](sources/embedded-linux/rauc-basics-and-integration.md)
