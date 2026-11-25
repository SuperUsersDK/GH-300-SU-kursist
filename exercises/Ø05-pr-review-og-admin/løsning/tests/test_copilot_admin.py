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


def test_copilot_events_counts_only_copilot_actions_most_frequent_first():
    log = [
        {"action": "copilot.content_exclusion_changed"},
        {"action": "repo.create"},
        {"action": "copilot.cfb_seat_assignment_created"},
        {"action": "copilot.cfb_seat_assignment_created"},
        {"action": "copilot.cfb_seat_cancelled"},
        {"action": "org.update_member"},
    ]
    assert list(copilot_events(log).items()) == [
        ("copilot.cfb_seat_assignment_created", 2),
        ("copilot.cfb_seat_cancelled", 1),
        ("copilot.content_exclusion_changed", 1),
    ]


def test_report_from_the_sample_files(capsys):
    from pathlib import Path

    from admin.copilot_admin import main

    folder = Path(__file__).resolve().parents[1] / "admin"
    assert main([str(folder / "seats.json"), str(folder / "audit-log.json"), "--today", "2026-11-25"]) == 0
    inactive_part, events_part = capsys.readouterr().out.split("Copilot events:")
    assert inactive_part.split()[-3:] == ["jonas-dyk", "ketut-bali", "sofus-reef"]
    assert "4  copilot.cfb_seat_assignment_created" in events_part
