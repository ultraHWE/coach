---
slug: buildroot
name: "Buildroot: a Makefile-driven image builder that rebuilds everything"
subjects: [embedded-linux]
kind: tool
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Build the distribution, do not install one: why embedded Linux images are built from source]]"]
causes: []
neighbour: ["[[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]]", "[[The Yocto Project, OpenEmbedded and Poky: what each name refers to]]", "[[Configuring the kernel: Kconfig, defconfig, built-in against loadable modules]]", "[[The shared state cache: task signatures, rebuild avoidance and reproducible builds]]"]
same_principle: []
analogy:
  - target: "[[A release job that runs rm -rf dist && make from a single config file]]"
    breaks_where: "a clean Buildroot build takes tens of minutes to hours, so in daily work you rebuild single packages instead, and Buildroot does not tell you what else your change should have rebuilt; and the config is a Kconfig file whose options depend on each other and on the toolchain, not a flat list of environment variables"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what Buildroot is for and what it deliberately is not: it 'simplifies and automates the process of building a complete Linux system for an embedded system, using cross-compilation', generating 'a cross-compilation toolchain, a root filesystem, a Linux kernel image and a bootloader' in any combination, so one tool takes a configuration to flashable images; and its developers keep it narrow on purpose, saying it 'strives to make it easy to generate a root filesystem (hence the name, by the way.)' and 'Buildroot is not meant to be a distribution', which is why there is no package manager and no compiler on the target ('Buildroot aims at easing the cross-compilation, making native compilation on the target unnecessary')."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/buildroot-manual-selected.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'you tick boxes in a menu, type make, and it compiles a whole small Linux for your board and hands you the files to flash'"
  - id: c2
    slot: mechanism
    text: "Explains how a build runs: make menuconfig produces 'a .config file that contains the entire configuration', which 'will be read by the top-level Makefile', and make savedefconfig 'strips the Buildroot configuration down by removing configuration options that are at their default value' so the defconfig can live in version control; Buildroot 'is basically a set of Makefiles that download, configure, and compile software with the correct options', with 'basically one Makefile per software package'; the main Makefile builds or imports the toolchain, then every selected package, installing headers and libraries into the toolchain sysroot under host/ and the runtime files into target/, then the kernel and bootloader, and finally the filesystem images, all under one output/ directory; per-package stamp files record which steps are done; and project files stay outside the tree through the br2-external mechanism, which 'allows to keep package recipes, board support and configuration files outside of the Buildroot tree', with root filesystem overlays and post-build scripts adjusting the final tree."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/buildroot-manual-selected.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the rebuild trade-off and its consequences: 'Buildroot does not attempt to detect what parts of the system should be rebuilt when the system configuration is changed', so 'it is the responsibility of the user to know when a full rebuild is necessary'; a newly enabled library is built but packages that could use it are not, because 'once a package has been built, it is never rebuilt unless explicitly told to do so'; a removed package leaves its files behind, since Buildroot 'does not remove the files installed by this package from the target root filesystem or from the toolchain sysroot', and 'Removing a package is unsupported by Buildroot without rebuilding from scratch'; architecture and toolchain changes need make clean all; the developers accept this because tracking installed files and reverse dependencies reliably would add complexity against the simplicity they aim for, and in exchange the result of a clean build is predictable; and a product that needs on-target compilation or partial package upgrades is out of scope ('If you need a compiler on your target anyway, then Buildroot is not suitable for your purpose')."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/buildroot-manual-selected.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is the simplest implementation of [[Build the distribution, do not install one: why embedded Linux images are built from source]]; it builds or imports the toolchain of [[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]] ('either built by Buildroot, or external'); its configuration is the same Kconfig machinery as [[Configuring the kernel: Kconfig, defconfig, built-in against loadable modules]] ('Configuration takes place through a *config interface similar to the kernel make menuconfig'); and it is the counterpart of [[The Yocto Project, OpenEmbedded and Poky: what each name refers to]]: Buildroot 'builds a fixed functionality root filesystem, no binary packages', has a 'very simple configuration system, but sometimes limited', and 'simple but somewhat dumb logic, no caching of built artifacts, full rebuilds needed for some config changes', where Yocto pays complexity for the caching of [[The shared state cache: task signatures, rebuild avoidance and reproducible builds]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-build-systems.md
    source_confidence: solid
  - id: m1
    text: "'after a configuration change, running make again brings every affected package up to date'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/buildroot-manual-selected.md
    source_confidence: solid
  - id: m2
    text: "'Buildroot produces binary packages that each device can install and upgrade individually'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/buildroot-manual-selected.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A developer enables OpenSSL in an existing Buildroot configuration, runs make, flashes the image and finds that an application which can optionally use TLS still has none. A colleague who built the same configuration from a clean tree gets TLS. Explain the difference, and the cheapest correct way to get the colleague's result."
  - lens: what_if
    text: "If you switched an existing Buildroot configuration from glibc to musl and ran make without cleaning, what would you expect to happen, and why does Buildroot leave that problem to you?"
  - lens: why_not
    text: "Why does Buildroot not simply record which package installed which file, so that taking a package out of the configuration deletes its files and rebuilds whatever depended on it?"
---

# Buildroot: a Makefile-driven image builder that rebuilds everything

**In one breath.** Buildroot is a set of Makefiles with a kernel-style menuconfig on top: tick what you want, type make, and get a toolchain, a kernel, a bootloader and a root filesystem image. It builds root filesystems, not distributions, and its answer to most configuration changes is a clean rebuild.

**Why it exists.** [[Build the distribution, do not install one: why embedded Linux images are built from source]] needs a tool, and the simplest one is "download, configure, compile, install" for every package in dependency order. Buildroot does exactly that, with one Makefile per package. It stays small on purpose: no package manager, no compiler on the target.

**How it works.** `make menuconfig`, the same Kconfig front end as [[Configuring the kernel: Kconfig, defconfig, built-in against loadable modules]], writes a `.config`; `make savedefconfig` shrinks it to the non-default options you keep in git. Then make builds or imports the cross toolchain and builds each selected package. Headers and libraries go into the sysroot, runtime files into a target tree. Kernel and bootloader follow, then the images in `output/images/`. Stamp files remember finished steps, so a second make skips them. Your packages, board files and defconfigs can live outside the tree in a br2-external directory.

```mermaid
flowchart LR
  MC[make menuconfig] -->|writes| CFG[.config and defconfig]
  CFG -->|read by| MK[top-level Makefile]
  MK -->|builds or imports| TC[cross toolchain]
  TC -->|compiles| PK[one .mk per package]
  PK -->|headers and libraries| ST[staging sysroot]
  PK -->|stripped runtime files| TG[target tree]
  TG -->|packed into| IM[output/images]
```

**Where it breaks.** Buildroot does not work out what a configuration change invalidates. Enable a library and packages that could have used it are not rebuilt. Remove a package and its files stay in the target and the sysroot. Change the architecture or the toolchain and only `make clean all` is safe. Knowing when to rebuild is your job; the payoff is that a clean build is predictable. [[The Yocto Project, OpenEmbedded and Poky: what each name refers to]] makes the opposite trade: heavy machinery, but cached results and rebuilds of only what changed. And there are no binary packages: you ship whole images.

**Nearest thing you already know.** It is a release job that runs `rm -rf dist && make` from one config file: configuration in, artifact out, no cache to trust. The analogy breaks on time. A clean build takes tens of minutes or hours, so day to day you rebuild single packages, and Buildroot will not tell you what else that change should have rebuilt.

## Notes

Manual version 2026.08. Bootlin's slides add the release rhythm (a release every three months, one long-term release every two years) and the comparison with Yocto. Top-level parallel build exists but is marked experimental. The BitBake manual's history section says early Buildroot-based systems were neither scalable nor maintainable; that describes the embedded build landscape of the mid-2000s, not current Buildroot.

## Sources

- [Buildroot manual: about, quick start, toolchain, rebuilds, customization, FAQ, how it works](sources/embedded-linux/buildroot-manual-selected.md)
- [Bootlin: embedded system building tools, Buildroot against Yocto](sources/embedded-linux/bootlin-el-build-systems.md)
- [BitBake User Manual: overview and history](sources/embedded-linux/bitbake-manual-overview.md)
