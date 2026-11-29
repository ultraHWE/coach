---
slug: actions-goal-feedback-result-cancel
name: "Actions: long-running goals with feedback, result, cancellation and preemption"
subjects: [ros2-and-autonomy]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]]"]
causes: []
neighbour: ["[[Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers]]", "[[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]]"]
same_principle: []
analogy:
  - target: "[[An asynchronous job system (Celery, Temporal): submit a job, poll or stream its progress, cancel it, read its result]]"
    breaks_where: "there is no persistent queue or worker pool: the goal lives only in the server's memory, the client generates the goal's UUID so it always knows it, feedback and status are ordinary topics every client of the server sees and must filter, the result is cached only for a configurable time, and 'preemption' is a policy the server author writes (accept, reject or replace) rather than a framework rule"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the gap actions fill: a topic is one-way, a service gives a reply but 'there is no information about the progress' and no way to stop it, yet navigating to a waypoint 'may take several seconds (or minutes)', so an action is 'a long-running remote procedure call with feedback and the ability to cancel or preempt the goal'; its interface has three parts, goal, result and feedback, each a message, and 'there is overhead in setting up and monitoring the connection', which is why short calls stay services."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a background job you can watch and cancel, with a final answer when it ends'"
  - id: c2
    slot: mechanism
    text: "Explains how an action is built from the two simpler interfaces and why: 'under the hood, an action is made up of three services and two topics', send_goal (returns accepted or rejected quickly), cancel_goal and get_result as services, status and feedback as topics; ROS 1's actionlib used only topics because its services were synchronous, ROS 2's services are asynchronous in the common C core so they can carry the goal and result reliably, and the client creates the goal's UUID so that 'clients always know the goal ID' without a round trip."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the goal state machine and who drives it: accepted goals move through ACCEPTED, EXECUTING and CANCELING to one of SUCCEEDED, ABORTED (server stopped it) or CANCELED (client asked, server agreed), rejected goals never enter the machine, a cancel request is itself accepted or refused by the server, and the status topic is transient local with depth one so a late observer sees the latest states; handling of several goals or a new goal while one runs (preemption) 'is up to the server to decide', which is how Nav2 lets a new navigation goal replace the current one."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says what actions do not give: no persistence (a server restart loses its goals), results are discarded after a timeout unless kept, feedback and status are single topics per server so many clients cost bandwidth and must filter by goal ID (the design deferred keyed topics as premature), cancellation is cooperative and only as prompt as the server's execution loop checks it, and the client still has to spin to receive feedback and result callbacks, so the executor rules of services apply to the client's own callbacks."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the mechanism: it is composed from [[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]] and topics, it is the interface through which [[Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers]] is commanded (NavigateToPose) and through which the tree commands its servers (ComputePathToPose, FollowPath, Spin), and its explicit goal states parallel the node states of [[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]]: both make a long-lived activity inspectable from outside."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: m1
    text: "'an action is a service that the framework runs in a background thread for you'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
  - id: m2
    text: "'sending a cancel request guarantees the goal stops immediately'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A fleet dashboard sends a new destination while a robot is halfway to the previous one, and the robot sometimes finishes the old trip first and sometimes turns at once. Explain which part of the system decides between those two behaviours and what the client can observe on the way."
  - lens: what_if
    text: "If an action server were restarted while twenty clients each had a goal in flight, what do the clients learn, through which channel, and what state does each goal end in from their point of view?"
  - lens: why_not
    text: "Why not implement a long navigation task as a service that simply takes a long time to return, with the client blocking in a separate thread?"
---

# Actions: long-running goals with feedback, result, cancellation and preemption

**In one breath.** An action is how you ask a ROS 2 node to do something that takes a while: you send a goal, you get progress while it runs, you can cancel it, and you get a result at the end. "Drive to the dock" is an action, not a service.

**Why it exists.** A topic is one-way. A service gives you a reply, but nothing in between: no progress, and no way to stop it. Driving to a waypoint can take seconds or minutes, and you want to watch it and call it off. Setting up and watching that connection costs something, so short calls stay services.

**How it works.** The `.action` file has three message parts: goal, result and feedback. Underneath, an action is three services (send goal, cancel goal, get result) and two topics (status, feedback). ROS 1's actionlib had to use topics alone because its services were synchronous; ROS 2's services are asynchronous, so they can carry the goal and the result reliably. The client generates the goal's ID itself, so it always knows it without a round trip. The server accepts or rejects the goal. An accepted goal moves through accepted, executing and cancelling, and ends succeeded, aborted or cancelled. The server also decides whether to honour a cancel and what a new goal does to a running one. That is how [[Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers]] lets a new destination replace the current trip.

**Where it breaks.** Nothing is persistent: restart the server and its goals are gone. Results are cached only for a while. Every client shares one feedback topic and one status topic, so many clients cost bandwidth and must filter by goal ID. Cancel is cooperative: the goal stops only when the server's loop checks for it. And the client still has to spin to get feedback and result callbacks, so the deadlock rules of [[Services: request-reply as RPC, and why a blocking call inside a callback deadlocks]] still apply.

**Nearest thing you already know.** It is an async job system like Celery: submit, stream progress, cancel, read the result. It stops there: no durable queue, no worker pool, the goal lives only in the server's memory, and preemption is a policy the server author writes, not a framework rule.

## Notes

The actions design article matches the current concept page; the Nav2 concepts page shows how actions are used in practice.

## Sources

- [ROS 2 docs: actions](sources/ros2-and-autonomy/ros2-docs-basic-concepts.md)
- [ROS 2 design: actions (entities, goal states, middleware implementation)](sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md), 2019-2020; matches the Jazzy concept page
- [Nav2 concepts: action servers](sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md)
