"""Reports for Copilot administrators, from the REST API and the audit log.

seats.json is the response from GET /orgs/{org}/copilot/billing/seats
audit-log.json is an audit log export (JSON), filtered with action:copilot

Usage (from sample-project/):  python -m admin.copilot_admin admin/seats.json admin/audit-log.json --today 2026-11-25
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import date, datetime
from pathlib import Path


def inactive_seats(seats_response: dict, today: date, days: int = 30) -> list[str]:
    """Logins of seats with no Copilot activity for more than `days` days, or never, sorted.

    Use last_activity_at (ISO 8601, may be null). Seats that already have a pending_cancellation_date are
    left out - they are on their way out anyway.
    """
    raise NotImplementedError


def copilot_events(audit_log: list[dict]) -> dict[str, int]:
    """Count audit log events whose action starts with "copilot.", per action.

    Most frequent first; ties alphabetically.
    """
    raise NotImplementedError


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Copilot seat and audit log report")
    parser.add_argument("seats", type=Path)
    parser.add_argument("audit_log", type=Path)
    parser.add_argument("--today", type=date.fromisoformat, default=date.today())
    parser.add_argument("--days", type=int, default=30)
    args = parser.parse_args(argv)

    seats = json.loads(args.seats.read_text(encoding="utf-8"))
    events = json.loads(args.audit_log.read_text(encoding="utf-8"))
    print(f"Inactive for more than {args.days} days:")
    for login in inactive_seats(seats, args.today, args.days):
        print(f"  {login}")
    print("Copilot events:")
    for action, count in copilot_events(events).items():
        print(f"  {count:3}  {action}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
