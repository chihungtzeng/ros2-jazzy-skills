# Package and test guide

## ROS 2 package design

- Follow the existing package layout. For new C++ libraries use `include/<package>/`, `src/` and `test/`. Preserve
  public visibility macros, exported targets, ABI boundaries and target-specific C++ standards.
- Separate algorithms from ROS communication so unit tests can run without an executor. For composable nodes accept
  `rclcpp::NodeOptions` and check that source registration and CMake plugin names agree.
- Keep parameter declarations, units, defaults, YAML, optional schemas and launch overrides consistent. Verify
  installed launch and configuration paths. Follow existing topic naming and trace remaps before changing endpoints.
- For Python bindings to native code, preserve public signatures and data ordering. Test serialization round trips and
  verify the extension loads on the target architecture and Python version.
- Compare `colcon list` with expected package manifests. If packages are missing, check for nested package roots and
  ignore markers before changing the workspace.

## Coding standards

Follow local formatting, lint configuration and license headers first. For new packages use the target ROS 2 style,
snake_case package/file names, PascalCase classes and explicit units in parameter names.

**C++** — Default new targets to C++17, two-space indentation, .hpp headers and .cpp implementations. Default to
snake_case functions and a trailing underscore for private data members. Preserve existing callback naming
conventions. Prefer RAII, const references, explicit constructors and override. Retain subscription, timer and
callback group handles. Avoid ownership cycles and join workers before destroying shared state. Use node loggers,
throttle repeated faults and validate parameters before applying changes. For lifecycle nodes test configure,
activate, deactivate, cleanup and error paths.

**Python** — Use four spaces, PEP 8, typed public signatures, snake_case functions and private _members. Keep imports
side-effect free. Keep handles on the node, use its logger, and release nodes and contexts in finally blocks. Use
asynchronous clients with bounded completion handling. Avoid CPU-heavy loops in executor callbacks. Match the distro
interpreter and use existing ament lint tools. For ament_python check resource index marker, setup.cfg script paths,
setup.py console_scripts and data_files against package.xml.

## Starter packages

Copy one directory from the skill's assets into a fresh workspace src directory. Leave the parent COLCON_IGNORE in
place. Copy the sibling `assets/LICENSE` into the package if retaining the Apache-2.0 license.
Check package names for collisions first.

| Directory | Build | Tests |
| --- | --- | --- |
| assets/temperature_cpp | ament_cmake, monitor executable | ament_cmake_gtest |
| assets/temperature_py | ament_python, monitor entry point | pytest |

Both examples define a new private ~/input/temperature subscription to sensor_msgs/msg/Temperature with sensor QoS.
Each node has its package name, so their resolved topics differ. Remap to a verified source if needed. There is no
actuator or publisher. Replace example maintainer details and confirm the license before distribution. When renaming,
update manifests, targets, includes, module, resource marker, script paths, entry point and tests together.

## Tests

In a clean isolated workspace, activate the intended ROS 2 underlay using the setup script for your shell.
Build both unmodified templates:

```text
colcon list
colcon build --packages-up-to temperature_cpp temperature_py
```

Activate the workspace overlay using the setup script in `install/` for your shell. Then run the following checks:

```text
ros2 pkg executables temperature_cpp
ros2 pkg executables temperature_py
colcon test --packages-select temperature_cpp temperature_py --return-code-on-test-failure
colcon test-result --verbose
```

Inspect each exit status and test XML, including after failures. Confirm tests were discovered. CTest wrappers and
individual GTest cases can both appear in totals.
- Prefer GoogleTest under BUILD_TESTING for C++. Link the production library when available. Use fixture teardown to
  release executors and ROS contexts. Use ament_add_ros_isolated_gtest only where the project's ament_cmake_ros
  supports it. Use pytest parametrization for Python.
- Cover boundary values, invalid parameters, missing data, clock jumps and regressions. For graph tests use bounded
  waits for discovery and callbacks, verify actual delivery, late join, incompatible QoS and shutdown. Test action
  cancellation and preemption where relevant. Avoid sleep-based assertions.
- Rebuild and rerun per target. Record target-native results separately from cross-compilation. Measure resource
  limits in the target environment only within authorized scope.
