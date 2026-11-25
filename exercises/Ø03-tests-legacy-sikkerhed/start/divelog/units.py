"""Unit conversion - the modern replacement for legacy_units.py.

The functions return exact values; round only when you display them.
"""

from __future__ import annotations

FEET_PER_METRE = 3.28084
PSI_PER_BAR = 14.5038
METRES_PER_BAR_SALT = 10.0
METRES_PER_BAR_FRESH = 10.3


def metres_to_feet(metres: float) -> float:
    raise NotImplementedError


def feet_to_metres(feet: float) -> float:
    raise NotImplementedError


def celsius_to_fahrenheit(celsius: float) -> float:
    raise NotImplementedError


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    raise NotImplementedError


def bar_to_psi(bar: float) -> float:
    raise NotImplementedError


def ambient_pressure_bar(depth_m: float, salt_water: bool = True) -> float:
    """Absolute pressure in bar at `depth_m` metres. Raise ValueError for a negative depth."""
    raise NotImplementedError


def format_depth(depth_m: float, unit: str = "m") -> str:
    """Format a depth for display: "18.4 m" or "60.4 ft" (1 decimal). Raise ValueError for other units."""
    raise NotImplementedError
