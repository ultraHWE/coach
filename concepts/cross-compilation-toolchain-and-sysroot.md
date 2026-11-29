---
slug: cross-compilation-toolchain-and-sysroot
name: "Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination"
subjects: [embedded-linux]
kind: mechanism
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The cross toolchain and the linker script as the placement of code and data]]"]
causes: []
neighbour: ["[[User space and kernel space: the MMU boundary and system calls]]"]
same_principle: []
analogy:
  - target: "[[Building a native Node.js addon on a Mac for an AWS Lambda that runs Amazon Linux]]"
    breaks_where: "there you can usually run the target's own image under emulation and build natively inside it, so the target's libraries are simply present; a cross compiler never runs target code, so every package's build must be told explicitly where the target's headers and libraries are, and a build that quietly used the laptop's files is not rejected at install time but fails, or behaves differently, on the device"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why embedded Linux software is built with a separate cross toolchain rather than the workstation's own compiler: for embedded work it is 'usually impossible or not interesting to use a native toolchain', since 'The target is too restricted in terms of storage and/or memory', is far slower than the workstation and should not carry development tools, so cross toolchains 'run on your workstation but generate code for your target'; and explains why that is a different tool rather than a compiler flag: GNU gcc and binutils 'can only be compiled for a specific target architecture at a time', and 'The choice of the C standard library must be made at cross-compiling toolchain generation time', which is what the tuple in the tool names records (architecture, optional vendor, operating system, then ABI or C library, as in arm-linux-gnueabihf), used 'as a prefix of cross-compilation tools, to differentiate them from the native toolchain'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-cross-compiling-toolchains.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the board is too small to compile on, so your laptop runs a compiler that makes ARM programs, and its name says exactly which kind of ARM Linux it builds for'"
  - id: c2
    slot: mechanism
    text: "Explains what the toolchain contains and how the sysroot makes it target-aware: binutils, gcc, a C library and the kernel headers, built in bootstrap order because the final compiler needs the target's C library and building that library needs a compiler, so a stripped-down first-stage compiler builds the C library and the final compiler is built against it; the C library and kernel headers are installed into a sysroot, a directory laid out like the target's filesystem, and the --sysroot option tells the compiler to 'Use dir as the logical root directory for headers and libraries', so where it would normally look in /usr/include and /usr/lib 'it instead searches dir/usr/include and dir/usr/lib' (a toolchain configured with a built-in sysroot does this by default); every library built for the target is then staged into the same tree so that later packages compile and link against it, while the files meant for the device are installed with a prefix naming where they will run on the target and a DESTDIR naming where they land on the build machine."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/gcc-directory-options.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains host contamination and the mismatches that compile cleanly but fail on the device: build scripts written for native builds probe the host, so a configure log can show that 'paths on the host were searched for files, which is not appropriate when cross-compiling', library config scripts and pkg-config files hand out host flags such as -I/usr/include and -L/usr/lib unless rewritten or prefixed with the sysroot, and build paths leak into outputs, which 'not only leaks build system configuration into the target, but also hinders binary reproducibility'; files can even carry the build user's ownership, although 'target IDs are independent from host IDs'; build systems answer with checks and fences, from an ELF check on architecture, bit size and endianness ('The test could indicate that the wrong compiler or compiler options have been used') to a filtered list of host tools and wrapped compilers; and two version rules bound the toolchain: its kernel headers must be no newer than the kernel the device runs, because newer headers let the C library use interfaces that kernel lacks, and all binaries on a system must share one ABI, so hard-float and soft-float builds do not mix."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-ref-qa-checks.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is the Linux form of [[The cross toolchain and the linker script as the placement of code and data]], where the toolchain carries a Linux-ready C library and the operating-system field of the tuple says linux rather than none, so the target is described by a sysroot instead of a memory map; the kernel headers in the sysroot are the system-call interface of [[User space and kernel space: the MMU boundary and system calls]]; [[Build the distribution, do not install one: why embedded Linux images are built from source]] and [[Buildroot: a Makefile-driven image builder that rebuilds everything]] exist largely to build this toolchain and keep every package inside it; [[BitBake recipes and tasks: the dependency graph from fetch to package]] narrows the sysroot per recipe, since in Yocto 'each recipe has two sysroots', a target one with the target libraries and headers and a native one with host tools, filled only from declared dependencies, the toolchain itself being 'A toolchain only used by and within BitBake'; and [[The Yocto SDK and devtool: building applications against the image without the whole build]] hands application developers 'A relocatable toolchain used outside of BitBake by developers'."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-ref-terms.md
    source_confidence: solid
  - id: m1
    text: "'if it compiles with the right cross compiler, it will run on the target'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/yocto-ref-qa-checks.md
    source_confidence: solid
  - id: m2
    text: "'the sysroot is the root filesystem that gets flashed to the device'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/buildroot-manual-selected.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "An application cross-compiled on a developer's laptop links without errors and the binary is ARM, yet on the device it refuses to start because of a missing shared library that the laptop has, and the same source built on the CI machine produces a binary that does start. Walk through what most likely happened during configure and link, and what in the build could have caught it before the device did."
  - lens: what_if
    text: "If the toolchain had been built with kernel headers from a newer kernel than the one the device actually runs, which programs would still work, which would fail, and why is the opposite mismatch harmless?"
  - lens: why_not
    text: "Why not compile everything natively on the device itself, which would remove any question of which headers and libraries the compiler is using?"
---

# Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination

**In one breath.** You build on an x86 laptop with a compiler that emits ARM code, and you point it at a sysroot: a directory laid out like the device's filesystem, holding the device's headers and libraries. Nearly every bug here is the build quietly reaching for the laptop's files instead.

**Why it exists.** The device is too small and too slow to compile its own software, so you build elsewhere. But a GNU compiler targets one architecture, one ABI and one C library, fixed when the compiler itself was built. The tuple in its name records them: `arm-linux-gnueabihf-gcc` is ARM, Linux, glibc, hard float. Firmware has the same split ([[The cross toolchain and the linker script as the placement of code and data]]), but here the target is a filesystem.

**How it works.** A cross toolchain is binutils, gcc, a C library and the kernel headers, built in bootstrap order because the compiler and the C library each need the other. The C library and the headers land in the sysroot, and `--sysroot` makes the compiler search there instead of `/usr/include` and `/usr/lib`. Each library you build is staged into that sysroot so the next package can link against it. Files for the device go to a separate tree: prefix says where they will live on the target, DESTDIR where they sit on the build machine.

```mermaid
flowchart LR
  SRC[Source code] -->|compiled by| CC[arm-linux-gnueabihf-gcc on x86]
  SYS[Sysroot: target headers and libraries] -->|searched via --sysroot| CC
  HOST[Host /usr/include and /usr/lib] -.->|must never be used| CC
  CC -->|ARM binaries| DEST[DESTDIR staging tree]
  DEST -->|libraries staged back into| SYS
  DEST -->|stripped copy becomes| ROOTFS[Target root filesystem]
```

**Where it breaks.** Build scripts assume a native build, so they probe the host. A configure script finds the laptop's OpenSSL; a `foo-config` script or a pkg-config file hands out `-L/usr/lib`. The result compiles, then fails on the device or differs between build machines. That is host contamination; build systems fight it with QA checks and filtered host tools. Kernel headers must be no newer than the device's kernel, the interface of [[User space and kernel space: the MMU boundary and system calls]]. And the sysroot is not the root filesystem: it is full of headers and unstripped libraries.

**Nearest thing you already know.** It is like building a native Node addon on a Mac for a Lambda on Amazon Linux: build against the target's libraries, not yours. The analogy stops because there you can usually run the target image under emulation and build inside it; a cross compiler never runs target code, so every package must be told where the target's files are, and a mistake only shows on the device.

## Notes

Toolchain components, the tuple, the C library choice at toolchain build time and the kernel-header compatibility rule agree across Bootlin's slides, the Buildroot manual and crosstool-NG; the sysroot definition across GCC, the Yocto glossary and Bootlin. Buildroot refuses Yocto SDKs and the distribution's own gcc as external toolchains because they are not pure toolchains. LLVM tools can target several architectures from one binary, unlike GNU gcc and binutils. Yocto bootstraps its own gcc-cross inside the build rather than using a downloaded one.

## Sources

- [Bootlin: cross-compiling toolchains; prefix, DESTDIR and pkg-config](sources/embedded-linux/bootlin-el-cross-compiling-toolchains.md)
- [GCC: options for directory search (--sysroot)](sources/embedded-linux/gcc-directory-options.md)
- [GCC: host, build and target; --with-sysroot](sources/embedded-linux/gcc-install-configure.md)
- [crosstool-NG: toolchain types](sources/embedded-linux/crosstool-ng-toolchain-types.md)
- [crosstool-NG: how a toolchain is constructed](sources/embedded-linux/crosstool-ng-toolchain-construction.md)
- [Buildroot manual: cross-compilation toolchain, output directories, config scripts](sources/embedded-linux/buildroot-manual-selected.md)
- [Yocto Project terms: cross-development toolchain, sysroot](sources/embedded-linux/yocto-ref-terms.md)
- [Yocto Project QA checks: arch, buildpaths, configure-unsafe, host-user-contaminated](sources/embedded-linux/yocto-ref-qa-checks.md)
- [Yocto Project variables: HOSTTOOLS, TARGET_SYS, TARGET_PREFIX](sources/embedded-linux/yocto-ref-variables-machine-distro-image.md)
- [Yocto Project concepts: cross-development toolchain generation](sources/embedded-linux/yocto-overview-concepts-build-system.md)
