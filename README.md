# nba-live-prob

Real-time NBA player performance forecasting with historical statistics,
live game data, Bayesian inference, stochastic processes, and Monte Carlo
simulation.

> **Status: project skeleton.** The architecture, configuration, database
> design, documentation, and development environment are in place. The data
> collection, modelling, and simulation logic is not implemented yet. See
> [Current implementation status](#current-implementation-status).

## Description

nba-live-prob aims to forecast the full probability distribution of an NBA
player's statistics (points, rebounds, assists, ...) before and during a
game. Forecasts are built from component models (minutes, pace, usage,
shooting efficiency, fouls, substitutions), combined by simulating the rest
of the game possession by possession thousands of times, and evaluated
against simple baselines, historical outcomes, and sportsbook markets.

## Research objectives

1. Build a reliable, reproducible database of NBA player and team
   statistics from 2016-17 onward, kept current automatically.
2. Reconstruct historical games from play-by-play (lineups, stints,
   possessions) so any past moment can be replayed without look-ahead.
3. Model the components of player production with Bayesian partial pooling
   and test each against simpler alternatives.
4. Simulate games as a stochastic process and produce calibrated joint
   distributions of player statistics.
5. Measure forecast quality with proper scoring rules, calibration checks,
   and walk-forward backtests, and compare with de-vigged market
   probabilities.

## Planned features

All of the following are **planned**, not yet working:

- Download historical player and team game logs, box scores, advanced
  stats, and play-by-play.
- Incremental daily database updates with backups and an audit log.
- Live game polling with provisional statistics stored separately from
  finalized data.
- Historical game reconstruction (lineups, player stints, possessions).
- Models of remaining minutes, substitutions, foul trouble, pace, usage,
  and shooting efficiency.
- Monte Carlo simulation (default 10,000 runs) of the remainder of a game.
- Probability distributions and over/under probabilities for player
  statistics.
- Walk-forward backtesting, calibration diagnostics, and historical replay.
- Sportsbook market comparison (analysis only).
- Interactive dashboard.

## Technology stack

| Purpose | Tools | Status |
|---|---|---|
| Language | Python 3.11+ (environment built with 3.14.8) | Installed |
| NBA data | nba_api 1.12.0 | Installed |
| Numerical / data | NumPy, pandas, SciPy, pyarrow | Installed |
| HTTP / utilities | requests, tqdm, python-dotenv | Installed |
| Storage | SQLite (standard library `sqlite3`), Parquet files | Available |
| Testing | pytest, pytest-cov | Installed |
| Notebooks / plots | Jupyter, ipykernel, matplotlib, seaborn | Installed |
| Lint / format | Ruff | Installed |

Future dependencies (not installed; add only when a roadmap phase needs
them): scikit-learn, numba, lightgbm, streamlit, plotly, duckdb, polars. See
`docs/architecture.md` for when each is expected.

## Installation (Windows)

Prerequisites: Python 3.11 or newer from https://www.python.org/ (check
with `py -0p` or `python --version`) and Git.

```powershell
# 1. Clone and enter the project
git clone https://github.com/nickfog123/Sports-Prediction-Model.git
cd Sports-Prediction-Model

# 2. Create the virtual environment (once)
py -3 -m venv .venv            # or: python -m venv .venv

# 3. Activate it (see the next section)
.\.venv\Scripts\Activate.ps1

# 4. Install dependencies into .venv only
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt   # runtime + development

# 5. Optional: local settings
Copy-Item .env.example .env

# 6. Check the setup
python main.py
pytest
ruff check .
```

`requirements.txt` holds runtime dependencies only;
`requirements-dev.txt` includes it and adds testing, notebook, and lint
tools.

## Virtual environment activation

| Shell | Command |
|---|---|
| PowerShell | `.\.venv\Scripts\Activate.ps1` |
| Command Prompt | `.venv\Scripts\activate.bat` |
| Git Bash | `source .venv/Scripts/activate` |
| Deactivate (any) | `deactivate` |

If PowerShell refuses to run the activation script ("running scripts is
disabled on this system"), allow local scripts for your user once:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

or for the current window only:
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`.

You can also skip activation and call the interpreter directly:
`.\.venv\Scripts\python.exe main.py`.

**Jupyter:** in Kiro / VS Code, open a notebook and pick the `.venv`
interpreter as the kernel. To use the browser interface instead, run
`jupyter lab` with `.venv` active.

## Running code

Run everything from the project root with `.venv` active.

| Command | What it does | Status |
|---|---|---|
| `python main.py` | Print the active configuration | Works |
| `python -m scripts.initialize_database` | Create the database from `schema.sql` | Stub |
| `python -m scripts.download_history` | Historical backfill | Stub |
| `python -m scripts.update_database` | Incremental update | Stub |
| `python -m scripts.monitor_live_games` | Live polling | Stub |
| `python -m scripts.run_simulation --game-id ...` | Simulate a game | Stub |
| `python -m scripts.run_backtest --start-date ... --end-date ...` | Backtest | Stub |
| `pytest` | Run tests (unfinished tests are skipped) | Works |
| `pytest --cov` | Tests with coverage | Works |
| `ruff check .` / `ruff format .` | Lint / format | Works |

Every script accepts `--help`. Use `python -m scripts.<name>` (not
`python scripts/<name>.py`) so that `from src...` imports resolve.

## Project directory overview

```
.kiro/steering/      Persistent instructions for the Kiro assistant
data/                All data (git-ignored except folder skeleton)
  raw/               Unmodified API responses (game_logs, play_by_play, box_scores, advanced_stats)
  processed/         Cleaned exports
  live/              Raw live-poll payloads (provisional)
  mock/              Synthetic data, clearly labelled
  backups/           Database backups
  database/          nba.db (SQLite)
src/
  config.py          All paths and tunable constants
  schemas.py         Table names, column contracts, ID formats
  database/          Connection, schema.sql, queries, inserts, maintenance
  ingestion/         Downloading (the only code that uses the network)
  processing/        Cleaning, validation, transformation, game reconstruction
  features/          Leakage-safe model inputs
  models/            Baselines and component models
  simulation/        Monte Carlo game simulation
  evaluation/        Backtesting, metrics, calibration, replay
  analytics/         Probabilities, correlation, uncertainty, odds math
  utils/             Logging, files, request helpers, time helpers
scripts/             Command-line entry points
notebooks/           Exploration and evaluation notebooks (01-05)
dashboard/           Future Streamlit dashboard
tests/               pytest suite (network blocked by default)
docs/                Architecture, database design, data dictionary, API reference,
                     methodology, roadmap
saved_models/        Fitted model parameters (git-ignored)
results/             Predictions, backtests, figures (git-ignored)
logs/                Run logs (git-ignored)
```

## Development phases

Detailed checklists: [`docs/development_roadmap.md`](docs/development_roadmap.md).

| Phase | Topic | Status |
|---|---|---|
| 1 | Environment and database initialization | Environment done; database not started |
| 2 | Historical player game log collection | Not started (current priority) |
| 3 | Incremental database updates | Not started |
| 4 | Live game data collection | Not started |
| 5 | Historical play-by-play collection | Not started |
| 6 | Historical game reconstruction | Not started |
| 7 | Exploratory statistical analysis | Not started |
| 8 | Feature engineering | Not started |
| 9 | Baseline prediction models | Not started |
| 10 | Bayesian statistical models | Not started |
| 11 | Monte Carlo simulation | Not started |
| 12 | Historical backtesting | Not started |
| 13 | Dashboard development | Not started |
| 14 | Performance optimization | Not started |

## Current implementation status

**Completed**

- Directory structure, `.gitignore`, `.env.example`, `pyproject.toml`
  (pytest, coverage, Ruff configuration).
- Virtual environment `.venv` with runtime and development dependencies.
- `src/config.py` (configuration with `.env` overrides), `src/schemas.py`
  (column contracts), `src/utils/logger.py` (logging), `main.py`.
- Argument parsing in every script.
- Function signatures, type hints, NumPy-style docstrings, and TODO lists
  for every module; every unfinished function raises `NotImplementedError`.
- Test suite skeleton: one import smoke test that passes; all other tests
  are skipped until their functions are implemented.
- Documentation in `docs/`, notebook outlines in `notebooks/`, Kiro
  steering files.

**Not implemented**

- All data collection, database operations, SQL schema statements,
  cleaning, validation, statistics, models, simulation, evaluation, and the
  dashboard.
- No NBA data has been downloaded and no database file exists.

## Documentation

- [Architecture](docs/architecture.md)
- [Database design](docs/database_design.md)
- [Data dictionary](docs/data_dictionary.md)
- [NBA API reference](docs/api_reference.md)
- [Mathematical methodology](docs/mathematical_methodology.md)
- [Development roadmap](docs/development_roadmap.md)

## Data and usage notes

Data is retrieved from NBA.com services through the community-maintained
`nba_api` package. Check NBA.com's terms of use before redistributing any
downloaded data; this repository does not include it.
