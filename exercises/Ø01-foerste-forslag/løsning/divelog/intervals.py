"""Surface intervals between dives."""

from __future__ import annotations

from datetime import timedelta

from .models import Dive

REPETITIVE_LIMIT = timedelta(hours=6)


def surface_interval(previous: Dive, following: Dive) -> timedelta:
    """Return the time on the surface between two dives.

    The interval runs from the end of `previous` (start + duration) to the start of `following`.
    Raises ValueError if `following` starts before `previous` has ended.
    """
    if following.start < previous.end:
        raise ValueError(f"dive {following.number} starts before dive {previous.number} has ended")
    return following.start - previous.end


def is_repetitive_dive(previous: Dive, following: Dive, limit: timedelta = REPETITIVE_LIMIT) -> bool:
    """Return True if the surface interval is shorter than `limit` (6 hours by default).

    An interval of exactly `limit` is not repetitive.
    """
    return surface_interval(previous, following) < limit
