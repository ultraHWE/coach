---
slug: launch-files-namespaces-and-remapping
name: "Launch: describing a system of processes with namespaces, remapping and events"
subjects: [ros2-and-autonomy]
kind: tool
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks]]", "[[ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack]]"]
causes: []
neighbour: ["[[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]]", "[[Composition and intra-process communication: process layout as a deploy-time choice]]", "[[Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence]]"]
same_principle: []
analogy:
  - target: "[[docker-compose: one file that names the processes to start, their arguments, environment and configuration]]"
    breaks_where: "a launch description is a program, not a static manifest: it is a tree of actions and substitutions evaluated at launch time, with an event loop that reacts to process exit, output and user events; it does not define the network (nodes find each other anyway), there is no restart policy beyond respawn, and the names a process uses on the graph are rewritten from outside by remapping rules rather than by the process reading its environment"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: 'a ROS 2 system typically consists of many nodes running across many different processes (and even different machines)', so the launch system automates 'what programs to run, where to run them, what arguments to pass them, and ROS-specific conventions which make it easy to reuse components throughout the system by giving them each a different configuration', and 'is also responsible for monitoring the state of the processes launched, and reporting and/or reacting to changes'; files can be Python, XML or YAML and are run with ros2 launch."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the start-up script for the whole robot: which programs, with which settings, in which namespace'"
  - id: c2
    slot: mechanism
    text: "Explains how a launch description runs: it is a list of actions (run a process, run a node, include another description, set an argument, group, timer, register an event handler) whose arguments may be substitutions evaluated only at launch time (a launch argument, an environment variable, the output of a command such as xacro); the launch service pulls events from a queue, dispatches them to matching handlers, and visits the entities they return depth-first, so process start, exit and output are events a file can react to, and the whole thing shuts down when no events or work remain."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-launch-lifecycle-and-testing.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains namespaces and remapping as the reuse mechanism: a node's namespace prefixes every relative name it creates, so two turtlesim nodes in /turtlesim1 and /turtlesim2 publish distinct pose topics from identical code, and remapping rules (-r old:=new, __node, __ns) rewrite a node's topic, service, node name or namespace from outside at start-up, which is how the mimic node is wired from one simulator's pose to the other's command topic; remappings are static for the life of the node and can be addressed to one node in a shared process by prefixing its name."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-launch-lifecycle-and-testing.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says what launch does not give: starting a node does not mean it is ready (discovery, parameter reading and hardware initialisation take time), so order in the file is not order of readiness and a file that starts a planner before its map is up relies on luck; a crashed process is only restarted if respawn was requested and only in non-composed bringup; there is no cross-machine process start built in (one launches per machine and the graph joins by discovery); and the arguments a node sees are whatever the file resolved at launch time, so a wrong substitution fails late and inside the node."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-configuration-guide.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the tool: it hands YAML files to [[Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks]] and names to the graph of [[ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack]]; readiness and order are solved by [[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]], the process layout it declares is [[Composition and intra-process communication: process layout as a deploy-time choice]], and launch_testing in [[Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence]] reuses the same descriptions under test."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-launch-lifecycle-and-testing.md
    source_confidence: solid
  - id: m1
    text: "'nodes listed earlier in a launch file are up and ready before the later ones start'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: m2
    text: "'a topic remapping can be changed while the node is running, like a reverse proxy rule'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-launch-lifecycle-and-testing.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A warehouse runs ten identical robots from one bringup package and the only change per robot is a namespace argument. Explain what that single argument does to every topic, service and frame name the drivers create, and name the one kind of name it does not touch."
  - lens: what_if
    text: "If the launch system were replaced by a plain shell script that started the same processes in the same order, which three capabilities of the robot's start-up would be lost first?"
  - lens: why_not
    text: "Why not describe a robot's processes in a static YAML manifest like a compose file, instead of a Python program with an event loop?"
---

# Launch: describing a system of processes with namespaces, remapping and events

**In one breath.** A launch file says which nodes to start, with which arguments, parameters and names, and `ros2 launch` starts them and keeps watching. It is how you bring up a robot that is twenty processes instead of one.

**Why it exists.** A robot is many processes, often on several machines. Starting them by hand in twenty terminals, each with the right parameters and topic names, does not scale and does not repeat. You want one description of the whole system, and you want to reuse the same nodes in different robots without editing their code.

**How it works.** A launch description is a program, not a manifest. It is a tree of actions: run a node, include another file, declare an argument, group, set a timer, handle an event. Arguments are substitutions resolved at launch time, such as the output of running xacro on a robot description. The launch service then runs an event loop, and process start, exit and output are events your file can react to. Reuse comes from namespaces and remapping. A node's namespace prefixes every relative name it creates, so the same code under `/robot1` and `/robot2` publishes different topics. Remapping rewrites a topic, service, node name or namespace from outside, before the node starts. That is how a generic node gets wired into your particular graph, alongside the values in [[Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks]].

**Where it breaks.** Launch tells you a process started, not that it is ready. File order is not readiness order, so a node can come up before the thing it needs. Only [[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]] makes bringup deterministic. Respawn is the only restart policy you get.

**Nearest thing you already know.** It is docker-compose: one file naming the processes, their arguments and configuration. It stops there: launch is an evaluated program with events, it defines no network because nodes find each other anyway, and names are rewritten from outside by remapping rather than read from the environment.

## Notes

The architecture document is from the ros2/launch repository (rolling) and describes the execution model in more detail than the Jazzy tutorials; the two agree.

## Sources

- [ROS 2 docs: launch concept](sources/ros2-and-autonomy/ros2-docs-basic-concepts.md)
- [ROS 2 docs: creating launch files, node arguments, launch architecture](sources/ros2-and-autonomy/ros2-docs-launch-lifecycle-and-testing.md)
- [Nav2 tuning guide: launch options, respawn and composition](sources/ros2-and-autonomy/nav2-configuration-guide.md)
- [Nav2 concepts: lifecycle nodes and bringup](sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md)
