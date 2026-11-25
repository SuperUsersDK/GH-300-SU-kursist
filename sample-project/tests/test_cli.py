from pathlib import Path

from divelog.cli import main

SAMPLE = Path(__file__).resolve().parents[1] / "data" / "dives.csv"


def test_summary_prints_statistics(capsys):
    assert main(["summary", str(SAMPLE)]) == 0
    out = capsys.readouterr().out
    assert "dives: 10" in out
    assert "max_depth_m: 30.0" in out
