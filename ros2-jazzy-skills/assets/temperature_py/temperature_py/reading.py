import math


def valid_reading(celsius: float) -> bool:
    return math.isfinite(celsius) and celsius >= -273.15
