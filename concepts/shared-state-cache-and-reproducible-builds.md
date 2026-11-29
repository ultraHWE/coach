---
slug: shared-state-cache-and-reproducible-builds
name: "The shared state cache: task signatures, rebuild avoidance and reproducible builds"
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
neighbour: ["[[Build the distribution, do not install one: why embedded Linux images are built from source]]", "[[Buildroot: a Makefile-driven image builder that rebuilds everything]]", "[[The Yocto SDK and devtool: building applications against the image without the whole build]]"]
same_principle: []
analogy:
  - target: "[[Docker's layer cache or a Bazel remote cache: reuse a build step's output when the hash of its inputs matches]]"
    breaks_where: "Docker's cache is a linear chain in which invalidating one layer rebuilds every later layer, whereas BitBake hashes every task of a graph (variables, task code and the hashes of its dependencies) and, with hash equivalence, stops the ripple when a rerun task produces identical output; and like Bazel it is only as good as its hermeticity, so an input the hash cannot see (a host tool, an undeclared file) produces a silent stale hit rather than an error"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: building every component from source is what makes an embedded image trustworthy, since 'all parts are built fresh and there is no possibility of stale data', but it 'takes much longer as it generally means rebuilding things that do not necessarily need to be rebuilt', and a distribution is thousands of tasks; so incremental building has to answer the questions the manual names, 'What pieces of the system have changed and what pieces have not changed?', how the changed pieces are removed and replaced, and how prebuilt pieces are reused when available; and it must answer them per task rather than per recipe, because one change (the manual's example is switching the packaging backend from IPK to DEB) leaves the outputs of do_install and do_package valid, which a per-recipe scheme would throw away."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-concepts-shared-state-cache.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'building everything from scratch is safe but slow, so the build remembers a fingerprint of everything that went into each step and reuses the old output of a step whose fingerprint has not changed'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism: BitBake hashes what goes into each task, the generated 'run' script of a shell task or the variables and functions a Python task uses, while deliberately excluding the work directory and path-like variables (the BB_BASEHASH_IGNORE_VARS list) so the hash does not depend on where the build runs; that base hash is combined with the hashes of the tasks it depends on, so that 'changes to metadata automatically ripple across the build'; a cached output (an sstate object) is stored under a name containing its signature, so its 'validity can be detected just by looking at the filename'; before running anything, a setscene pass works backwards from the requested targets and fetches only the end products it needs, so that if the packages are available 'the compiler is not needed. Thus, the compiler is not even downloaded'; and SSTATE_MIRRORS lets developers and CI share one cache over a file share or HTTP."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-concepts-shared-state-cache.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains hash equivalence and why it depends on reproducibility: a task whose inputs changed must rerun, but if its output comes out identical to an output already recorded, the hash equivalence server maps the new signature onto the old one, so the downstream tasks keep their old signatures and are restored from the cache instead of rebuilt (a whitespace change, or a library security fix whose dependants rebuild to identical binaries, stops propagating there); this works only if builds are reproducible, which the Yocto Project defines as one input configuration giving the 'same binary output regardless of when it is built', regardless of the build path and of the host distribution, obtained by mapping debug paths, declaring dependencies explicitly, 'Using recipe specific sysroots to isolate recipes so they only see their dependencies' and filtering the host tools; the product payoff is that a later rebuild for a security fix changes 'only the components that have been modified', which bounds what has to be revalidated."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-reproducible-builds.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains where it breaks: the signature covers only the inputs the build system can see, so a change outside them (the manual's example is a host tool whose output changes) produces a stale cache hit rather than an error, because such implicit changes 'do not trigger the shared state code into rebuilding a recipe', and the remedy is to make the change visible (even a cosmetic edit to the task function forces a rerun) or to declare the missing dependency by hand; a shared cache is a set of binaries other machines built, and its objects 'are not signed by default', so sharing a cache across a team or from a public mirror is a supply-chain trust decision; prebuilt objects from the public Yocto mirror target generic emulator machines and are 'less likely to be reusable in real projects'; and a recipe that is not reproducible defeats hash equivalence and can even be matched to an older cached object that is not truly equivalent."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/yocto-sstate-pitfalls.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: the signatures are computed over the task graph of [[BitBake recipes and tasks: the dependency graph from fetch to package]]; the cache is what makes [[Build the distribution, do not install one: why embedded Linux images are built from source]] affordable from day to day; [[Buildroot: a Makefile-driven image builder that rebuilds everything]] makes the opposite choice on purpose, its manual saying it 'does not attempt to detect what parts of the system should be rebuilt' because doing so reliably 'is very difficult', so after a configuration change the user decides when a full rebuild is needed; and the extensible SDK of [[The Yocto SDK and devtool: building applications against the image without the whole build]] is assembled from shared state objects, so its users install prebuilt pieces instead of building them."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/buildroot-manual-when-to-rebuild.md
    source_confidence: solid
  - id: m1
    text: "'if a task's signature has not changed, its cached output is guaranteed to match what a fresh build would produce'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/yocto-sstate-pitfalls.md
    source_confidence: solid
  - id: m2
    text: "'the cache works per recipe: as long as a recipe's version is unchanged, its old build output is reused'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/yocto-concepts-shared-state-cache.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A teammate fixes a typo in a comment of a widely used C library and rebuilds the image: the library recompiles, and almost nothing after it runs. Last month, changing one compiler flag of the same library rebuilt hundreds of packages. Explain both outcomes."
  - lens: what_if
    text: "If the build system included the absolute path of the build directory in every task's signature, what would change for a team that shares one cache server across its developers and CI?"
  - lens: why_not
    text: "Why not decide what to rebuild the way make does, by comparing the timestamps of each step's inputs and outputs, instead of hashing every task's inputs?"
---

# The shared state cache: task signatures, rebuild avoidance and reproducible builds

**In one breath.** Yocto fingerprints the inputs of every build step and stores each step's output under that fingerprint. Change nothing and the step is restored from the cache; change one thing and only what depends on it runs again.

**Why it exists.** [[Build the distribution, do not install one: why embedded Linux images are built from source]] is what makes the image trustworthy, and it takes hours. Building from scratch avoids stale results, but after a small change most of that work does not need redoing. So the build has to know what changed, replace just those outputs, and reuse prebuilt pieces, even ones another machine built.

**How it works.** [[BitBake recipes and tasks: the dependency graph from fetch to package]] supplies the graph. For each task, BitBake hashes the task code and every variable it reads, leaving out the build path. Then it mixes in the hashes of the tasks it depends on. That signature names the cached output. Before building anything, BitBake walks back from your targets and fetches only the end products it needs; if the packages are cached, the compiler is never even downloaded. With hash equivalence, a task that reruns but produces identical bytes is mapped back to its old signature, so the ripple stops there. That only works when builds are reproducible: same inputs, same bits, whatever the date, the path or the host.

```mermaid
flowchart LR
  I[Task code and variables] -->|hashed together with| D[Hashes of dependency tasks]
  D -->|gives| S[Task signature]
  S -->|looked up in| C[Shared state cache or mirror]
  C -->|hit: restore output| O[Task output]
  C -->|miss: run the task| R[Task runs]
  R -->|output stored under signature| C
  R -->|output hash reported to| H[Hash equivalence server]
  H -->|identical output seen before: reuse old signature| S
```

**Where it breaks.** The hash sees only declared inputs. A host tool that changes its output, or a dependency BitBake cannot detect, gives you a stale hit, not an error. Cached objects are unsigned by default, so sharing a cache is a trust decision. The public mirror is built for generic emulator machines and rarely matches your board. A recipe that is not reproducible defeats equivalence, or gets matched to an older object that is not really the same.

**Nearest thing you already know.** It is Docker's layer cache, or a Bazel remote cache: reuse a step when the hash of its inputs matches. Docker's chain rebuilds every later layer once one changes, while BitBake hashes a whole graph and can stop the ripple when outputs come out identical. And like Bazel, it is only as good as its hermeticity: an input it cannot see gives a wrong hit, silently.

## Notes

Hash equivalence is on by default in Poky (`BB_SIGNATURE_HANDLER = "OEEquivHash"`, `BB_HASHSERVE = "auto"`); without it the handler is OEBasicHash, which puts the task hash in the stamp file. The test manual guarantees reproducibility only for BitBake and OE-Core: adding any layer voids it, and Go packages remain path-dependent. [[Buildroot: a Makefile-driven image builder that rebuilds everything]] deliberately has no per-task signatures; its user decides when a full rebuild is needed. The extensible SDK of [[The Yocto SDK and devtool: building applications against the image without the whole build]] is constructed from shared state. Shared state signing with GPG exists but is off by default.

## Sources

- [Yocto Overview and Concepts Manual: stamp files, setscene, shared state cache, hash equivalence](sources/embedded-linux/yocto-concepts-shared-state-cache.md)
- [Yocto Test Environment Manual: Reproducible Builds](sources/embedded-linux/yocto-reproducible-builds.md)
- [Reproducible Builds project: Definitions](sources/embedded-linux/reproducible-builds-definition.md)
- [Yocto: invalidating shared state, sstate signing, SSTATE_MIRRORS, SOURCE_DATE_EPOCH](sources/embedded-linux/yocto-sstate-pitfalls.md)
- [Buildroot manual: when a full rebuild is necessary](sources/embedded-linux/buildroot-manual-when-to-rebuild.md)
