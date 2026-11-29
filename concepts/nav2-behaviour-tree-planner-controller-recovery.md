---
slug: nav2-behaviour-tree-planner-controller-recovery
name: "Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers"
subjects: [ros2-and-autonomy]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces]]"]
requires: ["[[Costmaps: layered occupancy grids with inflation as the planner's world model]]", "[[Actions: long-running goals with feedback, result, cancellation and preemption]]", "[[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]]"]
causes: []
neighbour: ["[[ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not]]", "[[Real-time means bounded, not fast: deadlines, jitter, the end-to-end latency budget and keeping best-effort work off the real-time path]]"]
same_principle: []
analogy:
  - target: "[[A workflow orchestrator (Temporal, Airflow) whose activities are calls into separate microservices, with retries and compensations declared in the workflow definition]]"
    breaks_where: "the tree is ticked every 10 ms and every node answers SUCCESS, FAILURE or RUNNING, so long tasks are polled rather than awaited and a branch can be halted and re-ticked reactively (a new goal cancels the current path at once); the activities are action servers that host expensive shared state (the costmaps) and pluggable algorithms; and a Fallback is not a retry policy but a declared alternative behaviour, back up or spin, that changes the world so the main branch can succeed"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the architecture and the problem it solves: Nav2 must take a goal pose and 'compute an environmental model from sensor and semantic data, dynamically route a path through the environment, compute feasible motor commands, avoid obstacles, and structure higher-level robot behaviors', so it is 'many independent modular servers' (planner, controller, behavior, smoother, route, waypoint follower, map server, AMCL, lifecycle manager) communicating 'with the behavior tree (BT) over a ROS interface such as an action server or service', and the BT navigator exposes NavigateToPose and NavigateThroughPoses as actions to the application."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a script that keeps asking a planner for a route and a controller to follow it, and tries recovery moves when either fails'"
  - id: c2
    slot: mechanism
    text: "Explains planner against controller: the planner server hosts the global costmap and plugins (NavFn's Dijkstra or A* on a grid, Smac Hybrid-A* or State Lattice for kinematically feasible paths with reversing) and 'computes a valid, and potentially optimal, path from the current pose to a goal pose' on request; the controller server hosts the local costmap and 'the way we follow the globally computed path', running at controller_frequency (20 Hz) with plugins (DWB scoring sampled trajectories with critics, MPPI optimising perturbed samples, Regulated Pure Pursuit for exact following) that emit cmd_vel, plus progress and goal checkers; the split exists because global search over the whole map at 1 Hz and local reaction at 20 Hz need different costmaps, frames and rates."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-configuration-guide.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the behaviour tree and why it beat a state machine: 'a signal called tick is sent to the root of the tree and propagates' and each node returns SUCCESS, FAILURE or RUNNING; a Sequence runs children in order and fails on the first failure, a Fallback tries the next child when one fails, decorators rate-limit or invert, and leaves are clients of the action servers; the default navigate_to_pose tree is a RecoveryNode wrapping a PipelineSequence that replans at 1 Hz (ComputePathToPose) while FollowPath runs, with a reactive check for an updated goal; against 'a finite state machine (FSM) which may have dozens of states and hundreds of transitions', the tree composes reusable primitives, is human-readable XML loaded at runtime, and can be nested as a subtree of a larger application tree."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/behaviortree-cpp-introduction.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains recoveries and the limits: 'recovery behaviors are a mainstay of fault-tolerant systems', so when planning or control fails the tree ticks a Fallback of behaviours from the behavior server (clear costmap for 'the environmental representation being full of fake obstacles', spin, back up, wait) and retries up to number_of_retries before aborting with an error code; the limits are that recoveries are blind moves checked only against the local costmap, that a tree cannot express timing guarantees (the controller server offers soft real-time priority for that), that the costmaps and TF buffers are shared inside servers precisely because duplicating them is too expensive, and that behaviour must be authored per application, the stock tree 'contains no integration with automatic door, elevator, or other APIs'."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the pattern: it is the plan-and-control stage of [[The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces]], it reads [[Costmaps: layered occupancy grids with inflation as the planner's world model]], every leaf speaks [[Actions: long-running goals with feedback, result, cancellation and preemption]], every server is one of the [[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]]; its cmd_vel goes to the diff-drive controller of [[ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not]], and its loop rates are the middle of the budget in [[Real-time means bounded, not fast: deadlines, jitter, the end-to-end latency budget and keeping best-effort work off the real-time path]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: m1
    text: "'the planner sends velocity commands to the wheels once it has a path'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: m2
    text: "'a behaviour tree is a state machine drawn as a tree; each node is a state the robot is in'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/behaviortree-cpp-introduction.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A robot in a warehouse aisle meets a pallet left across its path, hesitates, backs up, spins, and then drives around it through the next aisle. Name which servers and which tree nodes were ticked in which order to produce that sequence, and what would have happened with the pallet if replanning were not periodic."
  - lens: what_if
    text: "If the controller server's loop rate were cut from 20 Hz to 2 Hz while everything else stayed the same, which behaviours of the robot would degrade first, and why would a higher-rate planner not compensate?"
  - lens: why_not
    text: "Why not implement navigation logic as a hierarchical state machine, which engineers already know how to draw and test, instead of a behaviour tree?"
---

# Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers

**In one breath.** Nav2 takes a goal pose and drives the robot there. A behaviour tree decides what to do next, and separate servers do the planning, the path following and the recoveries.

**Why it exists.** Navigation is not one algorithm. You need a global path, a fast loop that follows it and dodges what moves, and a plan for when you get stuck. Hard-wiring that into one state machine makes it brittle and hard to extend. Nav2 splits the work into independent servers and puts the decision logic in a tree you can read and change.

**How it works.** Each server is a lifecycle-managed action server hosting pluggable algorithms and expensive shared state. The planner server owns the global costmap and computes a path on request, with grid search like NavFn or kinematically feasible search like Smac Hybrid-A*. The controller server owns the local costmap and runs at 20 Hz. It follows the path and dodges obstacles with DWB, MPPI or Regulated Pure Pursuit, and emits velocity commands. The behavior server offers recoveries: clear the costmap, spin, back up, wait. Above them, the BT navigator ticks a behaviour tree every 10 ms. A tick runs down from the root, and every node answers SUCCESS, FAILURE or RUNNING. A Sequence stops at the first failure, a Fallback tries the next alternative, decorators rate-limit, and the leaves are action clients of the servers. The stock tree replans at 1 Hz while the controller follows the current path. It reacts at once to a new goal, and wraps everything in a recovery node that tries the behaviours a few times before aborting.

**Where it breaks.** Recoveries are not retries; they change the world so the main branch can succeed, and if they cannot, the goal aborts. A slow planner leaves the controller following a stale path. The tree was picked over a state machine for reusable primitives, readable XML loaded at runtime, and nesting inside a larger task tree, but the logic is only as good as the tree you write. See [[Costmaps: layered occupancy grids with inflation as the planner's world model]] for what the servers plan on.

**Nearest thing you already know.** It is a workflow orchestrator like Temporal calling microservices. It stops working on three points: long tasks are polled every tick, not awaited; a branch can be halted and re-ticked the moment a new goal arrives; and a Fallback is a different behaviour, not a retry policy.

## Notes

Nav2's own concepts page acknowledges hierarchical state machines as the alternative and gives popularity and modularity as the reasons for behaviour trees. BehaviorTree.CPP's introduction is the primary source for the tick semantics.

## Sources

- [Nav2 concepts: overview, navigation servers, behaviour trees, Nav2 BT nodes, default tree walkthrough](sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md)
- [Nav2 configuration: planner server, controller server, behavior server, BT navigator, NavFn, Smac, DWB, tuning](sources/ros2-and-autonomy/nav2-configuration-guide.md)
- [BehaviorTree.CPP: introduction to BTs](sources/ros2-and-autonomy/behaviortree-cpp-introduction.md)
- [Wikipedia: behavior tree (sequence and fallback semantics)](sources/ros2-and-autonomy/wikipedia-localisation-estimation-and-control.md)
