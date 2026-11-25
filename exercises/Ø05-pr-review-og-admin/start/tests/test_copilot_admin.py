from datetime import date

from admin.copilot_admin import copilot_events, inactive_seats


def seat(login, last_activity_at, pending=None):
    return {"assignee": {"login": login}, "last_activity_at": last_activity_at, "pending_cancellation_date": pending}


TODAY = date(2026, 11, 25)


def test_inactive_seats_older_than_30_days_and_never_used():
    response = {"seats": [
        seat("active", "2026-11-24T08:00:00Z"),
        seat("old", "2026-09-02T14:30:00Z"),
        seat("never", None),
    ]}
    assert inactive_seats(response, TODAY) == ["never", "old"]


def test_exactly_30_days_is_not_inactive():
    response = {"seats": [seat("edge", "2026-10-26T23:59:00Z"), seat("over", "2026-10-25T00:00:00Z")]}
    assert inactive_seats(response, TODAY) == ["over"]


def test_seats_pending_cancellation_are_left_out():
    response = {"seats": [seat("leaving", None, pending="2026-12-01")]}
    assert inactive_seats(response, TODAY) == []


# TODO: write a test for copilot_events - only actions starting with "copilot." are counted,
# most frequent first, ties alphabetically. Let Copilot help, but check the expected values yourself.
