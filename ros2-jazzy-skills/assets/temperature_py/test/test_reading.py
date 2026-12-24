import pytest

from temperature_py.monitor import valid_reading


@pytest.mark.parametrize('value, expected', [
    (-273.15, True), (20.0, True), (-274.0, False),
    (float('inf'), False), (float('nan'), False),
])
def test_reading(value, expected):
    assert valid_reading(value) is expected
