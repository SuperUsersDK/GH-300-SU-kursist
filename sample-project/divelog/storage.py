"""SQLite storage for dives."""

from __future__ import annotations

import sqlite3
from datetime import datetime

from .models import Dive

SCHEMA = """
CREATE TABLE IF NOT EXISTS dives (
    number INTEGER PRIMARY KEY,
    start TEXT NOT NULL,
    site TEXT NOT NULL,
    max_depth_m REAL NOT NULL,
    duration_min INTEGER NOT NULL,
    water_temp_c REAL,
    buddy TEXT
)
"""


def _row_to_dive(row: tuple) -> Dive:
    number, start, site, depth, duration, temp, buddy = row
    return Dive(number, datetime.fromisoformat(start), site, depth, duration, temp, buddy)


class DiveStore:
    """Stores dives in a SQLite database (in memory by default)."""

    def __init__(self, path: str = ":memory:") -> None:
        self.conn = sqlite3.connect(path)
        self.conn.execute(SCHEMA)

    def add(self, dive: Dive) -> None:
        self.conn.execute(
            "INSERT INTO dives VALUES (?, ?, ?, ?, ?, ?, ?)",
            (dive.number, dive.start.isoformat(), dive.site, dive.max_depth_m,
             dive.duration_min, dive.water_temp_c, dive.buddy),
        )
        self.conn.commit()

    def all(self) -> list[Dive]:
        rows = self.conn.execute("SELECT * FROM dives ORDER BY start").fetchall()
        return [_row_to_dive(r) for r in rows]

    def find_by_site(self, site: str) -> list[Dive]:
        rows = self.conn.execute(
            f"SELECT * FROM dives WHERE site = '{site}' ORDER BY start"
        ).fetchall()
        return [_row_to_dive(r) for r in rows]

    def count_by_site(self) -> dict[str, int]:
        sites = [r[0] for r in self.conn.execute("SELECT DISTINCT site FROM dives").fetchall()]
        return {site: len(self.find_by_site(site)) for site in sites}
