"""
Bring the database up to date with games played since the last sync.

Usage (from the project root, with the virtual environment active)::

    python -m scripts.update_database
    python -m scripts.update_database --season 2025-26 --include-play-by-play

Suitable for a daily Windows Task Scheduler job once it works reliably.
Argument parsing is implemented; the work in :func:`main` is yours.
"""

import argparse
from collections.abc import Sequence


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument(
        "--season",
        action="append",
        dest="seasons",
        help="Repeatable. Default: the current season.",
    )
    parser.add_argument(
        "--include-play-by-play",
        action="store_true",
        help="Also download play-by-play for newly final games.",
    )
    parser.add_argument(
        "--no-backup",
        action="store_true",
        help="Skip the pre-update database backup.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    """
    Run the incremental update.

    Parameters
    ----------
    argv : Sequence of str, optional
        Command-line arguments.

    Returns
    -------
    int
        Process exit code.

    TODO
    ----
    1. Open a connection; back up unless ``--no-backup``.
    2. ``ingestion.updater.run_incremental_update``.
    3. Log rows written per table.
    """
    args = parse_args(argv)  # noqa: F841  (used once main is implemented)
    raise NotImplementedError("Implement scripts/update_database.py main().")


if __name__ == "__main__":
    raise SystemExit(main())
