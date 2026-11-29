---
slug: perception-at-the-edge
name: "Perception at the edge: inference on an accelerator, with the model and its data on the device"
subjects: [autonomous-edge-systems]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Hailo-15H and neural-network accelerators]]", "[[Nvidia Jetson Orin NX as a system-on-module]]", "[[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]]"]
causes: []
neighbour: ["[[Power versus performance]]", "[[Choosing between an MCU, an MPU or SoM, and an accelerator]]", "[[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]]"]
same_principle: ["[[The budget and the margin: subtract every known loss from what is available, and design to what remains]]"]
analogy:
  - target: "[[Serving a model behind an API in the cloud, autoscaled, with the training pipeline next to it]]"
    breaks_where: "the cloud service has a fixed input shape, elastic compute and a network to receive the data; the edge has one accelerator with a power budget, a frame arriving every few tens of milliseconds whether or not the last one is done, and no link to send the frame anywhere, so the model is compiled for that one chip and sized to the frame period, and what leaves the device is the detection, not the pixels"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why the model runs on the device: a camera at 30 frames per second produces far more data than a tactical link can carry, the decision that depends on the frame (brake, avoid, track) has a deadline shorter than any round trip to a server, the link may be gone entirely, and the raw imagery may be sensitive; so inference happens where the sensor is, and what leaves the node is a small, structured result (a detection with class, position, confidence and time) that becomes a track on the bus, which the ONNX Runtime edge guidance lists as speed, privacy, offline operation and cost."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/onnx-runtime-and-tensorrt.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the camera's pictures never leave the vehicle; the vehicle works out what it sees and shares only that'"
  - id: c2
    slot: mechanism
    text: "Explains the toolchain as a black box with its inputs and outputs: a model trained elsewhere is exported to a portable graph (ONNX), then compiled for the specific accelerator on the node, where the compiler fuses layers, picks the fastest kernel for each operation on that chip and may reduce precision to 16-bit or 8-bit integers using calibration data, producing 'a serialized, hardware-specific binary called an engine' (TensorRT) or a device-specific compiled model for a dedicated NPU; at run time a runtime loads it and partitions any unsupported operations to the CPU; the output is a tensor the application turns into detections, so the application's contract is with the graph and its input shape, not with the chip."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/onnx-runtime-and-tensorrt.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the three-way trade of size, latency and power and how it is budgeted: a larger model is more accurate but takes longer per frame and more energy per inference, and the accelerator's throughput at a given power sets how large a model can run within the frame period; quantisation to 8-bit cuts memory and time on hardware that has the instructions ('Hardware support is required to achieve better performance with quantization') but 'is not a loss-less transformation' and must be checked for accuracy on the field data; the budget is written as frame period minus capture, pre-processing, post-processing and bus publication, with margin for thermal throttling, and the model is sized to what remains, which is why a model that runs on a workstation GPU is not the model that ships."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/onnx-runtime-and-tensorrt.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains what stays on the device and the consequences for the fleet: the compiled engine is tied to one chip and driver version, so a fleet with two accelerator types ships two artefacts for one model and an update must carry the right one; the training data stays off the vehicle but the field data the model sees cannot be sent back in bulk, so improvement depends on selective capture (frames where the model was uncertain or wrong, recorded locally and uploaded when a link allows); and a model's confidence is a property of the model, not of the world, so a detection is published with its confidence and provenance and the tracker, not the model, decides what becomes a track."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/onnx-runtime-and-tensorrt.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it and names the shared principle: the accelerator is [[Hailo-15H and neural-network accelerators]] or the GPU on [[Nvidia Jetson Orin NX as a system-on-module]], chosen as in [[Choosing between an MCU, an MPU or SoM, and an accelerator]] and bounded by [[Power versus performance]]; the frame-period budget is a case of [[The budget and the margin: subtract every known loss from what is available, and design to what remains]]; the reason the pixels stay is [[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]], and the detection becomes a record in [[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/autonomous-edge-systems/onnx-runtime-and-tensorrt.md
    source_confidence: solid
  - id: m1
    text: "'the model that was validated on the training workstation is the same artefact that runs on the vehicle'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/onnx-runtime-and-tensorrt.md
    source_confidence: solid
  - id: m2
    text: "'quantising a model to 8-bit integers always makes it faster'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/onnx-runtime-and-tensorrt.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A detector that scored well in the lab misses targets in the field only on hot afternoons, and the miss rate rises with mission duration. Give two hypotheses that involve the inference budget rather than the model's accuracy, and the cheapest measurement for each."
  - lens: what_if
    text: "If the fleet's link capacity doubled, which parts of perception would you still keep on the vehicle, and what would you now send that you did not before?"
  - lens: why_not
    text: "Why not run the largest, most accurate model and lower the frame rate to fit it in the budget?"
---

# Perception at the edge: inference on an accelerator, with the model and its data on the device

**In one breath.** Run the neural network on the vehicle, next to the camera, and send detections, not pixels. The link cannot carry the video, and the decision cannot wait for a round trip anyway.

**Why it exists.** A camera produces far more data than a tactical link can carry. The decision that depends on a frame has a deadline shorter than any round trip. The link may be gone entirely, the usual state in [[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]]. And the imagery may be sensitive. So inference runs where the sensor is, and what leaves the node is a detection: class, position, confidence and time.

**How it works.** Treat the toolchain as a black box with a contract. A model trained elsewhere is exported to a portable graph. A compiler for the node's accelerator fuses layers, chooses kernels and reduces precision using calibration data, producing an engine specific to that hardware. A runtime loads the engine and pushes any operations the accelerator cannot run back to the CPU. Then you budget. Size, latency and power trade three ways. The time you have is the frame period minus capture, pre-processing, post-processing and publishing, with margin left for thermal throttling. Quantisation only helps on hardware that has the instructions for it, and you must check its accuracy on field data. The whole design is bounded by [[Power versus performance]].

**Where it breaks.** The engine is tied to one chip. A mixed fleet, say [[Nvidia Jetson Orin NX as a system-on-module]] alongside [[Hailo-15H and neural-network accelerators]], ships one artefact per accelerator. Field data cannot be sent home in bulk, so improving the model depends on capturing the right samples locally. And confidence is a property of the model, not the world, so the tracker, not the detector, decides what becomes a track in [[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]].

**Nearest thing you already know.** A model served behind an autoscaled API in the cloud. The analogy stops at resources: the edge has one accelerator on a power budget, a new frame every few tens of milliseconds whether or not the last one is done, and no link for the pixels.

## Notes

Vendor documentation (ONNX Runtime, TensorRT) is primary for the toolchain; the budgeting is standard practice, the same pattern as [[The budget and the margin: subtract every known loss from what is available, and design to what remains]]. Choosing the hardware is [[Choosing between an MCU, an MPU or SoM, and an accelerator]]. No conflicts.

## Sources

- [ONNX Runtime and TensorRT](sources/autonomous-edge-systems/onnx-runtime-and-tensorrt.md)
