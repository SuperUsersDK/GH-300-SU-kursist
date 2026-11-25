import json
from datetime import datetime

import pytest

from divelog.cli import main
from divelog.export import dives_to_csv, dives_to_json
from divelog.models import Dive
from divelog.parser import parse_dives

DIVES = [
    Dive(1, datetime(2026, 6, 14, 9, 30), "Tulamben, USAT Liberty", 18.4, 52, 27.0, "Ketut"),
    Dive(9, datetime(2026, 8, 3, 9, 0), "Øresund Pipeline", 17.2, 48),
]


def test_json_is_a_list_of_objects_with_the_csv_field_names():
    data = json.loads(dives_to_json(DIVES))
    assert data[0] == {
        "number": 1,
        "start": "2026-06-14T09:30",
        "site": "Tulamben, USAT Liberty",
        "max_depth_m": 18.4,
        "duration_min": 52,
        "water_temp_c": 27.0,
        "buddy": "Ketut",
    }
    assert data[1]["water_temp_c"] is None
    assert data[1]["buddy"] is None


def test_json_keeps_non_ascii_and_is_indented():
    text = dives_to_json(DIVES)
    assert "Øresund" in text
    assert '\n  {' in text


def test_csv_round_trips_through_the_parser():
    assert parse_dives(dives_to_csv(DIVES)) == DIVES


@pytest.fixture
def csv_file(tmp_path):
    path = tmp_path / "dives.csv"
    path.write_text(
        "number,start,site,max_depth_m,duration_min,water_temp_c,buddy\n"
        '1,2026-06-14T09:30,"Tulamben, USAT Liberty",18.4,52,27.0,Ketut\n'
        "9,2026-08-03T09:00,Øresund Pipeline,17.2,48,,\n",
        encoding="utf-8",
    )
    return path


def test_cli_export_json_is_the_default(csv_file, capsys):
    assert main(["export", str(csv_file)]) == 0
    assert [d["number"] for d in json.loads(capsys.readouterr().out)] == [1, 9]


def test_cli_export_csv(csv_file, capsys):
    assert main(["export", str(csv_file), "--format", "csv"]) == 0
    assert parse_dives(capsys.readouterr().out) == DIVES


def test_cli_rejects_unknown_format(csv_file):
    with pytest.raises(SystemExit) as exc:
        main(["export", str(csv_file), "--format", "xml"])
    assert exc.value.code == 2


def test_cli_export_filters_by_site(csv_file, capsys):
    assert main(["export", str(csv_file), "--site", "Øresund Pipeline"]) == 0
    assert [d["number"] for d in json.loads(capsys.readouterr().out)] == [9]
