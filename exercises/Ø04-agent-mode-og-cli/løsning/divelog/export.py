"""Export dives as JSON or CSV."""

from __future__ import annotations

import csv
import io
import json

from .models import Dive
from .parser import FIELDS


def dive_to_dict(dive: Dive) -> dict[str, object]:
    """A JSON-friendly dict with the CSV field names; start as ISO 8601 to the minute."""
    return {
        "number": dive.number,
        "start": dive.start.isoformat(timespec="minutes"),
        "site": dive.site,
        "max_depth_m": dive.max_depth_m,
        "duration_min": dive.duration_min,
        "water_temp_c": dive.water_temp_c,
        "buddy": dive.buddy,
    }


def dives_to_json(dives: list[Dive]) -> str:
    """A JSON array of dives, indented by 2, with non-ASCII characters kept as they are."""
    return json.dumps([dive_to_dict(d) for d in dives], indent=2, ensure_ascii=False)


def dives_to_csv(dives: list[Dive]) -> str:
    """CSV in the same format as the dive computer export, so parse_dives() can read it back."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    for dive in dives:
        writer.writerow({key: "" if value is None else value for key, value in dive_to_dict(dive).items()})
    return buffer.getvalue()
