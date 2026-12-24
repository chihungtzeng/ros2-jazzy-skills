# ros2-jazzy-skills

This skill guides Codex through inspecting your ROS 2 project before writing, reviewing, or testing C++ and Python
code for your target distribution. It covers ROS 2 Jazzy and Humble and includes two subscriber node templates
that you can build independently.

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
The printed workspace path contains the build and test logs. CI runs the same script for both distributions.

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
