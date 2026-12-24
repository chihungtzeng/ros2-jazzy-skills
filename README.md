# ros2-jazzy-skills

This skill guides Codex through inspecting your ROS 2 project before writing, reviewing, or testing C++ and Python
code for your target distribution. It covers **ROS 2 Jazzy and Humble** and includes two subscriber node templates
that you can build independently.

If both nodes are running but the subscriber receives no messages, ask Codex to trace topic names, message types,
and quality of service (QoS) settings through the source code and launch files. It can then identify what to
verify in an isolated environment.

## Installation

You need Git and a version of Codex that supports skills. Copy the HTTPS or SSH clone URL from this repository.
Choose one installation method to avoid duplicate entries. Run the commands in Bash and paste the URL when prompted.

### Install for all your projects

```bash
read -r -p "Repository clone URL: " repo_url
mkdir -p "$HOME/.agents/skills"
git clone "$repo_url" "$HOME/.agents/skills/ros2-jazzy-skills"
```

### Install for a single project

Run these commands from the root of your project's Git repository. A Git submodule lets your team pin the skill
to a specific revision.

```bash
read -r -p "Repository clone URL: " repo_url
git submodule add "$repo_url" .agents/skills/ros2-jazzy-skills
```

Commit both `.gitmodules` and the submodule reference. After cloning the project, other team members can run
this command from the project root.

```bash
git submodule update --init -- .agents/skills/ros2-jazzy-skills
```

### Verify the installation

Open Codex in your project and enter the following prompt. This read-only check requires no running ROS 2 nodes
or robot connection.

```text
$ros2-jazzy-skills
List the package name, build system, and test framework for each of the two templates included in this skill.
Only read the files. Do not edit files or run code.
```

The response should list both packages in the [package templates](#package-templates) table.
If the skill does not appear, check that `SKILL.md` is directly inside the installation directory, then restart
Codex. See the [official Codex skills documentation](https://developers.openai.com/codex/skills/) for details.

## Development environment and test coverage

Installing the skill gives you the instructions and templates. To build or test the packages, install the
appropriate ROS 2 distribution, colcon, and package dependencies separately.

| ROS 2 | Ubuntu | Template verification |
| --- | --- | --- |
| Humble | 22.04 | Built and unit tested on x86_64 |
| Jazzy | 24.04 | Untested |

The skill also covers deployment checks for NVIDIA Jetson Orin and Thor, including JetPack, L4T, container images,
and native library versions. The templates have yet to be tested on either board.

## Key features

- **Architecture and coding style**. Follow the project's naming, directory layout, and build conventions.
  Separate algorithms from ROS communication so you can test them independently.
- **Compatibility and dependencies**. Verify APIs, topics, message types, `package.xml`, CMake, and Python packaging.
  Never invent interfaces or mix ROS 1 and ROS 2 APIs. Prefer public open-source packages and ask before adding
  dependencies.
- **QoS diagnostics**. Compare publisher and subscriber reliability, durability, and queue depth. Check latency,
  message loss, and behavior when subscribers join late.
- **Testing**. Use GoogleTest, pytest, and colcon. Preserve existing features and tests. Report what ran, the
  results, and what remains unverified.
- **Scalability**. Review executors, callback groups, work queues, and namespaces for multithreaded applications
  and multi-robot deployments.
- **Safety**. Start with simulations and test doubles. Check stale commands, timeouts, and failure handling.
  Never operate physical motors or robots without explicit user authorization.

This skill provides development guidance. Physical equipment still requires an independent emergency stop,
hardware safeguards, and safe operating procedures.

## Package templates

| Package | Language | Build system | Test framework |
| --- | --- | --- | --- |
| [temperature_cpp](assets/temperature_cpp/) | C++17 | ament_cmake | GoogleTest |
| [temperature_py](assets/temperature_py/) | Python | ament_python | pytest |

Both templates use the sensor data QoS profile to subscribe to `sensor_msgs/msg/Temperature` messages on the
private topic `~/input/temperature`. Each node has a different name, so the private topic resolves to a different
fully qualified name for each node. Both nodes only read temperatures and never publish control commands.

To use a template manually, copy the selected package directory into your ROS 2 workspace's `src/` directory.
Leave `assets/COLCON_IGNORE` in its original location. See the [package and testing guide](references/conventions.md)
and the [full skill instructions](SKILL.md).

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
