---
slug: build-the-distribution-from-source
name: "Build the distribution, do not install one: why embedded Linux images are built from source"
subjects: [embedded-linux]
kind: principle
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]]"]
causes: []
neighbour: ["[[Licence compliance in an image build: GPL obligations, manifests and what you ship]]", "[[The shared state cache: task signatures, rebuild avoidance and reproducible builds]]", "[[A/B system updates on Linux: SWUpdate, RAUC and Mender, the boot counter and rollback]]", "[[Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence]]", "[[Nvidia Jetson Orin NX as a system-on-module]]"]
same_principle: []
analogy:
  - target: "[[A Docker image built FROM scratch with pinned sources, instead of apt-get install on a stock Ubuntu base image]]"
    breaks_where: "a container borrows the host's kernel and usually a distribution's prebuilt binaries, and its base image is patched by someone else; the embedded image carries its own kernel and bootloader, is cross-compiled for one board, is flashed to storage rather than pulled by a runtime, and nobody upstream patches it for you: building the distribution makes you its security maintainer"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem the principle answers: an embedded device is a product with a fixed function on small hardware (Buildroot 'mostly targets small or very small target hardware with limited resource onboard'), so a general-purpose distribution's size and generic builds are a cost rather than a convenience; and above all a fleet whose devices install and upgrade packages one by one drifts, because when binary packages are used 'the system can be partially upgraded', which creates 'an enormous number of possible combinations of package versions' that would each need testing before reaching a device, whereas upgrading 'the entire root filesystem image at once' means the deployed image is 'guaranteed to really be the one that has been tested and validated', which is why that project calls binary packages, for most embedded systems, 'not necessary, and potentially harmful'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/buildroot-manual-selected.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a gadget should run one exact, tested set of software, and if every unit updates its own packages you soon have thousands of different gadgets nobody has tested'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism of building rather than installing: the developer specifies 'architecture, policies, patches and configuration details', and the build system fetches upstream sources, patches them, cross-compiles and packages each component, then generates the root filesystem image and an SDK, so the product is defined by configuration and recipes kept in version control rather than by the state of a machine; only the requested parts go in ('You only add the feature support or packages that you absolutely need for the device', which is the contrast the Yocto documentation draws with a full Linux distribution); because dependencies are explicit the output is repeatable, the Yocto Project reporting 'very high percentages of binary reproducibility', and the build can emit 'a license manifest' of what ships; and the consequence for change is that 'you must modify your configuration and rebuild to add additional packages' instead of installing them on the target."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-overview-introducing.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the costs and where the principle bends: a binary distribution stays 'Easy to create and extend', with an 'Extensive set of packages' and 'Usually excellent security maintenance', while an embedded build system is 'Not as easy as a binary distribution' and costs 'Build time', so by building you take on a distribution maintainer's job, including tracking security fixes for every component you ship once your build system's release stops providing them; building everything by hand instead brings 'Dependency hell' and 'Lack of reproducibility'; and the line is not absolute, since some builders assemble an image from Debian's binary packages and compile only the product's own software, and a build system can still publish runtime package feeds for teams that accept partial upgrades."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-build-systems.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: the build rests on [[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]], since every component is built by a toolchain the build system makes or imports; [[Buildroot: a Makefile-driven image builder that rebuilds everything]] and [[The Yocto Project, OpenEmbedded and Poky: what each name refers to]] are two implementations, a fixed root filesystem against a distribution generator; the build time it costs is what [[The shared state cache: task signatures, rebuild avoidance and reproducible builds]] attacks ('Yocto Project accomplishes this through its Shared State Cache (sstate) scheme'); the manifest it produces feeds [[Licence compliance in an image build: GPL obligations, manifests and what you ship]]; the whole image as the unit of release is what [[A/B system updates on Linux: SWUpdate, RAUC and Mender, the boot counter and rollback]] installs; and the opposite choice shows in [[Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence]], where a ROS distribution is pinned to one Ubuntu release, and in vendor stacks such as the one for [[Nvidia Jetson Orin NX as a system-on-module]], which ship an Ubuntu-based binary distribution."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-overview-introducing.md
    source_confidence: solid
  - id: m1
    text: "'building the image from source means compiling the software on the device'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/bootlin-el-build-systems.md
    source_confidence: solid
  - id: m2
    text: "'compiling every component from source makes builds less reproducible than installing binary packages'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/bootlin-el-build-systems.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A team ships a robot computer running a stock desktop distribution and lets every unit update its own packages from the internet. Six months later the units run dozens of different package combinations, a library update has broken the camera on some of them, and nobody can recreate the image that shipped in spring. Explain what went wrong in the way the software was assembled and released, what a different approach would have fixed, and what it would have cost."
  - lens: what_if
    text: "If a binary distribution offered packages already built for your exact board and stripped to the size you need, which reasons for building the image from source would remain, and which would disappear?"
  - lens: why_not
    text: "Why not let each device install and upgrade individual packages, the way a server does, instead of replacing the whole root filesystem with a new image on every update?"
---

# Build the distribution, do not install one: why embedded Linux images are built from source

**In one breath.** On a device you do not install a distribution and then customize it; you build one. A build system fetches every component's source, cross-compiles exactly what the product needs, and outputs one image that is the thing you test and ship.

**Why it exists.** A desktop distribution is easy to start from and well maintained, but it is big, built for generic hardware, often missing your architecture, and has no clean way to produce a flashable image. Worse, let each device upgrade package by package and the fleet drifts into combinations nobody tested. Building everything by hand is the other extreme: dependency hell and builds nobody can repeat.

**How it works.** You write down the architecture, the configuration, the patches and what to include. The build system downloads the upstream sources, patches them, and cross-compiles each one in dependency order with a toolchain it controls, the one from [[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]]. Out come the kernel, the bootloader and a root filesystem image with only what you asked for. Pinned inputs mean the same configuration rebuilds the same image, and the build can list every package and licence inside it. Updating a device means replacing the whole image with the next tested one.

**Where it breaks.** You pay in build time and in learning curve; the first build takes hours, which is why caches like [[The shared state cache: task signatures, rebuild avoidance and reproducible builds]] exist. You also become the distribution. A binary distro's security team patches its packages for you; here you track the fixes yourself. Adding a package means changing the configuration and rebuilding, not running apt on the device. And it is not all or nothing: some tools assemble an image from Debian's binary packages and build only your own code.

**Nearest thing you already know.** It is a Docker image built FROM scratch with pinned sources, instead of `apt-get install` on a stock Ubuntu base: one immutable artifact per release. It stops at the edges. A container borrows the host's kernel and someone else's binaries; this image carries its own kernel and bootloader, is compiled for one board, and nobody upstream patches it for you.

## Notes

Bootlin's comparison of the three approaches (by hand, binary distribution, build system), Buildroot's position statement on binary packages and the Yocto Project's feature list agree on the trade. They differ on packages: Yocto produces package feeds and supports runtime package management if you include it, while Buildroot refuses binary packages entirely. Isar is an example of the middle path, building Debian-based root filesystems from apt repositories plus custom packages. Yocto releases receive point releases for a limited window (the two most recent releases, LTS releases for at least four years), after which security fixes are the product team's.

## Sources

- [Bootlin: embedded system building tools, approaches, Buildroot, Yocto](sources/embedded-linux/bootlin-el-build-systems.md)
- [Buildroot manual: FAQ on binary packages and on-target compilers](sources/embedded-linux/buildroot-manual-selected.md)
- [Yocto Project: introducing the Yocto Project (features, challenges, workflow)](sources/embedded-linux/yocto-overview-introducing.md)
- [Isar user manual: introduction and how Isar works](sources/embedded-linux/isar-user-manual.md)
- [Reproducible Builds: definitions](sources/embedded-linux/reproducible-builds-definition.md)
- [Yocto Project terms: LTS, SBOM](sources/embedded-linux/yocto-ref-terms.md)
