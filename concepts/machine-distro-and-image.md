---
slug: machine-distro-and-image
name: "MACHINE, DISTRO and image recipes: the three axes of a Yocto build"
subjects: [embedded-linux]
kind: mechanism
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[BitBake recipes and tasks: the dependency graph from fetch to package]]", "[[Yocto layers and bbappend files: changing a recipe without forking it]]"]
causes: []
neighbour: ["[[The board support package: vendor kernel, bootloader and layer, and the cost of a vendor fork]]", "[[The device tree: describing hardware the kernel cannot discover]]", "[[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]]", "[[PID 1: systemd units, dependencies and restarts, or BusyBox init on a small system]]"]
same_principle: ["[[Abstraction layers: hardware, boot, OS, application]]"]
analogy:
  - target: "[[A Docker build with a target --platform, a company base image that carries the shared policies, and the app's own Dockerfile listing what to install]]"
    breaks_where: "the three axes interact: distribution policy such as the C library or init system changes how every package is compiled, not only what is installed; a feature appears only when both the board and the policy enable it; and switching the board rebuilds the machine-specific packages while sharing the generic ones, where a platform flag is a single switch over one build"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why a Yocto build is split into three independent choices: a product line has several boards, a few policies and several images (production, factory test, development), and mixing them multiplies configurations; the build system therefore takes three kinds of layer input, 'Machine BSP Configuration' that is 'specific to a particular target architecture', 'Policy Configuration' providing 'top-level or general policies for the images or SDKs being built for a particular distribution', and 'Software layers containing user-supplied recipe files, patches, and append files', selected by 'Target Machine Selection: Controlled by the MACHINE variable' and 'Distribution Policy: Controlled by the DISTRO variable', with the image chosen as the build target; 'Isolating hardware-specific configurations allows you to share other metadata', so a new board is a new MACHINE and a debug build is a different image recipe, not a new project."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-overview-concepts-build-system.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'one setting says which board, one says which house rules, and the recipe you build says which programs go on it, so you can mix and match them'"
  - id: c2
    slot: mechanism
    text: "Explains how each axis takes effect: MACHINE 'corresponds to a machine configuration file of the same name, through which machine-specific configurations are set' (kernel provider, CPU tune, device trees, bootloader, image formats); DISTRO 'corresponds to a distribution configuration file whose root name is the same as the variable’s argument', which sets policy such as the init manager (INIT_MANAGER 'Specifies the system init manager to use') and DISTRO_FEATURES, each of which is usually 'translated to the appropriate option supplied to the configure script' of every recipe that supports it; features needed on both sides are the 'hardware features that are enabled in both MACHINE_FEATURES and DISTRO_FEATURES'; the image is a recipe whose IMAGE_INSTALL is 'Used by recipes to specify the packages to install into an image through the image class', with IMAGE_FEATURES as 'The primary list of features to include in an image'; machine and distro names enter OVERRIDES ('The default value of OVERRIDES includes the values of the CLASSOVERRIDE, MACHINEOVERRIDES, and DISTROOVERRIDES variables'), so any recipe can be specialised per board or per distribution; and a recipe whose output depends on the board must say so, setting its package architecture to the machine when its 'output packages are built specific to the target machine rather than generally for the architecture of the machine'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-ref-variables-machine-distro-image.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where the axes stop being independent and the usual mistakes: machine and distro features 'combine to work out which kernel modules, utilities, and other packages to include', and 'some machine features might not be included if the distribution itself does not support them'; 'DISTRO_FEATURES is normally independent of kernel configuration', so a distro feature that needs kernel support needs a kernel configuration change too; 'Features do not have a one-to-one correspondence to packages', since a feature can change how recipes are built rather than what is installed; and in practice teams pile product settings and package additions into the build directory's local.conf, which applies to every image built there and lives outside version-controlled layers, when policy belongs in their own distribution file and contents in their own image recipe rather than an append to a shipped one."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-ref-features.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: machine files live in a BSP layer reached through [[Yocto layers and bbappend files: changing a recipe without forking it]], and 'These filenames correspond to the values to which users have set the MACHINE variable'; the machine file is where [[The board support package: vendor kernel, bootloader and layer, and the cost of a vendor fork]] becomes concrete, since the machine files 'bind together all the information contained elsewhere in the BSP', naming among other things the device trees of [[The device tree: describing hardware the kernel cannot discover]] ('The names of the generated Linux kernel device trees (i.e. the *.dtb) files') and the boot loader stages of [[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]] ('Defines the Secondary Program Loader (SPL) binary type'); the init system of [[PID 1: systemd units, dependencies and restarts, or BusyBox init on a small system]] is a distro decision; the image recipe is the top target of [[BitBake recipes and tasks: the dependency graph from fetch to package]]; and the split mirrors [[Abstraction layers: hardware, boot, OS, application]], board description, operating-system policy and application content each changing without the others."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-bsp-guide.md
    source_confidence: solid
  - id: m1
    text: "'listing a feature in MACHINE_FEATURES is enough to get that hardware supported in the image'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/yocto-ref-features.md
    source_confidence: solid
  - id: m2
    text: "'adding a package to IMAGE_INSTALL in local.conf affects only the image you are building'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/yocto-dev-customizing-images.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A team builds one product for two boards and has added Bluetooth support, the systemd init system and an SSH server for debugging as lines in local.conf. The release image for the second board turns out to contain the SSH server, and Bluetooth is missing on the first board even though its hardware has it. Explain where each of those settings should live and why each symptom appeared."
  - lens: what_if
    text: "If you change only the board setting from one board to another with the same CPU and build the same image again, what has to be rebuilt, what can be reused, and why?"
  - lens: why_not
    text: "Why not describe the board, the distribution policy and the list of applications together in one product configuration file, instead of splitting them across a machine file, a distro file and an image recipe?"
---

# MACHINE, DISTRO and image recipes: the three axes of a Yocto build

**In one breath.** Every Yocto build answers three questions. MACHINE: which board, so which kernel, device trees, bootloader and CPU tuning. DISTRO: which policy, so which C library, init system and features every package is built with. The image recipe: which packages go into this root filesystem.

**Why it exists.** A product line has several boards, a few policies and several images: production, factory test, development. Mix them and every combination is a configuration to maintain. Split them and a new board is one variable, a debug build is another recipe. It is [[Abstraction layers: hardware, boot, OS, application]] applied to build configuration.

**How it works.** `MACHINE = "myboard"` loads `conf/machine/myboard.conf` from a BSP layer, the file where [[The board support package: vendor kernel, bootloader and layer, and the cost of a vendor fork]] picks the kernel, the tune, the device trees and the bootloader. `DISTRO` loads `conf/distro/<name>.conf`, which sets the init manager, the C library and `DISTRO_FEATURES`; those features become configure options in every recipe that supports them. The image is an ordinary recipe listing packages and image features; `bitbake my-image` builds it. Machine and distro names also become overrides, so any recipe can say "only on this board".

```mermaid
flowchart LR
  M[MACHINE] -->|loads machine .conf| HW[kernel, device trees, bootloader, tune]
  D[DISTRO] -->|loads distro .conf| POL[libc, init manager, DISTRO_FEATURES]
  I[image recipe] -->|IMAGE_INSTALL and IMAGE_FEATURES| PKG[package list]
  HW -->|shapes| B[every recipe's build]
  POL -->|shapes| B
  B -->|produces packages for| R[root filesystem image]
  PKG -->|selects contents of| R
```

**Where it breaks.** The axes are not independent. A feature like Bluetooth lands only if the machine has it and the distro allows it, and distro features never touch the kernel configuration. Machine-specific packages rebuild per board; generic ones are shared. The classic mistake is piling settings into `local.conf`: they apply to every image built there and live outside version control. Policy belongs in your own distro file, contents in your own image recipe, not an append to someone else's.

**Nearest thing you already know.** It is a Docker build with a `--platform`, a company base image carrying the policies, and the app's Dockerfile listing what to install. The analogy breaks because the axes interact: distro policy changes how every package is compiled, not just what ships, and a feature appears only when board and policy both allow it.

## Notes

Current releases can also set MACHINE and DISTRO through configuration fragments (`bitbake-config-build enable-fragment machine/<name>`), besides local.conf. Poky defaults to SysVinit; INIT_MANAGER can select systemd or BusyBox init with mdev. The Yocto guidance is to create your own distribution once local.conf grows beyond paths and local settings, and to write your own image recipe rather than appending to a shipped one.

## Sources

- [Yocto Project concepts: user configuration; machine, distro and software layers](sources/embedded-linux/yocto-overview-concepts-build-system.md)
- [Yocto Project variables: MACHINE, DISTRO, DISTRO_FEATURES, INIT_MANAGER, IMAGE_INSTALL, OVERRIDES](sources/embedded-linux/yocto-ref-variables-machine-distro-image.md)
- [Yocto Project reference: features](sources/embedded-linux/yocto-ref-features.md)
- [Yocto Project BSP Developer's Guide: machine configuration](sources/embedded-linux/yocto-bsp-guide.md)
- [Yocto Project Development Tasks Manual: customizing images](sources/embedded-linux/yocto-dev-customizing-images.md)
- [Yocto Project reference: images](sources/embedded-linux/yocto-ref-images.md)
- [Transitioning to a custom environment for systems development](sources/embedded-linux/yocto-transitioning-to-a-custom-environment.md)
- [What I wish I'd known about Yocto Project](sources/embedded-linux/yocto-what-i-wish-id-known.md)
