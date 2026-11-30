"""Import dives from the transcribed paper logbook.

One dive per line, fields separated by "|":

    #12 | 14.06.2026 09:30 | Tulamben, USAT Liberty | 18,4 m | 52 min | 27 °C | buddy: Ketut

- number with a leading "#"
- start as DD.MM.YYYY HH:MM
- site (may contain commas)
- max depth in metres ("18,4 m") or feet ("60 ft"); feet are converted to metres, rounded to 1 decimal
- duration in whole minutes ("52 min")
- water temperature ("27 °C", "26,5°C") or "-" when unknown
- optional last field "buddy: <name>"

Decimals use a comma or a point. Extra spaces around fields are ignored.
"""

from __future__ import annotations

import re
from datetime import datetime

from .models import Dive

FEET_PER_METRE = 3.28084
_DEPTH = re.compile(r"(\d+(?:[.,]\d+)?)\s*(m|ft)")
_DURATION = re.compile(r"(\d+)\s*min")
_TEMPERATURE = re.compile(r"(-?\d+(?:[.,]\d+)?)\s*°?\s*C")


def _number(text: str) -> float:
    return float(text.replace(",", "."))


def _match(pattern: re.Pattern[str], text: str, what: str) -> re.Match[str]:
    match = pattern.fullmatch(text)
    if match is None:
        raise ValueError(f"invalid {what}: {text!r}")
    return match


def parse_logbook_line(line: str) -> Dive:
    """Parse one logbook line (format above). Raise ValueError if a field is invalid."""
    fields = [field.strip() for field in line.split("|")]
    if len(fields) not in (6, 7):
        raise ValueError(f"expected 6 or 7 fields, got {len(fields)}")
    number_text, start_text, site, depth_text, duration_text, temp_text = fields[:6]

    if not number_text.startswith("#") or not number_text[1:].isdigit():
        raise ValueError(f"invalid number: {number_text!r}")
    try:
        start = datetime.strptime(start_text, "%d.%m.%Y %H:%M")
    except ValueError:
        raise ValueError(f"invalid start: {start_text!r}") from None

    depth = _match(_DEPTH, depth_text, "depth")
    depth_m = _number(depth.group(1))
    if depth_m <= 0:
        raise ValueError(f"invalid depth: {depth_text!r}")
    if depth.group(2) == "ft":
        depth_m = round(depth_m / FEET_PER_METRE, 1)

    duration = int(_match(_DURATION, duration_text, "duration").group(1))
    if duration <= 0:
        raise ValueError(f"invalid duration: {duration_text!r}")
    temperature = None if temp_text == "-" else _number(_match(_TEMPERATURE, temp_text, "temperature").group(1))

    buddy = None
    if len(fields) == 7:
        key, _, name = fields[6].partition(":")
        if key.strip().lower() != "buddy":
            raise ValueError(f"invalid buddy field: {fields[6]!r}")
        buddy = name.strip() or None

    return Dive(int(number_text[1:]), start, site, depth_m, duration, temperature, buddy)


def parse_logbook(text: str) -> list[Dive]:
    """Parse all lines. Skip blank lines and comment lines starting with "//".

    A ValueError names the line number: "line 3: ...".
    """
    dives = []
    for number, line in enumerate(text.splitlines(), start=1):
        if not line.strip() or line.lstrip().startswith("//"):
            continue
        try:
            dives.append(parse_logbook_line(line))
        except ValueError as exc:
            raise ValueError(f"line {number}: {exc}") from exc
    return dives
