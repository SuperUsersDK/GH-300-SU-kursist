"""Command line interface: python -m divelog summary|export data/dives.csv"""

from __future__ import annotations

import argparse

from .export import dives_to_csv, dives_to_json
from .parser import load_dives
from .stats import summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="divelog", description="Dive log tools")
    sub = parser.add_subparsers(dest="command", required=True)

    p_summary = sub.add_parser("summary", help="print statistics for a CSV export")
    p_summary.add_argument("csv_file")

    p_export = sub.add_parser("export", help="print the dives as JSON or CSV")
    p_export.add_argument("csv_file")
    p_export.add_argument("--format", choices=["json", "csv"], default="json")
    p_export.add_argument("--site", help="only dives at this site")

    args = parser.parse_args(argv)
    dives = load_dives(args.csv_file)
    if args.command == "summary":
        for key, value in summary(dives).items():
            print(f"{key}: {value}")
    elif args.command == "export":
        if args.site:
            dives = [d for d in dives if d.site == args.site]
        print(dives_to_json(dives) if args.format == "json" else dives_to_csv(dives), end="")
    return 0
