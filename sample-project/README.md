# divelog

A small dive log library and command line tool. It is the practice project for the GH-300 course: during the day
you use GitHub Copilot to extend it, test it, modernize it and review it.

```
divelog/
  models.py        Dive dataclass
  parser.py        read the CSV export from the dive computer app
  stats.py         statistics over a list of dives
  storage.py       SQLite storage
  legacy_units.py  unit conversion from the old desktop app
  cli.py           python -m divelog summary data/dives.csv
data/dives.csv     sample export
tests/             pytest tests
```

## Run it

Python 3.11 or newer. From this folder:

```
python -m divelog summary data/dives.csv
python -m pytest
```

The project has no runtime dependencies; the tests need `pytest` (see `../exercises/requirements.txt`).
