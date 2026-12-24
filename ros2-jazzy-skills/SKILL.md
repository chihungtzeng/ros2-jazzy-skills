---
name: ros2-jazzy-skills
description: >-
  Develop, review, scaffold and debug ROS 2 Jazzy or Humble C++ and Python applications, ament packages, composable
  nodes, QoS and colcon tests on Ubuntu x86_64 or NVIDIA Jetson Orin/Thor. Use for ROS 2 nodes, interfaces, launch
  files and deployment compatibility.
---

# ROS 2 application development

## Establish the contract before editing

1. Read project instructions, nearby nodes, tests, CI, launch remaps, parameter files and formatting configuration.
   Preserve the existing architecture, public names and behavior. Read
   [package conventions](references/conventions.md) when choosing layout, naming or templates. Explain large edits
   first.
2. Identify the **target** separately from the build host. Check /etc/os-release, uname -m, ROS_DISTRO,
   AMENT_PREFIX_PATH, selected RMW and ros2 pkg prefix for each relevant package. Use one distribution per clean shell
   and separate build/install/log trees. Standard binary baselines are Humble on Ubuntu 22.04 and Jazzy on 24.04,
   amd64 or arm64. Check [REP 2000](https://github.com/ros-infrastructure/rep/blob/master/rep-2000.rst) for other
   combinations. On Orin/Thor record actual JetPack/L4T, host and container OS, arm64 libraries, CUDA/TensorRT and
   driver compatibility when relevant. Never infer these from the board name.
3. **Never invent an API, topic or message type. Never mix ROS 1 and ROS 2 APIs.** Trace each endpoint to source, IDL,
   launch/remap or an authorized graph. Use ros2 interface show with the exact pkg/msg/Type, pkg/srv/Type or
   pkg/action/Type. Check installed C++ headers, Python signatures and distro-specific documentation for every API in
   question. Verify against each claimed distribution separately. If unresolved, state what is unknown, obtain the
   missing contract before implementing dependent code and continue independent work. Label proposed new interfaces
   explicitly. Exclude roscpp, rospy, catkin and ROS 1 parameter or latch APIs.
4. Check package.xml **and** build dependencies on every package change. Match package name, build type, direct
   imports, headers, exported dependencies, runtime launch/plugins and test-only dependencies to CMake targets or
   Python packaging. Verify installed resources and executable discovery. Check rosdep check --from-paths src
   --ignore-src --rosdistro "$ROS_DISTRO" from the workspace when available. Investigate missing keys, overlay
   shadowing and ABI mismatches. Prefer maintained public open-source packages with compatible licenses, ROS releases
   and target binaries. Ask before adding dependencies. Never remove functionality, tests or assertions to make a
   build pass.

## Safety boundary

- Default to pure tests, mocks and simulation. **Never operate a physical motor or robot without explicit user
  authorization** covering the hardware and operation. Inspect launch includes, tests, bridges, remaps, bag playback
  and device access before execution. Isolate from production networks and devices. A domain ID alone cannot guarantee
  isolation. Stop if the destination or safety state is unclear.
- For control systems require reviewed limits, independent emergency stop, watchdog and safe state. Start disarmed.
  Validate units, frames, timestamps, finite values, rates and bounds. Reject stale or out-of-order commands. On
  timeout, clock reset, lost feedback, exception or deactivation, inhibit output and invoke the project's validated
  safe procedure. Never assume a zero command is safe. Test faults in simulation before authorized hardware work.

## QoS and scaling

Document resolved names, types, offered publisher and requested subscriber policies, expected rate, maximum age and
loss tolerance. Check both ends with ros2 topic info --verbose on an isolated authorized graph. See the distribution's
[Jazzy QoS guide](https://docs.ros.org/en/jazzy/Concepts/Intermediate/About-Quality-of-Service-Settings.html) or
[Humble guide](https://docs.ros.org/en/humble/Concepts/Intermediate/About-Quality-of-Service-Settings.html).

| Traffic | Starting point | Verify |
| --- | --- | --- |
| Sensors | Sensor data profile, best effort, volatile, bounded keep last | Loss and age at slowest reader |
| State/map | Reliable, transient local on both ends, depth 1 (latest) | Late join, restart, stale state |
| Commands | Volatile, bounded queue, controller-defined reliability | No replay, expiry, duplicates, watchdog |
| Services | Reliable, volatile | Bounded asynchronous waits and safe retry semantics |

A best-effort offer cannot satisfy a reliable request. A volatile offer cannot satisfy a transient-local request.
Reverse pairings can match, but volatile readers should not depend on history. Check deadline and liveliness
compatibility too. Size depth from rate, burst and allowable backlog. Measure drops and latency under load. DDS
deadlines and lifespan alone do not enforce application safety.

Use relative names, namespaces and remaps for multiple robots. Keep callbacks short, bound worker queues, specify
overload behavior and avoid synchronous waits on the same executor. Assign callback groups according to shared-state
ownership and test races before enabling multithreading. Profile composition and intra-process transport against
process isolation. Measure p95/p99 latency, memory, CPU, network and Jetson thermal throttling under realistic
fan-out.

## Verify and report

Use [the package and test guide](references/conventions.md) for language standards, examples and commands. Test
existing behavior and changed paths. Report exact environment, commands, counts, failures, skips and unverified
targets. **Never claim a test passed without executing it and checking its result.** Separate compilation, unit tests,
graph integration, simulation and hardware evidence.
