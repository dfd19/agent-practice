# textkit

Small Python text utilities. Python 3.11+, no runtime dependencies.

## Commands
- Tests: `python -m pytest`
- Lint: `ruff check .`
- Format: `ruff format .` (CI runs `ruff format --check .`)

## Layout
- Code in `src/textkit/`, one module per feature.
- Export every public function from `src/textkit/__init__.py` and add it to `__all__`.
- Tests in `tests/`, one file per module.

## Rules
- Every public function has type hints and a one-line docstring.
- Do not add dependencies or change `pyproject.toml` unless the requirement says so.
- Do not change test files that a requirement supplies. You may add tests in a new file.
- Do not change code outside the requirement's scope.
- A task is done only when tests, lint and the format check all pass.
- If something is still unclear, choose the simplest reading, finish the work, and list each
  assumption in your final message. Do not stop to ask.