from datetime import datetime
from pathlib import Path

import pytest

from divelog.parser import load_dives, parse_dives

HEADER = "number,start,site,max_depth_m,duration_min,water_temp_c,buddy\n"
SAMPLE = Path(__file__).resolve().parents[1] / "data" / "dives.csv"


def test_parses_a_full_row():
    [dive] = parse_dives(HEADER + '1,2026-06-14T09:30,"Tulamben, USAT Liberty",18.4,52,27,Ketut\n')
    assert dive.number == 1
    assert dive.start == datetime(2026, 6, 14, 9, 30)
    assert dive.site == "Tulamben, USAT Liberty"
    assert dive.max_depth_m == 18.4
    assert dive.duration_min == 52
    assert dive.water_temp_c == 27.0
    assert dive.buddy == "Ketut"


def test_empty_optional_fields_become_none():
    [dive] = parse_dives(HEADER + "3,2026-06-15T08:05,Amed,18.3,55,,\n")
    assert dive.water_temp_c is None
    assert dive.buddy is None


def test_bad_row_names_the_line():
    with pytest.raises(ValueError, match="line 3"):
        parse_dives(HEADER + "1,2026-06-14T09:30,A,10,40,,\n2,not-a-date,B,10,40,,\n")


def test_sample_file_is_sorted_by_start():
    dives = load_dives(SAMPLE)
    assert len(dives) == 10
    assert [d.start for d in dives] == sorted(d.start for d in dives)
