"""
Database housekeeping: backups, integrity checks, and pruning.

Run these from scripts or a notebook, not automatically at import time.

References
----------
* Online backup API: https://docs.python.org/3/library/sqlite3.html#sqlite3.Connection.backup
* ``PRAGMA integrity_check`` / ``foreign_key_check``:
  https://www.sqlite.org/pragma.html
* ``VACUUM``: https://www.sqlite.org/lang_vacuum.html
"""

import sqlite3
from pathlib import Path

from src.config import BACKUP_DIR


def backup_database(
    conn: sqlite3.Connection,
    backup_dir: Path = BACKUP_DIR,
    label: str | None = None,
) -> Path:
    """
    Copy the live database to a timestamped backup file.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection to the source database.
    backup_dir : Path
        Destination folder, default ``data/backups``.
    label : str, optional
        Short tag added to the file name, e.g. 'before_2024_reload'.

    Returns
    -------
    Path
        Path of the new backup, e.g.
        ``data/backups/nba_20260115T031500Z_before_2024_reload.db``.

    Raises
    ------
    FileExistsError
        If a file with the generated name already exists.
    sqlite3.Error
        If the backup fails.

    Notes
    -----
    ``Connection.backup`` produces a consistent copy even while other
    connections are writing. Copying the ``.db`` file with ``shutil`` does
    not, especially in WAL mode.

    TODO
    ----
    1. Create ``backup_dir`` if needed.
    2. Build a UTC timestamped file name.
    3. Open a destination connection and call ``conn.backup(dest)``.
    4. Close the destination and return its path.
    """
    raise NotImplementedError("Implement backup_database.")


def check_integrity(conn: sqlite3.Connection) -> list[str]:
    """
    Run SQLite's structural and foreign-key integrity checks.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.

    Returns
    -------
    list of str
        Human-readable problems. An empty list means both checks passed.

    Raises
    ------
    sqlite3.Error
        If a PRAGMA cannot run.

    TODO
    ----
    1. Run ``PRAGMA integrity_check``; anything other than a single 'ok'
       row is a problem.
    2. Run ``PRAGMA foreign_key_check``; each returned row is an orphan.
    3. Format both into strings.
    """
    raise NotImplementedError("Implement check_integrity.")


def get_table_row_counts(conn: sqlite3.Connection) -> dict[str, int]:
    """
    Count rows in every project table.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.

    Returns
    -------
    dict of str to int
        Table name to row count, for the tables in
        ``src.schemas.TABLE_NAMES`` that exist.

    Raises
    ------
    sqlite3.Error
        If a count query fails.

    TODO
    ----
    1. Intersect ``TABLE_NAMES`` with ``connection.list_tables(conn)``.
    2. ``SELECT COUNT(*)`` for each (names come from the allow-list).
    """
    raise NotImplementedError("Implement get_table_row_counts.")


def prune_live_snapshots(
    conn: sqlite3.Connection,
    keep_final_games: bool = False,
) -> int:
    """
    Delete provisional snapshots for games that are now final.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    keep_final_games : bool
        If True, delete nothing and only return how many rows would go.
        Useful because snapshots of finished games are the raw material for
        evaluating live predictions.

    Returns
    -------
    int
        Number of rows deleted (or that would be deleted).

    Raises
    ------
    sqlite3.Error
        If the delete fails.

    Notes
    -----
    Back up first. Deleted snapshots cannot be re-downloaded: the live
    endpoints only serve the current state of a game.

    TODO
    ----
    1. Select snapshots whose ``game_id`` has ``status = 'final'``.
    2. Count, and delete unless ``keep_final_games`` is True.
    """
    raise NotImplementedError("Implement prune_live_snapshots.")


def vacuum_database(conn: sqlite3.Connection) -> None:
    """
    Rebuild the database file to reclaim space after large deletes.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection with no transaction in progress.

    Returns
    -------
    None

    Raises
    ------
    sqlite3.OperationalError
        If a transaction is open or another connection holds a lock.

    TODO
    ----
    1. Execute ``VACUUM``.
    """
    raise NotImplementedError("Implement vacuum_database.")
