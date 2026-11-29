---
slug: yocto-layers-and-bbappend
name: "Yocto layers and bbappend files: changing a recipe without forking it"
subjects: [embedded-linux]
kind: mechanism
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[BitBake recipes and tasks: the dependency graph from fetch to package]]"]
causes: []
neighbour: ["[[The board support package: vendor kernel, bootloader and layer, and the cost of a vendor fork]]", "[[Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence]]"]
same_principle: []
analogy:
  - target: "[[Kustomize overlays patching a Kubernetes base that you never edit]]"
    breaks_where: "an append is bound to a recipe by file name and version, so it fails loudly when upstream renames or upgrades the recipe; precedence between layers comes from a numeric layer priority, not from the order you list overlays; and an append can change build steps and dependencies, not only declarative data"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem layers and appends solve: a product combines core recipes, a vendor's board support, community software and its own code, and 'Layers allow you to isolate different types of customizations from each other'; changing someone else's recipe by copying it makes you its maintainer, because 'If you were copying recipes, you would have to manually merge changes as they occur', so the documented practice is: 'do not copy an entire recipe into your layer and then modify it', but use an append file 'to override only those parts of the original recipe you need to modify', while editing the shared layer itself loses the change at the next upgrade."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-dev-layers.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'instead of copying the vendor's build file to change one line, you keep a small file of your own that says change this line, and the build applies it on top'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism: the build directory's bblayers.conf lists the layers and 'BitBake parses each conf/layer.conf file from the top down as specified in the BBLAYERS variable', each layer.conf adding its recipe locations, a collection name, a BBFILE_PRIORITY that is used 'when the OpenEmbedded Build System finds recipes of the same name in different layers', its LAYERDEPENDS and a LAYERSERIES_COMPAT that 'Lists the Yocto Project release codenames (in lowercase) this layer is compatible with'; an append is matched to its recipe by name, since 'you must use the same root name as the corresponding recipe file', or by a wildcard ('the someapp_6.%.bbappend file can be created'), and is parsed after the recipe so it can extend variables and tasks, add files and patches by prepending its own directory to the file search path, and limit a change to one machine with an override; and 'Priority values also affect the order in which multiple .bbappend files for the same recipe are applied'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-dev-layers.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where it breaks: 'the original recipe and append filenames are version number-specific', and BitBake 'displays an error on startup' for an append whose recipe no longer matches, which is deliberate, since a rename forces you to check whether the append still applies; an append without a machine override changes the recipe for every machine built with that layer, as the documentation's base-files example shows; priority beats version, because a recipe 'with a lower version number PV in a layer that has a higher priority' can 'take precedence', and 'the layer priority does not currently affect the precedence order of .conf or .bbclass files'; 'Providing unconditional global level configuration from the layer.conf file is not a good practice', because it reaches every build that includes the layer; and what is in effect must be inspected with bitbake-layers (show-appends, and show-overlayed, where 'A recipe is overlayed when a recipe with the same name exists in another layer that has a higher layer priority')."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-dev-layers.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: an append is merged into the recipe that [[BitBake recipes and tasks: the dependency graph from fetch to package]] parses, so it can change any task or dependency of that recipe; vendor support arrives as a layer, one that is a BSP layer through 'the existence of at least one machine configuration file', so the way to adapt [[The board support package: vendor kernel, bootloader and layer, and the cost of a vendor fork]] without forking it is to 'Create a *.bbappend file for the modified recipe' in your own layer and 'Put the append file in a directory whose name matches the machine’s name'; machine and distribution files live in layers too, which is where [[MACHINE, DISTRO and image recipes: the three axes of a Yocto build]] finds them; the core layers of [[The Yocto Project, OpenEmbedded and Poky: what each name refers to]] are the base everyone appends to; and [[Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence]] uses the same stacking idea, an overlay workspace whose packages override the underlay's."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-bsp-guide.md
    source_confidence: solid
  - id: m1
    text: "'to change a recipe that lives in another layer, copy it into your own layer and edit the copy'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/yocto-dev-layers.md
    source_confidence: solid
  - id: m2
    text: "'when two layers provide the same recipe, the one with the newer version is always built'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/yocto-dev-layers.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "After moving to a new release, the build stops at startup with an error about an append file in your layer. Separately, in a second product that shares the same layers, a configuration file your layer adds for one board turns up on a different board. Explain each failure and the change to your layer that prevents it."
  - lens: what_if
    text: "If two layers both carry a recipe for the same library, one of them at a newer version, and a third layer appends to that library, what decides which recipe is built and how the append is applied?"
  - lens: why_not
    text: "Why not fork the vendor's layer into your own repository and edit its recipes directly, which looks simpler than changes spread across several layers?"
---

# Yocto layers and bbappend files: changing a recipe without forking it

**In one breath.** A layer is a directory of recipes and configuration you add to the build; a bbappend is a file in your layer that changes another layer's recipe in place. Together they let you customize the vendor's and the community's recipes without copying them.

**Why it exists.** A product mixes core recipes, a vendor's board support (the layer form of [[The board support package: vendor kernel, bootloader and layer, and the cost of a vendor fork]]), community software and your own code. Copy a recipe to change one line and you own the copy: every upstream fix is now a manual merge. Edit the core or vendor layer directly and the next upgrade wipes your work.

**How it works.** `bblayers.conf` lists the layers. Each layer's `layer.conf` says where its recipes are, gives it a priority, and names its dependencies and compatible releases. When [[BitBake recipes and tasks: the dependency graph from fetch to package]] parses a recipe, it then applies every append whose file name matches: same name and version, or a `%` wildcard. An append can add patches or files by prepending its own directory to the search path, extend variables and tasks, and limit a change to one machine with an override. If two layers carry the same recipe, the higher priority wins, and priority also orders the appends.

```mermaid
flowchart LR
  BL[bblayers.conf] -->|lists| CORE[openembedded-core]
  BL -->|lists| BSP[vendor BSP layer]
  BL -->|lists| OWN[your layer]
  CORE -->|provides| R[foo_1.2.bb]
  BSP -->|"foo_%.bbappend modifies"| R
  OWN -->|"foo_1.%.bbappend modifies"| R
  R -->|recipe plus appends parsed into| DS[one recipe datastore]
```

**Where it breaks.** Appends are bound to recipe file names, so an upstream version bump stops the build until you rename or wildcard the append; that noise is on purpose. An append without a machine override applies to every machine built with that layer. Priority beats version, so an old recipe in a high-priority layer can quietly win, and priority does not order configuration files or classes. Global settings in `layer.conf` leak into every build that includes the layer. `bitbake-layers show-appends` and `show-overlayed` tell you what is really in effect.

**Nearest thing you already know.** It is Kustomize: a base you never edit, overlays that patch it. The analogy breaks on binding. An append is matched by recipe name and version and fails loudly when upstream renames; precedence comes from layer priority, not overlay order; and an append can change build steps, not just data.

## Notes

LAYERSERIES_COMPAT names release codenames; the current documentation's example is "wrynose" (6.0). Layer names conventionally start with meta-, and some tools assume it. The Yocto guidance for BSPs is to create your own BSP layer even when using a vendor's: copy the vendor's machine definition under your board's name and make your layer depend on the vendor layer. The "never modify the core layers" rule is stated bluntly in What I wish I'd known.

## Sources

- [Yocto Project Development Tasks Manual: understanding and creating layers](sources/embedded-linux/yocto-dev-layers.md)
- [Yocto Project BSP Developer's Guide: BSP layers, customizing a recipe for a BSP](sources/embedded-linux/yocto-bsp-guide.md)
- [Yocto Project terms: append files, layer](sources/embedded-linux/yocto-ref-terms.md)
- [BitBake User Manual: append files, layers](sources/embedded-linux/bitbake-manual-overview.md)
- [What I wish I'd known about Yocto Project](sources/embedded-linux/yocto-what-i-wish-id-known.md)
- [Transitioning to a custom environment for systems development](sources/embedded-linux/yocto-transitioning-to-a-custom-environment.md)
