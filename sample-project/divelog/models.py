"""Domain model for the dive log."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass(frozen=True)
class Dive:
    """One logged dive."""

    number: int
    start: datetime
    site: str
    max_depth_m: float
    duration_min: int
    water_temp_c: float | None = None
    buddy: str | None = None

    @property
    def end(self) -> datetime:
        """When the diver surfaced."""
        return self.start + timedelta(minutes=self.duration_min)
