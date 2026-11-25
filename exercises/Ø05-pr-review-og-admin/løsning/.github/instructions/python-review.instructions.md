---
applyTo: "**/*.py"
---

When reviewing Python code in this repository:

- Flag secrets, tokens or passwords in code - they belong in environment variables or a secret store.
- Flag `os.system`, `subprocess` with `shell=True` and string-built shell commands - use argument lists.
- Flag bare `except:` and `except Exception: pass` - errors must be handled or raised.
- Flag mutable default arguments (`def f(items=[])`).
- Files must be opened with `with` and an explicit `encoding`.
- New public functions need type hints and a pytest test.
