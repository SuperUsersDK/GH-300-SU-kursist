---
applyTo: "**/*.py"
---

<!--
Example only - Copilot does not read this file here.
Copy it to .github/instructions/python-review.instructions.md in this folder (sample-project/), drop ".example",
and adapt the rules. Commit and push it on the SAME branch as the pull request (add-report): code review reads
the instructions from the PR's head branch. The front matter (between the --- lines) says which files the rules
apply to. Delete this comment when you copy it.
-->

When reviewing Python code in this repository:

- Flag passwords, tokens and API keys in code - they belong in environment variables or a secret store.
- Flag shell commands built from strings (`os.system`, `subprocess` with `shell=True`) - pass an argument list.
- Flag a bare `except:` and `except Exception: pass` - errors must be handled or raised, not hidden.
- New public functions need type hints and a pytest test.
- <Add one to three rules of your own - what do you want every review to look for in this project?>
