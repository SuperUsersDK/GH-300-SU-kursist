"""Acceptance checks for the club's requirements (see the brief in the exercise README).

The visible tests in tests/test_logbook.py do not cover these. Run from sample-project/ after each variant:

    python -m pytest ../exercises/Ø02-vag-til-praecis/kontrol -q

Do not open this file before you have tried all three prompts - the point is to see what the prompt carried.
"""

import pytest

from divelog.logbook import parse_logbook, parse_logbook_line

GOOD = "#16 | 16.06.2026 10:00 | Site | 18 m | 40 min | 27 °C"


@pytest.mark.parametrize("line", [
    "#16 | 16.06.2026 10:00 | Site | 0 m | 40 min | 27 °C",
    "#16 | 16.06.2026 10:00 | Site | 0 ft | 40 min | 27 °C",
    "#16 | 16.06.2026 10:00 | Site | -5 m | 40 min | 27 °C",
    "#16 | 16.06.2026 10:00 | Site | 18 m | 0 min | 27 °C",
    "#16 | 16.06.2026 10:00 | Site | 18 m | -5 min | 27 °C",
])
def test_depth_and_duration_must_be_above_zero(line):
    with pytest.raises(ValueError):
        parse_logbook_line(line)


@pytest.mark.parametrize("start", ["31.02.2026 10:00", "14.13.2026 10:00", "14.06.2026 25:00"])
def test_dates_that_do_not_exist_are_rejected(start):
    with pytest.raises(ValueError):
        parse_logbook_line(f"#16 | {start} | Site | 18 m | 40 min | 27 °C")


@pytest.mark.parametrize("temperature, expected", [("-2 °C", -2.0), ("-2,5°C", -2.5), ("0 °C", 0.0)])
def test_negative_temperature_is_valid(temperature, expected):
    dive = parse_logbook_line(f"#16 | 16.06.2026 10:00 | Site | 18 m | 40 min | {temperature}")
    assert dive.water_temp_c == expected


def test_dash_still_means_unknown_temperature():
    assert parse_logbook_line("#16 | 16.06.2026 10:00 | Site | 18 m | 40 min | -").water_temp_c is None


@pytest.mark.parametrize("line, field, value", [
    ("16 | 16.06.2026 10:00 | Site | 18 m | 40 min | 27 °C", "number", "16"),
    ("#16 | 2026-06-16 10:00 | Site | 18 m | 40 min | 27 °C", "start", "2026-06-16 10:00"),
    ("#16 | 16.06.2026 10:00 | Site | 18 yards | 40 min | 27 °C", "depth", "18 yards"),
    ("#16 | 16.06.2026 10:00 | Site | 18 m | forty min | 27 °C", "duration", "forty min"),
    ("#16 | 16.06.2026 10:00 | Site | 18 m | 40 min | warm", "temperature", "warm"),
])
def test_error_names_the_field_and_the_value(line, field, value):
    with pytest.raises(ValueError) as error:
        parse_logbook_line(line)
    message = str(error.value)
    assert field in message.lower(), f"the message should name the field {field!r}: {message!r}"
    assert value in message, f"the message should contain the invalid value {value!r}: {message!r}"


def test_logbook_error_has_line_number_field_and_value():
    text = f"// header\n\n{GOOD}\n#17 | 17.06.2026 10:00 | Site | 18 yards | 40 min | 27 °C\n"
    with pytest.raises(ValueError) as error:
        parse_logbook(text)
    message = str(error.value)
    assert "line 4" in message and "depth" in message.lower() and "18 yards" in message
