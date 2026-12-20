"""
Project entry point: print the active configuration.

Usage (from the project root, with the virtual environment active)::

    python main.py

This file is implemented and safe to run: it only reads ``src.config``. It
does not create the database, download data, or contact the network. The
real work lives in ``scripts/`` (see README.md).
"""

from src import __version__, config


def main() -> int:
    """Print the configured paths and settings, then point to the scripts."""
    end_season = config.END_SEASON or "auto (current season)"
    print(f"nba-live-prob {__version__}")
    print(f"  Project root       : {config.PROJECT_ROOT}")
    print(f"  Database           : {config.DATABASE_PATH}")
    print(f"  Database exists    : {config.DATABASE_PATH.is_file()}")
    print(f"  Seasons            : {config.START_SEASON} to {end_season}")
    print(f"  Season types       : {', '.join(config.SEASON_TYPES)}")
    print(f"  Offline mode       : {config.OFFLINE_MODE}")
    print(f"  Random seed        : {config.RANDOM_SEED}")
    print(f"  Monte Carlo runs   : {config.N_SIMULATIONS:,}")
    print()
    print("Next step: python -m scripts.initialize_database  (after implementing it)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
