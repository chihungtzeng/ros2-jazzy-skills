#pragma once

#include <cmath>

namespace temperature_cpp
{
inline bool valid_reading(double celsius)
{
  return std::isfinite(celsius) && celsius >= -273.15;
}
}  // namespace temperature_cpp
