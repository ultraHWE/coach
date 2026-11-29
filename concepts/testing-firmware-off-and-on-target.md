---
slug: testing-firmware-off-and-on-target
name: "Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI"
subjects: [embedded-firmware]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven]]", "[[The cross toolchain and the linker script as the placement of code and data]]"]
causes: []
neighbour: ["[[Debugging real-time code: probe, breakpoints, trace and the cost of printf]]", "[[The state machine as the structure of event-driven firmware]]", "[[Undefined behaviour with nothing underneath to catch it]]", "[[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]"]
same_principle: []
analogy:
  - target: "[[Unit tests with mocked dependencies, integration tests against a staging environment, and CI]]"
    breaks_where: "a service's dependencies are other software and can be mocked faithfully; firmware's dependencies are physics and silicon, so a fake register captures what the code wrote but not what the hardware would have done, a simulator models the core but rarely the peripheral's timing quirks, and the staging environment is a rack of real boards with wires that CI must own"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why testing firmware on the target alone fails and what the alternative is: on-target testing is 'slow and inconvenient', needs a board per developer and per CI job, cannot drive most error paths (a flash that fails, a bus that times out, a packet that is malformed) and reports failures through a debugger or an LED; the way out is to notice that most firmware logic is not hardware, protocol parsers, state machines, storage layouts, schedulers of work, and to compile that logic for the host with the register boundary replaced by a stub, fake or mock, so that 'testing a majority of the firmware only takes a minute' and 'regressions are caught immediately when running tests locally or in CI'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-unit-testing-profiling-debug-interfaces.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'build the logic on your laptop with a pretend hardware layer underneath, test it there in seconds, and keep the real boards for the few things only real hardware can show'"
  - id: c2
    slot: mechanism
    text: "Explains the layers of the approach and what each can verify: a unit test on the host compiles a module with the same compiler flags for integer width where possible (Zephyr's native_sim defaults to a 32-bit build 'as some bugs are dependent on the size of pointers and longs') and replaces the driver or HAL calls with a stub that returns canned values, a fake that models the peripheral's state (a fake flash with pages and erase counts), or a mock that asserts the calls made; the same host build can run under ASan and UBSan to catch what the target never reports; a simulator or emulator (Zephyr's native_sim runs the whole kernel and application as a Linux executable with simulated time, Renode models a board) runs the real scheduler and real drivers against modelled peripherals, deterministically, so a race can be replayed; and hardware-in-the-loop puts the real binary on a real board wired to instruments and stimulus, driven by CI, for the few properties that depend on silicon and timing."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-testing-native-sim-coredump-tfm.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the limits of each layer and the design pressure it creates: a host test cannot see a register side effect, a bus timing, a cache line, an interrupt priority or a stack size, so a module that passes every unit test can still fail on target in exactly the embedded-specific ways, and 'testing firmware drivers and hardware is very different and time is best spent writing functional and integration tests that run on target'; a simulator shares the peripheral model's blind spots and runs 'as fast as the host compute power would allow', so it proves logic and ordering, not performance; hardware-in-the-loop is slow, flaky when wires and instruments are, and costs a rack that must be maintained; and because off-target testing is only possible where the code has a seam at the hardware boundary, it forces the architecture that drivers, HALs and state machines were already recommending, with the register access isolated behind a small interface that can be faked."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-unit-testing-profiling-debug-interfaces.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: the seam it needs is the register boundary of [[Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven]], and the most testable code is [[The state machine as the structure of event-driven firmware]]; the host build is a second configuration of [[The cross toolchain and the linker script as the placement of code and data]] with integer widths matched; the host's sanitizers catch [[Undefined behaviour with nothing underneath to catch it]] before the target hides it; what cannot be tested off target is handed to [[Debugging real-time code: probe, breakpoints, trace and the cost of printf]]; and the hardware-in-the-loop rack is the automated form of [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-testing-native-sim-coredump-tfm.md
    source_confidence: solid
  - id: m1
    text: "'firmware can only be meaningfully tested on the real hardware'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/interrupt-unit-testing-profiling-debug-interfaces.md
    source_confidence: solid
  - id: m2
    text: "'a module that passes its host unit tests under the sanitizers will behave the same on the target'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/zephyr-testing-native-sim-coredump-tfm.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A settings-storage module has a bug that only appears after thousands of writes and a power loss at the wrong moment. The team has one board and a flaky bench supply. Describe how you would get this bug under test in under a minute per run, what you would fake, and what you would still have to confirm on the board."
  - lens: what_if
    text: "If a project compiled its host unit tests as 64-bit native code with the host's int sizes, which classes of firmware bug would the tests become blind to, and why?"
  - lens: why_not
    text: "Why not invest everything in a full board simulator that models every peripheral, so that no fakes and no hardware rack are needed?"
---

# Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI

**In one breath.** Most firmware logic is not hardware. Compile it on your laptop with the hardware faked and test it in seconds; keep the real boards for what only silicon can tell you.

**Why it exists.** Testing only on the target is slow, needs a board per developer and per CI job, cannot easily drive error paths like a failing flash or a bus timeout, and reports through a debugger or an LED. But parsers, state machines, storage layouts and work schedulers do not care what chip they run on. Build them for the host and most of the firmware tests in about a minute, with regressions caught locally or in CI.

**How it works.** Cut at the register boundary, the seam that [[Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven]] already gives you. Replace the driver calls with a stub that returns canned values, a fake that models the peripheral (a fake flash with pages and erase counts), or a mock that checks which calls were made. Match integer widths where you can, because some bugs depend on pointer and long sizes. Run the host build under sanitizers to catch the undefined behaviour the target never reports. One step up, a simulator such as Zephyr's native_sim or Renode runs the real kernel and drivers against modelled peripherals with simulated time, so an ordering bug replays the same way each run. At the top, hardware-in-the-loop puts the real binary on real boards wired to instruments, driven by CI.

**Where it breaks.** Each layer is blind to something. A host test cannot see register side effects, bus timing, cache lines, interrupt priorities or stack size, so code that passes every unit test can still fail on target in exactly the embedded ways. Drivers are better tested on target. A simulator shares its model's blind spots and proves logic and order, not performance. A hardware rack is slow, flaky when its wires are, and needs upkeep. The rest goes to [[Debugging real-time code: probe, breakpoints, trace and the cost of printf]]. And no seam, no off-target test, which pushes you toward small, fakeable hardware interfaces.

**Nearest thing you already know.** It is unit tests with mocks, integration tests on staging, and CI. The analogy stops at what gets mocked: a service's dependencies are software and mock faithfully, while firmware's are physics and silicon, so a fake records what the code wrote, not what the hardware would have done.

## Notes

The on-target pain points, the stub/fake/mock distinction and the driver caveat are from the Interrupt unit-testing post; native_sim's 32-bit default, simulated time and the sanitizers (ASan, UBSan) from Zephyr. Hardware-in-the-loop is described from general practice without a cached source.

## Sources

- [Interrupt: embedded C/C++ unit testing basics](sources/embedded-firmware/interrupt-unit-testing-profiling-debug-interfaces.md)
- [Zephyr: Ztest and native_sim](sources/embedded-firmware/zephyr-testing-native-sim-coredump-tfm.md)
- [Interrupt: device firmware update cookbook (Renode)](sources/embedded-firmware/interrupt-firmware-update-and-code-signing.md)
