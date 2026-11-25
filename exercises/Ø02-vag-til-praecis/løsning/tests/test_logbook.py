from datetime import datetime

import pytest

from divelog.logbook import parse_logbook, parse_logbook_line


def test_full_line():
    dive = parse_logbook_line("#12 | 14.06.2026 09:30 | Tulamben, USAT Liberty | 18,4 m | 52 min | 27 °C | buddy: Ketut")
    assert dive.number == 12
    assert dive.start == datetime(2026, 6, 14, 9, 30)
    assert dive.site == "Tulamben, USAT Liberty"
    assert dive.max_depth_m == 18.4
    assert dive.duration_min == 52
    assert dive.water_temp_c == 27.0
    assert dive.buddy == "Ketut"


def test_line_without_buddy():
    dive = parse_logbook_line("#13 | 14.06.2026 14:10 | Tulamben, Drop-off | 24.0 m | 47 min | 28 °C")
    assert dive.max_depth_m == 24.0
    assert dive.buddy is None


def test_feet_are_converted_and_unknown_temperature_is_none():
    dive = parse_logbook_line("#14 | 15.06.2026 08:05 | Amed, Jemeluk Bay | 60 ft | 55 min | -")
    assert dive.max_depth_m == 18.3
    assert dive.water_temp_c is None


def test_decimal_comma_without_space_and_extra_spaces():
    dive = parse_logbook_line("  #15|16.06.2026 10:00 |  Shark's Cave  | 30 m |38 min| 26,5°C ")
    assert dive.site == "Shark's Cave"
    assert dive.water_temp_c == 26.5


@pytest.mark.parametrize("line", [
    "#16 | 16.06.2026 10:00 | Site | 18 yards | 40 min | 27 °C",
    "#16 | 2026-06-16 10:00 | Site | 18 m | 40 min | 27 °C",
    "16 | 16.06.2026 10:00 | Site | 18 m | 40 min | 27 °C",
    "#16 | 16.06.2026 10:00 | Site | 18 m | 40 min",
])
def test_invalid_lines_raise(line):
    with pytest.raises(ValueError):
        parse_logbook_line(line)


def test_logbook_skips_blank_and_comment_lines():
    text = "// Bali, June 2026\n\n#12 | 14.06.2026 09:30 | Tulamben | 18 m | 52 min | 27 °C\n#13 | 14.06.2026 14:10 | Tulamben | 24 m | 47 min | -\n"
    assert [d.number for d in parse_logbook(text)] == [12, 13]


def test_logbook_error_names_the_line():
    text = "// header\n#12 | 14.06.2026 09:30 | Tulamben | 18 m | 52 min | 27 °C\n#13 | 14.06.2026 | Tulamben | 24 m | 47 min | -\n"
    with pytest.raises(ValueError, match="line 3"):
        parse_logbook(text)
