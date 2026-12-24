import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Temperature

from .reading import valid_reading


class Monitor(Node):

    def __init__(self) -> None:
        super().__init__('temperature_py')
        self._subscription = self.create_subscription(
            Temperature, '~/input/temperature', self._on_reading, qos_profile_sensor_data)

    def _on_reading(self, msg: Temperature) -> None:
        if not valid_reading(msg.temperature):
            self.get_logger().warning('Invalid temperature', throttle_duration_sec=5.0)
            return
        self.get_logger().debug(f'{msg.temperature:.2f} C')


def main(args=None) -> None:
    rclpy.init(args=args)
    try:
        node = Monitor()
        try:
            rclpy.spin(node)
        finally:
            node.destroy_node()
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        rclpy.try_shutdown()
