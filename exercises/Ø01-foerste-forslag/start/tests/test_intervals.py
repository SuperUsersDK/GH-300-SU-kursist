from datetime import datetime, timedelta

import pytest

from divelog.intervals import is_repetitive_dive, surface_interval
from divelog.models import Dive


def dive(number: int, start: str, minutes: int) -> Dive:
    return Dive(number, datetime.fromisoformat(start), "Test site", 18.0, minutes)


def test_interval_runs_from_end_of_previous_to_start_of_next():
    first = dive(1, "2026-06-14T09:30", 52)   # surfaces 10:22
    second = dive(2, "2026-06-14T14:10", 47)
    assert surface_interval(first, second) == timedelta(hours=3, minutes=48)


def test_night_dive_across_midnight():
    night = dive(4, "2026-06-15T23:30", 50)   # surfaces 00:20 the next day
    morning = dive(5, "2026-06-16T10:00", 38)
    assert surface_interval(night, morning) == timedelta(hours=9, minutes=40)


def test_interval_longer_than_a_day():
    first = dive(1, "2026-06-14T10:00", 60)
    second = dive(2, "2026-06-16T12:00", 45)
    assert surface_interval(first, second) == timedelta(days=2, hours=1)


def test_back_to_back_dives_give_zero():
    first = dive(1, "2026-06-14T10:00", 30)
    second = dive(2, "2026-06-14T10:30", 30)
    assert surface_interval(first, second) == timedelta(0)


def test_overlapping_dives_raise():
    first = dive(1, "2026-06-14T10:00", 60)
    second = dive(2, "2026-06-14T10:30", 30)
    with pytest.raises(ValueError):
        surface_interval(first, second)


def test_repetitive_when_shorter_than_six_hours():
    first = dive(1, "2026-06-14T09:00", 60)   # surfaces 10:00
    assert is_repetitive_dive(first, dive(2, "2026-06-14T15:59", 40)) is True
    assert is_repetitive_dive(first, dive(2, "2026-06-14T16:00", 40)) is False


def test_custom_limit():
    first = dive(1, "2026-06-14T09:00", 60)
    second = dive(2, "2026-06-14T11:00", 40)
    assert is_repetitive_dive(first, second, limit=timedelta(hours=1)) is False
