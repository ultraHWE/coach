---
slug: reliability-failure
name: A reliability failure in a system
question: How does a system notice that something has failed, keep the damage contained, recover, and prove that it can, in
  every field I work in?
columns:
- id: firmware
  name: Firmware and the MCU
  subjects:
  - embedded-firmware
  - embedded-compute-platforms
- id: networking
  name: Networking (TCP and the stack)
  subjects:
  - internet-transport
  - osi-model
- id: buses
  name: Buses (CAN, I2C, USB)
  subjects:
  - embedded-interfaces
- id: robot
  name: ROS 2 and the fleet
  subjects:
  - ros2-and-autonomy
  - autonomous-edge-systems
- id: power-memory
  name: Power, memory and the board
  subjects:
  - power-electronics-and-protection
  - memory-technologies
  - high-speed-digital-design
  - pcb-layout
stages:
- id: cause
  name: What goes wrong
  question: What is the fault, and why does it raise no flag by itself?
- id: detect
  name: How it is noticed
  question: What independent evidence tells the system something has failed?
- id: contain
  name: What limits the damage
  question: What stops one failure from taking the rest down?
- id: recover
  name: How it recovers
  question: What brings the system back to a known-good state, and what if the fault recurs?
- id: prove
  name: What proves it works
  question: How do you know the detection and recovery are real before the field finds out?
cells:
- stage: cause
  column: firmware
  concepts:
  - '[[Stack sizing and stack overflow as silent corruption]]'
  - '[[Mutexes, priority inversion and priority inheritance]]'
  - '[[The ISR-to-main race: atomicity, critical sections and disabling interrupts]]'
  - '[[Undefined behaviour with nothing underneath to catch it]]'
- stage: cause
  column: networking
  concepts:
  - '[[Loss as the congestion signal: fast retransmit and recovery]]'
  - '[[Head-of-line blocking]]'
- stage: cause
  column: buses
  concepts:
  - '[[I2C stuck bus]]'
- stage: cause
  column: robot
  concepts:
  - '[[The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt]]'
  - '[[Executor starvation and message loss under load: slow callbacks, full queues, UDP fragments and socket buffers]]'
  - '[[QoS mismatch: incompatible profiles connect nothing and say nothing]]'
  - '[[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]]'
- stage: cause
  column: power-memory
  concepts:
  - '[[Automotive transients: load dump and cold crank]]'
  - '[[Power sequencing failures]]'
  - '[[Soft errors and ECC]]'
  - '[[Row hammer]]'
- stage: detect
  column: firmware
  concepts:
  - '[[The watchdog timer]]'
  - '[[Faults, asserts, reset causes and post-mortem without a console]]'
- stage: detect
  column: networking
  concepts:
  - '[[Retransmission and the retransmission timeout]]'
- stage: detect
  column: buses
  concepts:
  - '[[CAN error detection and error confinement]]'
- stage: detect
  column: robot
  concepts:
  - '[[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]]'
  - '[[Loss-of-link behaviours: how a node knows the link is gone and what it does next]]'
  - '[[Discovery without a registry: multicast, gossip, static peers and the discovery storm]]'
- stage: detect
  column: power-memory
  concepts:
  - '[[Reset and the boot chain]]'
- stage: contain
  column: firmware
  concepts:
  - '[[The watchdog as a software contract: kick only from a health-checking loop]]'
  - '[[The MPU as the only process isolation you get]]'
- stage: contain
  column: networking
  concepts:
  - '[[Loss as the congestion signal: fast retransmit and recovery]]'
- stage: contain
  column: buses
  concepts:
  - '[[CAN error detection and error confinement]]'
- stage: contain
  column: robot
  concepts:
  - '[[Fail-safe against fail-operational: watchdogs, geofences and the simplex architecture]]'
  - '[[Split brain across a partitioned fleet]]'
- stage: contain
  column: power-memory
  concepts:
  - '[[Soft errors and ECC]]'
- stage: recover
  column: firmware
  concepts:
  - '[[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]]'
  - '[[Commit only after proof: keep the old state in force until the new one has shown it works]]'
- stage: recover
  column: networking
  concepts:
  - '[[Retransmission and the retransmission timeout]]'
- stage: recover
  column: buses
  concepts:
  - '[[I2C stuck bus]]'
- stage: recover
  column: robot
  concepts:
  - '[[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]]'
  - '[[Fleet updates: A/B over-the-air with rollback and schema evolution on the bus]]'
  - '[[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]]'
- stage: recover
  column: power-memory
  concepts:
  - '[[Storing settings in flash: write granularity, wear and power loss]]'
- stage: prove
  column: firmware
  concepts:
  - '[[Testing firmware: off-target unit tests with fakes, simulators, hardware-in-the-loop and CI]]'
  - '[[Debugging real-time code: probe, breakpoints, trace and the cost of printf]]'
- stage: prove
  column: networking
  concepts: []
- stage: prove
  column: buses
  concepts: []
- stage: prove
  column: robot
  concepts:
  - '[[Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection]]'
- stage: prove
  column: power-memory
  concepts: []
principles:
- '[[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]'
- '[[A check matched to its error model: parity, checksum, CRC and ECC each catch what their own medium breaks]]'
- '[[Commit only after proof: keep the old state in force until the new one has shown it works]]'
- '[[The budget and the margin: subtract every known loss from what is available, and design to what remains]]'
confirmed: true
proposed_in: inbox/threads/reliability-failure.md
created: '2026-10-13'
tags:
- reliability
- failure
---

## Why these belong together

Every column tells the same story in its own vocabulary. A fault that raises no flag by itself (a wedged main loop, a lost packet, a slave holding SDA low, a publisher whose QoS silently does not match, a soft error in DRAM) is noticed only by an independent agent that expects positive evidence on time: the watchdog, the retransmission timer, the CAN error counters, the DDS liveliness lease, the brown-out and reset logic. That is one principle, [[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]], with five instances already linked. Containment is where the fields differ most: firmware isolates with the MPU and a watchdog contract that proves the right tasks ran, CAN confines a babbling node by counting its errors, a fleet falls back to a safe behaviour or detects its own split, memory corrects what its error model predicts. Recovery is the second shared principle, [[Commit only after proof]]: swap the image only after the new one has run, journal settings so a power loss leaves the old record intact, roll a fleet back when the update does not report in.

## Gaps this thread makes visible

- The causes in the first row have no `causes` link to the detectors in the second: stack overflow, priority inversion and the ISR race do not yet point at the watchdog reset, and load dump and power sequencing do not point at the reset chain. Those are the first links to propose from a graded answer or a `/review-graph`.
- The "prove" row is empty for networking, buses and power: there is no concept yet for protocol conformance or fault-injection testing, for bus analysers and error-frame injection, or for surge and ESD test campaigns (the power subject has the standards but not the test as a concept). Candidates for `/add-subject` or `/open-layer`.
- Networking's "contain" cell leans on congestion control, which is a different kind of containment (of load, not of a fault); a head-of-line-blocking or circuit-breaker concept would fit better and does not exist.

## How to read it

Across a row: the same move in five fields. Down a column: one field's whole failure story, in the order you would explain it in an interview. Colour: how comfortable you are with each piece today.
