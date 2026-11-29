---
slug: low-power-firmware-and-duty-cycle
name: "Low power in software: scheduler-driven sleep, wake sources and the duty-cycle arithmetic"
subjects: [embedded-firmware]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Power domains and sleep modes]]", "[[The tick, time bases and software timers]]", "[[The interrupt service routine as a callback that preempts you mid-statement]]"]
causes: []
neighbour: ["[[The watchdog as a software contract: kick only from a health-checking loop]]", "[[Superloop or RTOS: when the kernel pays for itself]]", "[[Clocks, oscillators and the PLL]]", "[[Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven]]"]
same_principle: ["[[Power versus performance]]"]
analogy:
  - target: "[[Scaling a service to zero between requests]]"
    breaks_where: "scale-to-zero trades cold-start latency for cost on a bill that can be paid; a sleeping microcontroller trades wake latency for microamps from a battery that cannot be refilled, and the arithmetic is dominated by how long and how often it is awake rather than by how deeply it sleeps"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the budget and the surprising conclusion that follows from it: a device meant to run for years from a small battery has an average current budget set by the battery, not by the chip (Ganssle: a CR2032 has about 225 mAh and no vendor guarantees more than ten years of shelf life, so 'a system running for ten years off a CR2032 battery can only consume 2.5 uA on average'), and since the deepest sleep currents are now tens of nanoamps, 'MCU sleep currents are almost irrelevant' and the budget is spent almost entirely in the brief periods the device is awake, so the firmware's job is to make those periods as short and as rare as the function allows."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/ganssle-ultra-low-power.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'average current is the awake current times the fraction of time awake, plus a tiny sleep current; shorten and space out the awake time and the sleep current hardly matters'"
  - id: c2
    slot: mechanism
    text: "Explains how the scheduler drives sleep and what the kernel must get right: with nothing to run the idle task is the only thing scheduled, so that is where sleep is entered; Zephyr's idle thread locks interrupts, asks the policy manager for the deepest power state whose minimum residency plus exit latency fits the time until the next scheduled event ('the sum of the minimum residency value and the latency to exit the mode must be less than or equal to the system idle time duration scheduled by the kernel'), suspends devices, enters the state, and on wake resumes devices and corrects the kernel's clock for the time asleep; a periodic tick would wake the core uselessly, so tickless idle stops the tick and programs a one-shot timer for the next deadline instead; and 'it is the application's responsibility to set up a wake-up event', a timer, a real-time clock, a GPIO edge or a peripheral interrupt, bearing in mind that 'not all peripherals may be active' in every state."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-power-management-and-flash-storage.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the traps that eat the budget: a sleep entered between checking a flag and the interrupt that sets it is missed and the core sleeps until some other event ('this can cause the CPU to idle until another interrupt occurs, which might be never'), so the check-and-sleep must be atomic; running fast to finish sooner and sleep longer is usually right but the vendors' advice is 'naive' because start-up of oscillators and regulators is itself a cost; a watchdog that must be kicked more often than the device wants to wake forces wake-ups and must be chosen or clocked for the sleep period; peripherals, pull-ups, LEDs and leaking capacitors draw current the chip's datasheet never mentions; 'typical' current figures are not design figures ('never, ever, use a typical specification as design guidance'); and average current can only be known by measuring it over whole duty cycles with an instrument that captures microamp sleeps and milliamp bursts in the same trace."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/ganssle-ultra-low-power.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: the states it enters are [[Power domains and sleep modes]] and the clocks it stops are [[Clocks, oscillators and the PLL]]; the tick it suspends is [[The tick, time bases and software timers]] and the wake source is [[The interrupt service routine as a callback that preempts you mid-statement]]; the kernel's idle hook is one reason to accept the cost in [[Superloop or RTOS: when the kernel pays for itself]]; the watchdog constraint belongs to [[The watchdog as a software contract: kick only from a health-checking loop]]; drivers must suspend and resume their peripherals as in [[Drivers and the HAL: a state machine over registers, blocking, interrupt-driven or DMA-driven]]; and the whole trade is the software face of [[Power versus performance]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-power-management-and-flash-storage.md
    source_confidence: solid
  - id: m1
    text: "'battery life is determined mainly by the microcontroller's deep-sleep current'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/ganssle-ultra-low-power.md
    source_confidence: solid
  - id: m2
    text: "'the idle task can simply execute a sleep instruction whenever it runs; the kernel's tick will wake it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/zephyr-kernel-threads-and-scheduling.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A sensor node sleeps at 2 microamps, wakes every ten seconds for a 20 ms measurement at 8 mA, and sends a radio packet every minute for 50 ms at 20 mA. Work out roughly where the average current goes, say which change would halve it, and explain why switching to a part with a 200 nA sleep current would not."
  - lens: what_if
    text: "If the kernel kept its periodic tick running during sleep instead of going tickless, what would the device gain in simplicity and what would it cost in the duty-cycle arithmetic?"
  - lens: why_not
    text: "Why not run the core at its lowest clock all the time to save power, instead of sleeping and waking at full speed?"
---

# Low power in software: scheduler-driven sleep, wake sources and the duty-cycle arithmetic

**In one breath.** Battery life is decided by how long and how often you are awake, not by how deeply you sleep. The firmware's job is to wake rarely and finish fast.

**Why it exists.** A device that must run for years on a coin cell gets its current budget from the battery, not the chip. A CR2032 lasting ten years allows about 2.5 microamps on average. Deep-sleep currents are now tens of nanoamps, so sleep barely registers. Average current is roughly the awake current times the fraction of time awake. Almost the whole budget goes on the brief moments the device is running.

**How it works.** When no task is ready, the idle task runs, so that is where sleep happens. The kernel looks at the time until the next scheduled event and picks the deepest power state whose entry and exit cost fits. It suspends devices and stops the periodic tick, since a tick would only wake the core for nothing; a one-shot timer is set for the next deadline instead. Then it sleeps. On wake it resumes devices and corrects its clock for the time asleep. Something has to wake it: a timer, a real-time clock, a pin edge or a peripheral interrupt. Arranging that is your job, and you must check that source still runs in the state you chose.

**Where it breaks.** Check a flag, then sleep, and the interrupt that sets the flag can land in between; the core then sleeps until some other event, maybe never. So check-and-sleep must be atomic. "Run fast, sleep long" is usually right, but oscillators and regulators cost energy to start. A watchdog that needs kicking more often than you want to wake forces extra wake-ups; see [[The watchdog as a software contract: kick only from a health-checking loop]]. Pull-ups, LEDs, peripherals and leaky capacitors draw current the chip's datasheet never mentions. Typical figures are not design figures. And you only know the average by measuring whole duty cycles with an instrument that sees microamp sleeps and milliamp bursts in one trace.

**Nearest thing you already know.** It is scaling a service to zero between requests. The analogy stops at the bill: scale-to-zero trades cold-start latency for money, while sleep trades wake latency for microamps from a battery you cannot refill, and the maths is ruled by awake time, not sleep depth.

## Notes

The budget, the irrelevance of sleep current, the typical-specification warning and the running-fast caveat are from Ganssle's report; the idle-thread sequence, residency policy and wake-source responsibility from Zephyr's power management documentation; the atomic idle race from Zephyr's scheduling page; tickless idle from the FreeRTOS kernel book's tickless option.

## Sources

- [Ganssle: designing ultra-low power systems](sources/embedded-firmware/ganssle-ultra-low-power.md)
- [Zephyr: system power management](sources/embedded-firmware/zephyr-power-management-and-flash-storage.md)
- [Zephyr: CPU idling and the atomic idle race](sources/embedded-firmware/zephyr-kernel-threads-and-scheduling.md)
- [FreeRTOS Kernel Book: tickless idle option](sources/embedded-firmware/freertos-kernel-book-heap-and-tasks.md)
