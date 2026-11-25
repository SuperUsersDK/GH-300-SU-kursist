from datetime import datetime

import pytest

from divelog.models import Dive
from divelog.stats import deepest_dive, dives_per_site, summary


def dive(number: int, depth: float, minutes: int = 40, site: str = "Site", day: int = 1) -> Dive:
    return Dive(number, datetime(2026, 6, day, 10, 0), site, depth, minutes)


def test_summary_of_several_dives():
    result = summary([dive(1, 18.4, 52), dive(2, 24.0, 47), dive(3, 12.0, 50)])
    assert result == {"dives": 3, "total_minutes": 149, "max_depth_m": 24.0, "average_depth_m": 18.1}


def test_summary_of_empty_list_is_zeros():
    assert summary([]) == {"dives": 0, "total_minutes": 0, "max_depth_m": 0, "average_depth_m": 0}


def test_summary_of_one_dive():
    assert summary([dive(1, 30.0, 38)])["average_depth_m"] == 30.0


def test_average_is_rounded_to_one_decimal():
    assert summary([dive(1, 10.0), dive(2, 10.0), dive(3, 10.1)])["average_depth_m"] == 10.0


def test_deepest_dive_of_empty_list_is_none():
    assert deepest_dive([]) is None


def test_deepest_dive_tie_returns_the_earliest():
    early = dive(1, 30.0, day=5)
    late = dive(2, 30.0, day=8)
    assert deepest_dive([early, late]) is early
    assert deepest_dive([late, early]) is early


def test_dives_per_site_most_visited_first_then_alphabetical():
    dives = [dive(1, 10, site="B"), dive(2, 10, site="A"), dive(3, 10, site="C"), dive(4, 10, site="C")]
    assert list(dives_per_site(dives).items()) == [("C", 2), ("A", 1), ("B", 1)]


@pytest.mark.parametrize("depth", [0.0, 40.0])
def test_summary_accepts_boundary_depths(depth):
    assert summary([dive(1, depth)])["max_depth_m"] == depth
