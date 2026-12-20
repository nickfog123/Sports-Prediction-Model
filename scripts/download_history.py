"""
Download historical game logs into the database.

Usage (from the project root, with the virtual environment active)::

    python -m scripts.download_history --start-season 2016-17 --end-season 2016-17
    python -m scripts.download_history --season-type "Regular Season" --season-type Playoffs

Start with a single season. Inspect the result before downloading all of
them. Argument parsing is implemented; the work in :func:`main` is yours.
"""

import argparse
from collections.abc import Sequence

from src.config import END_SEASON, SEASON_TYPES, START_SEASON


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--start-season", default=START_SEASON, help="First season, e.g. 2016-17.")
    parser.add_argument(
        "--end-season",
        default=END_SEASON,
        help="Last season. Omit to use the current season.",
    )
    parser.add_argument(
        "--season-type",
        action="append",
        dest="season_types",
        help="Repeatable. Default: the values in config.SEASON_TYPES.",
    )
    parser.add_argument(
        "--use-cached-raw",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Reuse files in data/raw instead of re-requesting them.",
    )
    args = parser.parse_args(argv)
    if args.season_types is None:
        args.season_types = list(SEASON_TYPES)
    return args


def main(argv: Sequence[str] | None = None) -> int:
    """
    Run the historical backfill.

    Parameters
    ----------
    argv : Sequence of str, optional
        Command-line arguments.

    Returns
    -------
    int
        0 if every season succeeded, 1 otherwise.

    TODO
    ----
    1. Set up logging with ``get_logger(__name__, log_file=config.LOG_FILE)``.
    2. Open a connection.
    3. Call ``ingestion.historical.download_history``.
    4. Print the summary DataFrame; return 1 if any season failed.
    """
    args = parse_args(argv)  # noqa: F841  (used once main is implemented)
    raise NotImplementedError("Implement scripts/download_history.py main().")


if __name__ == "__main__":
    raise SystemExit(main())
