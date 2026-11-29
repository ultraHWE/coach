---
slug: bitbake-recipes-and-tasks
name: "BitBake recipes and tasks: the dependency graph from fetch to package"
subjects: [embedded-linux]
kind: mechanism
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The Yocto Project, OpenEmbedded and Poky: what each name refers to]]"]
causes: []
neighbour: ["[[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]]"]
same_principle: []
analogy:
  - target: "[[A Turborepo or Nx task pipeline, where dependsOn ^build makes a package's build wait for its dependencies' builds and outputs are cached by input hash]]"
    breaks_where: "BitBake also builds the compiler it uses, splits each component into several installable packages, keeps a separate runtime dependency graph that decides what lands on the device, and gives each recipe a sysroot holding only what it declared, where a JavaScript build would quietly resolve an undeclared dependency hoisted into node_modules"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem a task engine solves: assembling an embedded distribution means hundreds of components, each needing its source fetched, unpacked, patched, configured, compiled, installed and packaged, some built for the target and some as native tools for the build machine, with build-time and runtime dependencies between them; BitBake's original goals were to 'Handle cross-compilation', to 'Handle inter-package dependencies (build time on target architecture, build time on native architecture, and runtime)', to 'Support running any number of tasks within a given package' and to 'Be self-contained, rather than tightly integrated into the build machine’s root filesystem', so it is 'a generic task execution engine' that runs shell and Python tasks in parallel 'within complex inter-task dependency constraints', driven by recipes rather than makefiles."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bitbake-manual-overview.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'each piece of software gets a recipe split into steps like download, patch, compile and package, and BitBake runs all the steps of all the recipes in the right order, many at once'"
  - id: c2
    slot: mechanism
    text: "Explains the graph: tasks are 'BitBake execution units that make up the steps that BitBake can run for a given recipe', declared with addtask and ordered with after and before ('addtask printdate after do_fetch before do_build'), so each recipe becomes a chain from fetch through unpack, patch, configure, compile and install to packaging and sysroot staging, with do_build as the default target; because 'BitBake handles dependencies at the task level', recipes are joined task to task: build dependencies through a deptask flag, so that 'the do_populate_sysroot task of each item in DEPENDS must complete before do_configure can execute', runtime dependencies through rdeptask, so that 'the do_packagedata task of each item in RDEPENDS must have completed before do_package_qa can execute', and an image through a recursive flag, so that packaging data of 'all recipes reachable (by way of dependencies) from the image recipe' exists before the root filesystem task runs; and nothing runs unless it is 'a direct or indirect dependency of some other task that is scheduled to run'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/bitbake-manual-syntax-tasks-dependencies.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where the model bites: a recipe sees only what it declared, so a library missing from its build dependencies is absent from its sysroot and configure either fails or silently builds without the feature; build-time and runtime dependencies are separate declarations, as the tasks-map example shows by requiring both 'Make sure that sayhello recipe DEPENDS on libhello' and 'Make sure that sayhello recipe RDEPENDS on libhello', because the program links against the library and 'It also depends on it at runtime as the shared library loader needs to find the library'; reruns follow inputs, since BitBake skips a task only if 'a stamp file with a matching input checksum exists for the task', and 'If any local file has been modified, the do_fetch task and all tasks that depend on it are re-executed'; one recipe yields several packages, but 'A given file can only ever be in one package'; and package post-install scripts are a trap, because scripts that fail on the build host 'are run on the target when the target system is first booted', which a read-only root filesystem cannot allow."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-overview-concepts-build-system.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: BitBake is the engine of [[The Yocto Project, OpenEmbedded and Poky: what each name refers to]]; the do_prepare_recipe_sysroot task 'Installs the files into the individual recipe specific sysroots' from the declared dependencies, which is [[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]] made per recipe and enforced; recipes come from layers and are changed without copying through [[Yocto layers and bbappend files: changing a recipe without forking it]]; the top of the graph is an image recipe whose root filesystem is built after packages are 'identified for installation into the image', steered by [[MACHINE, DISTRO and image recipes: the three axes of a Yocto build]]; do_populate_sysroot 'is a shared state (sstate) task, which means that the task can be accelerated through sstate use', the subject of [[The shared state cache: task signatures, rebuild avoidance and reproducible builds]]; and do_populate_lic 'Writes license information for the recipe that is collected later when the image is constructed', the input to [[Licence compliance in an image build: GPL obligations, manifests and what you ship]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-ref-tasks.md
    source_confidence: solid
  - id: m1
    text: "'adding a library to DEPENDS also installs that library on the device'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/yocto-ref-variables-machine-distro-image.md
    source_confidence: solid
  - id: m2
    text: "'BitBake builds one whole recipe after another, like running make in each source directory in turn'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/bitbake-manual-syntax-tasks-dependencies.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A new recipe for an application builds cleanly, but the program comes out without compression support even though the compression library is in the image; separately, a program from another new recipe built fine yet fails on the device with a missing shared library. Give the most likely cause of each and what in the recipes would fix them."
  - lens: what_if
    text: "If you edit one patch file applied by the recipe of a low-level library that many packages use, what does BitBake rerun on the next image build, and why does the change reach so far?"
  - lens: why_not
    text: "Why does BitBake schedule individual steps such as configure and compile across all recipes at once, instead of finishing each recipe completely before starting the next, as a script that runs make in each directory would?"
---

# BitBake recipes and tasks: the dependency graph from fetch to package

**In one breath.** A recipe is a small file saying where a component's source is and how to build it. BitBake turns every recipe into a chain of tasks, fetch to package, wires all the chains into one graph, and runs whatever is not already done, in parallel.

**Why it exists.** An image is hundreds of components. Each must be fetched, patched, configured, compiled, installed and packaged, some for the target and some as tools for the build machine, with build-time and runtime dependencies between them. Make knows files in one tree; this needs steps across packages, cross and native builds, and recipes shared between projects.

**How it works.** BitBake parses the configuration, the layers and every recipe, picks a provider and version for each name, and computes the task list. Each recipe gets the standard chain: fetch, unpack, patch, configure, compile, install into a holding directory, then split into packages and stage a subset into a sysroot. Dependencies join tasks, not recipes. `DEPENDS` makes your configure wait until each dependency has staged its sysroot. `RDEPENDS` records a runtime dependency in the package. An image waits for the packaging of everything it reaches. Ready tasks run in parallel threads.

```mermaid
flowchart LR
  F[do_fetch] -->|then| U[do_unpack]
  U -->|then| P[do_patch]
  P -->|then| C[do_configure]
  LIB[dependency's do_populate_sysroot] -->|DEPENDS gates| C
  C -->|then| K[do_compile]
  K -->|then| I[do_install into D]
  I -->|split by FILES| PK[do_package and package_write]
  I -->|subset staged| S[do_populate_sysroot]
  PK -->|installed by| R[image do_rootfs]
```

**Where it breaks.** A recipe sees only what it declared, the per-recipe form of [[Cross compiling for Linux: the toolchain triplet, the sysroot and host contamination]]. A library missing from `DEPENDS` is absent from its sysroot, so configure fails or silently drops a feature. Build and runtime dependencies are separate, though common library dependencies are detected for you. A task reruns when its input checksum changes, so one edited local file reruns everything after its fetch. A file belongs to only one package. And post-install scripts that cannot run on the build host run at first boot, which a read-only root forbids.

**Nearest thing you already know.** It is a Turborepo or Nx pipeline: `dependsOn: ["^build"]` makes a package wait for its dependencies, and outputs are cached by input hash. It stops because BitBake also builds its own compiler, splits each component into several packages, keeps a separate runtime graph, and gives each recipe a sysroot holding only what it declared, where a JavaScript build would quietly find a hoisted dependency.

## Notes

Task names, the default chain and the sysroot tasks are defined by the OpenEmbedded build system's classes; BitBake itself supplies the engine and a base class with basic fetch, unpack, compile and install tasks. Current releases unpack sources into UNPACKDIR (default `sources`) inside the recipe's work directory. Shell tasks leave a run script and a log per task under the recipe's temporary directory, the first place to look when one fails.

## Sources

- [BitBake User Manual: overview, goals, recipes, append files](sources/embedded-linux/bitbake-manual-overview.md)
- [BitBake User Manual: execution (parsing, providers, task list, signatures)](sources/embedded-linux/bitbake-manual-execution.md)
- [BitBake User Manual: tasks and dependencies](sources/embedded-linux/bitbake-manual-syntax-tasks-dependencies.md)
- [Yocto Project concepts: the BitBake tool, package splitting, image generation, tasks map](sources/embedded-linux/yocto-overview-concepts-build-system.md)
- [Yocto Project reference: tasks](sources/embedded-linux/yocto-ref-tasks.md)
- [Yocto Project variables: DEPENDS, RDEPENDS, PREFERRED_PROVIDER](sources/embedded-linux/yocto-ref-variables-machine-distro-image.md)
