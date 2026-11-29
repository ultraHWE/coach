---
slug: verified-boot-and-dm-verity
name: "Verified boot on Linux: a signed chain from ROM to kernel, and dm-verity for the root filesystem"
subjects: [embedded-linux]
kind: mechanism
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The embedded Linux boot sequence: ROM code, SPL, U-Boot, kernel, initramfs, init]]", "[[The root filesystem on flash: read-only root, overlayfs for state, and a filesystem per medium]]", "[[Device security basics: attack surface, secure boot, debug-port locking and secrets in flash]]"]
causes: []
neighbour: ["[[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]]", "[[A/B system updates on Linux: SWUpdate, RAUC and Mender, the boot counter and rollback]]", "[[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]]"]
same_principle: []
analogy:
  - target: "[[Subresource integrity under a signed page: each fetched script is checked against a hash the trusted page pinned]]"
    breaks_where: "a browser's trust anchors are a certificate list its vendor keeps updating, and a page is checked once when it is fetched; on a device the anchor is a key fused into the SoC that can never change, every stage from ROM to kernel must check the next before running it, and the root filesystem is checked block by block against a hash tree every time a block is read from flash, so it must be strictly read-only and a tampered block becomes an I/O error at run time"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: software that runs before a check can defeat it, since rooting software 'can hide from detection programs' because it is 'often more privileged than the detectors', so integrity has to be established before untrusted code runs and from an anchor the attacker cannot change; and a check that stops at the kernel leaves the largest attack surface open, while one that starts in the kernel is too late, because 'dm-verity protection lives in the kernel. So if rooting software compromises the system before the kernel comes up, it retains that access'; hence the chain runs from 'a key burned into the device' through every bootloader to the kernel, and then from the kernel over the root filesystem, the store of persistent code where a rootkit would otherwise live."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/android-dm-verity.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'each piece checks the signature of the next before letting it run, starting from a key baked into the chip, and the kernel then keeps checking the disk as it reads it'"
  - id: c2
    slot: mechanism
    text: "Explains the signed chain: verified boot means 'the verification of all software loaded into a machine during the boot process', each stage checking the next with a public key it holds, the first key kept where it cannot be altered, because 'If the public key can be changed, then the verification is worthless'; keys chain, the 'Master public key is placed in read-only memory' and a secondary public key placed in the first-stage image verifies the second stage, with a different key per stage so that 'a compromise in one place will not affect the whole' chain; U-Boot verifies a FIT image holding the kernel, device tree and ramdisk, and signs configurations rather than individual images, because signing images alone allows a 'mix and match attack' and a 'roll-back attack'; and because only signed code runs, 'it is safe to read software from an updatable medium', which is what makes verified boot compatible with field updates."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/u-boot-verified-boot-and-fit-signature.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains dm-verity: it 'provides transparent integrity checking of block devices' through a hash tree in which each leaf is the hash of one data block and each node the hash of its children, so only the root hash needs to be trusted, the documentation saying it 'should be trusted as there is no other authenticity beyond this point'; nothing is hashed in bulk at boot, instead 'all hashes will be verified on-demand during disk access', and if a block cannot be verified up to the root hash 'the I/O will fail'; so the root hash has to reach the kernel through the verified chain, either in the kernel command line 'in a rooted chain of trust where the command-line is verified' (dm-init can create the verity device from that command line without an initramfs), from a verified initramfs that sets the device up, or as a root-hash signature checked against the kernel's trusted keyring."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-dm-verity-and-dm-init.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the limits: 'This target is read-only', so it fits only a root filesystem that is never written, every image change yields a new root hash (which suits whole-image A/B updates and rules out patching files in place), and writable data needs separate protection; the response to a bad block is a design choice, failing the read, 'restart_on_corruption', which 'requires user space support to avoid restart loops', or forward error correction that repairs flash errors and re-checks the corrected block against the hash; check_at_most_once saves CPU but 'provides a reduced level of security'; and the scheme is only as strong as the path the root hash takes, so a kernel command line or bootloader environment that is not itself verified lets an attacker point the kernel at a hash tree of their own."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-dm-verity-and-dm-init.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: the chain follows the stages of [[The embedded Linux boot sequence: ROM code, SPL, U-Boot, kernel, initramfs, init]], the U-Boot documentation's own example being 'loading U-Boot from read-only memory', then a signed kernel, then dm-verity 'to mount a signed root filesystem'; the signature check of the kernel bundle runs in [[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]]; dm-verity needs the read-only root of [[The root filesystem on flash: read-only root, overlayfs for state, and a filesystem per medium]]; the threat model and key fusing are [[Device security basics: attack surface, secure boot, debug-port locking and secrets in flash]], and the microcontroller form of the same image check is [[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]]; signed update bundles and a new root hash per slot tie it to [[A/B system updates on Linux: SWUpdate, RAUC and Mender, the boot counter and rollback]]; and locking a device to one signing key is what triggers the GPLv3 installation clause of [[Licence compliance in an image build: GPL obligations, manifests and what you ship]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/u-boot-verified-boot-and-fit-signature.md
    source_confidence: solid
  - id: m1
    text: "'once the bootloader has verified the kernel signature, the device is running only authentic code'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/android-dm-verity.md
    source_confidence: solid
  - id: m2
    text: "'dm-verity hashes the whole partition at boot and compares the result with a stored value'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/android-dm-verity.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A security review finds that on your product someone can desolder the eMMC, replace the SSH daemon in the root filesystem with a trojan, put the chip back, and the device boots normally, even though U-Boot rejects any unsigned kernel. Explain the gap and how you would close it."
  - lens: what_if
    text: "If the U-Boot console stayed reachable over the serial port in production and its environment could be saved, what could someone with a USB-serial cable do to a device whose kernel bundle and root hash are otherwise properly signed?"
  - lens: why_not
    text: "Why not have the initramfs compute one checksum over the whole root partition at boot and compare it with a signed value?"
---

# Verified boot on Linux: a signed chain from ROM to kernel, and dm-verity for the root filesystem

**In one breath.** Every boot stage checks the signature of the next before running it, starting from a key the chip cannot forget and ending at the kernel. The kernel then checks the root filesystem block by block, as it reads it, against one trusted hash.

**Why it exists.** Malware with root can lie to anything that runs after it, so a check made by compromised software proves nothing. Checking must start from something an attacker cannot change, a key fused into the SoC, and each stage must refuse unsigned code. Stopping at the kernel is not enough: the root filesystem holds most of the code, and anyone who can write the flash could swap a binary there.

**How it works.** It follows [[The embedded Linux boot sequence: ROM code, SPL, U-Boot, kernel, initramfs, init]]. The ROM checks the first loader with the fused key, and each loader carries the public key for the next. [[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]] checks a signed bundle of kernel, device tree and initramfs, signing the combination so nobody can pair a signed kernel with the wrong tree or an older part. The root filesystem is too big to hash at boot, so dm-verity keeps a hash tree over its blocks: each leaf hashes one block, each node hashes its children, up to one root hash. That root hash rides inside something already verified, such as the kernel command line. Every block read is checked up the tree, and a mismatch is an I/O error.

```mermaid
flowchart LR
  ROM[Boot ROM with fused key] -->|verifies| FL[First-stage loader]
  FL -->|key it carries verifies| UB[U-Boot]
  UB -->|verifies signed configuration| K[Kernel, device tree, initramfs]
  K -->|reads root hash from verified command line| RH[Root hash]
  RH -->|anchors| HT[dm-verity hash tree]
  HT -->|checks every block as it is read| RFS[Read-only root filesystem]
```

**Where it breaks.** dm-verity is read-only, so it needs [[The root filesystem on flash: read-only root, overlayfs for state, and a filesystem per medium]], and the writable data needs its own protection. The chain is only as strong as its weakest unverified input: if the root hash arrives through a command line nobody checked, an editable bootloader environment can point the kernel at an attacker's tree. On a bad block you choose an error, a reboot that needs loop protection, or error correction. And the fused key never changes after the factory.

**Nearest thing you already know.** It is subresource integrity under a signed page: each script is checked against a hash the trusted page pinned. The analogy stops at the anchor and the timing: a browser's trust list keeps getting updated while a fused key never is, and here every block is rechecked on each read from flash.

## Notes

The ROM-to-first-loader step and key fusing are SoC-specific (each vendor's secure-boot ROM and signing tool); U-Boot's part is FIT signature verification (`CONFIG_FIT_SIGNATURE`, keys in U-Boot's control device tree, `required` keys, signed configurations). The kernel side is `veritysetup` from cryptsetup, `dm-mod.create=` for setting up the device without an initramfs, and optional root-hash signatures (`DM_VERITY_VERIFY_ROOTHASH_SIG`). Android is the best-known deployment: its documentation describes the bootloader chain up to the kernel and dm-verity with forward error correction. The tension with GPLv3's installation clause is in [[Licence compliance in an image build: GPL obligations, manifests and what you ship]].

## Sources

- [Android: Implement dm-verity](sources/embedded-linux/android-dm-verity.md)
- [U-Boot: Verified Boot; FIT signature verification](sources/embedded-linux/u-boot-verified-boot-and-fit-signature.md)
- [Linux kernel: dm-verity; early creation of mapped devices](sources/embedded-linux/kernel-dm-verity-and-dm-init.md)
