<!--
Example only - Copilot does not read this file here.
Copy it to .github/copilot-instructions.md in this folder (sample-project/), drop ".example", and adapt the rules.
Keep it short: 5-8 rules Copilot should follow in every chat and agent run. Delete this comment when you copy it.
-->

# divelog - instructions for Copilot

- divelog is a small Python 3.11 command-line tool for a dive log. Use only the standard library; do not add
  dependencies.
- Put type hints on public functions. `Dive` in `divelog/models.py` is the only data model - do not create others.
- New code gets pytest tests in `tests/`. Never change an existing test to make it pass; fix the code instead.
- Names, comments and docstrings are in English.
- Invalid input raises `ValueError` with a message that says what was wrong and which value caused it.
- Run `python -m pytest` before you say a task is done, and say what the result was.
- <Add one or two rules of your own - what do you always have to tell Copilot?>
