---
subject: cross-new-subjects
date: '2026-10-13'
trigger: review-graph
decisions:
- kind: merge
  what: qos-mismatch-silent-no-match into qos-mismatch-silent-no-messages
  decision: approved
  note: drop qos-mismatch-silent-no-match; keep qos-mismatch-silent-no-messages with subjects ros2-and-autonomy, autonomous-edge-systems
- kind: move
  what: 'data-centric-mission-platform: definition -> design_pattern'
  decision: approved
  note: the file's own name and definition describe a pattern ('the pattern fixes a small set of shared record types as the
    only interface... and replicates the model across a network of nodes'), composed from global-data-space, entities-tracks
    and intent-based-tasking with Lattice as the public example; it is a reusable architecture, like publish-subscribe-decoupling
    and zero-trust-between-nodes, which are filed as design_pattern, not a definition of a term like ddil-environment-and-the-edge-cloud-split
    or global-data-space
- kind: concept
  what: run-to-completion-and-never-block-the-dispatcher
  decision: approved
  note: new principle concept, inbox/cross-new/run-to-completion-and-never-block-the-dispatcher.md; subjects ros2-and-autonomy,
    embedded-firmware
- kind: concept
  what: commit-only-after-proof
  decision: approved
  note: new principle concept, inbox/cross-new/commit-only-after-proof.md; subjects embedded-firmware, autonomous-edge-systems,
    ros2-and-autonomy
- kind: concept
  what: stamp-at-the-source-and-bound-the-staleness
  decision: approved
  note: new principle concept, inbox/cross-new/stamp-at-the-source-and-bound-the-staleness.md; subjects ros2-and-autonomy,
    autonomous-edge-systems
- kind: link
  what: xn001 ros2-control-and-the-control-loop same_principle hardware-abstraction-layers
  decision: approved
  note: 'same-principle: the hardware component plugin that exposes each joint''s state and command interfaces to the controllers
    is a HAL at the ROS 2 level: the controller never sees the bus or the register'
- kind: link
  what: xn002 sensors-drivers-and-sensor-msgs same_principle hardware-abstraction-layers
  decision: approved
  note: 'same-principle: the driver node hides the device''s protocol behind a sensor_msgs type with fixed units and frames,
    so every consumer is written to the contract and not to the sensor'
- kind: link
  what: xn003 multi-machine-graphs-and-micro-ros same_principle layering-and-abstraction
  decision: approved
  note: 'same-principle: DDS-XRCE replaces DDS under an unchanged rcl because the rmw boundary is a layer cut: the chip''s
    topics look like any other node to every tool above the cut'
- kind: link
  what: xn004 qos-policies-and-request-offered-compatibility same_principle timeout-as-the-failure-detector
  decision: approved
  note: 'same-principle: the liveliness lease and the deadline policy are the principle written into the middleware: a publisher
    is alive only while positive evidence keeps arriving within the lease'
- kind: link
  what: xn005 loss-of-link-behaviours same_principle timeout-as-the-failure-detector
  decision: approved
  note: 'same-principle: a lost link makes no sound; MQTT keep-alive, the DDS liveliness lease and the deadline each declare
    the far side gone when its evidence stops arriving on time, as the file''s own c5 says'
- kind: link
  what: xn006 discovery-without-a-registry same_principle timeout-as-the-failure-detector
  decision: approved
  note: 'same-principle: presence on a brokerless bus is a lease that expires when announcements stop, and gossip adds indirect
    probes and a suspicion period: the detector is the timeout, with the lease length as its trade-off'
- kind: link
  what: xn007 cap-for-a-fleet-that-must-act-now same_principle timeout-as-the-failure-detector
  decision: rejected
  note: 'left out: a resemblance rather than one principle, as the reviewer itself noted'
- kind: link
  what: xn008 dds-rtps-and-the-rmw-layer same_principle negotiate-before-committing
  decision: approved
  note: 'same-principle: endpoint discovery exchanges each side''s topic, type and QoS and only matching pairs connect before
    any sample flows: detect the partner, exchange abilities, agree by one rule, then send'
- kind: link
  what: xn009 discovery-without-a-registry same_principle negotiate-before-committing
  decision: approved
  note: 'same-principle: the endpoint exchange after participant discovery (SEDP, Zenoh scouting) is the ability exchange
    of the principle, done pairwise because there is no registry to hold the agreement'
- kind: link
  what: xn010 stack-sizing-and-stack-overflow same_principle budget-and-margin-principle
  decision: approved
  note: 'same-principle: a stack is a fixed reservation that must cover the longest call chain plus the deepest interrupt
    nesting at the same instant, with margin, because exceeding it corrupts silently: the budget principle with bytes as the
    quantity'
- kind: link
  what: xn011 static-allocation-and-bounded-heap same_principle budget-and-margin-principle
  decision: approved
  note: 'same-principle: static placement makes the RAM total known at link time and removes failure handling; a bounded heap
    or fixed pools is the margin kept for what cannot be sized statically'
- kind: link
  what: xn012 low-power-firmware-and-duty-cycle same_principle budget-and-margin-principle
  decision: approved
  note: 'same-principle: the battery sets an average current budget, awake current times fraction awake is spent against it,
    and every trap (a missed sleep, a watchdog wake) is a loss subtracted before the margin'
- kind: link
  what: xn013 fleet-time-sync-ptp-holdover-and-drift same_principle budget-and-margin-principle
  decision: approved
  note: 'same-principle: the file''s c3 is a drift budget: during holdover the clock error grows at the oscillator''s drift
    rate, so the mission duration and the fusion tolerance decide which oscillator and which bound on staleness'
- kind: link
  what: xn014 tf2-transform-tree-and-time-travel same_principle propagation-delay-against-the-unit-time
  decision: approved
  note: 'same-principle: the ''extrapolation into the future'' error exists because a broadcast transform takes time to arrive
    relative to the lookup instant: the medium''s delay against the sample period decides whether ''now'' is answerable'
- kind: link
  what: xn015 delay-tolerant-networking-and-why-tcp-fails-there same_principle propagation-delay-against-the-unit-time
  decision: approved
  note: 'same-principle: TCP''s handshake and retransmission timer assume a round trip that is small and steady against the
    session; when the path''s delay is hours against a session of seconds the design flips to store-carry-forward'
- kind: link
  what: xn016 autonomy-levels-and-the-on-board-loop same_principle propagation-delay-against-the-unit-time
  decision: approved
  note: 'same-principle: at the lower levels the link''s latency sits inside the sense-decide-act loop and bounds the machine;
    moving the loop on board takes the delay out of the loop period, which is the ratio the principle names'
- kind: link
  what: xn017 dds-rtps-and-the-rmw-layer same_principle end-to-end-vs-hop-by-hop
  decision: approved
  note: 'same-principle: DDS runs over UDP and rebuilds sequencing, heartbeats, acknowledgements and retransmission inside
    the middleware, in the ends, so that the transport underneath can be swapped or lossy'
- kind: link
  what: xn018 delivery-semantics-ordering-and-backpressure same_principle end-to-end-vs-hop-by-hop
  decision: approved
  note: 'same-principle: exactly once cannot be had from the messaging layer because the effect happens in the receiving process;
    at least once with an idempotent receiver is the end-to-end argument''s own conclusion'
- kind: link
  what: xn019 brokered-vs-brokerless-pubsub same_principle end-to-end-vs-hop-by-hop
  decision: approved
  note: 'same-principle: the file''s c5 names it: a broker is a relay that holds the state, a brokerless bus keeps discovery,
    history and flow control in the participants, which is the choice of where the function lives'
- kind: link
  what: xn020 bootloader-image-slots-and-update same_principle error-check-matched-to-the-error-model
  decision: approved
  note: 'same-principle: a hash catches a corrupted image and a signature catches a forged one; the file''s m2 is the principle''s
    failure, a check chosen for the wrong error model'
- kind: link
  what: xn021 debouncing-and-input-filtering same_principle error-check-matched-to-the-error-model
  decision: rejected
  note: 'left out: a resemblance rather than one principle, as the reviewer itself noted'
- kind: link
  what: xn022 topics-and-typed-messages same_principle decouple-by-data-not-by-calls
  decision: approved
  note: 'same-principle: anonymous publish-subscribe is the principle in ROS 2 form: a recorder, a viewer or a replacement
    driver joins without anyone being told, because the interface is the typed topic and not a partner'
- kind: link
  what: xn023 hierarchical-state-machines-and-active-objects same_principle decouple-by-data-not-by-calls
  decision: approved
  note: 'same-principle: an active object''s private data is reached only from its own thread and producers post events and
    never wait, which is decoupling by data inside one chip: no object depends on another being free at an instant'
- kind: link
  what: xn024 real-time-against-best-effort-and-the-latency-budget same_principle determinism-wcet-and-bounded-resources
  decision: approved
  note: 'same-principle: the Linux-and-ROS 2 statement of the firmware principle: a bounded worst case, not a low average;
    everything with an unknown wait (page faults, allocation, locks, I/O) is removed from the real-time path exactly as the
    MCU bound is earned by construction'
- kind: link
  what: xn025 determinism-wcet-and-bounded-resources same_principle real-time-against-best-effort-and-the-latency-budget
  decision: approved
  note: 'same-principle: reverse of the link above: the MCU statement of the same principle, where the bound is WCET plus
    interference against the deadline and every average-improving mechanism widens the gap'
- kind: link
  what: xn026 multi-machine-graphs-and-micro-ros same_principle determinism-wcet-and-bounded-resources
  decision: approved
  note: 'same-principle: the split between the host and the microcontroller follows the deadlines: the motor loop, encoder
    counting and safety stop go where the worst case is bounded, under an RTOS with static pools and the rclc executor'
- kind: link
  what: xn027 multi-machine-graphs-and-micro-ros same_principle assume-disconnection-local-authority-global-intent
  decision: approved
  note: 'same-principle: the microcontroller keeps the reflexes (safety stops, the motor loop) under its own authority while
    the host sends setpoints as intent, so losing the agent link cannot take the stop away: the principle at the scale of
    one robot'
- kind: link
  what: xn028 nodes-callbacks-and-executors neighbour rtos-tasks-and-priority-scheduling
  decision: approved
  note: 'neighbour: the executor is a scheduler without priorities or preemption: round-robin over a ready set, where the
    RTOS gives fixed priorities and a switch mid-statement; a ROS 2 learner should see what the executor lacks'
- kind: link
  what: xn029 rtos-tasks-and-priority-scheduling neighbour nodes-callbacks-and-executors
  decision: approved
  note: 'neighbour: the kernel''s scheduler is what the ROS 2 executor is not: it preempts; the executor serves callbacks
    round-robin on one thread and documents its own priority inversion'
- kind: link
  what: xn030 nodes-callbacks-and-executors neighbour isr-as-preempting-callback
  decision: approved
  note: 'neighbour: ''callback'' in two senses: a ROS 2 callback runs to completion on an event loop and can take as long
    as it likes at everyone''s expense, an ISR preempts between two instructions and may wait for nothing'
- kind: link
  what: xn031 isr-as-preempting-callback neighbour nodes-callbacks-and-executors
  decision: approved
  note: 'neighbour: the firmware file''s m1 (''a handler runs after the current function finishes, like a callback on an event
    loop'') is exactly how a ROS 2 callback does run; the contrast is the lesson'
- kind: link
  what: xn032 nodes-callbacks-and-executors neighbour superloop
  decision: approved
  note: 'neighbour: a single-threaded executor is a superloop over a wait set: cooperative, run to completion, one slow job
    stalls every other; the firmware file names the same failure and the same fix (chop or defer)'
- kind: link
  what: xn033 superloop neighbour nodes-callbacks-and-executors
  decision: approved
  note: 'neighbour: the ROS 2 executor is the superloop a backend engineer meets first; the executor''s history-overwrite
    and round-robin are the loop''s ''next pass'' with a middleware queue underneath'
- kind: link
  what: xn034 real-time-against-best-effort-and-the-latency-budget neighbour mutex-priority-inversion-and-inheritance
  decision: approved
  note: 'neighbour: the ROS 2 file removes ''blocking locks (priority inversion)'' from the real-time path by rule; the firmware
    file is the mechanism and the Pathfinder case that shows why'
- kind: link
  what: xn035 real-time-against-best-effort-and-the-latency-budget neighbour static-allocation-and-bounded-heap
  decision: approved
  note: 'neighbour: ''no dynamic allocation on the real-time path'' is the Linux form of the firmware trade-off: preallocate,
    bound message sizes, use a real-time allocator'
- kind: link
  what: xn036 multi-machine-graphs-and-micro-ros neighbour superloop-versus-rtos
  decision: approved
  note: 'neighbour: micro-ROS runs rclc on FreeRTOS, Zephyr or NuttX, so putting a ROS 2 client on the chip is a decision
    that the kernel pays for itself; the firmware file is that decision'
- kind: link
  what: xn037 superloop-versus-rtos neighbour multi-machine-graphs-and-micro-ros
  decision: approved
  note: 'neighbour: a microcontroller that must join a ROS 2 graph is one of the cases where the kernel is required rather
    than chosen: the agent transport, the rclc executor and the motor loop need separate tasks'
- kind: link
  what: xn038 multi-machine-graphs-and-micro-ros neighbour rtos-tasks-and-priority-scheduling
  decision: approved
  note: 'neighbour: the rclc executor runs as one task among the motor and sensor tasks, below the safety stop in priority;
    the firmware file is what ''task'' and ''priority'' mean there'
- kind: link
  what: xn039 multi-machine-graphs-and-micro-ros neighbour drivers-and-the-hal
  decision: approved
  note: 'neighbour: the XRCE transport over serial or USB and the IMU and encoder sampling on the chip are drivers in the
    firmware sense: a state machine over registers, interrupt- or DMA-driven'
- kind: link
  what: xn040 multi-machine-graphs-and-micro-ros neighbour static-allocation-and-bounded-heap
  decision: approved
  note: 'neighbour: micro-ROS uses static memory pools and advertises under 75 KB of flash and a few KB of RAM; the firmware
    file is why the pools are static and what the budget means'
- kind: link
  what: xn041 multi-machine-graphs-and-micro-ros neighbour firmware-without-an-os
  decision: approved
  note: 'neighbour: what ''ROS 2 cannot run on the microcontroller'' means: there is no operating system there, only the image
    in flash and an RTOS in the same address space'
- kind: link
  what: xn042 ros2-control-and-the-control-loop neighbour drivers-and-the-hal
  decision: approved
  note: 'neighbour: the hardware component plugin reads and writes the physical device every cycle; its blocking-read mode
    and the rule that a serial driver must not stall the loop are the firmware file''s blocking-against-interrupt-against-DMA
    choice seen from above'
- kind: link
  what: xn043 drivers-and-the-hal neighbour ros2-control-and-the-control-loop
  decision: approved
  note: 'neighbour: a ros2_control hardware component is the consumer of the driver on the host side; the read-update-write
    cycle at a fixed rate is what the driver''s waiting mode must fit inside'
- kind: link
  what: xn044 sensors-drivers-and-sensor-msgs neighbour drivers-and-the-hal
  decision: approved
  note: 'neighbour: ''driver'' at two levels: a ROS 2 driver node speaks the device''s protocol and publishes a sensor_msgs
    contract; underneath, on the chip or in the kernel, a driver is a state machine over registers'
- kind: link
  what: xn045 drivers-and-the-hal neighbour sensors-drivers-and-sensor-msgs
  decision: approved
  note: 'neighbour: the firmware driver''s upper edge (a completed transfer, a sample) is what the ROS 2 driver node turns
    into a stamped, framed, unit-correct message'
- kind: link
  what: xn046 sensors-drivers-and-sensor-msgs neighbour debouncing-and-input-filtering
  decision: approved
  note: 'neighbour: encoder edges and ADC samples are filtered on the firmware side before they become a message; the sign,
    unit and covariance the contract demands are set after that filtering'
- kind: link
  what: xn047 lifecycle-nodes-and-bringup-order neighbour state-machine-for-event-driven-firmware
  decision: approved
  note: 'neighbour: a managed node is a state machine with run-to-completion transitions, and ''activate must do nothing lengthy''
    is the firmware rule that an action never waits inside a transition'
- kind: link
  what: xn048 state-machine-for-event-driven-firmware neighbour lifecycle-nodes-and-bringup-order
  decision: approved
  note: 'neighbour: the firmware pattern at the scale of a ROS 2 process: primary states, transition callbacks that may fail,
    and application logic that lives inside Active rather than as extra states'
- kind: link
  what: xn049 lifecycle-nodes-and-bringup-order neighbour watchdog-as-software-contract
  decision: approved
  note: 'neighbour: Nav2''s bond with each server is a watchdog contract: a heartbeat that proves the server''s process is
    alive, and a bond timeout that brings the set down rather than leaving it half-alive'
- kind: link
  what: xn050 watchdog-as-software-contract neighbour lifecycle-nodes-and-bringup-order
  decision: approved
  note: 'neighbour: the lifecycle manager''s bond is the same contract at process level; the firmware file shows why a heartbeat
    from a timer proves nothing and the bond should come from the server''s working loop'
- kind: link
  what: xn051 nav2-behaviour-tree-planner-controller-recovery neighbour hierarchical-state-machines-and-active-objects
  decision: approved
  note: 'neighbour: the ROS 2 file''s m2 (''a behaviour tree is a state machine drawn as a tree'') is answered by the firmware
    file: a hierarchical state machine is the alternative orchestration, with nesting and entry and exit actions where the
    tree has Sequence, Fallback and tick'
- kind: link
  what: xn052 composition-and-intra-process-communication neighbour mpu-as-process-isolation
  decision: approved
  note: 'neighbour: the same trade-off one level down: components in one process share a crash and gain zero-copy, tasks in
    one address space share a wild write and gain nothing but the MPU''s few regions to turn it into a fault'
- kind: link
  what: xn053 packages-colcon-testing-and-distributions neighbour testing-firmware-off-and-on-target
  decision: approved
  note: 'neighbour: launch_testing starts the real nodes under a test and checks them live, which is the firmware file''s
    hardware-in-the-loop layer; colcon test per package is its host-side unit layer'
- kind: link
  what: xn054 testing-firmware-off-and-on-target neighbour packages-colcon-testing-and-distributions
  decision: approved
  note: 'neighbour: the firmware test ladder (host unit tests, simulator, hardware-in-the-loop) has its ROS 2 counterpart
    in colcon test, Gazebo and launch_testing with a domain ID per test'
- kind: link
  what: xn055 parameters-declared-yaml-and-callbacks neighbour flash-settings-wear-and-power-loss
  decision: approved
  note: 'neighbour: settings at two levels: a ROS 2 parameter lives in YAML and is read by the node at start, a firmware setting
    lives in a flash journal that must survive wear and power loss'
- kind: link
  what: xn056 sros2-and-dds-security neighbour device-security-basics
  decision: approved
  note: 'neighbour: an enclave is a directory holding a private key on a robot''s disk; the firmware file is what protecting
    a key means when the attacker holds the device'
- kind: link
  what: xn057 ros-time-sim-time-and-timestamps neighbour tick-time-bases-and-software-timers
  decision: approved
  note: 'neighbour: the three ROS clocks (steady for hardware timeouts, system for the wall, ROS time for comparison) are
    the Linux form of the firmware file''s tick against hardware timer, where the tick period is the resolution of software
    time'
- kind: link
  what: xn058 services-as-rpc-and-the-deadlock-trap neighbour isr-main-race-and-critical-sections
  decision: approved
  note: 'neighbour: the same shape of deadlock: a callback waits for a reply that only its own executor thread can deliver,
    as a handler that blocked on a lock held by the interrupted code would wait forever because the holder cannot run until
    the handler returns'
- kind: link
  what: xn059 isr-main-race-and-critical-sections neighbour services-as-rpc-and-the-deadlock-trap
  decision: approved
  note: 'neighbour: the firmware file''s ''only one side can wait'' is the ROS 2 deadlock trap in miniature: a context that
    blocks on something only the blocked context could provide'
- kind: link
  what: xn060 ros2-computation-graph neighbour firmware-without-an-os
  decision: approved
  note: 'neighbour: ''ROS 2 is not an operating system'' meets ''firmware has no operating system'': what runs on the Linux
    computer and what runs on the chip, and why the graph stops at the agent'
- kind: link
  what: xn061 topics-and-typed-messages neighbour publish-subscribe-decoupling
  decision: approved
  note: 'neighbour: the ROS 2 topic is the pattern''s instance: anonymous, typed, decoupled in space; the edge file names
    the three decouplings and what the pattern cannot give (no backpressure, no ''nobody received it'') that QoS has to add'
- kind: link
  what: xn062 publish-subscribe-decoupling neighbour topics-and-typed-messages
  decision: approved
  note: 'neighbour: ROS 2 topics are where a software engineer meets the pattern with a type system and a QoS contract bolted
    on; the ROS 2 file shows the IDL and the semantics the compiler cannot check'
- kind: link
  what: xn063 topics-and-typed-messages neighbour global-data-space
  decision: approved
  note: 'neighbour: a set of typed topics in a shared space that any node may write and read is what ROS 2 inherits from DDS;
    the edge file is the model stated without ROS'
- kind: link
  what: xn064 qos-policies-and-request-offered-compatibility neighbour delivery-semantics-ordering-and-backpressure
  decision: approved
  note: 'neighbour: reliability, history depth and lifespan are the ROS 2 knobs for the at-most-once, at-least-once, ordering
    and backpressure choices the edge file states generally, with MQTT and Kafka beside DDS'
- kind: link
  what: xn065 delivery-semantics-ordering-and-backpressure neighbour qos-policies-and-request-offered-compatibility
  decision: approved
  note: 'neighbour: DDS best effort and reliable are the edge file''s at most once and at least once; the ROS 2 file shows
    the profiles built from them and the matching rule between a request and an offer'
- kind: link
  what: xn066 executor-starvation-and-message-loss-under-load neighbour delivery-semantics-ordering-and-backpressure
  decision: approved
  note: 'neighbour: reliable QoS turning loss into stalls, and keep-last overwriting the oldest, are the edge file''s ordering
    stall and backpressure seen from inside a ROS 2 node'
- kind: link
  what: xn067 delivery-semantics-ordering-and-backpressure neighbour executor-starvation-and-message-loss-under-load
  decision: approved
  note: 'neighbour: the ROS 2 file is the concrete case: a reliable writer whose history fills and blocks publish(), a 64
    kB fragment lost that drops a whole frame'
- kind: link
  what: xn068 dds-rtps-and-the-rmw-layer neighbour discovery-without-a-registry
  decision: approved
  note: 'neighbour: SPDP and SEDP in the ROS 2 file are the multicast half of the edge file, which adds gossip, static peers
    and the storm as the general problem of finding peers with no server'
- kind: link
  what: xn069 discovery-without-a-registry neighbour dds-rtps-and-the-rmw-layer
  decision: approved
  note: 'neighbour: DDS discovery as ROS 2 runs it: one participant per process, multicast on a domain port, a lease kept
    alive; the ROS 2 file is where the general mechanism is tuned and debugged'
- kind: link
  what: xn070 multi-machine-graphs-and-micro-ros neighbour brokered-vs-brokerless-pubsub
  decision: approved
  note: 'neighbour: the micro-ROS agent is a broker reintroduced for constrained clients: the chip connects to one address
    and the agent represents it on the brokerless bus, which is the edge file''s MQTT-SN gateway case'
- kind: link
  what: xn071 brokered-vs-brokerless-pubsub neighbour multi-machine-graphs-and-micro-ros
  decision: approved
  note: 'neighbour: the edge file''s rule that brokers win for constrained clients behind a gateway has its ROS 2 instance
    in the XRCE agent: the microcontroller cannot discover or keep history itself'
- kind: link
  what: xn072 multi-machine-graphs-and-micro-ros neighbour multi-hop-mesh-and-manet-routing
  decision: approved
  note: 'neighbour: a multi-robot graph over radio has no multicast and links that change by the second; discovery needs initial
    peers or a discovery server, and the edge file is why the network underneath behaves that way'
- kind: link
  what: xn073 multi-machine-graphs-and-micro-ros neighbour discovery-without-a-registry
  decision: approved
  note: 'neighbour: configured peers and the discovery server that a multi-machine graph needs where multicast is absent are
    the edge file''s static peers and the escape from the storm'
- kind: link
  what: xn074 autonomy-pipeline-sense-to-act neighbour autonomy-levels-and-the-on-board-loop
  decision: approved
  note: 'neighbour: the pipeline is the on-board loop drawn as stages; the edge file says which stages run on the machine
    and which on a human at each level, and why the link''s latency moves out of the loop as autonomy rises'
- kind: link
  what: xn075 autonomy-levels-and-the-on-board-loop neighbour autonomy-pipeline-sense-to-act
  decision: approved
  note: 'neighbour: the ROS 2 file is what the on-board loop looks like when it is built: stages with rates and frames, each
    a replaceable node'
- kind: link
  what: xn076 autonomy-pipeline-sense-to-act neighbour perception-at-the-edge
  decision: approved
  note: 'neighbour: the perceive stage is where the edge file''s inference on an accelerator sits: detections with class,
    position, confidence and time are what the next stage consumes'
- kind: link
  what: xn077 perception-at-the-edge neighbour autonomy-pipeline-sense-to-act
  decision: approved
  note: 'neighbour: perception on the device is one stage of the pipeline; the ROS 2 file names what it consumes (images,
    clouds) and what it must produce (stamped, framed detections)'
- kind: link
  what: xn078 sensors-drivers-and-sensor-msgs neighbour perception-at-the-edge
  decision: approved
  note: 'neighbour: the rates and sizes in the sensor contract (megabyte images at 5 Hz) are why inference runs beside the
    camera and why only detections leave the node'
- kind: link
  what: xn079 nav2-behaviour-tree-planner-controller-recovery neighbour fail-safe-fail-operational-and-runtime-assurance
  decision: approved
  note: 'neighbour: Nav2''s recovery behaviours are a fail-operational reflex and its controller is the high-performance black
    box the edge file''s simplex architecture wraps with a verified safety controller'
- kind: link
  what: xn080 fail-safe-fail-operational-and-runtime-assurance neighbour nav2-behaviour-tree-planner-controller-recovery
  decision: approved
  note: 'neighbour: the simplex architecture''s primary controller is, on a ROS 2 robot, the Nav2 controller server; the edge
    file says what must sit beside it to take over when a command leaves the safe region'
- kind: link
  what: xn081 lifecycle-nodes-and-bringup-order neighbour loss-of-link-behaviours
  decision: approved
  note: 'neighbour: the bond is loss-of-link detection within one robot: a server whose heartbeat stops is declared gone after
    a timeout and the set is brought down, which is the edge file''s deadline-then-act at process scale'
- kind: link
  what: xn082 loss-of-link-behaviours neighbour lifecycle-nodes-and-bringup-order
  decision: approved
  note: 'neighbour: the edge file''s menu (return, hold, continue, fail safe) is what a lifecycle manager chooses from when
    a bond breaks; the ROS 2 file shows the detector and the deterministic teardown'
- kind: link
  what: xn083 actions-goal-feedback-result-cancel neighbour intent-based-tasking
  decision: approved
  note: 'neighbour: a Nav2 goal is a task in the edge file''s sense: a specification, a status that cannot change once terminal,
    feedback while it runs, and a server that may reject or abort; the edge file''s m1 and the ROS 2 file''s m1 are the same
    misconception'
- kind: link
  what: xn084 intent-based-tasking neighbour actions-goal-feedback-result-cancel
  decision: approved
  note: 'neighbour: the ROS 2 action is the intent-based task at robot scale, with the same shape of status and the same preemption
    rule when a new goal arrives'
- kind: link
  what: xn085 actions-goal-feedback-result-cancel neighbour decouple-by-data-not-by-calls
  decision: approved
  note: 'neighbour: an action is three services and two topics: the goal is a call, but status and feedback are published
    state, which is the edge principle''s rewrite of a call as desired state plus reported outcome'
- kind: link
  what: xn086 services-as-rpc-and-the-deadlock-trap neighbour decouple-by-data-not-by-calls
  decision: approved
  note: 'neighbour: the ROS 2 service is the call the edge principle argues against: a dependency on a partner at an instant,
    which is also what makes the deadlock possible'
- kind: link
  what: xn087 costmaps-and-inflation neighbour stale-world-state-acted-on-as-fresh
  decision: approved
  note: 'neighbour: the costmap is a cache of the world: the obstacle layer marks and clears along rays and keeps observations
    for a bounded time, which is the edge file''s expiry on every fact applied to a grid'
- kind: link
  what: xn088 stale-world-state-acted-on-as-fresh neighbour costmaps-and-inflation
  decision: approved
  note: 'neighbour: the ROS 2 costmap is the concrete cache the edge file warns about: a cell marked by an old scan is an
    obstacle that is no longer there unless clearing or a persistence bound removes it'
- kind: link
  what: xn089 ros-time-sim-time-and-timestamps neighbour stale-world-state-acted-on-as-fresh
  decision: approved
  note: 'neighbour: the ROS 2 file''s m2 (ordering by arrival) is the edge file''s m2 (arrival time as the time the fact was
    true); stamps and a shared clock are how a node knows a sample is old'
- kind: link
  what: xn090 stale-world-state-acted-on-as-fresh neighbour ros-time-sim-time-and-timestamps
  decision: approved
  note: 'neighbour: the edge failure seen inside a ROS 2 node: a message stamped hours away from everyone else''s clock is
    discarded by transform lookups and message filters, which is the bound doing its job'
- kind: link
  what: xn091 tf2-transform-tree-and-time-travel neighbour keyed-instances-late-joiners-and-durability
  decision: approved
  note: 'neighbour: tf2 is a table of the latest transform per edge, rebuilt by every listener from broadcasts, with /tf_static
    published once with transient-local durability so a late joiner gets it: keyed instances and durability without the names'
- kind: link
  what: xn092 keyed-instances-late-joiners-and-durability neighbour tf2-transform-tree-and-time-travel
  decision: approved
  note: 'neighbour: the ROS 2 transform tree is a keyed-instance table a learner has already used: one row per frame pair,
    history per row, a durable snapshot for late joiners'
- kind: link
  what: xn093 tf2-transform-tree-and-time-travel neighbour fleet-time-sync-ptp-holdover-and-drift
  decision: approved
  note: 'neighbour: a lookup across machines compares stamps set on different hosts; the interpolation between samples assumes
    the clocks agree to better than the sample period, which the edge file is about'
- kind: link
  what: xn094 odometry-and-sensor-fusion-ekf neighbour entities-tracks-and-the-common-operating-picture
  decision: approved
  note: 'neighbour: the EKF weights each source by the covariance it reports; track fusion at fleet scale takes reports with
    position, error, time and source and does the same, so the covariance in the sensor contract is the provenance of the
    edge file'
- kind: link
  what: xn095 ros2-computation-graph neighbour open-architectures-mosa-sosa-face-jaus
  decision: approved
  note: 'neighbour: ROS 2''s conventions (message semantics, frames, units) and its swappable rmw are a de facto open architecture:
    the interface is standardised and the implementation left free, which is what the named standards do by law'
- kind: link
  what: xn096 open-architectures-mosa-sosa-face-jaus neighbour ros2-computation-graph
  decision: approved
  note: 'neighbour: the standards fix interfaces at a boundary and leave implementation free; a ROS 2 graph is where a software
    engineer has already seen that choice made, with sensor_msgs as the message set'
- kind: link
  what: xn097 data-centric-mission-platform neighbour ros2-computation-graph
  decision: approved
  note: 'neighbour: the robot-level graph is what one node of the fleet platform runs; the platform''s entities and tasks
    are what a robot''s topics and actions become at fleet scale, and the platform is consumer rather than master of them'
- kind: link
  what: xn098 simulation-and-tools-gazebo-rviz-rosbag2-cli neighbour stale-world-state-acted-on-as-fresh
  decision: approved
  note: 'neighbour: ros2 bag play publishes /clock so nodes relive the recorded moment: a replay read by source time, which
    is the edge file''s rule for a drained backlog'
- kind: link
  what: xn099 packages-colcon-testing-and-distributions neighbour fleet-updates-rollback-and-schema-evolution
  decision: approved
  note: 'neighbour: a distribution per year and containers per distribution are how a ROS 2 system is versioned; the edge
    file is what shipping it to a fleet costs: A/B images, rollback and message types that must stay compatible across the
    rollout'
- kind: link
  what: xn100 slam-and-amcl-localisation-on-a-map neighbour gnss-denial-and-dead-reckoning
  decision: approved
  note: 'neighbour: localising on a map is the indoor answer to the question the edge file asks when GNSS is gone: AMCL corrects
    drifting odometry with observations as an inertial estimate is corrected by fixes'
- kind: link
  what: xn101 gnss-denial-and-dead-reckoning neighbour slam-and-amcl-localisation-on-a-map
  decision: approved
  note: 'neighbour: a map-based localiser is one of the fallbacks the edge file lists (map matching) and the one a ROS 2 learner
    has already run; the edge file adds spoofing detection and the budget as uncertainty grows'
- kind: link
  what: xn102 flash-settings-wear-and-power-loss neighbour store-and-forward-and-deferred-telemetry
  decision: approved
  note: 'neighbour: on a microcontroller the only store that survives when no peer is reachable is the flash journal, with
    its wear and power-loss rules; the edge file assumes such a store exists'
- kind: link
  what: xn103 tick-time-bases-and-software-timers neighbour fleet-time-sync-ptp-holdover-and-drift
  decision: approved
  note: 'neighbour: the tick is the local time base that drifts with its crystal and must be disciplined or corrected after
    sleep; the edge file is what disciplining it across a fleet takes and what holdover costs'
- kind: orphan
  what: xn104 executor-starvation-and-message-loss-under-load neighbour queues-semaphores-and-isr-safe-api
  decision: approved
  note: 'neighbour: two answers to a full queue: the middleware''s keep-last overwrites the oldest silently, the kernel queue
    blocks the sender with a timeout and copies by value; a ROS 2 learner should see the other choice'
- kind: orphan
  what: xn105 queues-semaphores-and-isr-safe-api neighbour executor-starvation-and-message-loss-under-load
  decision: approved
  note: 'neighbour: the kernel queue''s blocking send and bounded storage are the alternative to the ROS 2 history policy;
    the ROS 2 file shows what overwriting costs under load'
- kind: orphan
  what: xn106 simulation-and-tools-gazebo-rviz-rosbag2-cli neighbour debugging-real-time-code
  decision: approved
  note: 'neighbour: the observer effect at two levels: rosbag record and the ros2 CLI subscribe like any node and add load,
    printf over a UART costs 90 microseconds a character; both change the timing they observe'
- kind: orphan
  what: xn107 debugging-real-time-code neighbour simulation-and-tools-gazebo-rviz-rosbag2-cli
  decision: approved
  note: 'neighbour: the firmware probe, trace and cycle counter are what debugging becomes when there is no process to attach
    to; the ROS 2 tools are the same questions asked of a graph of processes'
- kind: orphan
  what: xn108 cross-toolchain-and-linker-script neighbour multi-machine-graphs-and-micro-ros
  decision: approved
  note: 'neighbour: the micro-ROS client''s 75 KB of flash and few KB of RAM are placements this script makes; a ROS 2 learner
    porting to a chip meets the linker script here'
- kind: orphan
  what: xn109 rep-105-frames-map-odom-base-link neighbour cursor-on-target-and-tak
  decision: approved
  note: 'neighbour: the agreed convention that lets different makers'' data merge, at two scales: REP 103 and 105 fix axes,
    units and frame semantics inside a robot, CoT fixes datum, time and error on a position shared across a fleet'
- kind: orphan
  what: xn110 cursor-on-target-and-tak neighbour rep-105-frames-map-odom-base-link
  decision: approved
  note: 'neighbour: CoT''s point on a stated datum with error at 95 % confidence is the fleet-scale version of REP 105''s
    frames and REP 103''s units: an agreement about what a position means'
- kind: orphan
  what: xn111 split-brain-across-a-partitioned-fleet neighbour multi-machine-graphs-and-micro-ros
  decision: approved
  note: 'neighbour: two robots on one domain whose radio link drops each see the other''s participants'' leases expire and
    carry on as if alone: a ROS 2 multi-machine graph partitions exactly as the edge file describes'
- kind: orphan
  what: xn112 multi-machine-graphs-and-micro-ros neighbour split-brain-across-a-partitioned-fleet
  decision: approved
  note: 'neighbour: the edge failure in ROS 2 terms: discovery on each side of a broken link stays internally consistent,
    so nothing reports the partition and two robots may both believe they own a task'
- kind: link
  what: xn113 run-to-completion-and-never-block-the-dispatcher requires nodes-callbacks-and-executors
  decision: approved
  note: 'requires: the new principle is stated over this concept; it must be understood before the principle is asked'
- kind: link
  what: xn114 run-to-completion-and-never-block-the-dispatcher requires superloop
  decision: approved
  note: 'requires: the new principle is stated over this concept; it must be understood before the principle is asked'
- kind: link
  what: xn115 nodes-callbacks-and-executors same_principle run-to-completion-and-never-block-the-dispatcher
  decision: approved
  note: 'same-principle: the executor runs one callback to completion and a blocking callback stalls the node: the dispatcher
    the principle protects'
- kind: link
  what: xn116 run-to-completion-and-never-block-the-dispatcher neighbour nodes-callbacks-and-executors
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn117 services-as-rpc-and-the-deadlock-trap same_principle run-to-completion-and-never-block-the-dispatcher
  decision: approved
  note: 'same-principle: the synchronous call inside a callback is the canonical violation: the callback waits for a reply
    that only the same executor can deliver'
- kind: link
  what: xn118 run-to-completion-and-never-block-the-dispatcher neighbour services-as-rpc-and-the-deadlock-trap
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn119 superloop same_principle run-to-completion-and-never-block-the-dispatcher
  decision: approved
  note: 'same-principle: each job runs to completion and returns; one slow job delays every other job''s turn, which is the
    principle''s cost when there is no priority'
- kind: link
  what: xn120 run-to-completion-and-never-block-the-dispatcher neighbour superloop
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn121 isr-as-preempting-callback same_principle run-to-completion-and-never-block-the-dispatcher
  decision: approved
  note: 'same-principle: the handler captures the event, clears the source, hands the work on and leaves, because nothing
    a task holds can be waited for inside it'
- kind: link
  what: xn122 run-to-completion-and-never-block-the-dispatcher neighbour isr-as-preempting-callback
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn123 state-machine-for-event-driven-firmware same_principle run-to-completion-and-never-block-the-dispatcher
  decision: approved
  note: 'same-principle: run-to-completion is the execution model: an action starts an operation and a later event finishes
    it, so no transition ever waits'
- kind: link
  what: xn124 run-to-completion-and-never-block-the-dispatcher neighbour state-machine-for-event-driven-firmware
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn125 hierarchical-state-machines-and-active-objects same_principle run-to-completion-and-never-block-the-dispatcher
  decision: approved
  note: 'same-principle: the active object handles one event at a time and posts to peers without blocking; Samek''s framework
    requirement is an RTC context per machine'
- kind: link
  what: xn126 run-to-completion-and-never-block-the-dispatcher neighbour hierarchical-state-machines-and-active-objects
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn127 nav2-behaviour-tree-planner-controller-recovery same_principle run-to-completion-and-never-block-the-dispatcher
  decision: approved
  note: 'same-principle: a ticked node returns RUNNING instead of waiting, which is how a 10 ms tick can orchestrate a navigation
    that takes minutes'
- kind: link
  what: xn128 run-to-completion-and-never-block-the-dispatcher neighbour nav2-behaviour-tree-planner-controller-recovery
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn129 lifecycle-nodes-and-bringup-order same_principle run-to-completion-and-never-block-the-dispatcher
  decision: approved
  note: 'same-principle: the activate callback must do nothing lengthy and transitions run on the node''s executor: the lifecycle
    obeys the dispatcher rule'
- kind: link
  what: xn130 run-to-completion-and-never-block-the-dispatcher neighbour lifecycle-nodes-and-bringup-order
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn131 run-to-completion-and-never-block-the-dispatcher neighbour queues-semaphores-and-isr-safe-api
  decision: approved
  note: 'neighbour: the carrier that makes deferring possible: the handler gives or sends with the interrupt-safe call and
    the task does the work'
- kind: link
  what: xn132 run-to-completion-and-never-block-the-dispatcher neighbour head-of-line-blocking
  decision: approved
  note: 'neighbour: the queue-level symptom when the rule is broken: everything behind the blocked item waits'
- kind: link
  what: xn133 commit-only-after-proof requires bootloader-image-slots-and-update
  decision: approved
  note: 'requires: the new principle is stated over this concept; it must be understood before the principle is asked'
- kind: link
  what: xn134 commit-only-after-proof requires fleet-updates-rollback-and-schema-evolution
  decision: approved
  note: 'requires: the new principle is stated over this concept; it must be understood before the principle is asked'
- kind: link
  what: xn135 bootloader-image-slots-and-update same_principle commit-only-after-proof
  decision: approved
  note: 'same-principle: the test swap, the run-time mark OK and the revert on the next boot are the principle at the chip:
    the old image stays until the new one has proven itself'
- kind: link
  what: xn136 commit-only-after-proof neighbour bootloader-image-slots-and-update
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn137 fleet-updates-rollback-and-schema-evolution same_principle commit-only-after-proof
  decision: approved
  note: 'same-principle: write to the inactive partition, commit on the first boot, roll back if the device reboots first:
    the same three parts at fleet scale'
- kind: link
  what: xn138 commit-only-after-proof neighbour fleet-updates-rollback-and-schema-evolution
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn139 flash-settings-wear-and-power-loss same_principle commit-only-after-proof
  decision: approved
  note: 'same-principle: a record''s data is written before the small entry that makes it valid, so a write cut off by power
    loss has no valid entry and the previous record stays current'
- kind: link
  what: xn140 commit-only-after-proof neighbour flash-settings-wear-and-power-loss
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn141 parameters-declared-yaml-and-callbacks same_principle commit-only-after-proof
  decision: approved
  note: 'same-principle: the set chain validates without acting because a later callback may still refuse; the value is current
    only once the whole chain has accepted'
- kind: link
  what: xn142 commit-only-after-proof neighbour parameters-declared-yaml-and-callbacks
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn143 lifecycle-nodes-and-bringup-order same_principle commit-only-after-proof
  decision: approved
  note: 'same-principle: a transition callback may fail into ErrorProcessing and the node stays in its previous primary state
    rather than half-configured'
- kind: link
  what: xn144 commit-only-after-proof neighbour lifecycle-nodes-and-bringup-order
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn145 commit-only-after-proof neighbour negotiate-before-committing
  decision: approved
  note: 'neighbour: the sibling principle: agreement between partners proven before applying power or rate, where this one
    proves one system''s new state before discarding the old'
- kind: link
  what: xn146 commit-only-after-proof neighbour watchdog-as-software-contract
  decision: approved
  note: 'neighbour: the proof the new image cannot fake: the kick happens only when the program has shown it is working, and
    the hardware reset is the way back'
- kind: link
  what: xn147 commit-only-after-proof neighbour watchdog-timer
  decision: approved
  note: 'neighbour: the trigger that the new state cannot disarm: it forces the reboot that lets the bootloader revert'
- kind: link
  what: xn148 stamp-at-the-source-and-bound-the-staleness requires ros-time-sim-time-and-timestamps
  decision: approved
  note: 'requires: the new principle is stated over this concept; it must be understood before the principle is asked'
- kind: link
  what: xn149 stamp-at-the-source-and-bound-the-staleness requires fleet-time-sync-ptp-holdover-and-drift
  decision: approved
  note: 'requires: the new principle is stated over this concept; it must be understood before the principle is asked'
- kind: link
  what: xn150 ros-time-sim-time-and-timestamps same_principle stamp-at-the-source-and-bound-the-staleness
  decision: approved
  note: 'same-principle: every stamped message carries the time of the measurement and consumers compare stamps, not arrivals;
    /clock distributes one time rather than restamping'
- kind: link
  what: xn151 stamp-at-the-source-and-bound-the-staleness neighbour ros-time-sim-time-and-timestamps
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn152 tf2-transform-tree-and-time-travel same_principle stamp-at-the-source-and-bound-the-staleness
  decision: approved
  note: 'same-principle: a lookup names a time and the buffer interpolates between stamped samples; a request past the newest
    sample is refused as extrapolation'
- kind: link
  what: xn153 stamp-at-the-source-and-bound-the-staleness neighbour tf2-transform-tree-and-time-travel
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn154 sensors-drivers-and-sensor-msgs same_principle stamp-at-the-source-and-bound-the-staleness
  decision: approved
  note: 'same-principle: the header stamp and frame set at the driver are what let a consumer move the reading through tf2
    at the instant it was made'
- kind: link
  what: xn155 stamp-at-the-source-and-bound-the-staleness neighbour sensors-drivers-and-sensor-msgs
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn156 stale-world-state-acted-on-as-fresh same_principle stamp-at-the-source-and-bound-the-staleness
  decision: approved
  note: 'same-principle: the failure when the rule is broken, and the fleet-level statement of the bound: every fact carries
    when it was true and when it must stop being acted on'
- kind: link
  what: xn157 stamp-at-the-source-and-bound-the-staleness neighbour stale-world-state-acted-on-as-fresh
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn158 cursor-on-target-and-tak same_principle stamp-at-the-source-and-bound-the-staleness
  decision: approved
  note: 'same-principle: time, start and stale on every event are the stamp and the bound written into the minimal message
    everyone can read'
- kind: link
  what: xn159 stamp-at-the-source-and-bound-the-staleness neighbour cursor-on-target-and-tak
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn160 entities-tracks-and-the-common-operating-picture same_principle stamp-at-the-source-and-bound-the-staleness
  decision: approved
  note: 'same-principle: provenance''s source update time and the expiry after which the entity is deleted are the stamp and
    the bound on the fleet''s record'
- kind: link
  what: xn161 stamp-at-the-source-and-bound-the-staleness neighbour entities-tracks-and-the-common-operating-picture
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn162 store-and-forward-and-deferred-telemetry same_principle stamp-at-the-source-and-bound-the-staleness
  decision: approved
  note: 'same-principle: the drain after a link returns must be read by source time, not arrival, or an hour of backlog is
    acted on as live'
- kind: link
  what: xn163 stamp-at-the-source-and-bound-the-staleness neighbour store-and-forward-and-deferred-telemetry
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn164 fleet-time-sync-ptp-holdover-and-drift same_principle stamp-at-the-source-and-bound-the-staleness
  decision: approved
  note: 'same-principle: the shared clock the comparison needs; holdover drift is an error term inside the bound'
- kind: link
  what: xn165 stamp-at-the-source-and-bound-the-staleness neighbour fleet-time-sync-ptp-holdover-and-drift
  decision: approved
  note: 'neighbour: the principle''s instance; reverse navigation from the principle to where it is applied'
- kind: link
  what: xn166 stamp-at-the-source-and-bound-the-staleness neighbour crdts-and-ordering-under-partition
  decision: approved
  note: 'neighbour: when a stamp must also order writes across nodes, physical clocks disagree by their synchronisation error
    and a hybrid logical clock carries causality with the time'
- kind: link
  what: xn167 stamp-at-the-source-and-bound-the-staleness neighbour timeout-as-the-failure-detector
  decision: approved
  note: 'neighbour: the bound on a fact is the same move as the lease on a peer: evidence must be newer than a limit to count'
added:
- commit-only-after-proof
- run-to-completion-and-never-block-the-dispatcher
- stamp-at-the-source-and-bound-the-staleness
merged:
- qos-mismatch-silent-no-match -> qos-mismatch-silent-no-messages
relinked:
- l2121
- l2122
- l2123
- l2124
- l2125
- l2126
- l2127
- l2128
- l2129
- l2130
- l2131
- l2132
- l2133
- l2134
- l2135
- l2136
- l2137
- l2138
- l2139
- l2140
- l2141
- l2142
- l2143
- l2144
- l2145
- l2146
- l2147
- l2148
- l2149
- l2150
- l2151
- l2152
- l2153
- l2154
- l2155
- l2156
- l2157
- l2158
- l2159
- l2160
- l2161
- l2162
- l2163
- l2164
- l2165
- l2166
- l2167
- l2168
- l2169
- l2170
- l2171
- l2172
- l2173
- l2174
- l2175
- l2176
- l2177
- l2178
- l2179
- l2180
- l2181
- l2182
- l2183
- l2184
- l2185
- l2186
- l2187
- l2188
- l2189
- l2190
- l2191
- l2192
- l2193
- l2194
- l2195
- l2196
- l2197
- l2198
- l2199
- l2200
- l2201
- l2202
- l2203
- l2204
- l2205
- l2206
- l2207
- l2208
- l2209
- l2210
- l2211
- l2212
- l2213
- l2214
- l2215
- l2216
- l2217
- l2218
- l2219
- l2220
- l2221
- l2222
- l2223
- l2224
- l2225
- l2226
- l2227
- l2228
- l2229
- l2230
- l2231
- l2232
- l2233
- l2234
- l2235
- l2236
- l2237
- l2238
- l2239
- l2240
- l2241
- l2242
- l2243
- l2244
- l2245
- l2246
- l2247
- l2248
- l2249
- l2250
- l2251
- l2252
- l2253
- l2254
- l2255
- l2256
- l2257
- l2258
- l2259
- l2260
- l2261
- l2262
- l2263
- l2264
- l2265
- l2266
- l2267
- l2268
- l2269
- l2270
- l2271
- l2272
- l2273
- l2274
- l2275
- l2276
moved:
- data-centric-mission-platform
cross_topic_links:
- l2121
- l2122
- l2123
- l2124
- l2125
- l2126
- l2127
- l2128
- l2129
- l2130
- l2131
- l2132
- l2133
- l2134
- l2135
- l2136
- l2137
- l2138
- l2139
- l2140
- l2141
- l2142
- l2143
- l2144
- l2145
- l2167
- l2168
- l2169
- l2170
- l2171
- l2172
- l2173
- l2174
- l2175
- l2176
- l2177
- l2178
- l2179
- l2180
- l2181
- l2182
- l2183
- l2184
- l2185
- l2186
- l2187
- l2188
- l2189
- l2190
- l2191
- l2192
- l2193
- l2194
- l2195
- l2196
- l2197
- l2198
- l2199
- l2200
- l2201
- l2202
- l2203
- l2204
- l2205
- l2206
- l2207
- l2208
- l2209
- l2210
- l2211
- l2212
- l2213
- l2214
- l2215
- l2216
- l2217
- l2218
- l2219
- l2220
- l2221
- l2222
- l2223
- l2224
- l2225
- l2226
- l2227
- l2228
- l2229
- l2230
- l2231
- l2232
- l2233
- l2234
- l2235
- l2236
- l2237
- l2238
- l2239
- l2240
- l2241
- l2242
- l2252
- l2258
- l2260
- l2270
---

# Cross-subject graph review: ros2-and-autonomy, embedded-firmware, autonomous-edge-systems (2026-10-13)

Researcher review of the three subjects added today (30 concepts each), which were researched in parallel and could not link to each other. Before this review `links.yaml` held 17 link pairs between ros2-and-autonomy and autonomous-edge-systems (the edge researcher's pending file, applied), 4 pairs between embedded-firmware and autonomous-edge-systems, and none between ros2-and-autonomy and embedded-firmware. Proposed here: 1 merge, 1 reclassification, 3 new principle concepts, and 167 links (27 same_principle from the 90 to existing principles, 85 neighbour between the three subjects including 9 orphan fixes, and 55 carried by the three new principle concepts: 21 same_principle from their instances, 28 neighbour, 6 requires), every one `confirmed: false` in `inbox/links-cross-new.yaml`. No file under `concepts/` was modified; `links.yaml`, `schedule.json` and `attempts/` were not touched. Link ids `xn001`.. are review-local; the agent assigns `l` ids on apply. Same-principle links are proposed in one direction (instance to principle), as in the 2026-10-12 review; the agent adds the reverse where its convention wants it.

## Merges

1. **keep `qos-mismatch-silent-no-messages`, drop `qos-mismatch-silent-no-match`**, subjects `['ros2-and-autonomy', 'autonomous-edge-systems']`. one failure mode under two names: both are black-box failure_mode nodes saying that on a bus matched by discovery a reader and a writer on the same topic can both be healthy and never exchange a sample because a requested policy is stricter than the offered one, and that nothing fails loudly; the edge file's c2 (direction of the inequality, ownership must be equal) and c3 (per-side library defaults, vendor profiles, upgrades that tighten one side) are the ROS 2 file's c1 and c2 restated for DDS in general, and the ROS 2 file adds the detection (ros2 topic info -v, the opt-in incompatible-QoS events) and the seams where it bites; keep the ROS 2 slug because it carries the `causes` edge from qos-policies-and-request-offered-compatibility, the mechanism that holds the per-policy detail; fold into it the edge file's inequality direction and the type-or-schema mismatch of its c5 (with the neighbour to fleet-updates-rollback-and-schema-evolution), add the same_principle to negotiate-before-committing, and re-point the edge file's incoming links (delivery-semantics-ordering-and-backpressure, fleet-updates-rollback-and-schema-evolution, negotiate-before-committing) to the kept slug. Decision: deferred.

Considered and not proposed:

- `real-time-against-best-effort-and-the-latency-budget` (ros2, principle) against `determinism-wcet-and-bounded-resources` (firmware, principle). The principle is one (a bounded worst case, not a low average; everything that improves the average widens the worst case; remove the unbounded from the path) but the two files carry different mechanism: the ROS 2 file is the Linux process (page faults, mlockall, allocation, the executor on the critical callbacks, the end-to-end budget across nodes), the firmware file is WCET analysis on a microcontroller (measurement underestimates, bound by construction, interference from handlers). Two views from two levels; joined by same_principle in both directions (xn024, xn025) with `determinism-wcet-and-bounded-resources` as the principle slug, since that is the node the graph already treats as the principle. If the user prefers one principle node, merge the ROS 2 file into the firmware one and move its c2 and c3 into `ros2-control-and-the-control-loop` and `nodes-callbacks-and-executors`.
- `discovery-without-a-registry` (edge) against `dds-rtps-and-the-rmw-layer` and `ros-domain-id-and-discovery-storms` (ros2). The edge file covers multicast discovery, gossip (SWIM), static peers and the storm as a general problem; the ROS 2 files cover SPDP/SEDP as ROS 2 runs it, the data path, the RMW vendors, and the domain-ID port arithmetic with its remedies. The edge researcher asked for a merge only if a near-identical DDS-discovery node appeared; none did. Kept separate, neighbours added both ways between dds-rtps-and-the-rmw-layer and discovery-without-a-registry (see Neighbour links).
- `sros2-and-dds-security` (ros2, mechanism) against `zero-trust-between-nodes` (edge, design_pattern): mechanism against the design it serves; already neighbours both ways.
- `ros-time-sim-time-and-timestamps` against `fleet-time-sync-ptp-holdover-and-drift`: the abstracted clock against disciplining the wall clock; already neighbours; both become instances of the new principle `stamp-at-the-source-and-bound-the-staleness`.
- `bootloader-image-slots-and-update` (firmware) against `fleet-updates-rollback-and-schema-evolution` (edge): the A/B-and-rollback mechanism appears in both, but one is the MCU bootloader (signatures, swap, vector relocation) and the other the fleet (OTA, schema evolution, staged rollout); already neighbours; both become instances of the new principle `commit-only-after-proof`.
- `multi-machine-graphs-and-micro-ros` against the firmware RTOS concepts: micro-ROS is a client over an RTOS, not an RTOS; neighbours proposed instead.
- `ddil-environment-and-the-edge-cloud-split` against `assume-disconnection-local-authority-global-intent`: the edge researcher's optional merge; definition of the environment against the principle it forces; not proposed.

## Same-principle links (grouped by principle)

### Abstraction layers: hardware, boot, OS, application (`hardware-abstraction-layers`)

- xn001: `ros2-control-and-the-control-loop` -> `hardware-abstraction-layers`: the hardware component plugin that exposes each joint's state and command interfaces to the controllers is a HAL at the ROS 2 level: the controller never sees the bus or the register. Decision: deferred.
- xn002: `sensors-drivers-and-sensor-msgs` -> `hardware-abstraction-layers`: the driver node hides the device's protocol behind a sensor_msgs type with fixed units and frames, so every consumer is written to the contract and not to the sensor. Decision: deferred.

### Layering and abstraction (`layering-and-abstraction`)

- xn003: `multi-machine-graphs-and-micro-ros` -> `layering-and-abstraction`: DDS-XRCE replaces DDS under an unchanged rcl because the rmw boundary is a layer cut: the chip's topics look like any other node to every tool above the cut. Decision: deferred.

### Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time (`timeout-as-the-failure-detector`)

- xn004: `qos-policies-and-request-offered-compatibility` -> `timeout-as-the-failure-detector`: the liveliness lease and the deadline policy are the principle written into the middleware: a publisher is alive only while positive evidence keeps arriving within the lease. Decision: deferred.
- xn005: `loss-of-link-behaviours` -> `timeout-as-the-failure-detector`: a lost link makes no sound; MQTT keep-alive, the DDS liveliness lease and the deadline each declare the far side gone when its evidence stops arriving on time, as the file's own c5 says. Decision: deferred.
- xn006: `discovery-without-a-registry` -> `timeout-as-the-failure-detector`: presence on a brokerless bus is a lease that expires when announcements stop, and gossip adds indirect probes and a suspicion period: the detector is the timeout, with the lease length as its trade-off. Decision: deferred.
- xn007: `cap-for-a-fleet-that-must-act-now` -> `timeout-as-the-failure-detector`: Brewer's partition detection is a time bound, and the file's c4 shows the principle's own weakness at fleet scale: two nodes with different timeouts disagree about whether a partition exists. Decision: deferred.

### Negotiate before committing: detect the partner, exchange abilities at the weakest common mode, agree by one rule, then apply the power or the rate (`negotiate-before-committing`)

- xn008: `dds-rtps-and-the-rmw-layer` -> `negotiate-before-committing`: endpoint discovery exchanges each side's topic, type and QoS and only matching pairs connect before any sample flows: detect the partner, exchange abilities, agree by one rule, then send. Decision: deferred.
- xn009: `discovery-without-a-registry` -> `negotiate-before-committing`: the endpoint exchange after participant discovery (SEDP, Zenoh scouting) is the ability exchange of the principle, done pairwise because there is no registry to hold the agreement. Decision: deferred.

### The budget and the margin: subtract every known loss from what is available, and design to what remains (`budget-and-margin-principle`)

- xn010: `stack-sizing-and-stack-overflow` -> `budget-and-margin-principle`: a stack is a fixed reservation that must cover the longest call chain plus the deepest interrupt nesting at the same instant, with margin, because exceeding it corrupts silently: the budget principle with bytes as the quantity. Decision: deferred.
- xn011: `static-allocation-and-bounded-heap` -> `budget-and-margin-principle`: static placement makes the RAM total known at link time and removes failure handling; a bounded heap or fixed pools is the margin kept for what cannot be sized statically. Decision: deferred.
- xn012: `low-power-firmware-and-duty-cycle` -> `budget-and-margin-principle`: the battery sets an average current budget, awake current times fraction awake is spent against it, and every trap (a missed sleep, a watchdog wake) is a loss subtracted before the margin. Decision: deferred.
- xn013: `fleet-time-sync-ptp-holdover-and-drift` -> `budget-and-margin-principle`: the file's c3 is a drift budget: during holdover the clock error grows at the oscillator's drift rate, so the mission duration and the fusion tolerance decide which oscillator and which bound on staleness. Decision: deferred.

### Propagation delay against the unit time: the ratio of the medium's delay to the bit, the edge or the round trip decides the design (`propagation-delay-against-the-unit-time`)

- xn014: `tf2-transform-tree-and-time-travel` -> `propagation-delay-against-the-unit-time`: the 'extrapolation into the future' error exists because a broadcast transform takes time to arrive relative to the lookup instant: the medium's delay against the sample period decides whether 'now' is answerable. Decision: deferred.
- xn015: `delay-tolerant-networking-and-why-tcp-fails-there` -> `propagation-delay-against-the-unit-time`: TCP's handshake and retransmission timer assume a round trip that is small and steady against the session; when the path's delay is hours against a session of seconds the design flips to store-carry-forward. Decision: deferred.
- xn016: `autonomy-levels-and-the-on-board-loop` -> `propagation-delay-against-the-unit-time`: at the lower levels the link's latency sits inside the sense-decide-act loop and bounds the machine; moving the loop on board takes the delay out of the loop period, which is the ratio the principle names. Decision: deferred.

### End-to-end versus hop-by-hop functions (`end-to-end-vs-hop-by-hop`)

- xn017: `dds-rtps-and-the-rmw-layer` -> `end-to-end-vs-hop-by-hop`: DDS runs over UDP and rebuilds sequencing, heartbeats, acknowledgements and retransmission inside the middleware, in the ends, so that the transport underneath can be swapped or lossy. Decision: deferred.
- xn018: `delivery-semantics-ordering-and-backpressure` -> `end-to-end-vs-hop-by-hop`: exactly once cannot be had from the messaging layer because the effect happens in the receiving process; at least once with an idempotent receiver is the end-to-end argument's own conclusion. Decision: deferred.
- xn019: `brokered-vs-brokerless-pubsub` -> `end-to-end-vs-hop-by-hop`: the file's c5 names it: a broker is a relay that holds the state, a brokerless bus keeps discovery, history and flow control in the participants, which is the choice of where the function lives. Decision: deferred.

### A check matched to its error model: parity, checksum, CRC and ECC each catch what their own medium breaks (`error-check-matched-to-the-error-model`)

- xn020: `bootloader-image-slots-and-update` -> `error-check-matched-to-the-error-model`: a hash catches a corrupted image and a signature catches a forged one; the file's m2 is the principle's failure, a check chosen for the wrong error model. Decision: deferred.
- xn021: `debouncing-and-input-filtering` -> `error-check-matched-to-the-error-model`: the sampling window is set from the measured bounce of the actual part and the ADC filter from the noise it sees: the filter is chosen from the error model of the medium, and a window chosen blind rejects too little or adds latency for nothing. Decision: deferred.

### Decouple by data, not by calls (`decouple-by-data-not-by-calls`)

- xn022: `topics-and-typed-messages` -> `decouple-by-data-not-by-calls`: anonymous publish-subscribe is the principle in ROS 2 form: a recorder, a viewer or a replacement driver joins without anyone being told, because the interface is the typed topic and not a partner. Decision: deferred.
- xn023: `hierarchical-state-machines-and-active-objects` -> `decouple-by-data-not-by-calls`: an active object's private data is reached only from its own thread and producers post events and never wait, which is decoupling by data inside one chip: no object depends on another being free at an instant. Decision: deferred.

### Determinism over throughput: worst-case execution time, deadlines and bounded resources (`determinism-wcet-and-bounded-resources`)

- xn024: `real-time-against-best-effort-and-the-latency-budget` -> `determinism-wcet-and-bounded-resources`: the Linux-and-ROS 2 statement of the firmware principle: a bounded worst case, not a low average; everything with an unknown wait (page faults, allocation, locks, I/O) is removed from the real-time path exactly as the MCU bound is earned by construction. Decision: deferred.
- xn025: `determinism-wcet-and-bounded-resources` -> `real-time-against-best-effort-and-the-latency-budget`: reverse of the link above: the MCU statement of the same principle, where the bound is WCET plus interference against the deadline and every average-improving mechanism widens the gap. Decision: deferred.
- xn026: `multi-machine-graphs-and-micro-ros` -> `determinism-wcet-and-bounded-resources`: the split between the host and the microcontroller follows the deadlines: the motor loop, encoder counting and safety stop go where the worst case is bounded, under an RTOS with static pools and the rclc executor. Decision: deferred.

### Assume disconnection: local authority under global intent (`assume-disconnection-local-authority-global-intent`)

- xn027: `multi-machine-graphs-and-micro-ros` -> `assume-disconnection-local-authority-global-intent`: the microcontroller keeps the reflexes (safety stops, the motor loop) under its own authority while the host sends setpoints as intent, so losing the agent link cannot take the stop away: the principle at the scale of one robot. Decision: deferred.

### Run to completion and never block the dispatcher: capture the event, hand the wait on, return (`run-to-completion-and-never-block-the-dispatcher`)

- xn115: `nodes-callbacks-and-executors` -> `run-to-completion-and-never-block-the-dispatcher`: the executor runs one callback to completion and a blocking callback stalls the node: the dispatcher the principle protects. Decision: deferred.
- xn117: `services-as-rpc-and-the-deadlock-trap` -> `run-to-completion-and-never-block-the-dispatcher`: the synchronous call inside a callback is the canonical violation: the callback waits for a reply that only the same executor can deliver. Decision: deferred.
- xn119: `superloop` -> `run-to-completion-and-never-block-the-dispatcher`: each job runs to completion and returns; one slow job delays every other job's turn, which is the principle's cost when there is no priority. Decision: deferred.
- xn121: `isr-as-preempting-callback` -> `run-to-completion-and-never-block-the-dispatcher`: the handler captures the event, clears the source, hands the work on and leaves, because nothing a task holds can be waited for inside it. Decision: deferred.
- xn123: `state-machine-for-event-driven-firmware` -> `run-to-completion-and-never-block-the-dispatcher`: run-to-completion is the execution model: an action starts an operation and a later event finishes it, so no transition ever waits. Decision: deferred.
- xn125: `hierarchical-state-machines-and-active-objects` -> `run-to-completion-and-never-block-the-dispatcher`: the active object handles one event at a time and posts to peers without blocking; Samek's framework requirement is an RTC context per machine. Decision: deferred.
- xn127: `nav2-behaviour-tree-planner-controller-recovery` -> `run-to-completion-and-never-block-the-dispatcher`: a ticked node returns RUNNING instead of waiting, which is how a 10 ms tick can orchestrate a navigation that takes minutes. Decision: deferred.
- xn129: `lifecycle-nodes-and-bringup-order` -> `run-to-completion-and-never-block-the-dispatcher`: the activate callback must do nothing lengthy and transitions run on the node's executor: the lifecycle obeys the dispatcher rule. Decision: deferred.

### Commit only after proof: keep the old state in force until the new one has shown it works (`commit-only-after-proof`)

- xn135: `bootloader-image-slots-and-update` -> `commit-only-after-proof`: the test swap, the run-time mark OK and the revert on the next boot are the principle at the chip: the old image stays until the new one has proven itself. Decision: deferred.
- xn137: `fleet-updates-rollback-and-schema-evolution` -> `commit-only-after-proof`: write to the inactive partition, commit on the first boot, roll back if the device reboots first: the same three parts at fleet scale. Decision: deferred.
- xn139: `flash-settings-wear-and-power-loss` -> `commit-only-after-proof`: a record's data is written before the small entry that makes it valid, so a write cut off by power loss has no valid entry and the previous record stays current. Decision: deferred.
- xn141: `parameters-declared-yaml-and-callbacks` -> `commit-only-after-proof`: the set chain validates without acting because a later callback may still refuse; the value is current only once the whole chain has accepted. Decision: deferred.
- xn143: `lifecycle-nodes-and-bringup-order` -> `commit-only-after-proof`: a transition callback may fail into ErrorProcessing and the node stays in its previous primary state rather than half-configured. Decision: deferred.

### Stamp at the source and bound the staleness: a fact carries when it was true, and the consumer judges it against a shared clock (`stamp-at-the-source-and-bound-the-staleness`)

- xn150: `ros-time-sim-time-and-timestamps` -> `stamp-at-the-source-and-bound-the-staleness`: every stamped message carries the time of the measurement and consumers compare stamps, not arrivals; /clock distributes one time rather than restamping. Decision: deferred.
- xn152: `tf2-transform-tree-and-time-travel` -> `stamp-at-the-source-and-bound-the-staleness`: a lookup names a time and the buffer interpolates between stamped samples; a request past the newest sample is refused as extrapolation. Decision: deferred.
- xn154: `sensors-drivers-and-sensor-msgs` -> `stamp-at-the-source-and-bound-the-staleness`: the header stamp and frame set at the driver are what let a consumer move the reading through tf2 at the instant it was made. Decision: deferred.
- xn156: `stale-world-state-acted-on-as-fresh` -> `stamp-at-the-source-and-bound-the-staleness`: the failure when the rule is broken, and the fleet-level statement of the bound: every fact carries when it was true and when it must stop being acted on. Decision: deferred.
- xn158: `cursor-on-target-and-tak` -> `stamp-at-the-source-and-bound-the-staleness`: time, start and stale on every event are the stamp and the bound written into the minimal message everyone can read. Decision: deferred.
- xn160: `entities-tracks-and-the-common-operating-picture` -> `stamp-at-the-source-and-bound-the-staleness`: provenance's source update time and the expiry after which the entity is deleted are the stamp and the bound on the fleet's record. Decision: deferred.
- xn162: `store-and-forward-and-deferred-telemetry` -> `stamp-at-the-source-and-bound-the-staleness`: the drain after a link returns must be read by source time, not arrival, or an hour of backlog is acted on as live. Decision: deferred.
- xn164: `fleet-time-sync-ptp-holdover-and-drift` -> `stamp-at-the-source-and-bound-the-staleness`: the shared clock the comparison needs; holdover drift is an error term inside the bound. Decision: deferred.

## Neighbour links

### ros2-and-autonomy <-> embedded-firmware (no link existed between these subjects)

- xn028: `nodes-callbacks-and-executors` -> `rtos-tasks-and-priority-scheduling`: the executor is a scheduler without priorities or preemption: round-robin over a ready set, where the RTOS gives fixed priorities and a switch mid-statement; a ROS 2 learner should see what the executor lacks. Decision: deferred.
- xn029: `rtos-tasks-and-priority-scheduling` -> `nodes-callbacks-and-executors`: the kernel's scheduler is what the ROS 2 executor is not: it preempts; the executor serves callbacks round-robin on one thread and documents its own priority inversion. Decision: deferred.
- xn030: `nodes-callbacks-and-executors` -> `isr-as-preempting-callback`: 'callback' in two senses: a ROS 2 callback runs to completion on an event loop and can take as long as it likes at everyone's expense, an ISR preempts between two instructions and may wait for nothing. Decision: deferred.
- xn031: `isr-as-preempting-callback` -> `nodes-callbacks-and-executors`: the firmware file's m1 ('a handler runs after the current function finishes, like a callback on an event loop') is exactly how a ROS 2 callback does run; the contrast is the lesson. Decision: deferred.
- xn032: `nodes-callbacks-and-executors` -> `superloop`: a single-threaded executor is a superloop over a wait set: cooperative, run to completion, one slow job stalls every other; the firmware file names the same failure and the same fix (chop or defer). Decision: deferred.
- xn033: `superloop` -> `nodes-callbacks-and-executors`: the ROS 2 executor is the superloop a backend engineer meets first; the executor's history-overwrite and round-robin are the loop's 'next pass' with a middleware queue underneath. Decision: deferred.
- xn034: `real-time-against-best-effort-and-the-latency-budget` -> `mutex-priority-inversion-and-inheritance`: the ROS 2 file removes 'blocking locks (priority inversion)' from the real-time path by rule; the firmware file is the mechanism and the Pathfinder case that shows why. Decision: deferred.
- xn035: `real-time-against-best-effort-and-the-latency-budget` -> `static-allocation-and-bounded-heap`: 'no dynamic allocation on the real-time path' is the Linux form of the firmware trade-off: preallocate, bound message sizes, use a real-time allocator. Decision: deferred.
- xn036: `multi-machine-graphs-and-micro-ros` -> `superloop-versus-rtos`: micro-ROS runs rclc on FreeRTOS, Zephyr or NuttX, so putting a ROS 2 client on the chip is a decision that the kernel pays for itself; the firmware file is that decision. Decision: deferred.
- xn037: `superloop-versus-rtos` -> `multi-machine-graphs-and-micro-ros`: a microcontroller that must join a ROS 2 graph is one of the cases where the kernel is required rather than chosen: the agent transport, the rclc executor and the motor loop need separate tasks. Decision: deferred.
- xn038: `multi-machine-graphs-and-micro-ros` -> `rtos-tasks-and-priority-scheduling`: the rclc executor runs as one task among the motor and sensor tasks, below the safety stop in priority; the firmware file is what 'task' and 'priority' mean there. Decision: deferred.
- xn039: `multi-machine-graphs-and-micro-ros` -> `drivers-and-the-hal`: the XRCE transport over serial or USB and the IMU and encoder sampling on the chip are drivers in the firmware sense: a state machine over registers, interrupt- or DMA-driven. Decision: deferred.
- xn040: `multi-machine-graphs-and-micro-ros` -> `static-allocation-and-bounded-heap`: micro-ROS uses static memory pools and advertises under 75 KB of flash and a few KB of RAM; the firmware file is why the pools are static and what the budget means. Decision: deferred.
- xn041: `multi-machine-graphs-and-micro-ros` -> `firmware-without-an-os`: what 'ROS 2 cannot run on the microcontroller' means: there is no operating system there, only the image in flash and an RTOS in the same address space. Decision: deferred.
- xn042: `ros2-control-and-the-control-loop` -> `drivers-and-the-hal`: the hardware component plugin reads and writes the physical device every cycle; its blocking-read mode and the rule that a serial driver must not stall the loop are the firmware file's blocking-against-interrupt-against-DMA choice seen from above. Decision: deferred.
- xn043: `drivers-and-the-hal` -> `ros2-control-and-the-control-loop`: a ros2_control hardware component is the consumer of the driver on the host side; the read-update-write cycle at a fixed rate is what the driver's waiting mode must fit inside. Decision: deferred.
- xn044: `sensors-drivers-and-sensor-msgs` -> `drivers-and-the-hal`: 'driver' at two levels: a ROS 2 driver node speaks the device's protocol and publishes a sensor_msgs contract; underneath, on the chip or in the kernel, a driver is a state machine over registers. Decision: deferred.
- xn045: `drivers-and-the-hal` -> `sensors-drivers-and-sensor-msgs`: the firmware driver's upper edge (a completed transfer, a sample) is what the ROS 2 driver node turns into a stamped, framed, unit-correct message. Decision: deferred.
- xn046: `sensors-drivers-and-sensor-msgs` -> `debouncing-and-input-filtering`: encoder edges and ADC samples are filtered on the firmware side before they become a message; the sign, unit and covariance the contract demands are set after that filtering. Decision: deferred.
- xn047: `lifecycle-nodes-and-bringup-order` -> `state-machine-for-event-driven-firmware`: a managed node is a state machine with run-to-completion transitions, and 'activate must do nothing lengthy' is the firmware rule that an action never waits inside a transition. Decision: deferred.
- xn048: `state-machine-for-event-driven-firmware` -> `lifecycle-nodes-and-bringup-order`: the firmware pattern at the scale of a ROS 2 process: primary states, transition callbacks that may fail, and application logic that lives inside Active rather than as extra states. Decision: deferred.
- xn049: `lifecycle-nodes-and-bringup-order` -> `watchdog-as-software-contract`: Nav2's bond with each server is a watchdog contract: a heartbeat that proves the server's process is alive, and a bond timeout that brings the set down rather than leaving it half-alive. Decision: deferred.
- xn050: `watchdog-as-software-contract` -> `lifecycle-nodes-and-bringup-order`: the lifecycle manager's bond is the same contract at process level; the firmware file shows why a heartbeat from a timer proves nothing and the bond should come from the server's working loop. Decision: deferred.
- xn051: `nav2-behaviour-tree-planner-controller-recovery` -> `hierarchical-state-machines-and-active-objects`: the ROS 2 file's m2 ('a behaviour tree is a state machine drawn as a tree') is answered by the firmware file: a hierarchical state machine is the alternative orchestration, with nesting and entry and exit actions where the tree has Sequence, Fallback and tick. Decision: deferred.
- xn052: `composition-and-intra-process-communication` -> `mpu-as-process-isolation`: the same trade-off one level down: components in one process share a crash and gain zero-copy, tasks in one address space share a wild write and gain nothing but the MPU's few regions to turn it into a fault. Decision: deferred.
- xn053: `packages-colcon-testing-and-distributions` -> `testing-firmware-off-and-on-target`: launch_testing starts the real nodes under a test and checks them live, which is the firmware file's hardware-in-the-loop layer; colcon test per package is its host-side unit layer. Decision: deferred.
- xn054: `testing-firmware-off-and-on-target` -> `packages-colcon-testing-and-distributions`: the firmware test ladder (host unit tests, simulator, hardware-in-the-loop) has its ROS 2 counterpart in colcon test, Gazebo and launch_testing with a domain ID per test. Decision: deferred.
- xn055: `parameters-declared-yaml-and-callbacks` -> `flash-settings-wear-and-power-loss`: settings at two levels: a ROS 2 parameter lives in YAML and is read by the node at start, a firmware setting lives in a flash journal that must survive wear and power loss. Decision: deferred.
- xn056: `sros2-and-dds-security` -> `device-security-basics`: an enclave is a directory holding a private key on a robot's disk; the firmware file is what protecting a key means when the attacker holds the device. Decision: deferred.
- xn057: `ros-time-sim-time-and-timestamps` -> `tick-time-bases-and-software-timers`: the three ROS clocks (steady for hardware timeouts, system for the wall, ROS time for comparison) are the Linux form of the firmware file's tick against hardware timer, where the tick period is the resolution of software time. Decision: deferred.
- xn058: `services-as-rpc-and-the-deadlock-trap` -> `isr-main-race-and-critical-sections`: the same shape of deadlock: a callback waits for a reply that only its own executor thread can deliver, as a handler that blocked on a lock held by the interrupted code would wait forever because the holder cannot run until the handler returns. Decision: deferred.
- xn059: `isr-main-race-and-critical-sections` -> `services-as-rpc-and-the-deadlock-trap`: the firmware file's 'only one side can wait' is the ROS 2 deadlock trap in miniature: a context that blocks on something only the blocked context could provide. Decision: deferred.
- xn060: `ros2-computation-graph` -> `firmware-without-an-os`: 'ROS 2 is not an operating system' meets 'firmware has no operating system': what runs on the Linux computer and what runs on the chip, and why the graph stops at the agent. Decision: deferred.

### ros2-and-autonomy <-> autonomous-edge-systems

- xn061: `topics-and-typed-messages` -> `publish-subscribe-decoupling`: the ROS 2 topic is the pattern's instance: anonymous, typed, decoupled in space; the edge file names the three decouplings and what the pattern cannot give (no backpressure, no 'nobody received it') that QoS has to add. Decision: deferred.
- xn062: `publish-subscribe-decoupling` -> `topics-and-typed-messages`: ROS 2 topics are where a software engineer meets the pattern with a type system and a QoS contract bolted on; the ROS 2 file shows the IDL and the semantics the compiler cannot check. Decision: deferred.
- xn063: `topics-and-typed-messages` -> `global-data-space`: a set of typed topics in a shared space that any node may write and read is what ROS 2 inherits from DDS; the edge file is the model stated without ROS. Decision: deferred.
- xn064: `qos-policies-and-request-offered-compatibility` -> `delivery-semantics-ordering-and-backpressure`: reliability, history depth and lifespan are the ROS 2 knobs for the at-most-once, at-least-once, ordering and backpressure choices the edge file states generally, with MQTT and Kafka beside DDS. Decision: deferred.
- xn065: `delivery-semantics-ordering-and-backpressure` -> `qos-policies-and-request-offered-compatibility`: DDS best effort and reliable are the edge file's at most once and at least once; the ROS 2 file shows the profiles built from them and the matching rule between a request and an offer. Decision: deferred.
- xn066: `executor-starvation-and-message-loss-under-load` -> `delivery-semantics-ordering-and-backpressure`: reliable QoS turning loss into stalls, and keep-last overwriting the oldest, are the edge file's ordering stall and backpressure seen from inside a ROS 2 node. Decision: deferred.
- xn067: `delivery-semantics-ordering-and-backpressure` -> `executor-starvation-and-message-loss-under-load`: the ROS 2 file is the concrete case: a reliable writer whose history fills and blocks publish(), a 64 kB fragment lost that drops a whole frame. Decision: deferred.
- xn068: `dds-rtps-and-the-rmw-layer` -> `discovery-without-a-registry`: SPDP and SEDP in the ROS 2 file are the multicast half of the edge file, which adds gossip, static peers and the storm as the general problem of finding peers with no server. Decision: deferred.
- xn069: `discovery-without-a-registry` -> `dds-rtps-and-the-rmw-layer`: DDS discovery as ROS 2 runs it: one participant per process, multicast on a domain port, a lease kept alive; the ROS 2 file is where the general mechanism is tuned and debugged. Decision: deferred.
- xn070: `multi-machine-graphs-and-micro-ros` -> `brokered-vs-brokerless-pubsub`: the micro-ROS agent is a broker reintroduced for constrained clients: the chip connects to one address and the agent represents it on the brokerless bus, which is the edge file's MQTT-SN gateway case. Decision: deferred.
- xn071: `brokered-vs-brokerless-pubsub` -> `multi-machine-graphs-and-micro-ros`: the edge file's rule that brokers win for constrained clients behind a gateway has its ROS 2 instance in the XRCE agent: the microcontroller cannot discover or keep history itself. Decision: deferred.
- xn072: `multi-machine-graphs-and-micro-ros` -> `multi-hop-mesh-and-manet-routing`: a multi-robot graph over radio has no multicast and links that change by the second; discovery needs initial peers or a discovery server, and the edge file is why the network underneath behaves that way. Decision: deferred.
- xn073: `multi-machine-graphs-and-micro-ros` -> `discovery-without-a-registry`: configured peers and the discovery server that a multi-machine graph needs where multicast is absent are the edge file's static peers and the escape from the storm. Decision: deferred.
- xn074: `autonomy-pipeline-sense-to-act` -> `autonomy-levels-and-the-on-board-loop`: the pipeline is the on-board loop drawn as stages; the edge file says which stages run on the machine and which on a human at each level, and why the link's latency moves out of the loop as autonomy rises. Decision: deferred.
- xn075: `autonomy-levels-and-the-on-board-loop` -> `autonomy-pipeline-sense-to-act`: the ROS 2 file is what the on-board loop looks like when it is built: stages with rates and frames, each a replaceable node. Decision: deferred.
- xn076: `autonomy-pipeline-sense-to-act` -> `perception-at-the-edge`: the perceive stage is where the edge file's inference on an accelerator sits: detections with class, position, confidence and time are what the next stage consumes. Decision: deferred.
- xn077: `perception-at-the-edge` -> `autonomy-pipeline-sense-to-act`: perception on the device is one stage of the pipeline; the ROS 2 file names what it consumes (images, clouds) and what it must produce (stamped, framed detections). Decision: deferred.
- xn078: `sensors-drivers-and-sensor-msgs` -> `perception-at-the-edge`: the rates and sizes in the sensor contract (megabyte images at 5 Hz) are why inference runs beside the camera and why only detections leave the node. Decision: deferred.
- xn079: `nav2-behaviour-tree-planner-controller-recovery` -> `fail-safe-fail-operational-and-runtime-assurance`: Nav2's recovery behaviours are a fail-operational reflex and its controller is the high-performance black box the edge file's simplex architecture wraps with a verified safety controller. Decision: deferred.
- xn080: `fail-safe-fail-operational-and-runtime-assurance` -> `nav2-behaviour-tree-planner-controller-recovery`: the simplex architecture's primary controller is, on a ROS 2 robot, the Nav2 controller server; the edge file says what must sit beside it to take over when a command leaves the safe region. Decision: deferred.
- xn081: `lifecycle-nodes-and-bringup-order` -> `loss-of-link-behaviours`: the bond is loss-of-link detection within one robot: a server whose heartbeat stops is declared gone after a timeout and the set is brought down, which is the edge file's deadline-then-act at process scale. Decision: deferred.
- xn082: `loss-of-link-behaviours` -> `lifecycle-nodes-and-bringup-order`: the edge file's menu (return, hold, continue, fail safe) is what a lifecycle manager chooses from when a bond breaks; the ROS 2 file shows the detector and the deterministic teardown. Decision: deferred.
- xn083: `actions-goal-feedback-result-cancel` -> `intent-based-tasking`: a Nav2 goal is a task in the edge file's sense: a specification, a status that cannot change once terminal, feedback while it runs, and a server that may reject or abort; the edge file's m1 and the ROS 2 file's m1 are the same misconception. Decision: deferred.
- xn084: `intent-based-tasking` -> `actions-goal-feedback-result-cancel`: the ROS 2 action is the intent-based task at robot scale, with the same shape of status and the same preemption rule when a new goal arrives. Decision: deferred.
- xn085: `actions-goal-feedback-result-cancel` -> `decouple-by-data-not-by-calls`: an action is three services and two topics: the goal is a call, but status and feedback are published state, which is the edge principle's rewrite of a call as desired state plus reported outcome. Decision: deferred.
- xn086: `services-as-rpc-and-the-deadlock-trap` -> `decouple-by-data-not-by-calls`: the ROS 2 service is the call the edge principle argues against: a dependency on a partner at an instant, which is also what makes the deadlock possible. Decision: deferred.
- xn087: `costmaps-and-inflation` -> `stale-world-state-acted-on-as-fresh`: the costmap is a cache of the world: the obstacle layer marks and clears along rays and keeps observations for a bounded time, which is the edge file's expiry on every fact applied to a grid. Decision: deferred.
- xn088: `stale-world-state-acted-on-as-fresh` -> `costmaps-and-inflation`: the ROS 2 costmap is the concrete cache the edge file warns about: a cell marked by an old scan is an obstacle that is no longer there unless clearing or a persistence bound removes it. Decision: deferred.
- xn089: `ros-time-sim-time-and-timestamps` -> `stale-world-state-acted-on-as-fresh`: the ROS 2 file's m2 (ordering by arrival) is the edge file's m2 (arrival time as the time the fact was true); stamps and a shared clock are how a node knows a sample is old. Decision: deferred.
- xn090: `stale-world-state-acted-on-as-fresh` -> `ros-time-sim-time-and-timestamps`: the edge failure seen inside a ROS 2 node: a message stamped hours away from everyone else's clock is discarded by transform lookups and message filters, which is the bound doing its job. Decision: deferred.
- xn091: `tf2-transform-tree-and-time-travel` -> `keyed-instances-late-joiners-and-durability`: tf2 is a table of the latest transform per edge, rebuilt by every listener from broadcasts, with /tf_static published once with transient-local durability so a late joiner gets it: keyed instances and durability without the names. Decision: deferred.
- xn092: `keyed-instances-late-joiners-and-durability` -> `tf2-transform-tree-and-time-travel`: the ROS 2 transform tree is a keyed-instance table a learner has already used: one row per frame pair, history per row, a durable snapshot for late joiners. Decision: deferred.
- xn093: `tf2-transform-tree-and-time-travel` -> `fleet-time-sync-ptp-holdover-and-drift`: a lookup across machines compares stamps set on different hosts; the interpolation between samples assumes the clocks agree to better than the sample period, which the edge file is about. Decision: deferred.
- xn094: `odometry-and-sensor-fusion-ekf` -> `entities-tracks-and-the-common-operating-picture`: the EKF weights each source by the covariance it reports; track fusion at fleet scale takes reports with position, error, time and source and does the same, so the covariance in the sensor contract is the provenance of the edge file. Decision: deferred.
- xn095: `ros2-computation-graph` -> `open-architectures-mosa-sosa-face-jaus`: ROS 2's conventions (message semantics, frames, units) and its swappable rmw are a de facto open architecture: the interface is standardised and the implementation left free, which is what the named standards do by law. Decision: deferred.
- xn096: `open-architectures-mosa-sosa-face-jaus` -> `ros2-computation-graph`: the standards fix interfaces at a boundary and leave implementation free; a ROS 2 graph is where a software engineer has already seen that choice made, with sensor_msgs as the message set. Decision: deferred.
- xn097: `data-centric-mission-platform` -> `ros2-computation-graph`: the robot-level graph is what one node of the fleet platform runs; the platform's entities and tasks are what a robot's topics and actions become at fleet scale, and the platform is consumer rather than master of them. Decision: deferred.
- xn098: `simulation-and-tools-gazebo-rviz-rosbag2-cli` -> `stale-world-state-acted-on-as-fresh`: ros2 bag play publishes /clock so nodes relive the recorded moment: a replay read by source time, which is the edge file's rule for a drained backlog. Decision: deferred.
- xn099: `packages-colcon-testing-and-distributions` -> `fleet-updates-rollback-and-schema-evolution`: a distribution per year and containers per distribution are how a ROS 2 system is versioned; the edge file is what shipping it to a fleet costs: A/B images, rollback and message types that must stay compatible across the rollout. Decision: deferred.
- xn100: `slam-and-amcl-localisation-on-a-map` -> `gnss-denial-and-dead-reckoning`: localising on a map is the indoor answer to the question the edge file asks when GNSS is gone: AMCL corrects drifting odometry with observations as an inertial estimate is corrected by fixes. Decision: deferred.
- xn101: `gnss-denial-and-dead-reckoning` -> `slam-and-amcl-localisation-on-a-map`: a map-based localiser is one of the fallbacks the edge file lists (map matching) and the one a ROS 2 learner has already run; the edge file adds spoofing detection and the budget as uncertainty grows. Decision: deferred.

### embedded-firmware <-> autonomous-edge-systems

- xn102: `flash-settings-wear-and-power-loss` -> `store-and-forward-and-deferred-telemetry`: on a microcontroller the only store that survives when no peer is reachable is the flash journal, with its wear and power-loss rules; the edge file assumes such a store exists. Decision: deferred.
- xn103: `tick-time-bases-and-software-timers` -> `fleet-time-sync-ptp-holdover-and-drift`: the tick is the local time base that drifts with its crystal and must be disciplined or corrected after sleep; the edge file is what disciplining it across a fleet takes and what holdover costs. Decision: deferred.

### From the new principle concepts (neighbour to each instance and to related concepts)

- xn116: `run-to-completion-and-never-block-the-dispatcher` -> `nodes-callbacks-and-executors`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn118: `run-to-completion-and-never-block-the-dispatcher` -> `services-as-rpc-and-the-deadlock-trap`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn120: `run-to-completion-and-never-block-the-dispatcher` -> `superloop`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn122: `run-to-completion-and-never-block-the-dispatcher` -> `isr-as-preempting-callback`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn124: `run-to-completion-and-never-block-the-dispatcher` -> `state-machine-for-event-driven-firmware`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn126: `run-to-completion-and-never-block-the-dispatcher` -> `hierarchical-state-machines-and-active-objects`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn128: `run-to-completion-and-never-block-the-dispatcher` -> `nav2-behaviour-tree-planner-controller-recovery`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn130: `run-to-completion-and-never-block-the-dispatcher` -> `lifecycle-nodes-and-bringup-order`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn131: `run-to-completion-and-never-block-the-dispatcher` -> `queues-semaphores-and-isr-safe-api`: the carrier that makes deferring possible: the handler gives or sends with the interrupt-safe call and the task does the work. Decision: deferred.
- xn132: `run-to-completion-and-never-block-the-dispatcher` -> `head-of-line-blocking`: the queue-level symptom when the rule is broken: everything behind the blocked item waits. Decision: deferred.
- xn136: `commit-only-after-proof` -> `bootloader-image-slots-and-update`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn138: `commit-only-after-proof` -> `fleet-updates-rollback-and-schema-evolution`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn140: `commit-only-after-proof` -> `flash-settings-wear-and-power-loss`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn142: `commit-only-after-proof` -> `parameters-declared-yaml-and-callbacks`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn144: `commit-only-after-proof` -> `lifecycle-nodes-and-bringup-order`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn145: `commit-only-after-proof` -> `negotiate-before-committing`: the sibling principle: agreement between partners proven before applying power or rate, where this one proves one system's new state before discarding the old. Decision: deferred.
- xn146: `commit-only-after-proof` -> `watchdog-as-software-contract`: the proof the new image cannot fake: the kick happens only when the program has shown it is working, and the hardware reset is the way back. Decision: deferred.
- xn147: `commit-only-after-proof` -> `watchdog-timer`: the trigger that the new state cannot disarm: it forces the reboot that lets the bootloader revert. Decision: deferred.
- xn151: `stamp-at-the-source-and-bound-the-staleness` -> `ros-time-sim-time-and-timestamps`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn153: `stamp-at-the-source-and-bound-the-staleness` -> `tf2-transform-tree-and-time-travel`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn155: `stamp-at-the-source-and-bound-the-staleness` -> `sensors-drivers-and-sensor-msgs`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn157: `stamp-at-the-source-and-bound-the-staleness` -> `stale-world-state-acted-on-as-fresh`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn159: `stamp-at-the-source-and-bound-the-staleness` -> `cursor-on-target-and-tak`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn161: `stamp-at-the-source-and-bound-the-staleness` -> `entities-tracks-and-the-common-operating-picture`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn163: `stamp-at-the-source-and-bound-the-staleness` -> `store-and-forward-and-deferred-telemetry`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn165: `stamp-at-the-source-and-bound-the-staleness` -> `fleet-time-sync-ptp-holdover-and-drift`: the principle's instance; reverse navigation from the principle to where it is applied. Decision: deferred.
- xn166: `stamp-at-the-source-and-bound-the-staleness` -> `crdts-and-ordering-under-partition`: when a stamp must also order writes across nodes, physical clocks disagree by their synchronisation error and a hybrid logical clock carries causality with the time. Decision: deferred.
- xn167: `stamp-at-the-source-and-bound-the-staleness` -> `timeout-as-the-failure-detector`: the bound on a fact is the same move as the lease on a peer: evidence must be newer than a limit to count. Decision: deferred.

## Reclassifications

- `data-centric-mission-platform`: `definition` -> `design_pattern`. the file's own name and definition describe a pattern ('the pattern fixes a small set of shared record types as the only interface... and replicates the model across a network of nodes'), composed from global-data-space, entities-tracks and intent-based-tasking with Lattice as the public example; it is a reusable architecture, like publish-subscribe-decoupling and zero-trust-between-nodes, which are filed as design_pattern, not a definition of a term like ddil-environment-and-the-edge-cloud-split or global-data-space. Decision: deferred.

Checked and left as filed: `real-time-against-best-effort-and-the-latency-budget` (principle; it states the principle and its Linux application, see Merges), `nav2-behaviour-tree-planner-controller-recovery` (design_pattern though named after a component; the file teaches the tree-over-servers pattern), `ros-domain-id-and-discovery-storms` (failure_mode though half of it is the port mechanism; the ros2 review accepted it), `device-security-basics` (definition of the attack surface with three mechanisms inside; borderline with design_pattern), `multi-machine-graphs-and-micro-ros` (component). The three new principle concepts are `principle`.

## Orphans

No concept among the 90 lacks an incoming link (the lowest have two: `actions-goal-feedback-result-cancel`, `crdts-and-ordering-under-partition`, `decouple-by-data-not-by-calls`, `sros2-and-dds-security`). Before this review every embedded-firmware concept and every ros2-and-autonomy concept lacked a link to the other subject. After the links above, the following still have no link to another of the three subjects; a link is proposed where one plainly exists and the rest are recorded as firmware- or fleet-internal.

- xn104: `executor-starvation-and-message-loss-under-load` -> `queues-semaphores-and-isr-safe-api`: two answers to a full queue: the middleware's keep-last overwrites the oldest silently, the kernel queue blocks the sender with a timeout and copies by value; a ROS 2 learner should see the other choice. Decision: deferred.
- xn105: `queues-semaphores-and-isr-safe-api` -> `executor-starvation-and-message-loss-under-load`: the kernel queue's blocking send and bounded storage are the alternative to the ROS 2 history policy; the ROS 2 file shows what overwriting costs under load. Decision: deferred.
- xn106: `simulation-and-tools-gazebo-rviz-rosbag2-cli` -> `debugging-real-time-code`: the observer effect at two levels: rosbag record and the ros2 CLI subscribe like any node and add load, printf over a UART costs 90 microseconds a character; both change the timing they observe. Decision: deferred.
- xn107: `debugging-real-time-code` -> `simulation-and-tools-gazebo-rviz-rosbag2-cli`: the firmware probe, trace and cycle counter are what debugging becomes when there is no process to attach to; the ROS 2 tools are the same questions asked of a graph of processes. Decision: deferred.
- xn108: `cross-toolchain-and-linker-script` -> `multi-machine-graphs-and-micro-ros`: the micro-ROS client's 75 KB of flash and few KB of RAM are placements this script makes; a ROS 2 learner porting to a chip meets the linker script here. Decision: deferred.
- xn109: `rep-105-frames-map-odom-base-link` -> `cursor-on-target-and-tak`: the agreed convention that lets different makers' data merge, at two scales: REP 103 and 105 fix axes, units and frame semantics inside a robot, CoT fixes datum, time and error on a position shared across a fleet. Decision: deferred.
- xn110: `cursor-on-target-and-tak` -> `rep-105-frames-map-odom-base-link`: CoT's point on a stated datum with error at 95 % confidence is the fleet-scale version of REP 105's frames and REP 103's units: an agreement about what a position means. Decision: deferred.
- xn111: `split-brain-across-a-partitioned-fleet` -> `multi-machine-graphs-and-micro-ros`: two robots on one domain whose radio link drops each see the other's participants' leases expire and carry on as if alone: a ROS 2 multi-machine graph partitions exactly as the edge file describes. Decision: deferred.
- xn112: `multi-machine-graphs-and-micro-ros` -> `split-brain-across-a-partitioned-fleet`: the edge failure in ROS 2 terms: discovery on each side of a broken link stays internally consistent, so nothing reports the partition and two robots may both believe they own a task. Decision: deferred.

Left without a cross-link, deliberately: `memory-map-and-memory-mapped-registers`, `volatile-and-memory-barriers`, `undefined-behaviour-with-nothing-underneath`, `stack-sizing-and-stack-overflow`, `faults-asserts-and-post-mortem`, `startup-from-reset-vector-to-main`, `low-power-firmware-and-duty-cycle` (firmware-internal; their cross links go to embedded-compute-platforms and memory-technologies); `urdf-robot-description-and-robot-state-publisher`, `launch-files-namespaces-and-remapping` (ROS 2-internal; launch already neighbours lifecycle, which now reaches both other subjects); `cap-for-a-fleet-that-must-act-now`, `crdts-and-ordering-under-partition`, `ddil-environment-and-the-edge-cloud-split`, `delay-tolerant-networking-and-why-tcp-fails-there` (fleet-internal; cap and dtn gain same_principle links to older principles above, crdts gains a neighbour from the new time principle). A `low-power-firmware-and-duty-cycle` -> `loss-of-link-behaviours` link (remaining energy selects the behaviour; keep-alives cost duty cycle) was considered and judged not plain enough.

## New principle concepts

- `run-to-completion-and-never-block-the-dispatcher`: Run to completion and never block the dispatcher: capture the event, hand the wait on, return. Subjects ['ros2-and-autonomy', 'embedded-firmware']. File `inbox/cross-new/run-to-completion-and-never-block-the-dispatcher.md`, `confirmed: false`, layer black_box, kind principle, criteria in four slots with two must_not, three gated prompts. Requires `nodes-callbacks-and-executors`, `superloop`. Instances (8): `nodes-callbacks-and-executors`, `services-as-rpc-and-the-deadlock-trap`, `superloop`, `isr-as-preempting-callback`, `state-machine-for-event-driven-firmware`, `hierarchical-state-machines-and-active-objects`, `nav2-behaviour-tree-planner-controller-recovery`, `lifecycle-nodes-and-bringup-order`. Decision: deferred.
- `commit-only-after-proof`: Commit only after proof: keep the old state in force until the new one has shown it works. Subjects ['embedded-firmware', 'autonomous-edge-systems', 'ros2-and-autonomy']. File `inbox/cross-new/commit-only-after-proof.md`, `confirmed: false`, layer black_box, kind principle, criteria in four slots with two must_not, three gated prompts. Requires `bootloader-image-slots-and-update`, `fleet-updates-rollback-and-schema-evolution`. Instances (5): `bootloader-image-slots-and-update`, `fleet-updates-rollback-and-schema-evolution`, `flash-settings-wear-and-power-loss`, `parameters-declared-yaml-and-callbacks`, `lifecycle-nodes-and-bringup-order`. Decision: deferred.
- `stamp-at-the-source-and-bound-the-staleness`: Stamp at the source and bound the staleness: a fact carries when it was true, and the consumer judges it against a shared clock. Subjects ['ros2-and-autonomy', 'autonomous-edge-systems']. File `inbox/cross-new/stamp-at-the-source-and-bound-the-staleness.md`, `confirmed: false`, layer black_box, kind principle, criteria in four slots with two must_not, three gated prompts. Requires `ros-time-sim-time-and-timestamps`, `fleet-time-sync-ptp-holdover-and-drift`. Instances (8): `ros-time-sim-time-and-timestamps`, `tf2-transform-tree-and-time-travel`, `sensors-drivers-and-sensor-msgs`, `stale-world-state-acted-on-as-fresh`, `cursor-on-target-and-tak`, `entities-tracks-and-the-common-operating-picture`, `store-and-forward-and-deferred-telemetry`, `fleet-time-sync-ptp-holdover-and-drift`. Decision: deferred.

Notes on the three: `run-to-completion-and-never-block-the-dispatcher` is the clearest case (eight concepts across ros2 and firmware restate it). `commit-only-after-proof` spans all three subjects; its Mender source does not mention the watchdog, which is the fleet-updates researcher's gloss, repeated in the body. `stamp-at-the-source-and-bound-the-staleness` sits closest to an existing node (`stale-world-state-acted-on-as-fresh`, the fleet failure mode that already states the bound); it adds the source-side stamp and the shared clock and spans ros2; it is the one to drop if three feels like too many. No new sources were fetched; every criterion cites a file already under `sources/`.

## Validation

`inbox/links-cross-new.yaml` validated against `schema/links.schema.json` by the generating script; every slug resolves to a file in `concepts/` or `inbox/cross-new/`; no proposed link repeats a `from`+`type`+`to` already in `links.yaml`; the three new concept files passed the write hook and every wikilink in them resolves to an existing concept name. `coach validate` was run at the end (see the researcher's report).

## Decisions (2026-10-13)

Applied under the user's blanket approval: every proposed neighbour and same_principle link, every move, every new principle concept, and the merges listed in the frontmatter (dropped files kept in graph-reviews/merged/).
