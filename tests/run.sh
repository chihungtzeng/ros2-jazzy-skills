#!/usr/bin/env bash
# Source the target ROS underlay before running this script.
set -eo pipefail
repo=$(cd "$(dirname "$0")/.." && pwd)
workspace=$(mktemp -d)
echo "Test workspace: $workspace"
mkdir "$workspace/src"
cp -R "$repo"/ros2-jazzy-skills/assets/temperature_* "$workspace/src/"
cd "$workspace"
rosdep check --from-paths src --ignore-src --rosdistro "$ROS_DISTRO"
colcon build
source install/setup.bash
ros2 pkg executables temperature_cpp
ros2 pkg executables temperature_py
status=0
colcon test --return-code-on-test-failure || status=$?
colcon test-result --verbose || status=$?
python3 -B -m pytest -p no:cacheprovider -q "$repo/tests/test_monitors.py" || status=$?
exit "$status"
