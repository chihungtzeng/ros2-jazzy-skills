# ros2-jazzy-skills

A Codex skill for developing, reviewing, debugging, and testing
ROS 2 applications in C++ and Python.
It supports ROS 2 Jazzy and Humble.

The skill instructs Codex to inspect the existing project and target
environment before making changes, verify ROS 2 APIs and dependencies,
preserve existing functionality, and report what has been tested.

It includes two independently buildable subscriber templates in C++
and Python, along with coding conventions and testing guidance.

The skill was generated with the following concepts in mind:
- Architecture and coding style: Follow the project's naming, directory layout, and build conventions.
  Separate algorithms from ROS communication so you can test them independently.
- Compatibility and dependencies: Verify APIs, topics, message types, `package.xml`, CMake, and Python packaging.
  Never invent interfaces or mix ROS 1 and ROS 2 APIs. Prefer public open-source packages and ask before adding
  dependencies.
- QoS diagnostics: Compare publisher and subscriber reliability, durability, and queue depth. Check latency,
  message loss, and behavior when subscribers join late.
- Testing: Use GoogleTest, pytest, and colcon. Preserve existing features and tests. Report what ran, the
  results, and what remains unverified.
- Scalability: Review executors, callback groups, work queues, and namespaces for multithreaded applications
  and multi-robot deployments.
- Safety: Start with simulations and test doubles. Check stale commands, timeouts, and failure handling.
  Never operate physical motors or robots without explicit user authorization.


## Installation

From the root of this checkout, set `project` to your ROS 2 project and copy the inner skill directory.

```bash
project=/path/to/your/ros2_project
mkdir -p "$project/.agents/skills"
cp -R ./ros2-jazzy-skills "$project/.agents/skills/"
test -f "$project/.agents/skills/ros2-jazzy-skills/SKILL.md"
```

See the [package and test guide](ros2-jazzy-skills/references/conventions.md) for building the templates.
Both example packages declare Apache-2.0. The [license text](ros2-jazzy-skills/assets/LICENSE)
is included with the examples. Keep a copy when redistributing them.


This skill provides development guidance. Physical equipment still requires an independent emergency stop,
hardware safeguards, and safe operating procedures.

## Test the templates

From the checkout root, use a clean shell with Humble or Jazzy, colcon, pytest and an initialized
rosdep database. For example, on Humble:

```bash
source /opt/ros/humble/setup.bash
bash tests/run.sh
```

The script checks dependencies, builds both examples in a new temporary workspace and runs their
unit tests. The integration tests start the installed monitors on localhost, remap each input to a
unique topic, send valid and invalid readings with sensor QoS and verify shutdown on SIGINT.

## Usage examples

### Create a C++ node

```text
$ros2-jazzy-skills
Use temperature_cpp as a starting point for a temperature monitoring package on Humble.
Verify the project's topic names and message types first. Add GoogleTest cases for invalid readings,
then report which tests you ran and their results.
```

### Diagnose why a Python subscriber receives no messages

```text
$ros2-jazzy-skills
Review the Python subscriber and C++ publisher in this Jazzy project.
Check launch remappings, namespaces, message types, and QoS settings for possible causes.
Include file locations and verification steps. Use static analysis only. Do not connect to a physical robot.
```

### Review an existing ROS 2 package

```text
$ros2-jazzy-skills
Review the current changes for regressions on Humble. Compare imports and build targets with
package.xml, and check whether launch files still resolve the installed executables and parameters.
Rank findings by impact and include file locations and reproduction steps. Leave the files unchanged.
```

### Migrate a package from Humble to Jazzy

```text
$ros2-jazzy-skills
Port this package to Jazzy while preserving its public topics, message types, and parameters.
Verify changed APIs and dependencies against both distributions. Build and test in separate
workspaces for each available distribution. List any compatibility checks you could not run.
```

### Investigate delayed callbacks

```text
$ros2-jazzy-skills
Our sensor callbacks fall behind when a service request arrives. Trace the executor, callback
groups, and blocking calls. Propose a way to reproduce the delay in simulation and measure
callback latency before and after the smallest change that addresses the cause.
```

### Review robot control safety

```text
$ros2-jazzy-skills
Trace how the controller handles stale commands, lost feedback, and clock resets. Compare each
path with the project's documented safe state and flag any missing requirements. Suggest a
simulation test for each failure. Use static analysis only and do not launch nodes or access hardware.
```

### Add unit and integration tests

```text
$ros2-jazzy-skills
Add pytest cases for boundary values and invalid readings in the Python temperature monitor.
On an isolated local ROS graph, test topic remapping, message delivery with sensor QoS, and
clean shutdown. Use bounded waits and report unit and integration results separately.
```

## Limitations

- This skill provides instructions and development guidance for Codex.
- Verification depends on the available ROS 2 environment, tools,
  dependencies, and target hardware.
- Compatibility must be verified separately for each target distribution.
- Physical robot operation requires explicit user authorization and
  appropriate safety measures.
