"""Read dives from the CSV export of the dive computer app."""

from __future__ import annotations

import csv
import io
from datetime import datetime
from pathlib import Path

from .models import Dive

FIELDS = ["number", "start", "site", "max_depth_m", "duration_min", "water_temp_c", "buddy"]


def parse_dives(text: str) -> list[Dive]:
    """Parse CSV text with a header row into dives, sorted by start time.

    Empty optional fields (water_temp_c, buddy) become None.
    Raises ValueError that names the line number if a row is invalid.
    """
    reader = csv.DictReader(io.StringIO(text))
    if reader.fieldnames != FIELDS:
        raise ValueError(f"unexpected header: {reader.fieldnames}")
    dives = []
    for row in reader:
        try:
            dives.append(
                Dive(
                    number=int(row["number"]),
                    start=datetime.fromisoformat(row["start"]),
                    site=row["site"].strip(),
                    max_depth_m=float(row["max_depth_m"]),
                    duration_min=int(row["duration_min"]),
                    water_temp_c=float(row["water_temp_c"]) if row["water_temp_c"] else None,
                    buddy=row["buddy"].strip() or None,
                )
            )
        except (AttributeError, TypeError, ValueError) as exc:
            raise ValueError(f"line {reader.line_num}: {exc}") from exc
    return sorted(dives, key=lambda d: d.start)


def load_dives(path: str | Path) -> list[Dive]:
    """Read and parse a CSV export file."""
    return parse_dives(Path(path).read_text(encoding="utf-8"))
