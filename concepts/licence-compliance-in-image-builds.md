---
slug: licence-compliance-in-image-builds
name: "Licence compliance in an image build: GPL obligations, manifests and what you ship"
subjects: [embedded-linux]
kind: trade_off
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[BitBake recipes and tasks: the dependency graph from fetch to package]]"]
causes: []
neighbour: ["[[Build the distribution, do not install one: why embedded Linux images are built from source]]", "[[Buildroot: a Makefile-driven image builder that rebuilds everything]]", "[[Yocto layers and bbappend files: changing a recipe without forking it]]", "[[Verified boot on Linux: a signed chain from ROM to kernel, and dm-verity for the root filesystem]]"]
same_principle: []
analogy:
  - target: "[[Running a licence scanner over package.json and the lockfile, and publishing a third-party notices page]]"
    breaks_where: "a web application runs on your own servers and usually conveys no copy to its users, and the npm licences in it mostly ask only for notices; a device puts binaries of GPL software into the customer's hands, which obliges you to offer the corresponding source, your build scripts and your patches, and under GPLv3 the means to install modified versions on that device, so the build has to archive sources and the choice of what to ship depends on how locked down the product is"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: an image contains components under 'hundreds of different open source licenses', and shipping the device distributes all of them, so their obligations travel with the product; the Yocto manual reduces the major licences' requirements to three areas, 'Source code must be provided', 'License text for the software must be provided' and 'Compilation scripts and modifications to the source code must be provided'; and because the build fetched, patched and compiled every component, the build system is the only place that knows exactly which components, versions, patches and licences are in the image, which is why compliance has to be produced by the build rather than reconstructed at release time."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-dev-manual-licenses.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'when you sell the box you hand out other people's code, and their licences say you must also hand out the source, the licence texts and how you built it'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism in Yocto: every recipe declares LICENSE and LIC_FILES_CHKSUM, checksums of the licence text that 'are validated at the end of the configure step, and if the checksums do not match, the build will fail', which catches an upstream relicensing; the image build writes a licence manifest 'to assist with any audits' and, by default, an SPDX software bill of materials; the archiver class places the source of every recipe that deploys packages to the image under DEPLOY_DIR/sources 'based on the LICENSE for each recipe', so the copyleft subset can be released on its own; COPY_LIC_MANIFEST, COPY_LIC_DIRS and LICENSE_CREATE_PACKAGE put the licence texts on the image itself; releasing the build system version and the layers used provides 'both compilation scripts and the source code modifications in one step'; and components with commercial terms stay out unless a matching LICENSE_FLAGS entry is accepted explicitly."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-dev-manual-licenses.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what the GPL actually asks of a device maker: GPLv2 requires the object code to be accompanied by 'the complete corresponding machine-readable source code' or by a written offer 'valid for at least three years', and defines complete source as 'all the source code for all modules it contains, plus any associated interface definition files, plus the scripts used to control compilation and installation of the executable', which is why the layers and build configuration count; GPLv3 adds, for a consumer 'User Product', 'Installation Information', meaning 'any methods, procedures, authorization keys, or other information required to install and execute modified versions', unless 'neither you nor any third party retains the ability to install modified object code on the User Product'; so a product its maker can still update but which refuses code signed by anyone else cannot ship GPLv3 components without handing over the means to install modified versions."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/gpl-2-0-and-3-0-source-clauses.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the trade-offs and holes: releasing the whole download directory is the easy way to provide source, but it is large and 'the more serious issue for most companies is accidental release of proprietary software'; a library linked statically into an application 'will neither appear in the generated license manifest nor in the generated source tarballs', so its obligations go unmet silently; a licence family can be kept out with INCOMPATIBLE_LICENSE, but set globally 'Most of the time this does not allow a feasible build', so the recommended way is to 'set the variable in specific image recipes', and it is regularly tested only for the GPLv3 family, which means giving up or replacing those components; and every output is only as good as the licences the recipes declare, so 'you should audit all artifacts to ensure completeness'."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-dev-manual-licenses.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: licence data lives in each recipe of [[BitBake recipes and tasks: the dependency graph from fetch to package]], and the checksum check runs as part of its configure task; compliance is possible only because of [[Build the distribution, do not install one: why embedded Linux images are built from source]], since the build holds every source it compiled; [[Buildroot: a Makefile-driven image builder that rebuilds everything]] offers the same with 'make legal-info', and its developers consider the build system itself part of the release because it 'is part of the scripts used to control compilation and installation of the executable', the same argument that puts your own [[Yocto layers and bbappend files: changing a recipe without forking it]] into the source release; and the GPLv3 installation clause is in direct tension with [[Verified boot on Linux: a signed chain from ROM to kernel, and dm-verity for the root filesystem]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/buildroot-manual-legal-info.md
    source_confidence: solid
  - id: m1
    text: "'we only ship binaries and never modified the GPL code, so we owe nobody any source'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/gpl-2-0-and-3-0-source-clauses.md
    source_confidence: solid
  - id: m2
    text: "'the licence manifest or the legal-info output of the build is a finished compliance delivery'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/buildroot-manual-legal-info.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A product ships a Yocto image containing a lightly patched BusyBox and an unmodified kernel. The team plans to publish only its two BusyBox patch files, and a customer has now asked for the source. What is missing from the team's plan, and why?"
  - lens: what_if
    text: "If the product's bootloader started refusing any kernel or root filesystem not signed with the company's key, what would change about which components you can put in the image, and why?"
  - lens: why_not
    text: "Why not gather the licence texts and source tarballs by hand at release time, from the list of packages the team remembers adding?"
---

# Licence compliance in an image build: GPL obligations, manifests and what you ship

**In one breath.** Shipping a device ships every open source package in its image, and several licences then require you to hand over source, licence texts and build scripts. The build knows exactly what went in, so compliance is a build output, not a scramble before release.

**Why it exists.** An image is hundreds of packages under many licences. Most obligations come down to three: provide the source, provide the licence text, provide your build scripts and changes. Copyleft licences insist on all three. Only the build knows every component, version and patch, because [[Build the distribution, do not install one: why embedded Linux images are built from source]] means it fetched and compiled all of them.

**How it works.** Each recipe of [[BitBake recipes and tasks: the dependency graph from fetch to package]] declares its licence and a checksum of the licence text; if upstream changes that text, the build fails until someone looks. Building the image writes a licence manifest and a bill of materials. An archiver collects the source of everything that lands in the image, sorted by licence, and the licence texts can be copied onto the device. Releasing your [[Yocto layers and bbappend files: changing a recipe without forking it]] covers the scripts and changes. [[Buildroot: a Makefile-driven image builder that rebuilds everything]] does the same with one command.

```mermaid
flowchart LR
  R[Recipe: licence and text checksum] -->|checked at configure| B[Image build]
  B -->|writes| M[Licence manifest and SBOM]
  B -->|archiver collects| S[Sources and patches by licence]
  L[Your layers and build config] -->|released as| SC[Build scripts and changes]
  M -->|audited into| D[Compliance delivery]
  S -->|audited into| D
  SC -->|audited into| D
```

**Where it breaks.** The output is only as good as each recipe's declared licence, so someone still audits it. Shipping every downloaded source is easy but huge, and risks releasing proprietary code by accident. A statically linked library can vanish from the manifest. GPLv3 on a consumer device also demands the keys or steps to install modified versions, which collides with [[Verified boot on Linux: a signed chain from ROM to kernel, and dm-verity for the root filesystem]]. So many products exclude GPLv3 per image and lose those components.

**Nearest thing you already know.** It is a licence scanner over your lockfile plus a third-party notices page. It stops where distribution starts: a web app runs on your servers and hands nobody a copy, while a device puts GPL binaries in the customer's hands, so you owe source, build scripts, and sometimes a way to run changed code.

## Notes

The Yocto manual says it gives no legal advice, and the Buildroot developers call their view on releasing Buildroot itself an opinion; both tell you to have the output checked. GPLv2 section 3 and GPLv3 section 6 are the clauses quoted in the criteria; GPLv3's installation clause applies to "User Products" (consumer goods) and not where nobody, maker included, can install modified code (code in ROM). Yocto's `INCOMPATIBLE_LICENSE = "GPL-3.0* LGPL-3.0* AGPL-3.0*"` is the only regularly tested exclusion. The SPDX output also lists versions and patches, which feeds vulnerability tracking.

## Sources

- [Yocto Development Tasks Manual: Working With Licenses; INCOMPATIBLE_LICENSE](sources/embedded-linux/yocto-dev-manual-licenses.md)
- [GNU GPL v2 section 3 and GPL v3 sections 0, 1 and 6 (SPDX texts)](sources/embedded-linux/gpl-2-0-and-3-0-source-clauses.md)
- [Buildroot manual: Legal notice and licensing](sources/embedded-linux/buildroot-manual-legal-info.md)
