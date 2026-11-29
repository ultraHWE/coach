---
slug: slam-and-amcl-localisation-on-a-map
name: "SLAM and AMCL as black boxes: build the occupancy grid, then localise on it"
subjects: [ros2-and-autonomy]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces]]"]
requires: ["[[Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters]]", "[[REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees on]]"]
causes: []
neighbour: ["[[Costmaps: layered occupancy grids with inflation as the planner's world model]]", "[[Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection]]"]
same_principle: []
analogy:
  - target: "[[Build a search index once, then answer queries against it; rebuild when the corpus changes]]"
    breaks_where: "the index (the map) is built by the same system that must know where it is while building it, which is why SLAM is a chicken-and-egg problem solved probabilistically; the query answer is a distribution over poses (a cloud of particles) that can be multi-modal in a corridor of identical doors; and the output is not a pose but a correction to someone else's pose, map-to-odom, so the local frame stays smooth"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the two problems and the order they are solved in: 'it is the job of the global positioning system (GPS, SLAM, Motion Capture) to, at minimum, provide the map to odom transformation', so first a map is built while driving, simultaneous localisation and mapping, where 'a computer constructs or updates a map of an unknown environment while simultaneously keeping track of an entity's location within it', then the saved map is served by the map server and a localiser estimates the pose on it; SLAM Toolbox is Nav2's default for the first, AMCL for the second, and both consume LaserScan on /scan plus the odom-to-base_link transform."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-first-time-setup-guides.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'drive around once to draw the floor plan; afterwards, match what the laser sees against the floor plan to find yourself on it'"
  - id: c2
    slot: mechanism
    text: "Explains SLAM Toolbox as a black box: a callback 'will generate a pose (using odometry) and a laser scan tied at that node', the posed scans form a pose graph in which 'odometry is refined using laser scan matching', the graph is searched for loop closures (recognising a place seen before) and 'if a loop closure is found, the pose graph is optimized, and pose estimates are updated', the scans at each pose are rasterised into a nav_msgs/OccupancyGrid published on /map, and the result of the optimisation is published as the map-to-odom transform; the graph can be serialised and continued later (lifelong mapping) or used in a localisation mode with a rolling scan window."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/slam-toolbox-and-rmw-zenoh-readmes.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains AMCL as a black box: a particle filter in which each particle 'represents a possible state, i.e., a hypothesis of where the robot is'; on each motion the particles are moved by the odometry plus noise (the alpha parameters model how much rotation and translation corrupt each other), on each scan every particle is weighted by how well the scan would fit the map from its pose (the likelihood-field model), particles are resampled in proportion to weight, the count adapts between min and max particles (KLD sampling), and the filter 'is unable to recover' if all particles die, which the recovery alphas counter by injecting random poses; the estimate is published as map-to-odom, post-dated by transform_tolerance."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/wikipedia-localisation-estimation-and-control.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says what each needs and where it fails: both assume a mostly static environment (the Markov assumption 'only works if the environment is static'), both need an initial pose (AMCL waits for one on initialpose or a parameter, SLAM Toolbox can start at the dock or a given pose), AMCL needs good odometry between scan updates and degrades in long featureless corridors or when the map is stale, SLAM is more expensive and the map 'should not be updated long-term' during localisation; an occupancy grid 'represents a slice of the 3d world' as independent cells, so overhangs and glass are invisible to a 2D lidar, and localising on a map of a changed building fails quietly."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/wikipedia-localisation-estimation-and-control.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the mechanism: it is the localise-globally and map stage of [[The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces]], it consumes the smooth estimate from [[Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters]] and publishes the map-to-odom correction defined by [[REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees on]]; its map is the static layer of [[Costmaps: layered occupancy grids with inflation as the planner's world model]], and its maps and poses are inspected and corrected in [[Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: m1
    text: "'AMCL publishes the robot's position in the map directly, replacing the odometry'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/reps-103-105-144-2000.md
    source_confidence: solid
  - id: m2
    text: "'once the map is built, the robot is localised: SLAM and localisation are the same running mode'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/slam-toolbox-and-rmw-zenoh-readmes.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A robot localises well in an office but, in a long warehouse aisle with identical racks, its map position occasionally snaps ten metres along the aisle and back. Describe what the particle cloud looks like in that aisle, why the snap is the filter doing its job, and what additional information would collapse the ambiguity."
  - lens: what_if
    text: "If the odometry quality halved (twice the drift between scans), which of the two black boxes suffers more and why, and what parameter family in each would a tuner reach for?"
  - lens: why_not
    text: "Why not keep running full SLAM during normal operation, so the map is always up to date, instead of freezing a map and running a separate localiser on it?"
---

# SLAM and AMCL as black boxes: build the occupancy grid, then localise on it

**In one breath.** Indoors without GPS, you drive the robot around once with SLAM to build a map, then run AMCL to work out where you are on that map. Both publish the same thing: the map-to-odom correction.

**Why it exists.** The planner needs the robot's pose in the map frame, and odometry drifts. Something has to anchor the robot to the world. Indoors there is no GPS, so the anchor is the building itself, seen by the lidar. But you cannot localise without a map, and you cannot build a map without knowing where you are. That is the chicken-and-egg problem SLAM solves.

**How it works.** Phase one is mapping. SLAM Toolbox ties each incoming laser scan to the odometry pose and refines it by scan matching. It builds a pose graph. When it recognises a place it has seen before, a loop closure, it optimises the whole graph. It rasterises the scans into an occupancy grid on `/map` and publishes the optimised correction as map-to-odom. You can save the graph and continue later. Phase two is localisation. The map server serves the saved map, and AMCL localises on it with a particle filter. Each particle is a guess at the pose. Odometry moves every particle, with noise added. Each is weighted by how well the current scan fits the map from that pose. Then the cloud is resampled in proportion to weight. The particle count adapts to the uncertainty, and random particles are injected so the cloud does not die out. As [[REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees on]] requires, the output is a correction, not a pose.

**Where it breaks.** Both need an initial pose, decent odometry and a mostly static world. A 2D grid sees one slice of a 3D world, so whatever sits outside that slice is missing from the map. In a corridor of identical doors, the particle cloud can split into several plausible poses. And a stale map fails quietly. The grid then feeds [[Costmaps: layered occupancy grids with inflation as the planner's world model]].

**Nearest thing you already know.** It is building a search index once and querying it, rebuilding when the corpus changes. It stops there: the index is built by a system that is lost while building it, the answer is a distribution rather than a hit, and the output corrects someone else's pose instead of replacing it.

## Notes

The algorithms are described at black-box depth from the Wikipedia summaries of Probabilistic Robotics; the ROS-side behaviour (topics, transforms, parameters, modes) is from the SLAM Toolbox README and Nav2's AMCL page. The Nav2 AMCL README states the port has "no algorithmic changes" from ROS 1.

## Sources

- [Nav2 setup guides: mapping and localisation](sources/ros2-and-autonomy/nav2-first-time-setup-guides.md)
- [SLAM Toolbox README](sources/ros2-and-autonomy/slam-toolbox-and-rmw-zenoh-readmes.md)
- [Nav2 configuration: AMCL parameters, map server](sources/ros2-and-autonomy/nav2-configuration-guide.md)
- [Wikipedia: Monte Carlo localization, occupancy grid mapping, SLAM](sources/ros2-and-autonomy/wikipedia-localisation-estimation-and-control.md)
- [REP 105: frame authorities](sources/ros2-and-autonomy/reps-103-105-144-2000.md)
- [Nav2 concepts: state estimation](sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md)
