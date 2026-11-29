---
slug: hailo-15h-and-npu-accelerators
name: "Hailo-15H and neural-network accelerators"
subjects: [embedded-compute-platforms]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[Memory hierarchy and the density-speed trade-off]]", "[[Microprocessor and SoC versus microcontroller]]", "[[Power versus performance]]"]
causes: []
neighbour: ["[[Nvidia Jetson Orin NX as a system-on-module]]", "[[The system-on-module and its carrier board]]", "[[ADC basics]]"]
same_principle: ["[[Power versus performance]]"]
analogy:
  - target: "[[A factory assembly line versus a job shop]]"
    breaks_where: "the line is laid out once per product and re-tooling is slow, which is the right picture; but a dataflow NPU is re-laid-out by a compiler in minutes, not weeks, and only for the operations the compiler knows"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why an inference-only engine beats a GPU on energy: inference is a fixed graph of matrix multiplies on quantised integers, and a GPU spends silicon and energy on things that graph never needs, general instruction fetch and scheduling, floating point, a deep cache hierarchy feeding a narrow DRAM path, and batching to fill its lanes; worse, weights do not cache (YOLOv3 streams 62 million of them layer by layer for every image), so a purpose-built accelerator puts multiply-accumulate arrays next to on-chip memory and moves data along the graph instead of through a memory hierarchy, which is how the Hailo-8 reaches 26 TOPS at 2.5 W typical with no external DRAM."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/electronicdesign-neural-inferencing-misconceptions.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a chip built only to run trained networks, with the arithmetic units wired next to the memory they need, so it does the same job as a graphics chip for a fraction of the power'"
  - id: c2
    slot: mechanism
    text: "Explains the dataflow idea at black-box level: the compiler examines each layer's compute, memory and data-flow needs and maps the whole network onto the chip's resources at compile time, so layers sit next to their neighbours, activations stream between them through distributed on-chip memory, and there is no run-time scheduler, cache or DRAM traffic in the loop; arithmetic is 8-bit (and 16-bit) integer after quantisation, which is why the TOPS figure counts INT8 operations; the run time loads a compiled network file, so a new model means a recompile and only layer types the compiler supports."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/hailo-8-product-page.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "Explains why TOPS misleads and what to ask for instead: TOPS is two times the number of multiply-accumulate units times the clock, a synthetic peak that correlates only weakly with ResNet-50 throughput; real throughput depends on how fully the model keeps the arrays busy (utilisation), on activation bandwidth at real resolutions that a 224 by 224 benchmark hides, on batch size (edge products run batch 1, where some architectures reach well under half their large-batch figure) and on process, voltage and temperature; so compare accelerators by frames per second, latency and watts on your model at your resolution, and check model coverage, since a chip mapped for convolutional networks may run transformers poorly or not at all."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/hailo-why-tops-are-not-enough.md
    source_confidence: solid
  - id: c4
    slot: mechanism
    text: "Explains where the ISP and the accelerator sit and how the part attaches: the Hailo-15H is a vision SoC, in which dual MIPI CSI-2 inputs feed an image signal processor (12 megapixels at 600 megapixels per second with HDR and AI denoising below 0.01 lux) and a vector DSP, the 20 TOPS neural core runs on the ISP's output beside an H.265 and H.264 encoder, and a quad Cortex-A53 at 1.3 GHz runs Yocto Linux with at least 2 GB of LPDDR4, all under 5 W in a 15 by 15 mm package; the alternative attach is a pure accelerator such as the Hailo-8 on M.2 or PCIe next to a host that owns the camera and ISP, trading a second chip and PCIe traffic for a free choice of host, and the Hailo-15 can itself be a PCIe Gen3 x4 endpoint."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/cnx-software-hailo-15-specifications.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects to the graph: it is [[Power versus performance]] won by specialisation; it is itself a [[Microprocessor and SoC versus microcontroller]] SoC (Cortex-A53, MMU, Linux, DRAM) with an accelerator beside the cores; its avoidance of DRAM is an argument from the [[Memory hierarchy and the density-speed trade-off]]; as an accelerator it attaches over PCIe like any carrier-board peripheral of [[The system-on-module and its carrier board]]; [[Nvidia Jetson Orin NX as a system-on-module]] is the general-purpose alternative; and [[Choosing between an MCU, an MPU or SoM, and an accelerator]] is where the decision is made."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/hailo-15h-product-page.md
    source_confidence: solid
  - id: m1
    text: "a chip with twice the TOPS runs any network about twice as fast"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/hailo-why-tops-are-not-enough.md
    source_confidence: solid
  - id: m2
    text: "a neural-network accelerator is a small GPU and runs the same CUDA or OpenCL programs"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/hailo-8-product-page.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "Two vendors quote 20 and 40 TOPS at similar prices, and on your 1080p detector the 20 TOPS part delivers more frames per second. Explain what the TOPS figure left out, and which measurements you would ask for instead."
  - lens: what_if
    text: "If the network had to be changed in the field every week, what does a compile-time dataflow architecture cost you compared with a GPU, and what does it still give you?"
  - lens: why_not
    text: "Why not put a small GPU in the camera instead of a dataflow accelerator, since the GPU would run any model and its tooling is mature?"
---

# Hailo-15H and neural-network accelerators

**In one breath.** An NPU is a chip built only to run trained networks, with the arithmetic wired right next to the memory it needs. It does a GPU's inference job for a fraction of the power, as long as your model is one its compiler understands.

**Why it exists.** Inference is a fixed graph of integer multiply-accumulates. A GPU spends silicon and energy on things that graph never needs: instruction fetch and scheduling, floating point, a deep cache hierarchy, and batching to fill its lanes. Weights do not cache well either, so every image streams them all again from DRAM. That costs watts a camera does not have.

**How it works.** A compiler looks at each layer's compute and memory needs and lays the whole network out on the chip ahead of time. Neighbouring layers sit next to each other, and activations flow between them through memory spread across the chip. There is no run-time scheduler, no cache and no DRAM round trip in the loop. The maths is 8-bit integer after quantisation. That is how a Hailo-8 reaches 26 TOPS at about 2.5 W with no external memory. The Hailo-15H wraps a 20 TOPS core into a whole vision SoC under 5 W: camera inputs, an image signal processor with HDR and low-light denoising, a video encoder, and a quad-core Cortex-A53 running Linux with LPDDR4. So it is itself a [[Microprocessor and SoC versus microcontroller]] SoC. The other way to attach one is a bare accelerator on M.2 or PCIe beside a host you choose.

**Where it breaks.** TOPS is two times the number of multiply-accumulate units times the clock: a peak, not a speed. Real throughput depends on how busy your model keeps the arrays, on activation bandwidth at your real resolution, and on batch size, and edge products run batch one. So compare on frames per second, latency and watts, on your model. A new model means a recompile, and only layer types the compiler supports will run; a chip mapped for convolutional networks may run transformers poorly or not at all. It is not a small GPU and does not run CUDA.

**Nearest thing you already know.** It is an assembly line versus a job shop: laid out once per product, very efficient, poor at surprises. The edge: a compiler re-lays the line in minutes, not weeks, but only for operations it knows.

## Notes

The DRAM argument is [[Memory hierarchy and the density-speed trade-off]]; the specialisation win is [[Power versus performance]]. Source confidence is thin for the Hailo-15H interface and ISP details, which come from Hailo's product page (vendor, light on specifications) and the CNX Software launch article (secondary); the Hailo-15H product brief and datasheet are behind the developer zone and were not fetched. A third-party research page found in search claimed 40 TOPS and PCIe Gen4 for the Hailo-15H, which contradicts Hailo's own 20 TOPS and the Gen3 x4 figure; the vendor figures are used and the disagreement is noted here rather than marked conflicting, since the contradicting page was not cached. The TOPS critique rests on two vendor-authored pieces (Hailo, Flex Logix) that agree with each other.

## Sources

- [Hailo-15H product page](sources/embedded-compute-platforms/hailo-15h-product-page.md)
- [Hailo-15 specifications (CNX Software)](sources/embedded-compute-platforms/cnx-software-hailo-15-specifications.md)
- [Hailo-8 product page](sources/embedded-compute-platforms/hailo-8-product-page.md)
- [Why TOPS Are Not Enough (Hailo)](sources/embedded-compute-platforms/hailo-why-tops-are-not-enough.md)
- [Top Four Misconceptions About Neural Inferencing (Electronic Design)](sources/embedded-compute-platforms/electronicdesign-neural-inferencing-misconceptions.md)
