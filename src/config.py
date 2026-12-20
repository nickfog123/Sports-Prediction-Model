"""
Centralized, editable configuration for nba-live-prob.

Every tunable constant used by the project lives in this module so that
experiments are reproducible and filesystem paths are never hardcoded
elsewhere. Change a default here, or override it per machine with an
environment variable in a local ``.env`` file (copy ``.env.example``).

Importing this module only reads environment variables and the optional
``.env`` file. It never creates directories, opens the database, or makes
network requests.

Notes
-----
All paths are built from ``PROJECT_ROOT`` with :class:`pathlib.Path`, so the
project works from any clone location. Relative paths given through
environment variables are resolved against ``PROJECT_ROOT``.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# Project root and environment
# ---------------------------------------------------------------------------

#: Absolute path of the repository root (the folder containing ``src/``).
PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent

# Values already set in the real environment take precedence over ``.env``.
load_dotenv(PROJECT_ROOT / ".env", override=False)


def _env_str(name: str, default: str) -> str:
    """Return an environment variable as a string, or ``default`` if unset."""
    value = os.getenv(name)
    return default if value is None or value.strip() == "" else value.strip()


def _env_int(name: str, default: int) -> int:
    """Return an environment variable parsed as ``int``, or ``default``."""
    return int(_env_str(name, str(default)))


def _env_float(name: str, default: float) -> float:
    """Return an environment variable parsed as ``float``, or ``default``."""
    return float(_env_str(name, str(default)))


def _env_bool(name: str, default: bool) -> bool:
    """
    Return an environment variable parsed as a boolean, or ``default``.

    Raises
    ------
    ValueError
        If the variable is set to something other than a recognized
        true/false spelling.
    """
    value = _env_str(name, str(default)).lower()
    if value in {"1", "true", "yes", "on"}:
        return True
    if value in {"0", "false", "no", "off"}:
        return False
    raise ValueError(f"Environment variable {name}={value!r} is not a boolean.")


def _env_path(name: str, default: Path) -> Path:
    """Return an environment variable as a path resolved against the root."""
    path = Path(_env_str(name, str(default)))
    return path if path.is_absolute() else PROJECT_ROOT / path


# ---------------------------------------------------------------------------
# Data directories
# ---------------------------------------------------------------------------

DATA_DIR: Path = PROJECT_ROOT / "data"

#: Untouched API responses. Treat everything in here as read-only.
RAW_DATA_DIR: Path = DATA_DIR / "raw"
RAW_GAME_LOGS_DIR: Path = RAW_DATA_DIR / "game_logs"
RAW_PLAY_BY_PLAY_DIR: Path = RAW_DATA_DIR / "play_by_play"
RAW_BOX_SCORES_DIR: Path = RAW_DATA_DIR / "box_scores"
RAW_ADVANCED_STATS_DIR: Path = RAW_DATA_DIR / "advanced_stats"

#: Cleaned, validated tables derived from raw data.
PROCESSED_DATA_DIR: Path = DATA_DIR / "processed"

#: Raw payloads captured while polling games in progress (provisional data).
LIVE_DATA_DIR: Path = DATA_DIR / "live"

#: Synthetic data for tests and offline development. Never real statistics.
MOCK_DATA_DIR: Path = DATA_DIR / "mock"

BACKUP_DIR: Path = DATA_DIR / "backups"
DATABASE_DIR: Path = DATA_DIR / "database"

#: SQLite database file. Override with NBA_DATABASE_PATH (e.g. for testing).
DATABASE_PATH: Path = _env_path("NBA_DATABASE_PATH", DATABASE_DIR / "nba.db")

#: SQL file containing the CREATE TABLE / CREATE INDEX statements.
SCHEMA_PATH: Path = PROJECT_ROOT / "src" / "database" / "schema.sql"

# ---------------------------------------------------------------------------
# Output directories
# ---------------------------------------------------------------------------

LOG_DIR: Path = PROJECT_ROOT / "logs"
LOG_FILE: Path = LOG_DIR / "nba_live_prob.log"
SAVED_MODELS_DIR: Path = PROJECT_ROOT / "saved_models"
RESULTS_DIR: Path = PROJECT_ROOT / "results"
PREDICTIONS_DIR: Path = RESULTS_DIR / "predictions"
BACKTESTS_DIR: Path = RESULTS_DIR / "backtests"
FIGURES_DIR: Path = RESULTS_DIR / "figures"

#: Every directory the project expects. Used by
#: ``src.utils.file_manager.ensure_directories``; importing creates nothing.
PROJECT_DIRECTORIES: tuple[Path, ...] = (
    RAW_GAME_LOGS_DIR,
    RAW_PLAY_BY_PLAY_DIR,
    RAW_BOX_SCORES_DIR,
    RAW_ADVANCED_STATS_DIR,
    PROCESSED_DATA_DIR,
    LIVE_DATA_DIR,
    MOCK_DATA_DIR,
    BACKUP_DIR,
    DATABASE_DIR,
    LOG_DIR,
    SAVED_MODELS_DIR,
    PREDICTIONS_DIR,
    BACKTESTS_DIR,
    FIGURES_DIR,
)

#: File format for raw and processed tabular files ("parquet" or "csv").
TABULAR_FILE_FORMAT: str = _env_str("NBA_TABULAR_FILE_FORMAT", "parquet")

# ---------------------------------------------------------------------------
# Historical coverage
# ---------------------------------------------------------------------------

#: NBA league identifier used by stats.nba.com ("00" = NBA).
LEAGUE_ID: str = "00"

#: First season to download, formatted 'YYYY-YY'.
START_SEASON: str = _env_str("NBA_START_SEASON", "2016-17")

#: Last season to download. ``None`` means "determine automatically at run
#: time" with ``src.utils.time_utils.infer_current_season()``. It is resolved
#: lazily by the caller, never at import time.
END_SEASON: str | None = os.getenv("NBA_END_SEASON") or None

#: Competition types to collect by default. Values must match the strings
#: accepted by nba_api (see docs/api_reference.md).
SEASON_TYPES: tuple[str, ...] = ("Regular Season", "Playoffs")

# ---------------------------------------------------------------------------
# Network behaviour
# ---------------------------------------------------------------------------

#: Seconds to wait for a single HTTP response before giving up.
REQUEST_TIMEOUT_SECONDS: int = _env_int("NBA_REQUEST_TIMEOUT", 30)

#: Minimum pause between consecutive requests to stats.nba.com.
REQUEST_DELAY_SECONDS: float = _env_float("NBA_REQUEST_DELAY", 1.0)

#: Retry attempts for a failed request (0 disables retries).
MAX_RETRIES: int = _env_int("NBA_MAX_RETRIES", 3)

#: Seconds between polls of the live scoreboard / box scores.
LIVE_POLL_INTERVAL_SECONDS: int = _env_int("NBA_LIVE_POLL_INTERVAL", 30)

#: When True, any code path that would contact the network must raise
#: instead. Use it for offline development against local files.
OFFLINE_MODE: bool = _env_bool("NBA_OFFLINE_MODE", False)

# ---------------------------------------------------------------------------
# Reproducibility and simulation
# ---------------------------------------------------------------------------

#: Seed for every random number generator. Pass it explicitly; never rely
#: on global NumPy random state.
RANDOM_SEED: int = _env_int("NBA_RANDOM_SEED", 42)

#: Default number of Monte Carlo game simulations.
N_SIMULATIONS: int = _env_int("NBA_N_SIMULATIONS", 10_000)

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------

#: One of DEBUG, INFO, WARNING, ERROR, CRITICAL.
LOG_LEVEL: str = _env_str("NBA_LOG_LEVEL", "INFO").upper()
LOG_FORMAT: str = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
