---
slug: odometry-and-sensor-fusion-ekf
name: "Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters"
subjects: [ros2-and-autonomy]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces]]"]
requires: ["[[Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract]]", "[[REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees on]]"]
causes: []
neighbour: ["[[SLAM and AMCL as black boxes: build the occupancy grid, then localise on it]]", "[[Fuel gauging as a black box]]", "[[ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not]]"]
same_principle: []
analogy:
  - target: "[[Integrating a counter you trust in the short term and reconciling it against a slower source of truth, weighting each by how much you trust it]]"
    breaks_where: "the counter is a velocity integrated through a nonlinear motion model in three dimensions, the weights are full covariance matrices that the sensors themselves must report honestly, a measurement that lags is handled by rewinding and replaying the filter's history, and the output is required to stay smooth even when it is wrong, which is why the drift-free corrections are kept in a different frame"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: odometry 'provides a locally accurate estimate of a robot's pose and velocity based on its motion' by integrating encoder, IMU or visual measurements, and because 'each estimate of position is relative to the previous one, errors are cumulative', so 'IMUs drift over time while wheel encoders drift over distance traveled, thus they are often used together to counter each other's negative characteristics'; Nav2 needs both an Odometry message (for velocity) and the odom-to-base_link transform, and the goal of fusion is one smooth, continuous estimate from N noisy sources."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-first-time-setup-guides.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'counting wheel turns tells you roughly where you went, but the error grows; an IMU helps with turning, and a filter blends them'"
  - id: c2
    slot: mechanism
    text: "Explains the black box: robot_localization's ekf_node 'uses an omnidirectional motion model to project the state forward in time, and corrects that projected estimate using perceived sensor data', tracking a 15-dimensional state (position, orientation, their velocities, linear accelerations) from any number of Odometry, Imu, PoseWithCovariance and TwistWithCovariance inputs; each input has a boolean mask saying which variables to fuse, the practice being 'if the odometry provides both position and linear velocity, fuse the linear velocity' and fuse orientation rather than angular velocity, and the filter keeps predicting from its motion model when a sensor goes quiet."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/robot-localization-documentation.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains why covariance matters: the filter weights each measurement against its own prediction by the covariances, so 'covariance values matter to robot_localization'; a zero variance on a fused variable is patched with a tiny epsilon and makes the filter over-trust it, an inflated variance 'to get the filter to ignore a given variable' is 'both unnecessary and even detrimental' (the mask exists for that), two absolute orientation sources with under-reported covariance 'get out of sync with one another and cause oscillations', and the process noise Q sets how fast the filter converges to a measurement."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/robot-localization-documentation.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says the limits and the frame rule: the EKF linearises a nonlinear model, 'is not an optimal estimator', can 'quickly diverge' from a bad initial state or model and tends to underestimate its own covariance; it cannot represent a multi-modal belief (that is what particle filters are for); a filter fusing only continuous sources must have world_frame set to odom and publishes odom-to-base_link, while one that fuses discrete-jumping sources such as GPS or landmark fixes must set world_frame to map, publish map-to-odom, and 'make sure something else is generating the odom to base_link transform', so two instances are typical; lagged measurements need smooth_lagged_data and a history to rewind."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/wikipedia-localisation-estimation-and-control.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the mechanism: it is the localise-locally stage of [[The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces]], consuming [[Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract]] and producing the odom-to-base_link edge of [[REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees on]]; [[SLAM and AMCL as black boxes: build the occupancy grid, then localise on it]] corrects its drift from above, the wheel odometry it fuses is computed by the diff-drive controller of [[ros2_control: hardware interfaces, controllers and the fixed-rate loop that runs in real time while the rest does not]], and the same integrate-then-reconcile estimator appears as [[Fuel gauging as a black box]], where coulomb counting drifts and voltage corrects it."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: m1
    text: "'to make the filter ignore a sensor's bad z estimate, set that variance very large'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/robot-localization-documentation.md
    source_confidence: solid
  - id: m2
    text: "'one EKF fusing wheels, IMU and GPS should publish the robot's pose straight into the map frame'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/robot-localization-documentation.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "After adding a second orientation source to the fusion filter, the robot's heading estimate begins to oscillate slowly even when it stands still. Explain what the two sources are telling the filter about themselves, why the filter cannot settle, and the two configuration changes that each stop it in a different way."
  - lens: what_if
    text: "If the wheel encoders failed silently and published a constant zero velocity with their usual covariance, what would the fused estimate do over the next minute, and what would the filter have done instead if the topic had simply stopped?"
  - lens: why_not
    text: "Why not average the pose from the wheels and the pose from the IMU, which is simpler than a Kalman filter and needs no covariance at all?"
---

# Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters

**In one breath.** Odometry is the robot guessing where it is by adding up how it moved, and it always drifts. You fuse wheels, IMU and anything else in an EKF, and the covariance each sensor reports decides who gets believed.

**Why it exists.** Wheel encoders count turns, an IMU integrates rates and accelerations, a camera tracks features. Each step is relative to the last one, so error piles up without bound. The sources drift differently: encoders with distance, IMUs with time. Combine them and each covers the other's weak spot.

**How it works.** robot_localization's `ekf_node` is the usual black box. It projects a 15-dimensional state forward with a motion model, then corrects it with each measurement as it arrives. It takes any number of odometry, IMU, pose and twist inputs. Each input gets a mask saying which variables to fuse: velocity rather than position from the wheels, orientation rather than rate from the IMU. The weighting is the covariance each sensor reports. That is why covariance is part of the sensor contract in [[Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract]]. The frame rule comes from [[REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees on]]. A filter fusing only continuous sources publishes odom to base_link. A filter fusing jumpy sources such as GPS publishes map to odom, and needs the first filter underneath it.

**Where it breaks.** Covariance is where people get it wrong. Report zero variance and the filter over-trusts that source. Inflate a variance to "ignore" a variable and you hurt the estimate; the mask is for that. Feed two absolute orientation sources with dishonest covariances and the heading oscillates. And the EKF linearises a nonlinear model, so it has known weaknesses when that approximation is poor.

**Nearest thing you already know.** It is like trusting a running counter short term and reconciling it against a slower source of truth, weighting each by how much you trust it. It stops there: the counter is a velocity pushed through a nonlinear 3D motion model, the weights are full matrices the sensors must report honestly, and the output must stay smooth even when wrong, so drift-free corrections live in a separate frame.

## Notes

robot_localization's documentation is the ROS 1 build of the same text used by the ROS 2 port (parameters unchanged); the EKF's known weaknesses are taken from the Wikipedia summary of the estimation literature.

## Sources

- [robot_localization: state estimation nodes, preparing sensor data](sources/ros2-and-autonomy/robot-localization-documentation.md)
- [Nav2 setup guides: odometry, smoothing odometry with robot_localization](sources/ros2-and-autonomy/nav2-first-time-setup-guides.md)
- [Nav2 concepts: state estimation](sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md)
- [Wikipedia: odometry, dead reckoning, extended Kalman filter](sources/ros2-and-autonomy/wikipedia-localisation-estimation-and-control.md)
