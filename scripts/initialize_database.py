"""
Create the SQLite database and all tables from ``src/database/schema.sql``.

Usage (from the project root, with the virtual environment active)::

    python -m scripts.initialize_database
    python -m scripts.initialize_database --db-path data/database/test.db

Running it twice is safe once ``schema.sql`` uses ``IF NOT EXISTS``.
Argument parsing is implemented; the work in :func:`main` is yours.
"""

import argparse
from collections.abc import Sequence
from pathlib import Path

from src.config import DATABASE_PATH, SCHEMA_PATH


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument(
        "--db-path", type=Path, default=DATABASE_PATH, help="SQLite file to create."
    )
    parser.add_argument("--schema-path", type=Path, default=SCHEMA_PATH, help="SQL schema file.")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    """
    Initialize the database.

    Parameters
    ----------
    argv : Sequence of str, optional
        Command-line arguments (None reads ``sys.argv``).

    Returns
    -------
    int
        Process exit code (0 on success).

    TODO
    ----
    1. ``file_manager.ensure_directories()``.
    2. Open a connection with ``connection.get_connection(args.db_path)``.
    3. ``connection.initialize_schema(conn, args.schema_path)``.
    4. Print ``connection.list_tables(conn)`` and compare with
       ``src.schemas.TABLE_NAMES``.
    5. Populate ``teams`` from the static list (no network needed).
    """
    args = parse_args(argv)  # noqa: F841  (used once main is implemented)
    raise NotImplementedError("Implement scripts/initialize_database.py main().")


if __name__ == "__main__":
    raise SystemExit(main())
