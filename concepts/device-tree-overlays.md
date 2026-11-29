---
slug: device-tree-overlays
name: "Device tree overlays: carrier-board and add-on variants without rebuilding the base tree"
subjects: [embedded-linux]
kind: mechanism
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The device tree: describing hardware the kernel cannot discover]]"]
causes: []
neighbour: ["[[The system-on-module and its carrier board]]", "[[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]]", "[[Yocto layers and bbappend files: changing a recipe without forking it]]", "[[GPIO and pin multiplexing]]"]
same_principle: []
analogy:
  - target: "[[A Kustomize overlay patching a base Kubernetes manifest by name]]"
    breaks_where: "Kustomize resolves names when you build and stops with an error if a target is missing; a device tree overlay is resolved against the base blob at boot, works only if the base was compiled with its symbol table, can silently fight another overlay over the same pins, and must match the exact base tree and kernel it was written for"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: one compute module goes onto several carrier boards and accepts optional displays, cameras or add-on boards, and every combination is a different piece of hardware, so a complete device tree per combination multiplies files and a fix to the module must be repeated in all of them; overlays 'provide a way to modify the overall device tree without re-compiling the complete device tree.', since 'Overlays are small pieces, or fragments of a complete device tree, and can be added or removed as needed, often enabling/disabling hardware components in the system.', which is why 'overlays provide an advantageous way of describing peripheral hardware that can be added or removed from the system' and why module vendors ship pre-built ones for their add-ons."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/toradex-device-tree-overlays-linux.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'keep one description of the main board and add small patch files for each extra board you plug in, chosen at boot'"
  - id: c2
    slot: mechanism
    text: "Explains how a fragment can point into a tree it was not compiled with: 'The basic unit of addressing in Device Tree is the phandle.', a number assigned at compile time, so an overlay cannot know the numbers of the base; the base is therefore compiled with an option that adds a __symbols__ node to 'record nodes that had labels in the base' tree, which can 'be safely ignored both by the bootloader and the kernel' when no overlay is used, and the overlay is compiled as a plugin 'that allows undefined references to nodes' to be recorded in a __fixups__ node that 'marks the location in the tree where' the loader must write the real phandle; applying an overlay looks each label up in the base symbols, patches the references and merges the fragments into the target nodes."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/dtc-dt-object-internal.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains where they are applied and what that requires: most boards apply them in the bootloader, before the kernel starts, and 'It requires both the base device-tree and all the overlays to be compiled with the -@ command line switch of the device-tree compiler so that symbol information is included.'; in U-Boot the base blob is loaded, selected with fdt addr, grown with fdt resize ('Make sure you have enough space to grow the base tree without overlapping anything.'), patched with fdt apply and then booted as usual, or the overlays are listed in a FIT image to 'have overlays automatically applied'; module vendors wrap this in a list of overlay files on the boot partition, so choosing an add-on is editing a text file and rebooting."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/u-boot-fdt-overlays.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains where they go wrong: two overlays can claim the same pins or interface, and 'enabling more than one overlay for the same interface may lead to undesired behavior', with no error to say so; an overlay depends on the labels and structure of one base tree, so 'As with normal device trees, overlays must get explicitly written for the correct kernel version.' and the vendor overlay branch 'matches perfectly with the Kernel branch'; a bad overlay can leave a board that never gets past loading the kernel, which is why vendors keep an escape such as 'setenv skip_fdt_overlays 1' at the bootloader prompt; and once the hardware of a product is fixed, folding the overlays back into one final tree removes a moving part."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/toradex-device-tree-overlays-linux.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: it extends [[The device tree: describing hardware the kernel cannot discover]] and is the software side of [[The system-on-module and its carrier board]]; it is usually applied by [[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]], and a node it adds is turned into a device so that 'a bar platform device will be registered and if a matching device driver is loaded the device will be created as expected', which is [[The Linux driver model: buses, devices, drivers and probe matched by compatible string]] at work; targeting by label is preferred because 'the overlay can be applied to any base DT containing the label, no matter where the label occurs in the DT'; overlays for connectors mostly set [[GPIO and pin multiplexing]]; and a vendor delivers them in its layer, extended without forking through [[Yocto layers and bbappend files: changing a recipe without forking it]], as part of [[The board support package: vendor kernel, bootloader and layer, and the cost of a vendor fork]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/kernel-devicetree-overlay-notes.md
    source_confidence: solid
  - id: m1
    text: "'an overlay is just an include file that gets merged into the board device tree when the kernel is built'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/u-boot-fdt-overlays.md
    source_confidence: solid
  - id: m2
    text: "'an overlay can refer to any label in the base tree, however the base tree was compiled'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/kernel-devicetree-overlay-notes.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A company sells one compute module on three carrier boards, with two optional camera add-ons. It keeps nine complete device tree files, and a pin fix on the module means editing all nine. Propose a restructuring, and say what the build and the boot have to do for it to work."
  - lens: what_if
    text: "If the base device tree on the boot partition were rebuilt from a newer kernel release while the add-on fragments stayed as they were, what could go wrong at boot, and why?"
  - lens: why_not
    text: "Why not support every add-on board by enabling all of their peripherals in one device tree and letting the drivers that find no hardware fail quietly?"
---

# Device tree overlays: carrier-board and add-on variants without rebuilding the base tree

**In one breath.** An overlay is a small device tree fragment, compiled on its own, that the bootloader patches into the board's tree before Linux starts. It is how one module supports many carriers, displays and cameras without a full tree for each combination.

**Why it exists.** A module vendor sells one compute module that goes on many carrier boards, each with its own add-ons. Every combination is different hardware. One complete tree per combination means dozens of files, and a fix to the module must be copied into all of them.

**How it works.** Device tree nodes point at each other by numbers fixed at compile time, which a separate fragment cannot know. So the base tree is compiled with a symbol table naming its labelled nodes. The overlay is compiled as a plugin that records each unresolved label and where its number belongs. At boot, U-Boot loads the base blob, makes room, applies each listed overlay and boots the merged tree. On a vendor image, picking an add-on is editing a list on the boot partition and rebooting.

```mermaid
flowchart LR
  B["base .dts"] -->|dtc -@| BB["base .dtb with symbols"]
  O["overlay .dtso"] -->|dtc -@, plugin| OB[".dtbo with fixups"]
  BB -->|fdt addr, resize| UB["U-Boot"]
  OB -->|fdt apply| UB
  UB -->|merged tree| K["Linux probes new devices"]
```

**Where it breaks.** Two overlays can claim the same pins and nothing warns you. An overlay is written against one base tree, so it must match the kernel version its base came from. A base built without symbols cannot take label-based overlays. A bad overlay can stop the board while loading the kernel, so keep an escape such as skipping overlays from the prompt. Once the hardware is final, folding overlays into one tree removes a moving part.

**Nearest thing you already know.** It is a Kustomize overlay patching a base manifest by name. The analogy stops at resolution: Kustomize fails at build time on a missing target, while an overlay is resolved at boot and fails quietly or not at all.

## Notes

The kernel can also apply overlays at run time to its live tree; any code that keeps pointers into a removed overlay is a bug, which keeps that path niche. Raw-NAND Toradex modules do not support overlays.

## Sources

- [Toradex, Device Tree Overlays (Linux)](sources/embedded-linux/toradex-device-tree-overlays-linux.md)
- [Toradex, build device tree overlays from source](sources/embedded-linux/toradex-build-device-tree-overlays.md)
- [dtc, Device Tree Dynamic Object format internals](sources/embedded-linux/dtc-dt-object-internal.md)
- [U-Boot, device tree overlays](sources/embedded-linux/u-boot-fdt-overlays.md)
- [Linux kernel, Devicetree overlay notes](sources/embedded-linux/kernel-devicetree-overlay-notes.md)
