"""Unit conversion - the modern replacement for legacy_units.py.

The functions return exact values; round only when you display them.
"""

from __future__ import annotations

FEET_PER_METRE = 3.28084
PSI_PER_BAR = 14.5038
METRES_PER_BAR_SALT = 10.0
METRES_PER_BAR_FRESH = 10.3


def metres_to_feet(metres: float) -> float:
    return metres * FEET_PER_METRE


def feet_to_metres(feet: float) -> float:
    return feet / FEET_PER_METRE


def celsius_to_fahrenheit(celsius: float) -> float:
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9


def bar_to_psi(bar: float) -> float:
    return bar * PSI_PER_BAR


def ambient_pressure_bar(depth_m: float, salt_water: bool = True) -> float:
    """Absolute pressure in bar at `depth_m` metres. Raise ValueError for a negative depth."""
    if depth_m < 0:
        raise ValueError(f"depth cannot be negative: {depth_m}")
    metres_per_bar = METRES_PER_BAR_SALT if salt_water else METRES_PER_BAR_FRESH
    return depth_m / metres_per_bar + 1


def format_depth(depth_m: float, unit: str = "m") -> str:
    """Format a depth for display: "18.4 m" or "60.4 ft" (1 decimal). Raise ValueError for other units."""
    if unit == "m":
        return f"{round(depth_m, 1)} m"
    if unit == "ft":
        return f"{round(metres_to_feet(depth_m), 1)} ft"
    raise ValueError(f"unknown unit: {unit!r}")
