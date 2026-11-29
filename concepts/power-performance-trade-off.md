---
slug: power-performance-trade-off
name: "Power versus performance"
subjects: [embedded-compute-platforms]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Clocks, oscillators and the PLL]]"]
causes: []
neighbour: ["[[Power domains and sleep modes]]", "[[Nvidia Jetson Orin NX as a system-on-module]]", "[[Hailo-15H and neural-network accelerators]]", "[[The bandwidth-versus-efficiency trade-off]]"]
same_principle: []
analogy:
  - target: "[[A car's fuel economy versus speed]]"
    breaks_where: "a parked car burns nothing, but a powered chip leaks even when idle, so the slowest setting is not the most economical per task"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the trade-off from the physics: a processor's rate of useful work is bounded by the energy it may dissipate (a battery or a thermal path), and switching power rises with clock frequency and steeply with supply voltage because each switched node charges a capacitance to the rail every cycle, which is why vendor data quotes current per megahertz and why the MSP430's active current falls from 300 to 200 microamps per MHz when the supply drops from 3 V to 2.2 V, and why Jetson throttling lowers frequency and with it the rail voltage."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'doing work faster costs more than proportionally more energy, so you run only as fast as the job needs'"
  - id: c2
    slot: mechanism
    text: "Explains the knobs and what each gives up: lower frequency and voltage together (Jetson power modes cap online cores and CPU, GPU and memory clocks to fit 10, 15 or 25 W); gate the clock to idle blocks (ARM's architectural clock gating, MSP430 peripherals that stop with their clock); gate the power and retain state (deep sleep with a wake-up interrupt controller); and move work into fixed-function hardware that does it in fewer joules (a timer generating PWM with no CPU, tensor cores or a dataflow NPU for multiply-accumulates), each step buying energy with flexibility or latency."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-power-and-thermal.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where the simple rule fails: at the bottom leakage and always-on circuits set a floor (MSP430 LPM4 at 0.1 microamps), so below some point running slower no longer saves energy per task and the better strategy is to finish fast and sleep, which TI states as maximising time in LPM3; at the top heat must leave the package, so Jetson throttles at 99 C whatever mode is set; and the deeper the saving the longer the recovery (oscillator and PLL restart, state reload), so a deadline limits how far down you may go."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: its instances are [[Power domains and sleep modes]] on a microcontroller, the nvpmodel budgets and thermal ladder of [[Nvidia Jetson Orin NX as a system-on-module]], and the specialisation argument of [[Hailo-15H and neural-network accelerators]] (20 TOPS under 5 W by doing only inference); frequency is set in [[Clocks, oscillators and the PLL]]; and performance per watt is only meaningful at a stated workload and operating corner, which is the TOPS caveat."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/electronicdesign-neural-inferencing-misconceptions.md
    source_confidence: solid
  - id: m1
    text: "a lower clock always saves energy per task"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: m2
    text: "a processor's power rating is a fixed property of the chip, independent of workload and temperature"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/nvidia-jetson-power-and-thermal.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A battery-powered sensor node runs its control loop at the lowest clock available 'to save power', and the battery life comes out worse than the datasheet arithmetic suggested. What is probably happening, and what would you change?"
  - lens: what_if
    text: "If supply voltage could not be lowered along with clock frequency, which of a platform's power modes would still be worth having and which would become pointless?"
  - lens: why_not
    text: "Why do edge platforms ship with several fixed power budgets selectable in software, rather than simply running as fast as the thermal solution allows at every moment?"
---

# Power versus performance

**In one breath.** Every chip trades work rate for energy, and the exchange rate is not linear. The fastest setting costs far more than it gives, and the slowest setting is often a bad deal too.

**Why it exists.** How much work a processor can do is capped by how much energy it may spend, either from a battery or out through a thermal path. Each cycle charges tiny capacitances to the supply rail. So switching power rises with clock frequency and steeply with supply voltage. That is why datasheets quote current per megahertz, and why the MSP430 draws less per megahertz at a lower supply.

**How it works.** You get four knobs, and each buys energy with flexibility or latency. Lower frequency and voltage together; the Jetson's 10, 15 and 25 W modes on [[Nvidia Jetson Orin NX as a system-on-module]] do this by capping cores and clocks. Gate the clock to idle blocks so they stop toggling. Gate the power to whole blocks and retain their state, which is deep sleep in [[Power domains and sleep modes]]. Or move the hot loop into fixed-function hardware that does it in fewer joules: a timer generating PWM with no CPU, Tensor cores, or a dataflow NPU like [[Hailo-15H and neural-network accelerators]], which gets 20 TOPS under 5 W by doing only inference. The frequency knob itself lives in [[Clocks, oscillators and the PLL]].

**Where it breaks.** At the bottom, leakage and always-on circuits set a floor. Below some speed, running slower stops saving energy per task, and the better plan is finish fast, then sleep. At the top, heat must leave the package, so the Jetson throttles at 99 C whatever mode you set. And the deeper the saving, the longer the recovery: oscillators restart, state reloads, so a deadline limits how far down you can go. Performance per watt also means nothing without a stated workload and temperature, which is the TOPS caveat.

**Nearest thing you already know.** It is a car's fuel economy versus speed: flat out burns disproportionately. The analogy stops at parking: a parked car burns nothing, but a powered chip leaks while idle, so the slowest setting is not the cheapest per task.

## Notes

The cached sources show the direction and the numbers (MSP430 current versus mode and supply; Jetson DVFS, budgets and trip points; ARM clock and power gating) but none states the C V-squared f law itself, so criterion c1 is marked thin on that point. The old body stated power grows with the square of supply voltage; that is the textbook law, unsourced here. The RF subject's [[The bandwidth-versus-efficiency trade-off]] is listed as a neighbour because it is the same shape of argument in a different domain, not the same mechanism.

## Sources

- [MSP430x2xx Family User's Guide (TI SLAU144K)](sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md)
- [Jetson power and thermal (Nvidia r36.3)](sources/embedded-compute-platforms/nvidia-jetson-power-and-thermal.md)
- [Cortex-M for Beginners (ARM, 2016)](sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md)
- [Top Four Misconceptions About Neural Inferencing (Electronic Design)](sources/embedded-compute-platforms/electronicdesign-neural-inferencing-misconceptions.md)
