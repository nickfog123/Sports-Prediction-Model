---
inclusion: always
---

# Development rules

## Priorities

Prioritize, in this order when they conflict: mathematical correctness,
readability, reproducibility, modularity, computational efficiency.

## Architecture

- Keep all data collection logic separate from prediction and simulation
  logic. `src/ingestion`, `src/processing`, and `src/database` never import
  from `src/features`, `src/models`, or `src/simulation`.
- Only `fetch_*` functions in `src/ingestion` contact the network. They
  check `config.OFFLINE_MODE` and go through `src/utils/api_helpers.py`.
- Importing any module must have no side effects: no network requests, no
  database creation, no directory creation.
- Save raw API responses to `data/raw/` before cleaning them.
- Prefer plain functions and simple data structures. Avoid unnecessary
  classes, abstract factories, deep inheritance, and enterprise patterns.

## Dependencies

- Do not introduce unnecessary dependencies. Use the standard library,
  NumPy, pandas, and SciPy first.
- Future dependencies (scikit-learn, numba, lightgbm, streamlit, plotly,
  duckdb, polars) are added only when a roadmap phase needs them, and only
  inside `.venv`.
- Never install packages globally or modify the system Python.

## Code conventions

- Python 3.11+, type hints on every function signature.
- NumPy-style docstrings with Parameters, Returns, Raises, Notes.
- Unfinished functions raise `NotImplementedError` and carry a TODO list.
- Filesystem paths use `pathlib.Path` and come from `src/config.py`. No
  absolute paths in code.
- Configuration constants live in `src/config.py`; secrets live in `.env`
  (git-ignored), never in code or logs.
- Column names come from `src/schemas.py`. Keep it in sync with
  `src/database/schema.sql` and `docs/database_design.md`.

## Data and SQL

- NBA player and team IDs are INTEGER and are the stable identifiers.
- Game IDs are TEXT (e.g. `'0022300001'`) to keep leading zeros. Check
  dtypes after every read.
- Use parameterized SQL (`?` placeholders). Table and column names come from
  the allow-lists in `src/schemas.py`.
- Back up the database before migrations or bulk deletes.

## Testing and tooling

- Run tests with `pytest` and lint with `ruff check .` from the project root
  inside the activated `.venv`.
- Unit tests run offline (sockets are blocked in `tests/conftest.py`) and use
  temporary databases.
- Unfinished tests are marked `@pytest.mark.skip`, never left passing
  vacuously.
- Do not push, publish, or connect to remote repositories unless asked.
