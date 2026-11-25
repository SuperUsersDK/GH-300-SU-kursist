"""Split a dive CSV export into one file per year: dives-2025.csv, dives-2026.csv, ...

Usage: python scripts/split_by_year.py data/dives.csv [--out OUTPUT_DIR]
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


def split_by_year(source: Path, out_dir: Path) -> dict[int, Path]:
    """Write one CSV per year (same header as the source) and return {year: path}."""
    with source.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        fieldnames = reader.fieldnames or []
        rows_by_year: dict[int, list[dict[str, str]]] = {}
        for row in reader:
            rows_by_year.setdefault(int(row["start"][:4]), []).append(row)

    out_dir.mkdir(parents=True, exist_ok=True)
    written = {}
    for year, rows in sorted(rows_by_year.items()):
        path = out_dir / f"dives-{year}.csv"
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        written[year] = path
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("source", type=Path)
    parser.add_argument("--out", type=Path, default=Path("."))
    args = parser.parse_args(argv)
    for year, path in split_by_year(args.source, args.out).items():
        print(f"{year}: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
