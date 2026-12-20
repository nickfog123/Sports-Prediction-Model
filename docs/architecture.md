# Architecture

## Goal

Forecast the full probability distribution of NBA player statistics, before
and during games, from historical data, live data, statistical component
models, and Monte Carlo simulation, and evaluate those forecasts honestly
against simple baselines and sportsbook markets.

## Layers and data flow

```
                 stats.nba.com            cdn.nba.com (live)
                       |                         |
          +------------v-------------------------v-----------+
          |  src/ingestion   fetch_*  ->  data/raw, data/live |   network only here
          +------------+-------------------------------------+
                       |
          +------------v-------------------+
          |  src/processing                |   pure functions
          |  clean -> validate -> transform|
          |  possessions, lineups, replay  |
          +------------+-------------------+
                       |
          +------------v-------------------+
          |  src/database   SQLite nba.db  |   single source of truth
          +------------+-------------------+
   ===================|================================  data / modeling boundary
          +------------v-------------------+
          |  src/features  (as_of cutoff)  |
          +------------+-------------------+
          |  src/models    fit_* / predict_*|
          +------------+-------------------+
          |  src/simulation  Monte Carlo    |
          +------------+-------------------+
          |  src/evaluation  src/analytics  |
          +------------+-------------------+
                       |
          +------------v-------------------+
          |  dashboard/   (read-only)      |
          +--------------------------------+
```

## Dependency rules

1. Imports point downward only. `ingestion`, `processing`, and `database`
   never import from `features`, `models`, `simulation`, `evaluation`, or
   `analytics`.
2. Only `src/ingestion/*.fetch_*` functions touch the network, always
   through `src/utils/api_helpers.py` (offline guard, delay, retries).
3. `src/processing` is pure: DataFrames in, DataFrames out. No I/O.
4. Database functions receive an open connection; they never open their
   own. The caller controls transactions.
5. Everything above the data/modeling boundary is reproducible from
   `data/raw` alone. Everything below it takes an explicit information
   cutoff and a seeded random generator.
6. Importing any module has no side effects (enforced by
   `tests/test_imports.py`).

## Module map

| Package | Responsibility | Status |
|---|---|---|
| `src/config.py` | All paths and tunable constants; `.env` overrides | Implemented |
| `src/schemas.py` | Table names, column tuples, natural keys, ID formats | Implemented (constants) |
| `src/utils/logger.py` | Logging setup | Implemented |
| `src/utils/*` (other) | Files, request discipline, time and season helpers | Stubs |
| `src/database` | Connection, schema, queries, inserts, maintenance | Stubs |
| `src/ingestion` | Fetch, save raw, orchestrate backfill and updates | Stubs |
| `src/processing` | Clean, validate, transform, reconstruct games | Stubs |
| `src/features` | Leakage-safe model inputs | Planned |
| `src/models` | Minutes, usage, shooting, pace, fouls, substitutions, baselines | Planned |
| `src/simulation` | Possession-level Monte Carlo | Planned |
| `src/evaluation` | Backtests, scoring rules, calibration, replay | Planned |
| `src/analytics` | Event probabilities, correlation, uncertainty, odds | Planned |
| `scripts/` | Command-line entry points (argument parsing implemented) | Stubs |
| `dashboard/` | Read-only UI (Streamlit, future dependency) | Planned |

## Storage layout

| Location | Contents | Mutability |
|---|---|---|
| `data/raw/game_logs/` | One file per (season, season type, player/team) | Write once |
| `data/raw/box_scores/<season>/` | One file per game and data set | Write once |
| `data/raw/advanced_stats/` | Advanced box scores, dashboards, shot charts | Write once |
| `data/raw/play_by_play/<season>/` | One file per game | Write once |
| `data/live/<date>/<game_id>/` | Raw JSON per poll | Write once |
| `data/processed/` | Optional cleaned exports (Parquet) | Rebuildable |
| `data/mock/` | Synthetic data, clearly labelled | Hand-made |
| `data/database/nba.db` | SQLite database | Upserted |
| `data/backups/` | Timestamped database copies | Write once |
| `saved_models/` | Fitted parameters | Versioned by name |
| `results/` | Predictions, backtests, figures | Regenerable |
| `logs/` | Run logs | Append |

All of these except the folder skeleton are git-ignored.

## Configuration

`src/config.py` defines every constant with a default. A local `.env` file
(template: `.env.example`) overrides them per machine. Code reads
`config.X`; it never reads environment variables directly or hardcodes
paths.

## Running code

Run everything from the project root with `.venv` active:

- `python main.py` prints the configuration (safe, no side effects).
- `python -m scripts.<name>` runs a script. The `-m` form puts the project
  root on `sys.path`, so `from src...` imports work without installing the
  project.
- `pytest` runs tests (`pyproject.toml` sets `pythonpath = ["."]`).
- Notebooks add the project root to `sys.path` in their first cell.

## Testing strategy

- Unit tests for pure functions with tiny literal inputs (`processing`,
  `utils/time_utils`, `analytics/odds_math`, `evaluation/metrics`).
- Database tests against a temporary file (`tmp_db_path` fixture).
- Ingestion tests with the nba_api endpoint replaced by a fake via
  `monkeypatch`; real-API tests only when marked `network`.
- Property tests for models and simulation (probabilities sum to one,
  same seed gives the same result, no future data changes a feature).

## Future dependencies

Not installed. Add them only when the listed phase needs them.

| Package | Likely use | Phase |
|---|---|---|
| scikit-learn | Regularized regression, cross-validation utilities | 9 |
| numba | JIT-compiling the possession loop | 14 |
| lightgbm | Gradient-boosted comparison models | 9-10 |
| streamlit | Dashboard | 13 |
| plotly | Interactive charts in the dashboard | 13 |
| duckdb | Fast analytical queries over Parquet / SQLite | 14 |
| polars | Faster DataFrame processing if pandas becomes a bottleneck | 14 |
