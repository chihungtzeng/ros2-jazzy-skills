"""Exercise both installed monitors on a temporary, local ROS topic."""

import os
from pathlib import Path
import signal
import subprocess
import time
from uuid import uuid4

from ament_index_python.packages import get_package_prefix
import pytest
import rclpy
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Temperature


@pytest.mark.parametrize('package', ['temperature_cpp', 'temperature_py'])
def test_monitor(package, tmp_path, monkeypatch):
    monkeypatch.setenv('ROS_LOCALHOST_ONLY', '1')
    monkeypatch.setenv('ROS_LOG_DIR', str(tmp_path))
    topic = '/test_temperature_' + uuid4().hex
    executable = Path(get_package_prefix(package)) / 'lib' / package / 'monitor'
    log = tmp_path / 'monitor.log'
    rclpy.init(args=[])
    try:
        node = rclpy.create_node('probe_' + package)
        try:
            publisher = node.create_publisher(Temperature, topic, qos_profile_sensor_data)
            with log.open('w') as output:
                process = subprocess.Popen(
                    [str(executable), '--ros-args', '-r', '~/input/temperature:=' + topic,
                     '--log-level', package + ':=debug'],
                    stdout=output, stderr=subprocess.STDOUT,
                    env=dict(os.environ, RCUTILS_LOGGING_BUFFERED_STREAM='0'))
            try:
                deadline = time.monotonic() + 15
                while time.monotonic() < deadline:
                    assert process.poll() is None, log.read_text()
                    if publisher.get_subscription_count():
                        publisher.publish(Temperature(temperature=21.25))
                        publisher.publish(Temperature(temperature=-274.0))
                    rclpy.spin_once(node, timeout_sec=0.05)
                    messages = log.read_text()
                    if '21.25 C' in messages and 'Invalid temperature' in messages:
                        break
                else:
                    pytest.fail('Missing sensor callbacks\n' + log.read_text())
                process.send_signal(signal.SIGINT)
                assert process.wait(timeout=5) == 0, log.read_text()
            finally:
                if process.poll() is None:
                    process.kill()
                    process.wait()
        finally:
            node.destroy_node()
    finally:
        rclpy.try_shutdown()
