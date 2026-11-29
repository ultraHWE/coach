---
slug: lifecycle-nodes-and-bringup-order
name: "Managed lifecycle nodes: the state machine, the bond, and why bringup order matters"
subjects: [ros2-and-autonomy]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Launch: describing a system of processes with namespaces, remapping and events]]", "[[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]]"]
causes: []
neighbour: ["[[Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers]]", "[[ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not]]", "[[The watchdog timer]]", "[[Reset and the boot chain]]"]
same_principle: ["[[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]"]
analogy:
  - target: "[[Kubernetes readiness and liveness probes with init containers: a service is not routed to until it reports ready, and is restarted when its probe fails]]"
    breaks_where: "the transitions are driven from outside by a manager calling services on the node (configure, activate, deactivate, cleanup, shutdown), the node does not decide for itself; inactive nodes keep their subscriptions but process nothing, so data that arrives is retained or dropped per QoS rather than queued; and the liveness check (the bond) brings the whole managed set down together rather than restarting one pod"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why a lifecycle exists: 'currently in ROS, a user would run a launch file and hope that all of their nodes start without crashing and then make the correct connections', so a managed node 'presents a known interface, executes according to a known life cycle state machine, and otherwise can be considered a black box', which lets a supervisor 'ensure that all components have been instantiated correctly before it allows any component to begin executing', restart or replace nodes online, and separate a non-real-time setup phase (allocate, open hardware) from the running phase."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'every important program reports whether it is configured, running or stopped, and a manager walks them up in order'"
  - id: c2
    slot: mechanism
    text: "Explains the state machine: four primary states, Unconfigured, Inactive, Active and Finalized, and six transition states in which the node's callbacks run; configure (onConfigure) loads parameters and creates publishers and subscriptions, activate (onActivate) starts processing and should not do lengthy work, deactivate and cleanup reverse them, shutdown leads to Finalized, any failing callback goes through ErrorProcessing back to Unconfigured or on to Finalized; 'in the inactive state, any data that arrives on managed topics will not be read' and service requests fail immediately, and every transition is published on a latched lifecycle_state topic for tools."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains bringup order and the bond with Nav2 as the worked case: the lifecycle manager 'will take in a set of ordered nodes to transition one-by-one into the configuration and activate states' (controller, planner, behaviour server, BT navigator, waypoint follower) and 'bring down the stack into the finalized state in the opposite order'; it keeps a bond heartbeat with each server (0.25 s period, 4 s timeout) so that 'if a server crashes, it lets the lifecycle manager know and transition down the system to prevent a critical failure', optionally reconnecting if the process respawns; the costmap's configure waits up to 60 s for the base-to-global transform, which is why localisation must be up before navigation is activated."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-configuration-guide.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says the limits: the lifecycle is a fixed primitive, 'not intended to be extended with additional states' (application state machines live inside Active, as micro-ROS system modes do); self-managing nodes 'interfere with external logic'; the inactive state does not buffer data for later, so a subscriber that must not miss samples needs transient-local or keep-all QoS; managed lifecycles are only fully supported in C++ in the feature table; and a crash still ends in a group teardown, so 'why bringup order matters' has a second edge: a bad ordering or a missing transform aborts configuration for the whole set."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/micro-ros-documentation.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the mechanism: it is driven from [[Launch: describing a system of processes with namespaces, remapping and events]] or a manager node and its callbacks run on the node's executor, see [[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]]; [[Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers]] and [[ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not]] build every server and controller on it; the bond is [[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]] at the node level, the same detector as [[The watchdog timer]], and the ordered walk from unconfigured to active mirrors [[Reset and the boot chain]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: m1
    text: "'a lifecycle node activates itself once its constructor has finished'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: m2
    text: "'messages that arrive while a node is inactive are queued and processed when it becomes active'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A navigation stack that starts cleanly in simulation fails on the real robot with every server deactivating a few seconds after the planner comes up, and the log mentions a transform that could not be found. Trace what the manager, the costmap and the localiser were each doing and why the order of their start-up decided the outcome."
  - lens: what_if
    text: "If the bond between the lifecycle manager and one server were disabled to stop 'spurious' teardowns, what failure would the system no longer notice, and what would a safety reviewer ask next?"
  - lens: why_not
    text: "Why not let each node decide for itself when it is ready and start working, as a web service starts serving when its port opens, instead of having a manager walk it through states?"
---

# Managed lifecycle nodes: the state machine, the bond, and why bringup order matters

**In one breath.** A lifecycle node has a known state machine, so a manager can configure and activate your nodes in order and know when each one is actually ready. It turns robot bringup from "run the launch file and hope" into something deterministic.

**Why it exists.** Without it, starting a robot means launching every process and hoping they all come up and connect. A started process is not an initialised one. The planner may start before the map exists, or the costmap before localisation publishes the transform it needs. You want someone outside the nodes to bring them up one at a time and notice when one dies.

**How it works.** The primary states are Unconfigured, Inactive, Active and Finalized. A manager drives the transitions by calling services on the node. Configure reads parameters, creates publishers and subscriptions, and allocates memory. Activate starts processing and should do nothing lengthy. Deactivate, cleanup and shutdown go the other way, and any transition callback can fail into ErrorProcessing. An inactive node keeps its interfaces but processes nothing and answers no service. Every transition is published on a latched topic. Nav2 is the worked example. Its lifecycle manager configures and activates an ordered list of servers one by one and tears them down in reverse. It keeps a bond heartbeat with each, so one crashed server brings the whole set down instead of leaving a half-alive stack. The costmap's configure waits for the base-to-map transform, so localisation must be up before navigation activates.

**Where it breaks.** Inactive does not mean buffering: data that arrives is kept or dropped per QoS, not queued for later. Your app-level modes still live inside Active; micro-ROS system modes layer them there. And the bond is all or nothing by design; that is the point, but it surprises people who expected one server to restart alone. The same rule as [[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]] applies: the bond proves life only by heartbeats arriving.

**Nearest thing you already know.** It is Kubernetes readiness and liveness probes with init containers. It stops working on three points: transitions are driven from outside through services, inactive nodes do not buffer, and a liveness failure takes the whole group down rather than restarting one pod.

## Notes

The design article is the specification; Nav2's lifecycle manager and bond are the production implementation and give the numbers. micro-ROS system modes show how application states are layered inside Active.

## Sources

- [ROS 2 design: managed nodes](sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md)
- [Nav2 concepts: lifecycle nodes and bond](sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md)
- [Nav2 configuration: lifecycle manager, costmap initial_transform_timeout](sources/ros2-and-autonomy/nav2-configuration-guide.md)
- [micro-ROS: lifecycle and system modes](sources/ros2-and-autonomy/micro-ros-documentation.md)
