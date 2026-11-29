---
slug: costmaps-and-inflation
name: "Costmaps: layered occupancy grids with inflation as the planner's world model"
subjects: [ros2-and-autonomy]
kind: data_structure
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces]]"]
requires: ["[[SLAM and AMCL as black boxes: build the occupancy grid, then localise on it]]", "[[Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract]]"]
causes: []
neighbour: ["[[Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers]]", "[[URDF and xacro with robot_state_publisher: links, joints and the static part of the transform tree]]"]
same_principle: []
analogy:
  - target: "[[A materialised view that merges several feeds into one table the query planner reads]]"
    breaks_where: "the merge is spatial and physical: cells are costs from free through inflated to lethal, layers are combined by maximum so an obstacle is never overwritten by a clear reading, clearing is done by ray-tracing from the sensor through free space, inflation turns a wall into a potential field sized by the robot's own footprint, and there are two views on purpose, a large slow one in the map frame and a small fast rolling one in the odometry frame"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the purpose: the environmental representation 'acts as the central localization for various algorithms and data sources to combine their information into a single space' that 'is then used by the controllers, planners, and recoveries'; the current representation is a costmap, 'a regular 2D grid of cells containing a cost from unknown, free, occupied, or inflated cost', 0 to 254 with 254 lethal, 'searched to compute a global plan or sampled to compute local control efforts', so that planner and controller need not understand any sensor."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a grid of squares, each scored by how bad it would be to drive there, built from the map and the sensors'"
  - id: c2
    slot: mechanism
    text: "Explains the layers and how they combine: layers are plugins buffered into the grid, the static layer from the /map topic (subscribed transient local so a late costmap gets the map), the obstacle layer marking cells hit by LaserScan or PointCloud2 returns within obstacle_max_range and clearing cells along the ray to each return within raytrace_max_range, the voxel layer doing the same in 3D columns, range and denoise layers, then the inflation layer; the combination method defaults to maximum so 'obstacles are not overwritten', and an option keeps the static map dominant so the robot never plans through what the map says is wall."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-configuration-guide.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains inflation and the footprint: the inflation layer 'places an exponential decay function around obstacles to increase cost to traverse near collision' and 'a lethal cost around obstacles within the robot's fully inscribed radius', so a circular approximation of the robot can be collision-checked per cell, with inflation_radius and cost_scaling_factor shaping the field; the maintainers' tuning advice is that 'the true value of the inflation layer is creating a consistent potential field around the entire map' so planners stay in the middle of corridors, and a polygon footprint lets feasible planners and controllers check the real shape in tight spaces."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-configuration-guide.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains why there are two and what each costs: the global costmap is the whole map in the map frame, updated at about 1 Hz for long-term planning, while the local costmap is a small rolling window (3 by 3 m in the example) in the odom frame updated at 5 Hz for collision avoidance, because the odom frame is smooth and the map frame jumps; resolution trades detail against computation (5 cm cells, 'smaller values increase map accuracy but require more computation'), a 2D grid cannot represent overhangs or slopes (3D, gradient and mesh maps exist), and a sensor fault that fills the grid with ghost obstacles leaves the robot stuck until a recovery clears the costmap."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-first-time-setup-guides.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the structure: it is the map stage of [[The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces]], its static layer comes from [[SLAM and AMCL as black boxes: build the occupancy grid, then localise on it]] and its live layers from [[Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract]], its footprint from the geometry in [[URDF and xacro with robot_state_publisher: links, joints and the static part of the transform tree]], and it is hosted inside the planner and controller servers of [[Nav2: a behaviour tree, not a state machine, orchestrating planner, controller and recovery servers]] precisely because it is 'costly to duplicate'."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: m1
    text: "'the costmap is the map from SLAM; the planner plans on it directly'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/nav2-first-time-setup-guides.md
    source_confidence: solid
  - id: m2
    text: "'inflation is a safety margin around walls; a small radius is enough if the robot is small'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/nav2-configuration-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A robot stops in an empty corridor and refuses to plan; the local costmap in RViz shows a wall of obstacles across the corridor that no one can see. Give two hypotheses about which layer put them there and which behaviour the stack runs to get going again."
  - lens: what_if
    text: "If the local costmap were moved from the odometry frame to the map frame to keep everything consistent, what would a localisation correction do to the obstacles the controller is steering around at that instant?"
  - lens: why_not
    text: "Why not plan and avoid obstacles on the raw point cloud, which is more accurate than a 5 cm grid and needs no layering?"
---

# Costmaps: layered occupancy grids with inflation as the planner's world model

**In one breath.** A costmap is the grid Nav2 plans on: every cell says how bad it is to put the robot there, from free to lethal. The lidar, the map and the robot's own size all get folded into that one picture.

**Why it exists.** The planner, the controller and the recoveries all need the same view of the world, and no single sensor should dictate it. The saved map knows the walls but not the person who just walked in. The lidar sees the person but forgets the wall behind it. Someone has to merge them, and that merged grid is the costmap.

**How it works.** Cells score from free (0) through inflated to lethal (254), plus unknown. The grid is built from layer plugins. The static layer copies the map from [[SLAM and AMCL as black boxes: build the occupancy grid, then localise on it]]. The obstacle layer marks cells where lidar or point-cloud returns land, and clears cells along each ray on the way out. The voxel layer does the same in 3D columns. Then the inflation layer spreads a decaying cost around every lethal cell. Everything within the robot's inscribed radius becomes lethal, so a round robot can be collision-checked one cell at a time. Layers combine by taking the maximum, so a clear reading never wipes out an obstacle. There are two costmaps on purpose. A large, slow global one in the map frame feeds the planner. A small rolling local one in the odometry frame, around 5 Hz, feeds collision avoidance, because odometry is smooth and the map frame jumps.

**Where it breaks.** People treat inflation as a safety margin and set it thin. The maintainers say inflate generously: that cost field is what keeps the planner in the middle of a corridor. Clearing only happens along rays, out to a configured range, so a mark outside that range stays until a recovery clears the costmap. And the voxel layer suits depth cameras and tilted 2D lidars, not sparse 3D lidars.

**Nearest thing you already know.** It is a materialised view that merges several feeds into one table the query planner reads. The analogy stops at the merge: it is spatial, it uses maximum and ray-tracing instead of joins, and the field is shaped by the robot's own body.

## Notes

The Nav2 README notes the costmap is "mostly a direct ROS 2 port" of the ROS 1 package; the concepts, configuration and tuning pages agree. Costmap filters (keepout and speed zones) are mentioned in the sources but left out of the criteria as beyond black-box depth.

## Sources

- [Nav2 concepts: environmental representation, navigation servers](sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md)
- [Nav2 configuration: costmap 2D, inflation layer, obstacle layer, tuning guide](sources/ros2-and-autonomy/nav2-configuration-guide.md)
- [Nav2 setup guides: mapping and localisation (costmap configuration), footprint](sources/ros2-and-autonomy/nav2-first-time-setup-guides.md)
