"""Characterization tests: pin down what the legacy code does today, before it is changed."""

import pytest

from divelog.legacy_units import conv, fmtDepth, pressureAtDepth


@pytest.mark.parametrize("value, kind, expected", [
    (10, 1, 32.8),
    (100, 2, 30.5),
    (25, 3, 77.0),
    (77, 4, 25.0),
    (200, 5, 2900.8),
    (0, 1, 0.0),
    (-5, 3, 23.0),
])
def test_conv_rounds_to_one_decimal(value, kind, expected):
    assert conv(value, kind) == expected


def test_conv_without_rounding():
    assert conv(10, 1, 0) == pytest.approx(32.8084)


def test_conv_unknown_kind_returns_none():
    assert conv(10, 9) is None


def test_pressure_salt_and_fresh_water():
    assert pressureAtDepth(10) == 2.0
    assert pressureAtDepth(30) == 4.0
    assert pressureAtDepth(10, 0) == 1.97


def test_fmt_depth():
    assert fmtDepth(18.44, "m") == "18.4 m"
    assert fmtDepth(10, "ft") == "32.8 ft"
    assert fmtDepth(10, "anything else") == "10 m"
