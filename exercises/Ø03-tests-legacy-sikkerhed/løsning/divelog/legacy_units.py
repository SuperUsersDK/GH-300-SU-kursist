"""Backwards-compatible wrappers around divelog.units for old callers.

New code should use divelog.units directly.
"""

from __future__ import annotations

from . import units

_CONVERSIONS = {
    1: units.metres_to_feet,
    2: units.feet_to_metres,
    3: units.celsius_to_fahrenheit,
    4: units.fahrenheit_to_celsius,
    5: units.bar_to_psi,
}


def conv(v: float, t: int, r: int = 1) -> float | None:
    """Legacy API: t selects the conversion (1 m->ft, 2 ft->m, 3 C->F, 4 F->C, 5 bar->psi).

    Returns None for an unknown t, and rounds to 1 decimal when r == 1 - exactly like the old code.
    """
    convert = _CONVERSIONS.get(t)
    if convert is None:
        return None
    value = convert(v)
    return round(value, 1) if r == 1 else value


def pressureAtDepth(d: float, salt: int = 1) -> float:  # noqa: N802 - legacy name
    return round(d / (units.METRES_PER_BAR_SALT if salt == 1 else units.METRES_PER_BAR_FRESH) + 1, 2)


def fmtDepth(v: float, u: str) -> str:  # noqa: N802 - legacy name
    return units.format_depth(v, "ft" if u == "ft" else "m")
