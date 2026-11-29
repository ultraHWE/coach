---
slug: yocto-poky-and-openembedded
name: "The Yocto Project, OpenEmbedded and Poky: what each name refers to"
subjects: [embedded-linux]
kind: definition
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Build the distribution, do not install one: why embedded Linux images are built from source]]"]
causes: []
neighbour: ["[[Buildroot: a Makefile-driven image builder that rebuilds everything]]", "[[The board support package: vendor kernel, bootloader and layer, and the cost of a vendor fork]]", "[[Yocto layers and bbappend files: changing a recipe without forking it]]", "[[MACHINE, DISTRO and image recipes: the three axes of a Yocto build]]"]
same_principle: []
analogy:
  - target: "[[webpack, the shared loaders and plugins everyone uses with it, and create-react-app as a reference setup built from them]]"
    breaks_where: "an app made with a reference template ships, while Poky exists to be copied and replaced and is explicitly not a product; the Yocto Project is an organisation that releases, tests and documents, not code you run; and the shared core is maintained jointly by two organisations, so the names overlap in a way no single JavaScript project's do"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why there are several names and why they confuse: OpenEmbedded came first, with the 'Goal is to build custom Linux distributions for embedded devices', but at the time had 'no stable releases, limited/no documentation, difficult to use for products'; the Yocto Project was started later, by the Linux Foundation, with the 'Goal is to industrialize OpenEmbedded', which it does as an umbrella that 'Funds the development of OpenEmbedded, makes regular stable releases, QA effort, extensive documentation', including 'One Long Term Support release every 2 years, supported for 4 years'; because the two projects now share the same engine and core metadata, people say 'Yocto' for the whole stack, and a newcomer cannot tell which part to download, which to edit and which ships."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-build-systems.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'OpenEmbedded is the community recipe collection, the Yocto Project is the organisation that turned it into regular tested releases, and people say Yocto for all of it'"
  - id: c2
    slot: mechanism
    text: "Defines each name by its role: BitBake is 'The task executor and scheduler used by the OpenEmbedded build system to build images', the generic engine; the OpenEmbedded build system is 'The build system used by the Yocto Project, using Bitbake as the task executor', that is, the engine plus its metadata; OpenEmbedded-Core is 'metadata comprised of foundational recipes, classes, and associated files that are meant to be common among many different OpenEmbedded-derived systems', 'a curated subset of an original repository developed by the OpenEmbedded community'; a layer is 'A collection of related recipes' added on top of that core; and Poky is 'a reference embedded distribution and a reference test configuration', which 'is not a product level distro' but 'a good starting point for customization'; the name also covered a repository that 'used to be a repository containing the combination of BitBake, OpenEmbedded-Core (OE-Core), the meta-yocto repository and the Yocto Project documentation', while 'Newer releases now use bitbake-setup to clone and setup the initial OpenEmbedded Build System environment'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-ref-terms.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the traps in the names: Poky is a reference, so 'you cannot use it as a product “out of the box” in its current form', and a product defines its own distribution configuration; the project is hard to learn ('The Yocto Project has a steep learning curve and has many different ways to accomplish similar tasks'); the OpenEmbedded layer index 'contains more layers but they are less universally validated' than the Yocto Project Compatible list, so a layer's name says nothing about its quality; every layer must match the release series in use, and releases come 'on a six-month cycle predictably in October and April' with point releases only for 'The most recent two releases' besides long-term ones; and the setup itself moved, since 'the Poky repository is no longer updated as bitbake-setup became the preferred way of setting up the repositories', so guides that begin by cloning poky describe a superseded layout."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-overview-introducing.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is the full-scale form of [[Build the distribution, do not install one: why embedded Linux images are built from source]], since 'Yocto/OpenEmbedded generate a distribution' with binary packages, unlike the fixed root filesystem of [[Buildroot: a Makefile-driven image builder that rebuilds everything]]; the engine's model is [[BitBake recipes and tasks: the dependency graph from fetch to package]]; a product is assembled by stacking layers, since 'For your project, you will typically combine a number of public layers', through [[Yocto layers and bbappend files: changing a recipe without forking it]], with 'BSP layers, provided by HW vendors or the community' as the delivery form of [[The board support package: vendor kernel, bootloader and layer, and the cost of a vendor fork]]; and the build is then pointed along [[MACHINE, DISTRO and image recipes: the three axes of a Yocto build]], where Poky is just one possible DISTRO."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/bootlin-el-build-systems.md
    source_confidence: solid
  - id: m1
    text: "'Poky is the embedded Linux distribution you put on your product'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/yocto-overview-introducing.md
    source_confidence: solid
  - id: m2
    text: "'Yocto and OpenEmbedded are two competing build systems, and you pick one'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/yocto-overview-introducing.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A new hire is told 'we use Yocto', follows an old tutorial that clones a repository called poky, puts the company's application recipe straight into one of the core directories it contains, and ships the distribution configuration that came with it. Explain what each of those pieces really is, and what will go wrong at the next release upgrade."
  - lens: what_if
    text: "If the Yocto Project as an organisation stopped work tomorrow, which parts of the stack could a product team keep building with, who maintains each of them, and what would the team lose?"
  - lens: why_not
    text: "Why does the Yocto Project ship a reference distribution that its own documentation says not to use as a product, instead of shipping a production-ready one?"
---

# The Yocto Project, OpenEmbedded and Poky: what each name refers to

**In one breath.** Four names, one stack. BitBake is the engine that runs recipes, OpenEmbedded-Core is the shared core set of recipes, Poky is a reference distribution built from them, and the Yocto Project is the umbrella that releases, tests and documents the lot.

**Why it exists.** OpenEmbedded began as a community project for building custom embedded distributions, with no stable releases and little documentation. The Yocto Project came later to industrialize it: fund the work, cut regular releases, run QA, write the docs. The two now share the core, so people say "Yocto" for everything, and newcomers cannot tell what to download, what to edit and what ships.

**How it works.** BitBake parses recipes and configuration and runs their tasks; it is maintained on its own. OpenEmbedded-Core is a curated, continuously tested layer of foundation recipes and classes. On top you stack layers: community ones, a vendor's BSP layer, your own. Poky is one distribution configuration, there to show how a distribution is customized and to test the project. "The OpenEmbedded build system" means BitBake plus that metadata. It is [[Build the distribution, do not install one: why embedded Linux images are built from source]] at industrial scale; [[Buildroot: a Makefile-driven image builder that rebuilds everything]] is the small alternative.

```mermaid
flowchart TB
  YP[Yocto Project: releases, QA, docs] -->|co-maintains with OpenEmbedded| OEC[OpenEmbedded-Core: core recipes and classes]
  YP -->|ships as reference| POKY[Poky: a DISTRO config]
  BB[BitBake: task engine] -->|parses and runs| OEC
  L[BSP, community and own layers] -->|stacked on| OEC
  POKY -->|sets policy over| OEC
```

**Where it breaks.** Poky is not a product; ship your own distribution configuration. Never edit the core layers, or your changes vanish at the next upgrade. Layer quality varies, and every layer must match your release. Releases come every six months and only the latest two get fixes, besides long-term ones. And the setup changed: old guides clone one combined poky repository, which newer releases replaced with bitbake-setup.

**Nearest thing you already know.** It is webpack, the loaders and plugins everyone shares, and create-react-app as a reference setup built from them. The analogy stops at Poky: a CRA app ships, while Poky exists to be copied and replaced, and the Yocto Project is an organisation that releases things, not code you run.

## Notes

Release-dependent: from Whinlatter (5.3) the combined poky repository is no longer updated and bitbake-setup clones BitBake, OpenEmbedded-Core and meta-yocto separately; the poky repository is still updated for older maintained releases. The current documentation is for the 6.0 (Wrynose) series. Bootlin calls the poky layer "in practice not useful for real projects", which matches the Yocto documentation's own warning.

## Sources

- [Yocto Project terms: BitBake, OpenEmbedded build system, OE-Core, layer, Poky](sources/embedded-linux/yocto-ref-terms.md)
- [Yocto Project: introducing the Yocto Project (components, Poky, challenges)](sources/embedded-linux/yocto-overview-introducing.md)
- [Bootlin: Yocto Project and OpenEmbedded, public layers](sources/embedded-linux/bootlin-el-build-systems.md)
- [What I wish I'd known about Yocto Project](sources/embedded-linux/yocto-what-i-wish-id-known.md)
- [BitBake User Manual: overview and history](sources/embedded-linux/bitbake-manual-overview.md)
