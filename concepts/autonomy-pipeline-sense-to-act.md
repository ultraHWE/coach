---
slug: autonomy-pipeline-sense-to-act
name: "The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces"
subjects: [ros2-and-autonomy]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack]]", "[[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]]"]
causes: []
neighbour: ["[[Real-time means bounded, not fast: deadlines, jitter, the end-to-end latency budget and keeping best-effort work off the real-time path]]", "[[Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers]]", "[[Abstraction layers: hardware, boot, OS, application]]"]
same_principle: ["[[Layering and abstraction]]"]
analogy:
  - target: "[[A streaming data pipeline: ingest, enrich, aggregate, decide, act, each stage a service reading the previous stage's topic]]"
    breaks_where: "the stages run at different rates and in different coordinate frames (an IMU at hundreds of hertz, a lidar at ten, a planner at one), later stages correct earlier ones (localisation rewrites where the sensing happened), the loop closes through the physical world rather than through a return topic, and the last stage has a hard deadline while the first ones are best effort"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the pattern and why it is a pattern: autonomy is a loop through the world, and robotics splits it into stages with agreed interfaces so that each can be replaced; sense (drivers publish sensor_msgs), perceive (detections, point clouds, obstacles), localise (where am I: map-to-odom), map (what is around: occupancy grid and costmaps), plan (a path in the map), control (velocity commands that follow it), act (motor commands through the hardware interface); micro-ROS describes the same 'sense-plan-act' loop and notes that 'the quality of localization algorithms highly depend on how old such sensor data is when it is processed'."
    axes: {accuracy: 1, structure: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/micro-ros-documentation.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'read the sensors, work out where you are and what is around, decide a route, turn it into wheel speeds, and keep doing that'"
  - id: c2
    slot: mechanism
    text: "Names what each stage consumes and produces in Nav2's terms: drivers produce LaserScan, PointCloud2, Image, Imu and Odometry messages; odometry fusion consumes those and produces odom-to-base_link plus a filtered Odometry; localisation or SLAM consumes scans and odometry and produces map-to-odom and a map; costmaps consume the map and the sensor streams and produce a global and a local grid; the planner consumes the global costmap and a goal and produces a Path; the controller consumes the path and the local costmap and produces a Twist on cmd_vel; the hardware interface consumes the Twist and produces joint commands and the encoder readings that start the loop again."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the rates and the frames as the hidden structure: stages run at their own rates (an IMU at 100 Hz, a lidar at 5 to 10 Hz, the controller at 20 Hz, the planner replanning at 1 Hz in Nav2's default tree, the control loop at hundreds of hertz) and in different frames (local control in odom, global planning in map), so the interfaces between stages are not just message types but a frame and a timestamp, and tf2 and the time abstraction are what let a stage consume an earlier stage's output measured at a different time."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-configuration-guide.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says where the clean pipeline breaks: later stages feed back into earlier ones (localisation corrects the frames the sensing was done in, recovery behaviours clear the costmap the perception filled), a stage can be too slow for the one after it (a planner that takes a second cannot serve a 20 Hz controller, so the controller follows a stale path), and the end-to-end latency from sensing an obstacle to the wheels slowing is a budget shared across all stages, which is why the last stages are isolated as real-time work and the first ones are best effort."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the pattern: it is the subject's classification parent for sensors, odometry fusion, localisation and mapping, costmaps, Nav2 and ros2_control, it is built on [[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]] over [[ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack]], its orchestration is [[Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers]], its timing is [[Real-time means bounded, not fast: deadlines, jitter, the end-to-end latency budget and keeping best-effort work off the real-time path]], and the stage split is [[Layering and abstraction]] applied along the data flow, the same move as [[Abstraction layers: hardware, boot, OS, application]] applied along the stack."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: m1
    text: "'the planner reads the sensors directly and sends motor commands; the stages in between are optional'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: m2
    text: "'each stage runs at the rate of the stage before it, like a request chain'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/nav2-configuration-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A robot sees a person step into its path and takes 600 ms to begin slowing. Walk the event through the stages from the lidar sweep to the wheel command and say, for each stage, what it was waiting on and which stage you would instrument first."
  - lens: what_if
    text: "If the localisation stage were removed and the planner fed odometry alone, which stages would keep working, for how long, and what would the first visible symptom be?"
  - lens: why_not
    text: "Why not build the autonomy as one process with function calls between stages, which would be faster and simpler than seven nodes exchanging messages?"
---

# The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces

**In one breath.** A robot's autonomy is a loop: read the sensors, work out where you are and what is around, plan a route, turn it into wheel speeds, and do it again. Robotics cuts that loop into stages with agreed interfaces so you can swap any one of them.

**Why it exists.** One block of code that goes from lidar points to motor currents cannot be tested, replaced or reasoned about. Splitting it means a new lidar only changes the driver, and a better planner only changes the planner. It is [[Layering and abstraction]] applied along the data flow instead of down the stack.

**How it works.** Drivers sense and publish `sensor_msgs`. Perception turns that into detections and obstacles. Localisation answers "where am I" with the map-to-odom correction. Mapping answers "what is around" with an occupancy grid and costmaps. The planner draws a path in the map frame. The controller follows it with velocity commands in the odometry frame. The hardware interface turns those into joint commands, and its encoder readings start the loop again. The hidden structure is rates and frames. An IMU runs at 100 Hz, a lidar at 5 to 10 Hz, the controller at 20 Hz, replanning at 1 Hz, the motor loop at hundreds of hertz. So an interface between stages is a type, a frame and a timestamp, and tf2 plus the time abstraction let one stage use another's output measured at a different moment.

**Where it breaks.** It is not a clean one-way chain. Localisation rewrites the frames the sensing was done in. Recoveries clear what perception filled into the costmap. A slow planner leaves the controller following a stale path. And the time from seeing an obstacle to the wheels slowing is one budget shared by every stage, which is why only the last stages run as real-time work (see [[Real-time means bounded, not fast: deadlines, jitter, the end-to-end latency budget and keeping best-effort work off the real-time path]]).

**Nearest thing you already know.** It looks like a streaming data pipeline: ingest, enrich, decide, act, each stage reading the previous one's topic. It stops working on the details: stages run at different rates and in different frames, later stages correct earlier ones, the loop closes through the physical world, and the last stage has a hard deadline.

## Notes

Proposed as the classification parent for the six pipeline concepts (sensors, odometry fusion, SLAM and AMCL, costmaps, Nav2, ros2_control). The sense-plan-act wording is from the micro-ROS execution-management page; the stage inventory is Nav2's.

## Sources

- [Nav2 concepts: navigation servers, state estimation, environmental representation](sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md)
- [Nav2 configuration: controller frequency, planner frequency, costmap update rates](sources/ros2-and-autonomy/nav2-configuration-guide.md)
- [micro-ROS: sense-plan-act pipeline in execution management](sources/ros2-and-autonomy/micro-ros-documentation.md)
