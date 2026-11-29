---
slug: rep-105-frames-map-odom-base-link
name: "REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees on"
subjects: [ros2-and-autonomy]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[tf2: the time-buffered tree of coordinate frames and lookups at any time]]"]
causes: []
neighbour: ["[[Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters]]", "[[SLAM and AMCL as black boxes: build the occupancy grid, then localise on it]]", "[[Costmaps: layered occupancy grids with inflation as the planner's world model]]"]
same_principle: []
analogy:
  - target: "[[Two views of the same record: a local cache that is always available and smooth but drifts from the truth, and a strongly consistent source that is right but updates in discrete jumps]]"
    breaks_where: "the two are not reconciled by replacing one with the other but by chaining them: the localiser never publishes map-to-base_link directly, it publishes the correction map-to-odom on top of the odometry's odom-to-base_link, so that local control reads the smooth frame and global planning reads the corrected one, and each stage picks the frame whose failure it can tolerate"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why the conventions exist: 'developers of drivers, models, and libraries need a shared convention for coordinate frames in order to better integrate and re-use software components', so REP 105 fixes names and semantics for mobile platforms and REP 103 fixes units (SI: metres, radians, seconds), chirality (right-handed), axes (x forward, y left, z up on a body; east-north-up for geographic frames; z forward, x right, y down for camera optical frames) and rotation representation (quaternion preferred), because 'inconsistency in units and conventions is a common source of integration issues' and a driver that reports a compass bearing instead of a counter-clockwise yaw breaks every consumer."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/reps-103-105-144-2000.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'everyone agrees on the names of the main frames, which way is forward, and that lengths are metres, so parts from different people fit together'"
  - id: c2
    slot: mechanism
    text: "Explains the three frames by their guarantees: base_link 'is rigidly attached to the mobile robot base'; odom is world-fixed and the pose in it 'is guaranteed to be continuous' but 'can drift over time, without any bounds', because it is integrated from wheel, visual or inertial odometry; map is world-fixed with z up and the pose in it 'should not significantly drift over time' but 'is not continuous', since 'a localization component constantly re-computes the robot pose in the map frame based on sensor observations, therefore eliminating drift, but causing discrete jumps when new sensor information arrives'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/reps-103-105-144-2000.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the tree and the frame authorities, which is the part interviewers probe: the chain is map, then odom, then base_link, then sensors, 'although intuition would say that both map and odom should be attached to base_link, this is not allowed because each frame can only have one parent'; the odometry source broadcasts odom-to-base_link, the localiser computes map-to-base_link 'but does not broadcast' it, instead it subtracts the odometry and broadcasts map-to-odom, so the correction and the smooth estimate compose, and a map change reparents odom without disturbing it."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/reps-103-105-144-2000.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says what each frame is good for and where it fails: odom 'is useful as an accurate, short-term local reference' for collision avoidance and control, so Nav2's local costmap and controller run in odom, while map is 'a long-term global reference' for planning, so the global costmap and planner run in map; data kept in odom must be discarded 'before the integrated position error accumulates enough to make the data invalid'; 32-bit floats lose centimetre accuracy about 83 km from the odom origin; and an earth frame (ECEF) is added only when several maps or robots must be related."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the definition: it is the agreed top of [[tf2: the time-buffered tree of coordinate frames and lookups at any time]]; odom-to-base_link is produced by [[Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters]], map-to-odom by [[SLAM and AMCL as black boxes: build the occupancy grid, then localise on it]], and the two [[Costmaps: layered occupancy grids with inflation as the planner's world model]] are deliberately placed one in each frame; Nav2's state-estimation page says the only hard requirement on a sensor set is to provide exactly these two transforms."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: m1
    text: "'the localiser publishes the robot's pose in the map frame directly as map to base_link'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/reps-103-105-144-2000.md
    source_confidence: solid
  - id: m2
    text: "'odom is just a less accurate map frame; once localisation works, everything should use map'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/reps-103-105-144-2000.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A robot's displayed position jumps half a metre every few seconds in the map view while its velocity controller runs perfectly smoothly. A colleague calls this a bug in the localiser. Explain what the two frames are each promising, why both observations are consistent with a healthy system, and which component would be at fault if the jumps appeared in the controller's frame instead."
  - lens: what_if
    text: "If a team wired their localiser to broadcast map-to-base_link directly because it seemed simpler, what would tf2 do with the odometry's existing edge, and what would break for the local costmap?"
  - lens: why_not
    text: "Why not run everything in one frame that is both smooth and drift-free, correcting the odometry in place as the localiser learns more?"
---

# REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees on

**In one breath.** Every ROS robot uses the same three frames, map, odom and base_link, and the same units and axes. Odom is smooth but drifts; map is right but jumps; and you pick the one whose failure you can live with.

**Why it exists.** Drivers, robot models and libraries come from different authors. They fit together only if everyone agrees which way x points, what a metre is, and what each frame promises. Without that, a lidar driver and a planner disagree about left and right.

**How it works.** The units-and-axes convention fixes SI units and right-handed axes: x forward, y left, z up on a body; east-north-up for geographic frames; z forward for camera optical frames. Rotations are preferably quaternions. The frames convention fixes the mobile-base frames and what each one promises. `base_link` is bolted to the robot. `odom` is world-fixed and continuous, but it drifts without bound, because it is integrated from wheel, visual or inertial odometry. `map` is world-fixed and does not drift, but it is not continuous: a localiser recomputes the pose from observations, and the estimate jumps when new information arrives. The tree runs map, then odom, then base_link, then the sensors, all in [[tf2: the time-buffered tree of coordinate frames and lookups at any time]].

**Where it breaks.** The authority rule is the part people get wrong. The odometry source broadcasts odom to base_link. The localiser works out map to base_link, but broadcasts only the correction, map to odom. Publish map to base_link directly and you get two parents for one frame. With the chain done right, local control and the local costmap read odom, which is smooth, and global planning reads map, which is correct. See [[Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters]] for who publishes which.

**Nearest thing you already know.** It is a local cache that is smooth but drifts, next to a consistent source that is right but updates in jumps. The analogy stops at reconciliation: you do not swap one for the other, you chain them, with map-to-odom as the correction on top.

## Notes

REP 105 is quoted directly; Nav2's state-estimation page confirms the two-transform requirement and the frame choice per costmap. REP 103 is the units and axes convention; REP 105 the mobile-platform frames.

## Sources

- [REP 103 and REP 105](sources/ros2-and-autonomy/reps-103-105-144-2000.md)
- [Nav2 concepts: state estimation; Nav2 configuration: costmap frames](sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md)
- [Nav2 setup guides: transforms](sources/ros2-and-autonomy/nav2-first-time-setup-guides.md)
