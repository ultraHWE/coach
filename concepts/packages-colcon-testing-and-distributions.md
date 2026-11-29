---
slug: packages-colcon-testing-and-distributions
name: "Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence"
subjects: [ros2-and-autonomy]
kind: tool
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack]]", "[[Launch: describing a system of processes with namespaces, remapping and events]]", "[[The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt]]"]
causes: []
neighbour: ["[[Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection]]", "[[Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent]]"]
same_principle: []
analogy:
  - target: "[[A monorepo of packages built in dependency order with per-package build tools, plus integration tests that spin up the services under test, plus LTS release trains]]"
    breaks_where: "nothing is usable until it is installed and the install's setup script is sourced into the shell (an overlay on an underlay), there is no in-tree 'devel' build, integration tests must isolate themselves on the network because nodes discover each other by multicast, and a distribution is pinned to one Ubuntu LTS and one set of dependency versions for its whole life"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem the build model solves: a robot is hundreds of interdependent packages from many authors in C++ and Python, so there must be one manifest (package.xml) that names a package and its dependencies, a per-package build tool (CMake through ament_cmake, setuptools through ament_python) and a meta-build tool (colcon) that 'knows how to topologically order a group of packages, and build or test them in the correct dependency order'; without the manifest nothing can find or order anything, without the meta tool every developer orders builds by hand."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-build-system-workspaces-and-releases.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'one folder per package with a manifest, one command that builds them all in the right order'"
  - id: c2
    slot: mechanism
    text: "Explains workspaces and sourcing: colcon does out-of-source builds into build/, install/ and log/, every package must be installed before use (there is no devel space, symlink-install stands in for it), and the install directory's setup script is sourced to extend PATH, PYTHONPATH and AMENT_PREFIX_PATH; a workspace sourced on top of another is an overlay whose packages override the underlay's, which is why the same package name can resolve to a different binary in two terminals and why building and sourcing in one terminal 'may create complex issues'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-build-system-workspaces-and-releases.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains how a ROS system is tested: unit tests per package through gtest or pytest under colcon test, and integration tests through launch_testing, where a Python launch description starts the nodes under test, a ReadyToTest action signals when active tests (which publish, subscribe and read stdout while nodes run) may start, and post-shutdown tests check exit codes; because nodes discover each other over the network, each launch test is run under a unique ROS_DOMAIN_ID so that tests running in parallel 'shouldn't communicate with each other'."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-launch-lifecycle-and-testing.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the deployment constraints: a distribution is 'a versioned set of ROS packages' released every May, alternating a five-year LTS in even years (Humble 2022, Jazzy 2024) and an eighteen-month release in odd years (Kilted 2025), each with Tier 1 support for a single Ubuntu LTS, so an application is pinned to a distribution and 'nodes are not guaranteed to be able to communicate across distributions'; targets that differ from the build machine are reached by cross-compilation (all dependencies pre-built for the target) or by multi-platform container images, and containers must expose the network (host networking or an explicit route for multicast) and, for real-time, the scheduler and memory-lock capabilities."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-build-system-workspaces-and-releases.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the tooling: it packages the conventions of [[ROS 2 is middleware plus conventions plus tooling: the computation graph and the rclcpp/rclpy over rcl over rmw stack]], launch_testing is built on [[Launch: describing a system of processes with namespaces, remapping and events]], test isolation depends on [[The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt]], and the same tests run against [[Gazebo, RViz, rosbag2 and the ros2 CLI: simulation, visualisation, recording and introspection]] in place of hardware; micro-ROS targets build through the same colcon flow with the RTOS toolchain plugged in, see [[Distributed graphs: ROS 2 across machines and micro-ROS on microcontrollers through an agent]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-control-documentation.md
    source_confidence: solid
  - id: m1
    text: "'colcon build in the workspace is enough; the binaries are found automatically afterwards'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-build-system-workspaces-and-releases.md
    source_confidence: solid
  - id: m2
    text: "'two launch tests on the same CI machine are isolated because they run in separate processes'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-launch-lifecycle-and-testing.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A CI job runs four integration tests in parallel on one agent and they pass alone but fail together with subscribers receiving messages from the wrong test. Explain what is crossing between them and what the standard test runner changes to stop it."
  - lens: what_if
    text: "If a developer edits a Python node and the change does not show up when the node is run from another terminal, list the three places in the build-and-source chain where the old version could still be winning and how to tell which."
  - lens: why_not
    text: "Why not release ROS 2 continuously from one rolling branch, as a web service team would, instead of freezing a named distribution every May and supporting it for years?"
---

# Packages, workspaces and colcon; launch_testing; containers and the yearly distribution cadence

**In one breath.** ROS 2 code lives in packages, colcon builds them in dependency order, and nothing works until you source the install. You test with launch_testing and you pin everything to one distribution.

**Why it exists.** A ROS 2 system is hundreds of packages written in C++ and Python, each with its own build system and dependencies. Something has to build them in the right order, put them where the tools can find them, and test them as running nodes rather than as libraries. And a robot in the field needs a stack that stays fixed for years.

**How it works.** Each package is a folder with a `package.xml` manifest naming it and its dependencies, over an ordinary build system: CMake through ament_cmake, or setuptools through ament_python. colcon reads the manifests, sorts the packages by dependency and builds each into `build/`, `install/` and `log/`. Then you source the install's setup script. That prepends your workspace to the search paths, as an overlay on whatever underlay you sourced first, usually `/opt/ros/<distro>`. Tests follow the same split. Unit tests run per package under `colcon test`. Integration tests use launch_testing. It starts the nodes under test from a Python launch description, runs active tests while they run, and runs post-shutdown tests on their exit codes. Each test gets its own domain ID so parallel tests cannot discover each other. Deployment pins a distribution. A new one ships every May: a five-year LTS in even years, an eighteen-month release in odd years, each tied to one Ubuntu LTS.

**Where it breaks.** Forget to source, or source in the wrong order, and the tools find old or missing packages. There is no in-tree build to run from. Tests that skip their own domain ID find each other on the network, because nodes discover by multicast (see [[The ROS_DOMAIN_ID, participants and discovery traffic: why shared and large networks hurt]]). And upgrading means moving the whole stack, OS included, to the next distribution.

**Nearest thing you already know.** It is a monorepo with a build graph, service-level integration tests and LTS release trains. It stops on three points: the sourcing step, tests that must isolate themselves on the network, and a distribution pinned to one OS and one set of dependency versions for its whole life.

## Notes

Containers and cross-compilation are covered from the documentation's own short pages (cross-compilation, the controller manager's Docker capability notes) rather than a dedicated primary source; the container criterion is therefore phrased at the level those pages support. Current examples: Jazzy is the LTS from May 2024, Kilted the eighteen-month release from May 2025.

## Sources

- [ROS 2 docs: build system, workspaces, packages, colcon, cross-compilation, distributions](sources/ros2-and-autonomy/ros2-docs-build-system-workspaces-and-releases.md)
- [ROS 2 docs: testing and launch_testing](sources/ros2-and-autonomy/ros2-docs-launch-lifecycle-and-testing.md)
- [REP 2000: release schedule](sources/ros2-and-autonomy/reps-103-105-144-2000.md)
- [ros2_control docs: controller manager in Docker with real-time capabilities](sources/ros2-and-autonomy/ros2-control-documentation.md)
