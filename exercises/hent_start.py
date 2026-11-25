"""Copy an exercise's start/ files into the current folder (sample-project/).

Usage (from sample-project/):  python ../exercises/hent_start.py Ø01
Existing files are never overwritten - your own work is safe.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

EXERCISES = Path(__file__).resolve().parent


def find_exercise(name: str) -> Path:
    number = "".join(ch for ch in name if ch.isdigit()).zfill(2)
    matches = sorted(EXERCISES.glob(f"Ø{number}-*"))
    if not matches:
        raise SystemExit(f"Ingen øvelse Ø{number} i {EXERCISES}")
    return matches[0]


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    start = find_exercise(argv[0]) / "start"
    if not start.is_dir():
        print(f"{start.parent.name} har ingen startfiler - læs README.md i øvelsen.")
        return 0
    target = Path.cwd()
    if not (target / "divelog").is_dir():
        raise SystemExit("Kør scriptet fra sample-project/ (mappen med divelog/).")
    for source in sorted(p for p in start.rglob("*") if p.is_file() and "__pycache__" not in p.parts):
        destination = target / source.relative_to(start)
        if destination.exists():
            print(f"findes allerede, ikke kopieret: {destination.relative_to(target)}")
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
        print(f"kopieret: {destination.relative_to(target)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
