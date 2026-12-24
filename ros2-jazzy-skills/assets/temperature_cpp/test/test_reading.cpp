#include <gtest/gtest.h>

#include <limits>

#include "temperature_cpp/reading.hpp"

TEST(Reading, RejectsImpossibleValues)
{
  using temperature_cpp::valid_reading;
  EXPECT_TRUE(valid_reading(-273.15));
  EXPECT_TRUE(valid_reading(20.0));
  EXPECT_FALSE(valid_reading(-274.0));
  EXPECT_FALSE(valid_reading(-273.150001));
  EXPECT_FALSE(valid_reading(-std::numeric_limits<double>::infinity()));
  EXPECT_FALSE(valid_reading(std::numeric_limits<double>::infinity()));
  EXPECT_FALSE(valid_reading(std::numeric_limits<double>::quiet_NaN()));
}
