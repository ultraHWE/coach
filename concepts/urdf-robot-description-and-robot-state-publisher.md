---
slug: urdf-robot-description-and-robot-state-publisher
name: "URDF and xacro with robot_state_publisher: links, joints and the static part of the transform tree"
subjects: [ros2-and-autonomy]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[tf2: the time-buffered tree of coordinate frames and lookups at any time]]", "[[Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks]]"]
causes: []
neighbour: ["[[ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not]]", "[[Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection]]", "[[Costmaps: layered occupancy grids with inflation as the planner's world model]]"]
same_principle: []
analogy:
  - target: "[[Infrastructure as code: one declarative model of the system from which the runtime topology is generated, templated with macros]]"
    breaks_where: "the model is physical geometry: links are rigid bodies with visual, collision and inertial properties, joints are the kinematic relation between two links, and the same file feeds four consumers with different needs (tf2 for frames, RViz for drawing, a physics engine for collision and mass, ros2_control for which joints are commanded), so a model good enough for one is routinely wrong for another"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the need: Nav2 and every perception consumer require 'the transformation from base_link to the various sensors and reference frames', and writing a broadcaster per sensor 'may become tedious', so the robot is described once in URDF, an XML file of links ('a rigid part or component') and joints ('the kinematic and dynamic properties between coordinate frames'), and robot_state_publisher reads it to 'publish all of the necessary transforms that can be directly inferred from the geometry and structure of the robot'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-first-time-setup-guides.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a parts list with how the parts are bolted or hinged together; one program turns it into the live frame tree'"
  - id: c2
    slot: mechanism
    text: "Explains how the description becomes transforms: the URDF string is given to robot_state_publisher as its robot_description parameter (required at start-up, republished transient local so late joiners such as RViz get it), fixed joints 'are published to the transient_local /tf_static topic once on startup' and movable joints (continuous, revolute with limits, prismatic) are published to /tf whenever a sensor_msgs/JointState for them arrives on joint_states, from encoders through a joint-state broadcaster on hardware or from a GUI slider in a demo; the publisher applies mimic joints and rate limits."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains xacro and why it is generated at launch: xacro adds properties (constants), arithmetic and parameterised macros so that two wheels are one macro instantiated with a reflect parameter and a prefix, and 'if we want to change that, we need to do so in two different places' is avoided; launch runs the xacro command as a substitution so the generated URDF 'stays up to date', at the cost of start-up time; the ros2_control hardware description and Gazebo plugins are added inside the same file as extra tags."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says what the description does not do and where models go wrong: visual geometry 'is only for visualization, not collision, so your robot will drive straight through obstacles' in simulation without collision and inertial tags; the URDF describes the robot, not the world, so a simulator needs an SDF (or a URDF with simulator tags) for the environment, physics step and sensor plugins; moving joints need a joint-state source or the tree is stale; a base_footprint link projected to the ground is a convention consumers such as Nav2 expect; and the kinematic parser dislikes inertia on the root link."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-first-time-setup-guides.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the component: it feeds the rigid part of [[tf2: the time-buffered tree of coordinate frames and lookups at any time]] and is delivered through [[Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks]]; [[ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not]] reads its ros2_control tags for joints and interfaces, [[Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection]] draw and simulate it, and the footprint that [[Costmaps: layered occupancy grids with inflation as the planner's world model]] use is derived from the same geometry."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-control-documentation.md
    source_confidence: solid
  - id: m1
    text: "'robot_state_publisher publishes the robot's position in the world'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md
    source_confidence: solid
  - id: m2
    text: "'a URDF that renders correctly in RViz is ready for physics simulation'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/nav2-first-time-setup-guides.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "RViz shows a robot whose lidar frame is drawn in the right place, yet obstacles appear on the wrong side of the robot in the costmap after the lidar was remounted facing backwards. Explain which file was not updated, which topic carries the stale information, and why a restart of the perception nodes alone did not fix it."
  - lens: what_if
    text: "If the robot's wheel joints were declared as fixed instead of continuous to simplify the model, what would still work, what would silently stop updating, and which consumer would notice first?"
  - lens: why_not
    text: "Why not let each sensor driver publish its own mounting transform from a config file, instead of maintaining one XML model of the whole robot?"
---

# URDF and xacro with robot_state_publisher: links, joints and the static part of the transform tree

**In one breath.** You describe the robot's body once in URDF, usually written as xacro, and `robot_state_publisher` turns it into the frames of the transform tree. Every sensor's position on the robot comes from that one file.

**Why it exists.** Every consumer of sensor data needs the transform from `base_link` to that sensor's frame. Writing a broadcaster per sensor does not scale, and the numbers drift apart. So you describe the robot once and generate the frames from it.

**How it works.** URDF is an XML model of links and joints. Links are rigid bodies with visual, collision and inertial properties. Joints connect two links: fixed, continuous, revolute with limits, or prismatic. You usually write it in xacro, which adds constants, arithmetic and macros, so two wheels are one definition. At launch, xacro runs as a substitution and the result is handed to `robot_state_publisher` as its `robot_description` parameter. The publisher puts fixed joints on `/tf_static` once, with transient-local durability. Movable joints go on `/tf` whenever a `JointState` arrives, from encoders or a slider, so the kinematic tree stays live in [[tf2: the time-buffered tree of coordinate frames and lookups at any time]].

**Where it breaks.** The same file feeds consumers who want different things. tf2 wants frames. RViz wants visuals. A physics engine wants collision shapes and inertia; a visual-only model drives straight through walls in simulation. [[ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not]] wants its joint and interface tags. Nav2 expects a `base_footprint` on the ground. A model good enough for one of them is routinely wrong for another.

**Nearest thing you already know.** It is infrastructure as code: one declarative model, templated with macros, from which the runtime topology is generated. It stops there: the model is physical geometry, not configuration, and it serves four consumers whose demands differ.

## Notes

The ROS 2 URDF tutorials and the Nav2 setup guide agree; the setup guide adds the Nav2-specific conventions (base_footprint, inertia placement) and the SDF-versus-URDF split for simulation.

## Sources

- [ROS 2 docs: URDF with robot_state_publisher, xacro, movable joints; robot_state_publisher README](sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md)
- [Nav2 setup guides: URDF, transforms](sources/ros2-and-autonomy/nav2-first-time-setup-guides.md)
- [ros2_control: hardware description in URDF](sources/ros2-and-autonomy/ros2-control-documentation.md)
