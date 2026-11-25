---
description: Add an option to a divelog CLI subcommand, with tests
agent: agent
---

Add the option `${input:option}` to the `${input:command}` subcommand in `divelog/cli.py`.

- Follow the existing argparse style in `cli.py`.
- Add pytest tests in `tests/` that cover the option, including an invalid value.
- Run `python -m pytest` and fix failures in the code, not in the tests.
