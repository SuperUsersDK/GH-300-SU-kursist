"""Statistics over a list of dives."""

from __future__ import annotations

from .models import Dive


def summary(dives: list[Dive]) -> dict[str, float | int]:
    """Return number of dives, total bottom time in minutes, max depth and average max depth.

    An empty list gives 0 for all values.
    The average depth is rounded to one decimal.
    """
    total = sum(d.duration_min for d in dives)
    deepest = max(d.max_depth_m for d in dives)
    average = round(sum(d.max_depth_m for d in dives) / len(dives), 1)
    return {
        "dives": len(dives),
        "total_minutes": total,
        "max_depth_m": deepest,
        "average_depth_m": average,
    }


def deepest_dive(dives: list[Dive]) -> Dive | None:
    """Return the deepest dive, or None for an empty list.

    If several dives share the max depth, the earliest of them (by start time) is returned.
    """
    best = None
    for dive in dives:
        if best is None or dive.max_depth_m >= best.max_depth_m:
            best = dive
    return best


def dives_per_site(dives: list[Dive]) -> dict[str, int]:
    """Return the number of dives per site, most visited first (ties alphabetically)."""
    counts: dict[str, int] = {}
    for dive in dives:
        counts[dive.site] = counts.get(dive.site, 0) + 1
    return dict(sorted(counts.items(), key=lambda item: (-item[1], item[0])))
