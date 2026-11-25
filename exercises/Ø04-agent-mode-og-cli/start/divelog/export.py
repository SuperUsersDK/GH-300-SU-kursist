"""Export dives as JSON or CSV."""

from __future__ import annotations

from .models import Dive


def dives_to_json(dives: list[Dive]) -> str:
    """See tests/test_export.py for the expected format."""
    raise NotImplementedError


def dives_to_csv(dives: list[Dive]) -> str:
    """See tests/test_export.py for the expected format."""
    raise NotImplementedError
