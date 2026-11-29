---
slug: tf2-transform-tree-and-time-travel
name: "tf2: the time-buffered tree of coordinate frames and lookups at any time"
subjects: [ros2-and-autonomy]
kind: data_structure
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]]", "[[ROS time against wall time: use_sim_time, the /clock topic and stamped messages]]"]
causes: []
neighbour: ["[[REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees on]]", "[[URDF and xacro with robot_state_publisher: links, joints and the static part of the transform tree]]", "[[Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract]]"]
same_principle: []
analogy:
  - target: "[[A time-indexed graph database replicated to every client: each node holds the whole history and answers path queries as of any timestamp]]"
    breaks_where: "the graph must be a tree (one parent per frame, so two estimators cannot both own a frame), queries interpolate between the two nearest samples and refuse to extrapolate, the history is ten seconds by default, and 'now' is almost always a few milliseconds ahead of the newest sample, so the obvious query, where is X right now, fails until the caller waits or asks for the latest instead"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: a robot 'typically has many 3D coordinate frames that change over time' (world, base, sensor, gripper) and data measured in one must be used in another, so tf2 'maintains the relationship between coordinate frames in a tree structure buffered in time and lets the user transform points, vectors, etc. between any two coordinate frames at any desired point in time'; without it every consumer would store and compose offsets by hand, which 'becomes a real pain as the number of coordinate frames increases' and is wrong as soon as a frame moves."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a shared family tree of where every part of the robot is, with history, so anyone can convert a point from the camera's view into the map's view at the moment the picture was taken'"
  - id: c2
    slot: mechanism
    text: "Explains the data structure: frames are string ids, each with exactly one parent, edges are transforms published as stamped messages on /tf (dynamic, many broadcasters) and /tf_static (fixed, transient local, published once); every listener builds its own buffer from these broadcasts, 'everything is broadcast and reassembled at end consumer points' so there is no bottleneck process, a lookup walks from source and target up to their common ancestor composing and inverting along the way, and because 'the probability that a specific query would be at the same timestamp of all the frames in the system is very unlikely', data is interpolated between the stored samples of each edge."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains time travel and why it is the right default: a lookup takes a time, time zero means 'the latest available', and the advanced form takes two times and a fixed frame, so one can ask where the carrot was five seconds ago relative to where the follower is now by going from the past source into the fixed world frame, travelling forward in that frame, and coming down to the target at the present; this is what lets a laser scan measured 50 ms ago be placed correctly even though the robot has moved since, and what a naive 'both frames five seconds ago' query gets wrong."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Names the failure modes and their reasons: 'Lookup would require extrapolation into the future' appears when asking for 'now' because 'when a broadcaster sends out a transform, it takes some time before that transform gets into the buffer', so either wait with a timeout, ask for the latest, or ask slightly in the past; a lookup older than the buffer (10 s by default) extrapolates into the past and fails too; a frame id that nobody publishes fails as nonexistent; two broadcasters of the same edge or an unsynchronised clock corrupt the tree quietly; and the stamp a broadcaster writes is a claim, which is why AMCL post-dates its map-to-odom transform by a tolerance so it stays valid until the next update."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the structure: it is built from stamped messages on [[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]] and indexed by [[ROS time against wall time: use_sim_time, the /clock topic and stamped messages]]; [[REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees on]] names its top of tree, [[URDF and xacro with robot_state_publisher: links, joints and the static part of the transform tree]] publishes its rigid part, and every consumer of [[Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract]] uses it to move a measurement out of the sensor's frame."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-first-time-setup-guides.md
    source_confidence: solid
  - id: m1
    text: "'tf2 keeps the transforms in one central server that nodes query'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md
    source_confidence: solid
  - id: m2
    text: "'asking tf2 for a transform at the current time is the normal, safe query'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A node that worked on a fast desktop fails intermittently on the robot's small computer with a message about extrapolation into the future, roughly once a second. Explain what race the message describes, why the slower machine exposes it, and the two legitimate fixes that differ in what the answer means."
  - lens: what_if
    text: "If a lidar driver stamped its scans with the time they were received by the computer rather than the time the sweep was taken, what would a consumer that transforms them into the map frame get wrong while the robot turns, and why would nothing report an error?"
  - lens: why_not
    text: "Why not let each node keep only the transforms it needs, updated by direct request to the node that owns each one, instead of every listener rebuilding the whole tree from broadcasts?"
---

# tf2: the time-buffered tree of coordinate frames and lookups at any time

**In one breath.** tf2 answers "where was frame A relative to frame B at time t". Every node keeps its own buffer of the robot's frame tree, and the classic bug is asking for "now".

**Why it exists.** A robot has many frames moving relative to each other: map, odometry, base, each sensor, each joint. A lidar point means nothing to the planner until it is expressed in the map frame, at the instant the lidar measured it. Doing that math by hand in every node, with every sensor's timing, does not scale.

**How it works.** tf2 holds the frames as a tree, one parent per frame. Every edge is a stamped transform. Moving parts broadcast on `/tf`, from many publishers. Rigid parts go on `/tf_static`, published once with transient-local durability. There is no server: every listener rebuilds the tree from the broadcasts into its own buffer, ten seconds deep by default. A lookup names a target frame, a source frame and a time. tf2 walks both frames up to their common ancestor, composing and inverting transforms on the way. No two edges are ever sampled at the same instant, so it interpolates between the stored samples of each edge. The advanced lookup takes two times and a fixed frame. That is how you correctly ask "where was the carrot five seconds ago, relative to where I am now".

**Where it breaks.** The characteristic failure is asking for "now". The newest sample is always a few milliseconds old, and tf2 refuses to extrapolate into the future. So the lookup fails until you wait, ask for the latest available, or ask slightly in the past. One parent per frame means two estimators cannot both own a frame, which is why [[REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees on]] chains map, odom and base_link. The static part of the tree comes from [[URDF and xacro with robot_state_publisher: links, joints and the static part of the transform tree]].

**Nearest thing you already know.** It is a time-indexed graph database replicated to every client, answering path queries as of any timestamp. It stops there: the graph must be a tree, queries interpolate and never extrapolate, and the history is only ten seconds deep.

## Notes

No conflict between the Jazzy pages and the package README; the README adds the 10 s default cache (TIMECACHE_DEFAULT_MAX_STORAGE_TIME) and the distributed-design rationale.

## Sources

- [ROS 2 docs: tf2 concept, time, time travel, debugging; tf2 README](sources/ros2-and-autonomy/ros2-docs-tf2-and-urdf.md)
- [Nav2 setup guides: transforms](sources/ros2-and-autonomy/nav2-first-time-setup-guides.md)
- [Nav2 configuration: AMCL transform_tolerance](sources/ros2-and-autonomy/nav2-configuration-guide.md)
