import pytest

from divelog import legacy_units
from divelog.units import (
    ambient_pressure_bar,
    bar_to_psi,
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    feet_to_metres,
    format_depth,
    metres_to_feet,
)


@pytest.mark.parametrize("value", [0, 1, 18.4, 30, 40.5])
def test_new_functions_match_legacy_conv(value):
    assert metres_to_feet(value) == pytest.approx(legacy_units.conv(value, 1, 0))
    assert feet_to_metres(value) == pytest.approx(legacy_units.conv(value, 2, 0))
    assert celsius_to_fahrenheit(value) == pytest.approx(legacy_units.conv(value, 3, 0))
    assert fahrenheit_to_celsius(value) == pytest.approx(legacy_units.conv(value, 4, 0))
    assert bar_to_psi(value) == pytest.approx(legacy_units.conv(value, 5, 0))


@pytest.mark.parametrize("depth", [0, 10, 18.4, 30])
def test_pressure_matches_legacy(depth):
    assert round(ambient_pressure_bar(depth), 2) == legacy_units.pressureAtDepth(depth)
    assert round(ambient_pressure_bar(depth, salt_water=False), 2) == legacy_units.pressureAtDepth(depth, 0)


def test_negative_depth_is_rejected():
    with pytest.raises(ValueError):
        ambient_pressure_bar(-1)


def test_format_depth():
    assert format_depth(18.44) == "18.4 m"
    assert format_depth(18.4, "ft") == legacy_units.fmtDepth(18.4, "ft")
    with pytest.raises(ValueError):
        format_depth(18.4, "yards")
