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

from .models import Dive


def parse_logbook_line(line: str) -> Dive:
    """Parse one logbook line (format above). Raise ValueError if a field is invalid."""
    # TODO: write a prompt that makes Copilot implement this - see prompts.md
    raise NotImplementedError


def parse_logbook(text: str) -> list[Dive]:
    """Parse all lines. Skip blank lines and comment lines starting with "//".

    A ValueError names the line number: "line 3: ...".
    """
    raise NotImplementedError
