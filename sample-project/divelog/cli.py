"""Command line interface: python -m divelog summary data/dives.csv"""

from __future__ import annotations

import argparse

from .parser import load_dives
from .stats import summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="divelog", description="Dive log tools")
    sub = parser.add_subparsers(dest="command", required=True)

    p_summary = sub.add_parser("summary", help="print statistics for a CSV export")
    p_summary.add_argument("csv_file")

    args = parser.parse_args(argv)
    if args.command == "summary":
        for key, value in summary(load_dives(args.csv_file)).items():
            print(f"{key}: {value}")
    return 0
