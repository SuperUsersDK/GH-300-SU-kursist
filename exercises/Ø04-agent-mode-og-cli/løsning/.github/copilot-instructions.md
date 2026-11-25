# divelog – instructions for Copilot

- Python 3.11+, standard library only. Do not add dependencies.
- Use type hints on all public functions and keep the `Dive` dataclass in `divelog/models.py` as the only model.
- New code gets pytest tests in `tests/`. Never change an existing test to make it pass - fix the code.
- Names, comments and docstrings are in English.
- Errors in input data raise `ValueError` with a message that says what was wrong.
- Run `python -m pytest` before you say a task is done.
