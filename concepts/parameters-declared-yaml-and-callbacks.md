---
slug: parameters-declared-yaml-and-callbacks
name: "Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks"
subjects: [ros2-and-autonomy]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]]", "[[ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack]]"]
causes: []
neighbour: ["[[Launch: describing a system of processes with namespaces, remapping and events]]", "[[ROS time against wall time: use_sim_time, the /clock topic and stamped messages]]", "[[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]]"]
same_principle: []
analogy:
  - target: "[[Typed configuration with runtime feature flags: a config file at start, a validated API to change values while running]]"
    breaks_where: "there is no central configuration service; every parameter belongs to one node, lives exactly as long as that node, is declared with its type up front so a typo in a YAML key is an error rather than a new setting, and a change is a service call into the node that the node's own callbacks may refuse, which ROS 1's global parameter blackboard did not do"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the design and why it moved away from ROS 1: ROS 1 kept 'a blackboard model with unrestricted read and write access from all nodes' and a separate dynamic_reconfigure for drivers; ROS 2 unifies them by hosting every parameter on a node so that 'their lifetime will be implicitly tied to the nodes lifetime' and 'the node will be responsible for validating current values', giving each setting an owner who can reject a bad value and a clear point where it disappears."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'each program owns its own settings, says up front which ones exist, and can refuse a bad change'"
  - id: c2
    slot: mechanism
    text: "Explains declaration and typing: 'a node needs to declare all of the parameters that it will accept' so 'the type and name of the parameters are well-defined at node startup time', the value is one of bool, int64, float64, string or homogeneous arrays, 'attempts to change the type of a declared parameter at runtime will fail' unless dynamic typing is opted into, and initial values come from the command line (-p name:=value), a YAML file under the node's name and the ros__parameters key (with wildcards for namespaces), or launch; undeclared keys in the file are ignored unless the node allows undeclared parameters."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains runtime change and the three callbacks: every node automatically serves describe, get, list, set and set-atomically parameter services, which ros2 param and other nodes call; on a set, a pre-set callback may modify the list, a set callback inspects and may reject it (and 'it is important that set parameter callbacks have no side-effects' because a later callback in the chain may still reject), and a post-set callback reacts after success; changes are also published on a parameter events topic so monitoring tools and other nodes can watch."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says what parameters are not for and where they bite: they are read by the node, not pushed to it, so a value set before the node declares it is simply an override waiting to be read, which is why lifecycle nodes read parameters in configure; parameters are not persisted across restarts unless the node writes them (AMCL saves its last pose to parameters at a bounded rate for this reason); large or binary data belongs in a topic or file, not a parameter; and because a set is a service call, calling it synchronously from a callback has the same deadlock as any service."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-configuration-guide.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the mechanism: parameters are implemented on top of [[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]] and belong to the node model of [[ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack]]; [[Launch: describing a system of processes with namespaces, remapping and events]] is where YAML files are handed to nodes, [[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]] fixes when they are read, and use_sim_time, the switch of [[ROS time against wall time: use_sim_time, the /clock topic and stamped messages]], is itself a parameter declared on every node."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-launch-lifecycle-and-testing.md
    source_confidence: solid
  - id: m1
    text: "'a parameter set in the YAML file takes effect even if the node never declared it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
  - id: m2
    text: "'there is a global parameter server where any node can read any other node's settings, as in ROS 1'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "An operator changes a controller's maximum speed with ros2 param set, the call returns success, and the robot keeps driving at the old speed until it is restarted. Give two hypotheses about where the new value stopped and the check that separates them."
  - lens: what_if
    text: "If a node were allowed to accept any parameter name without declaring it, what class of configuration mistake would become invisible, and what does the declared model do with the same mistake?"
  - lens: why_not
    text: "Why not keep one central configuration store that every node reads, as a twelve-factor service reads its environment, rather than scattering settings across nodes?"
---

# Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks

**In one breath.** In ROS 2 every setting belongs to one node: the node declares it with a type, you load values from YAML, and you can change it live through a service the node can refuse. There is no global settings server.

**Why it exists.** ROS 1 kept a global blackboard of settings that any node could read or write, plus a separate mechanism for live reconfiguration. Anyone could change anything, typos created new settings, and nobody owned validation. ROS 2 makes each node the sole owner and validator of its own settings.

**How it works.** A parameter exists while its node exists. The node declares it with a type up front, so an unknown key in a YAML file is ignored rather than becoming a setting, and a type change at runtime fails unless explicitly allowed. Values arrive from the command line, from a YAML file keyed by node name under `ros__parameters`, or from launch. Every node automatically serves get, set, list and describe services. A set runs through three callbacks. The pre-set callback may adjust the value. The set callback may reject it, and must have no side effects, because a later callback in the chain may still refuse. The post-set callback reacts once it is accepted. Changes are also published as events.

**Where it breaks.** Parameters are read by the node, not pushed into its logic, so a node that only reads them at startup ignores later changes. That is why [[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]] read them in configure. Values are not persisted: restart the node and you are back to the YAML, unless the node writes them back itself, as AMCL does with its saved pose. And because a set is a service call into the node, the rules of [[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]] apply.

**Nearest thing you already know.** It is typed configuration plus validated feature flags: a config file at start, an API to change values while running. It stops there: there is no central store, every parameter dies with its node, and each node alone decides whether a change is allowed.

## Notes

The parameter design article and the Jazzy page agree; the article's "global parameter server" node is described there as backward-compatible emulation, not the default.

## Sources

- [ROS 2 docs: parameters, node arguments and YAML files](sources/ros2-and-autonomy/ros2-docs-basic-concepts.md)
- [ROS 2 design: parameter API design](sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md), 2015-2019
- [Nav2 configuration: AMCL save_pose_rate](sources/ros2-and-autonomy/nav2-configuration-guide.md)
- [ROS 2 docs: passing ROS arguments to nodes, launch](sources/ros2-and-autonomy/ros2-docs-launch-lifecycle-and-testing.md)
