---
slug: ros2-control-and-the-control-loop
name: "ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not"
subjects: [ros2-and-autonomy]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces]]"]
requires: ["[[URDF and xacro with robot_state_publisher: links, joints and the static part of the transform tree]]", "[[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]]", "[[Real-time means bounded, not fast: deadlines, jitter, the end-to-end latency budget and keeping best-effort work off the real-time path]]"]
causes: []
neighbour: ["[[Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers]]", "[[Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters]]", "[[Timers and PWM]]", "[[CAN: differential bus with dominant and recessive arbitration]]", "[[Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent]]"]
same_principle: ["[[Feedback control stability: phase margin and compensation]]"]
analogy:
  - target: "[[A fixed-tick game loop: read inputs, update every system, write outputs, every frame, in one thread]]"
    breaks_where: "the outputs move real mass through real motors, so a missed tick is a jerk or a crash rather than a dropped frame; the loop thread is given a real-time scheduling priority and locked memory, the controllers and hardware are plugins whose access to each joint's command and state interfaces is brokered so two controllers cannot fight over a motor, and a controller that errors is deactivated by the loop itself and a fallback started"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what ros2_control is for and its three parts: a robot's motors and sensors need a control loop that 'reads data from the hardware components, updates outputs of all active controllers, and writes the result to the components' every cycle, so the framework separates hardware components (plugins that 'realize communication to physical hardware': system, actuator and sensor types) from controllers (plugins that 'compare the reference value with the measured output and, based on this error, calculate a system's input') and joins them through the controller manager, which 'matches required and provided interfaces, granting controllers access to hardware when enabled, or reporting an error if there is an access conflict'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-control-documentation.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'one loop that reads every sensor, runs every controller, writes every motor, hundreds of times a second; drivers and controllers plug into it'"
  - id: c2
    slot: mechanism
    text: "Explains the interfaces and the loop: the URDF's ros2_control tags declare each joint's command interfaces (position, velocity, effort) and state interfaces, the resource manager loads the hardware plugins and owns those interfaces, and in each update the manager calls read() on the hardware, update() on every active controller (which read the latest state and write to the command interfaces they were granted) and write() back to the hardware; a diff-drive controller consumes a Twist on cmd_vel, computes wheel velocities, and from the encoders computes and publishes Odometry and odom-to-base_link, while a joint-state broadcaster publishes joint_states for robot_state_publisher."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-control-documentation.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains why this loop is real-time and the rest is not: 'the normal linux kernel is optimized for computational throughput and therefore is not well suited for hardware control', so the controller manager's thread asks for SCHED_FIFO at priority 50, locks its memory to avoid page faults, can be pinned to a core, runs on a real-time or low-latency kernel for 'as little jitter as possible in the main control loop', and detects overruns; anything that can block for an unbounded time (parameter services, logging, lifecycle queries, the planner) is kept off this thread, and 'avoid using the get_lifecycle_state() method in the real-time control loop' is the documented example of a call that is not real-time safe."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-control-documentation.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says the limits and the failure handling: the loop rate is bounded by the slowest hardware read or write and by the kernel's jitter, so a bus that blocks (a serial motor driver) needs the blocking-read mode and a minimum cycle time; controllers are PID-style black boxes whose gains must be tuned per mechanism and whose stability is a property of the whole loop including the hardware's delay; switching controllers mid-loop and a controller or hardware returning ERROR cause the manager to stop the affected controllers and start fallbacks, 'which can introduce jitter'; and the manager is a node without its own executor, so it is embedded deliberately."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-control-documentation.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the component: it is the act stage of [[The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces]], configured from the ros2_control tags of [[URDF and xacro with robot_state_publisher: links, joints and the static part of the transform tree]], every controller and hardware component follows [[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]], and the loop is the hard end of [[Real-time means bounded, not fast: deadlines, jitter, the end-to-end latency budget and keeping best-effort work off the real-time path]]; it consumes cmd_vel from [[Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers]] and produces the wheel odometry that [[Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters]] fuses; the motors below it are driven by [[Timers and PWM]] over buses such as [[CAN: differential bus with dominant and recessive arbitration]], often on a microcontroller reached through [[Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent]]; the controllers obey [[Feedback control stability: phase margin and compensation]], since a loop with delay and too much gain oscillates whatever its software."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/wikipedia-localisation-estimation-and-control.md
    source_confidence: solid
  - id: m1
    text: "'a controller in ros2_control is a ROS node that subscribes to a command topic and talks to the motor driver itself'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-control-documentation.md
    source_confidence: solid
  - id: m2
    text: "'running the control loop on a fast machine is what makes it real-time'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-control-documentation.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A robot's wheels twitch every few seconds when the operator opens the web dashboard on the same computer, although CPU usage never exceeds 40 percent. Walk through what the control loop needs from the operating system that the dashboard is taking away, and the two settings that restore it."
  - lens: what_if
    text: "If two controllers were activated that both claim the velocity interface of the left wheel, what does the controller manager do and why is refusing better than averaging?"
  - lens: why_not
    text: "Why not let the navigation controller, which already computes velocity commands twenty times a second, write to the motors directly and drop the separate control framework?"
---

# ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not

**In one breath.** ros2_control is the fixed-rate loop that reads the motors, runs the controllers and writes commands back, every cycle, on a real-time thread. The rest of ROS 2 can be best effort; this part cannot.

**Why it exists.** Motors and the sensors on them need a loop that runs every cycle at a fixed rate and never stalls. A missed tick is a jerk, not a dropped frame. At the same time, you want controllers you can swap and hardware you can replace without rewriting the loop. So ros2_control splits the loop into plugins and keeps one thread in charge.

**How it works.** Hardware components are plugins that talk to the physical devices. They expose each joint's state interfaces (position, velocity, effort) and its command interfaces, declared in the robot's URDF. Controllers are plugins that take a reference, such as a velocity command or a trajectory, plus the measured state, and compute the command. Most are feedback loops of PID form. A diff-drive controller turns a `Twist` into wheel velocities, and encoder readings into odometry. A joint-state broadcaster feeds `robot_state_publisher`. The controller manager loads both kinds and brokers interface access, so two controllers can never command one joint. It runs the loop on a thread that asks for real-time priority, locks its memory and is pinned to a core. That needs a real-time or low-latency kernel, because an ordinary kernel is tuned for throughput, not bounded jitter.

**Where it breaks.** Everything that can block stays off that thread, from parameter services to planning; put it there and you lose the bound (see [[Real-time means bounded, not fast: deadlines, jitter, the end-to-end latency budget and keeping best-effort work off the real-time path]]). If a controller or hardware component errors, the loop deactivates it and starts a fallback, so you have to plan that fallback. The odometry it publishes still drifts; fusion is a separate job, in [[Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters]].

**Nearest thing you already know.** It is a fixed-tick game loop: read inputs, update every system, write outputs, in one thread. It stops there: the outputs move real mass, the thread gets real-time priority and locked memory, and interface ownership is enforced so controllers cannot fight over a motor.

## Notes

ros2_control's documentation is the only primary source for its architecture; PID behaviour is taken at black-box depth from Wikipedia, and the stability link points at the existing power-electronics principle rather than restating control theory.

## Sources

- [ros2_control: getting started (architecture), controller manager (determinism, errors), hardware interface types](sources/ros2-and-autonomy/ros2-control-documentation.md)
- [Nav2 setup guides: odometry via diff_drive_controller](sources/ros2-and-autonomy/nav2-first-time-setup-guides.md)
- [Wikipedia: PID controller](sources/ros2-and-autonomy/wikipedia-localisation-estimation-and-control.md)
