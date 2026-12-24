#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "sensor_msgs/msg/temperature.hpp"
#include "temperature_cpp/reading.hpp"

namespace temperature_cpp
{
class Monitor : public rclcpp::Node
{
public:
  explicit Monitor(const rclcpp::NodeOptions & options)
  : Node("temperature_cpp", options)
  {
    subscription_ = create_subscription<Reading>(
      "~/input/temperature", rclcpp::SensorDataQoS(),
      [this](Reading::ConstSharedPtr msg) {
        if (!valid_reading(msg->temperature)) {
          RCLCPP_WARN_THROTTLE(get_logger(), *get_clock(), 5000, "Invalid temperature");
          return;
        }
        RCLCPP_DEBUG(get_logger(), "%.2f C", msg->temperature);
      });
  }

private:
  using Reading = sensor_msgs::msg::Temperature;
  rclcpp::Subscription<Reading>::SharedPtr subscription_;
};
}  // namespace temperature_cpp

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<temperature_cpp::Monitor>(rclcpp::NodeOptions{}));
  rclcpp::shutdown();
  return 0;
}
