---
slug: sensors-drivers-and-sensor-msgs
name: "Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract"
subjects: [ros2-and-autonomy]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces]]"]
requires: ["[[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]]", "[[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]]", "[[REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees on]]"]
causes: []
neighbour: ["[[Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters]]", "[[Costmaps: layered occupancy grids with inflation as the planner's world model]]", "[[ADC basics]]", "[[I2C: the open-drain two-wire bus]]", "[[SPI: the four-wire synchronous bus]]", "[[Hailo-15H and neural-network accelerators]]", "[[Nvidia Jetson Orin NX as a system-on-module]]"]
same_principle: []
analogy:
  - target: "[[Connectors or adapters in an integration platform: each vendor's device is wrapped by a small service that emits a standard event schema]]"
    breaks_where: "the standard schema fixes physics, not just fields (units, axes, the frame the reading is in, covariance), the streams are heavy and periodic rather than event-shaped (a depth camera is megabytes at tens of hertz), every reading is stamped with when it was taken because the robot has moved since, and the delivery profile is deliberately lossy because a late reading is worth less than a missing one"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the design: 'mobile robots are equipped with a multitude of sensors' (lidar, radar, RGB and depth cameras, IMU, GPS, wheel encoders) and 'to standardize the message formats of these sensors and allow for easier interoperation between vendors, ROS provides the sensor_msgs package', so a vendor's driver is 'a ROS node that connects to the sensors, populates data into messages, and publishes them' in LaserScan, PointCloud2, Image, Imu, Range or NavSatFix form, and 'general software packages like Nav2 can then read these standardized messages and perform tasks independent of the sensor hardware'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-first-time-setup-guides.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'every sensor gets a small program that speaks its own protocol on one side and a standard message on the other'"
  - id: c2
    slot: mechanism
    text: "Explains the contract beyond the field names: each message carries a header with the stamp of the measurement and the frame_id of the sensor so consumers can transform it through tf2 into base_link or map at the right instant; units and signs follow REP 103 (an IMU turned counter-clockwise must report increasing yaw and positive yaw rate, a right-side-up IMU must read plus 9.81 on z) and orientation data must be in an ENU world frame, not the NED many IMUs report natively; and covariance fields are part of the data, because fusion filters 'covariance values matter' and a zero or inflated covariance misleads them."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/robot-localization-documentation.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the rates and sizes and how they shape the graph: the setup guide's simulated robot runs an IMU at 100 Hz, a 360-beam lidar at 5 Hz and a 640 by 480 depth camera at 5 Hz publishing both an image and a point cloud; images and clouds are megabytes per sample, so they are published best effort under the sensor-data profile, moved zero-copy or through shared memory when consumer and producer share a host, compressed (zstd, draco) or streamed through image_transport when they cross a network, and consumed by a perception stage that often runs on an accelerator rather than the main CPU."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-first-time-setup-guides.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says what the contract cannot guarantee and what goes wrong: the semantics are a convention the compiler cannot check, so a driver with the wrong sign, frame or unit produces plausible-looking data that corrupts fusion and mapping; a sensor's frame must exist in the tree or every consumer rejects it; a driver that stamps with arrival time instead of measurement time shifts every reading by the transport delay; the best-effort profile drops samples under load, which is by design but confuses a consumer written for reliable delivery; and 'there is no requirement on using a lidar', the only requirement on a sensor set is that it yields the two REP 105 transforms."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the component: it is the first stage of [[The autonomy pipeline: sense, perceive, localise, map, plan, control, act, and what each stage consumes and produces]], publishing on [[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]] under the sensor-data profile of [[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]] in frames of [[REP 105 and REP 103: map, odom and base_link, why odom drifts and map jumps, and the units and axes everyone agrees on]]; its consumers are [[Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters]] and [[Costmaps: layered occupancy grids with inflation as the planner's world model]]; below the driver, an IMU is a chip read over [[I2C: the open-drain two-wire bus]] or [[SPI: the four-wire synchronous bus]] and an analog sensor passes through [[ADC basics]]; perception on images runs on [[Nvidia Jetson Orin NX as a system-on-module]] or [[Hailo-15H and neural-network accelerators]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/nav2-first-time-setup-guides.md
    source_confidence: solid
  - id: m1
    text: "'as long as the driver fills the message fields with numbers, the rest of the stack can use them'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/robot-localization-documentation.md
    source_confidence: solid
  - id: m2
    text: "'sensor data should be published reliable so that no reading is ever lost'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-quality-of-service.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A new IMU is wired in and the fused odometry starts curving left whenever the robot drives straight, though the raw gyro looks plausible in a plot. Give two hypotheses about what the driver got wrong in the contract and the cheapest check that separates them."
  - lens: what_if
    text: "If the depth camera's point cloud were moved from the robot's own computer to an off-board machine over Wi-Fi without changing anything else, what would happen to the stream, and which three changes would a seasoned team make before blaming the network?"
  - lens: why_not
    text: "Why not define each sensor's message to match what the device reports natively, since converting units and frames in the driver costs time on a small computer?"
---

# Sensors as data sources: cameras, lidar, IMU and encoders, drivers as nodes, and the sensor_msgs contract

**In one breath.** Every sensor on a robot is wrapped by a driver node that speaks the device's protocol on one side and a standard `sensor_msgs` type on the other. The contract is not just the fields; it is the units, the axes, the frame, the timestamp and the covariance.

**Why it exists.** A mobile robot carries lidar, cameras, an IMU, wheel encoders and often GPS, all from different vendors. If each spoke its own format, every consumer would need a parser per device. A standard type per kind of sensor means the costmap does not care whose lidar it is.

**How it works.** The driver publishes `LaserScan`, `PointCloud2`, `Image`, `Imu`, `Range` or `NavSatFix`, with `Odometry` from the wheels. Every message carries the time of the measurement and the frame it was made in. That lets a consumer move it through tf2 to the robot's base or the map at the right instant. Units, axes and signs follow the shared convention: yaw increases counter-clockwise, an IMU at rest reads plus 9.81 on z, orientation is east-north-up, not north-east-down. Covariance fields are data, because fusion filters weight readings by them. The streams are heavy. The setup guide's robot runs an IMU at 100 Hz, a lidar at 5 Hz and a depth camera at 5 Hz, and images and clouds are megabytes per sample. So they go best effort, zero-copy or shared memory on one host, compressed across a network, and often into an accelerator.

**Where it breaks.** The compiler cannot check physics. A wrong sign or frame gives plausible-looking data that corrupts everything downstream, from [[Odometry, dead-reckoning drift and sensor fusion with the robot_localization EKF: why covariance matters]] to [[Costmaps: layered occupancy grids with inflation as the planner's world model]]. A dishonest covariance does the same, more quietly. And a best-effort sensor stream meets a reliable consumer and nothing flows; see [[Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match]].

**Nearest thing you already know.** It is an integration platform's adapter: wrap each vendor's device in a small service that emits a standard event schema. It stops there: the schema fixes physics, not just fields, the streams are heavy and periodic, every reading is stamped because the robot has moved since, and delivery is lossy on purpose.

## Notes

The frame, sign and covariance rules are quoted from robot_localization's data-preparation page because it states them as hard requirements; units, axes and signs follow REP 103. The rates and sizes are the Nav2 setup guide's example robot.

## Sources

- [Nav2 setup guides: sensors, odometry, mapping and localisation](sources/ros2-and-autonomy/nav2-first-time-setup-guides.md)
- [robot_localization: preparing sensor data](sources/ros2-and-autonomy/robot-localization-documentation.md)
- [Nav2 concepts: state estimation (no lidar requirement)](sources/ros2-and-autonomy/nav2-navigation-concepts-and-behaviour-trees.md)
- [ROS 2 docs: QoS sensor-data profile](sources/ros2-and-autonomy/ros2-docs-quality-of-service.md)
