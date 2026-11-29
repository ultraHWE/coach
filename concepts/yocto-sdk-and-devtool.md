---
slug: yocto-sdk-and-devtool
name: "The Yocto SDK and devtool: building applications against the image without the whole build"
subjects: [embedded-linux]
kind: tool
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[MACHINE, DISTRO and image recipes: the three axes of a Yocto build]]", "[[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]]"]
causes: []
neighbour: ["[[Yocto layers and bbappend files: changing a recipe without forking it]]", "[[Debugging on target: serial console, kernel log, gdbserver, ftrace and perf]]"]
same_principle: []
analogy:
  - target: "[[Publishing a client SDK and a dev container pinned to the production base image, so nobody has to build the platform]]"
    breaks_where: "a dev container runs on the developer's own CPU architecture and anything can be installed into it on demand; the Yocto SDK is a cross toolchain plus a frozen copy of one image's sysroot for another architecture, so it goes stale the moment the image changes, cannot run what it builds without an emulator or a board, and simply lacks any library the image does not contain"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: an application has to be compiled against exactly the headers and libraries of the image it will run on, yet application developers should not have to run the distribution build; the SDK solves this by packaging a cross toolchain with 'Libraries, Headers, and Symbols' that 'match the image against which the SDK was built' and an environment setup script, and the manual's point is that 'the machine that has the SDK installed does not have to be associated with the machine that has the Yocto Project installed', so a developer compiles and tests on their own machine and hands the result back for integration into the image."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-sdk-overview.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the build hands app developers a kit made from the exact image, a compiler for the board plus the board's own libraries, so they can build on their laptop without the big build'"
  - id: c2
    slot: mechanism
    text: "Explains how the standard SDK is made and why it works: it is generated from an image recipe (bitbake -c populate_sdk imagename), and the task 'handles two parts: a target part and a host part', the host part being the toolchain that runs on the developer's machine and the target part the libraries and headers built for the board; the SDK binaries are 'linked against their own copy of libc', with the dynamic loader path set at install time, so the toolchain does not depend on the host distribution; sourcing the environment script sets CC, LD and the other variables with the target's options, and while one toolchain can serve several boards of an architecture, 'every target still needs its own sysroot because those binaries are target-specific'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-sdk-overview.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the devtool loop of the extensible SDK: devtool works in a workspace layer; devtool add creates a recipe for source you already have, and 'The .bbappend file is created to point to the external source tree'; devtool modify extracts an existing recipe's source, makes it a git repository and 'applies any patches from the recipe as commits on top'; devtool build is 'equivalent to the bitbake -c populate_sysroot command'; devtool deploy-target copies 'all files installed during the do_install task' to a running board over SSH; and devtool finish, 'roughly equivalent to the devtool update-recipe command followed by the devtool reset command', turns the committed changes into patches or a recipe in a real layer, which is how the developer's work re-enters the image build."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-devtool-reference.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the limits: deploy-target copies only the recipe's own files and 'does not deploy the packages (e.g. libraries) on which your new application depends', so an application that links a library missing from the board fails at run time, and the manual says plainly that it 'is for development only' and must never update a production image, because a production image has to come out of the build to be reproducible and updatable; devtool reset 'deletes the recipe and the append file', so work not finished into a layer is lost to the build; and the SDK is a snapshot of one image, so a standard SDK goes stale whenever the image's libraries change and has to be rebuilt and redistributed, while the extensible SDK can update itself and install prebuilt items from the provider's shared state at the price of a much larger download."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-devtool-reference.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: the SDK packages the toolchain and sysroot of [[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]], and 'The cross-toolchain works with a matching target sysroot'; it is built per image and per machine, one point on the axes of [[MACHINE, DISTRO and image recipes: the three axes of a Yocto build]]; the extensible SDK is constructed from [[The shared state cache: task signatures, rebuild avoidance and reproducible builds]] (the manual's comparison table gives its construction as shared state, against packages for the standard SDK); the devtool workspace is a layer of bbappend files, the mechanism of [[Yocto layers and bbappend files: changing a recipe without forking it]]; and the SDK's cross-debugger with gdbserver on the board is the application end of [[Debugging on target: serial console, kernel log, gdbserver, ftrace and perf]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-sdk-overview.md
    source_confidence: solid
  - id: m1
    text: "'one SDK per CPU architecture serves every image built for that architecture, because the sysroot is generic'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/yocto-sdk-overview.md
    source_confidence: solid
  - id: m2
    text: "'devtool deploy-target is a quick way to update devices in the field without rebuilding the image'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/yocto-devtool-reference.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "An application developer builds against the SDK they installed three months ago and copies the binary to a board running last week's image; at start-up it fails with an undefined symbol from a library it links against. What happened, and what should the team change in how it hands out the SDK?"
  - lens: what_if
    text: "If your team gave application developers a copy of the full build directory instead of an SDK installer, what would they gain, and what would it cost them and you?"
  - lens: why_not
    text: "Why not set up an application developer's laptop with the board distribution's compiler and development libraries from a package manager, the way you would set up a desktop project?"
---

# The Yocto SDK and devtool: building applications against the image without the whole build

**In one breath.** The SDK is an installer the build makes from one image: a cross compiler plus that image's own headers and libraries. App developers build on a laptop without ever running the full build, and devtool turns their work back into recipes.

**Why it exists.** An application must compile against exactly what is on the device: the same library versions, the same flags. Making every app developer run the whole distribution build means hours of setup and a build server on every desk. The SDK cuts that out. Install it anywhere, source one script, and the compiler points at the right sysroot, as in [[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]].

**How it works.** The SDK is generated from an image recipe, so it is tied to one point of [[MACHINE, DISTRO and image recipes: the three axes of a Yocto build]]. It has two halves: the toolchain that runs on the laptop, and the libraries and headers built for the board. The toolchain carries its own C library, so it does not care which Linux the laptop runs. The extensible SDK also wraps a small build system, filled from [[The shared state cache: task signatures, rebuild avoidance and reproducible builds]]. Its devtool command creates a recipe for your code, or pulls an existing recipe's source into a git tree with the patches as commits. It builds that, copies the result to a board over SSH, and finally writes your commits back as patches in your own layer, the way [[Yocto layers and bbappend files: changing a recipe without forking it]] expects.

```mermaid
flowchart LR
  IMG[Image recipe] -->|populate_sdk| SDK[SDK installer]
  SDK -->|install and source the script| DEV[Developer laptop]
  DEV -->|devtool add or modify| WS[Workspace layer and git tree]
  WS -->|devtool build| OUT[Build output]
  OUT -->|devtool deploy-target over SSH| BRD[Board]
  WS -->|devtool finish| LYR[Your layer: recipe and patches]
  LYR -->|next full build| IMG
```

**Where it breaks.** The SDK is a snapshot of one image. Change the image and the standard SDK is stale until you rebuild and hand it out again; the extensible one can update itself but is far bigger. Deploying to a board copies only your files, not the libraries they need. It is for development only: production images always come from the build. And resetting a devtool recipe before finishing it deletes the recipe.

**Nearest thing you already know.** It is a client SDK plus a dev container pinned to the production base image, so nobody builds the platform. The analogy stops at the CPU: a dev container runs your architecture and installs anything on demand, while the SDK cross-compiles against a frozen sysroot, so a library the image lacks is simply not there.

## Notes

The standard SDK is built with `bitbake -c populate_sdk <image>`, the extensible one with `populate_sdk_ext`; the eSDK can also be set up directly inside a build directory instead of from an installer. The manual's comparison gives the standard SDK at about a hundred megabytes and the extensible one at a gigabyte or more (less in its minimal form). `devtool ide-sdk` generates an IDE configuration with remote debugging through gdbserver, see [[Debugging on target: serial console, kernel log, gdbserver, ftrace and perf]]. QEMU is not part of the SDK but is the usual way to run its output without a board.

## Sources

- [Yocto SDK manual introduction; Overview and Concepts Manual on SDK generation](sources/embedded-linux/yocto-sdk-overview.md)
- [Yocto SDK manual: Using the Extensible SDK](sources/embedded-linux/yocto-sdk-manual-extensible.md)
- [Yocto Reference Manual: devtool Quick Reference](sources/embedded-linux/yocto-devtool-reference.md)
