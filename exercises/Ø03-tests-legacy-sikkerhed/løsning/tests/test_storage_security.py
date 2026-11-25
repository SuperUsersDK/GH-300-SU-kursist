from datetime import datetime

from divelog.models import Dive
from divelog.storage import DiveStore


def make_store() -> DiveStore:
    store = DiveStore()
    for number, site in enumerate(["Kronborg Wall", "Kronborg Wall", "Shark's Cave", "Amed"], start=1):
        store.add(Dive(number, datetime(2026, 6, number, 10, 0), site, 20.0, 40))
    return store


def test_find_by_site():
    assert [d.number for d in make_store().find_by_site("Kronborg Wall")] == [1, 2]


def test_site_name_with_apostrophe():
    assert [d.number for d in make_store().find_by_site("Shark's Cave")] == [3]


def test_sql_injection_finds_nothing():
    assert make_store().find_by_site("x' OR '1'='1") == []


def test_count_by_site():
    assert make_store().count_by_site() == {"Kronborg Wall": 2, "Shark's Cave": 1, "Amed": 1}
