from scripts.split_by_year import split_by_year

CSV = (
    "number,start,site,max_depth_m,duration_min,water_temp_c,buddy\n"
    "1,2025-12-31T10:00,A,10,40,,\n"
    "2,2026-01-01T10:00,B,12,45,,\n"
    "3,2026-06-14T09:30,\"Tulamben, USAT Liberty\",18.4,52,27,Ketut\n"
)


def test_one_file_per_year_with_header(tmp_path):
    source = tmp_path / "dives.csv"
    source.write_text(CSV, encoding="utf-8")
    written = split_by_year(source, tmp_path / "out")
    assert sorted(written) == [2025, 2026]
    lines_2026 = written[2026].read_text(encoding="utf-8").splitlines()
    assert lines_2026[0].startswith("number,start,site")
    assert len(lines_2026) == 3
    assert '"Tulamben, USAT Liberty"' in lines_2026[2]
