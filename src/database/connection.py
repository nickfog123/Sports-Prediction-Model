"""
SQLite connection management and schema initialization.

Every other database module receives an open :class:`sqlite3.Connection`
as its first argument instead of opening its own. That keeps transactions
explicit and lets tests pass an isolated temporary database.

Notes
-----
SQLite disables foreign-key enforcement by default and the setting is per
connection, so ``PRAGMA foreign_keys = ON`` must run on every new connection.

References
----------
* Python ``sqlite3`` module: https://docs.python.org/3/library/sqlite3.html
* SQLite PRAGMA reference: https://www.sqlite.org/pragma.html
* SQLite foreign keys: https://www.sqlite.org/foreignkeys.html
"""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from src.config import DATABASE_PATH, SCHEMA_PATH


def get_connection(
    db_path: Path = DATABASE_PATH,
    read_only: bool = False,
) -> sqlite3.Connection:
    """
    Open a configured connection to the SQLite database.

    Parameters
    ----------
    db_path : Path
        Location of the database file. Defaults to
        ``config.DATABASE_PATH`` (``data/database/nba.db``).
    read_only : bool
        If True, open the file in read-only mode so analysis code cannot
        modify it. A read-only open must fail if the file does not exist.

    Returns
    -------
    sqlite3.Connection
        An open connection with foreign keys enforced and rows accessible
        by column name.

    Raises
    ------
    FileNotFoundError
        If ``read_only`` is True and ``db_path`` does not exist.
    sqlite3.Error
        If SQLite cannot open the file.

    Notes
    -----
    A read-only connection uses a URI such as
    ``f"file:{db_path.as_posix()}?mode=ro"`` together with ``uri=True``.

    TODO
    ----
    1. If not read-only, create ``db_path.parent`` if it is missing.
    2. If read-only and the file is missing, raise FileNotFoundError.
    3. Call ``sqlite3.connect`` (with a URI when read-only).
    4. Set ``conn.row_factory = sqlite3.Row``.
    5. Call ``apply_pragmas(conn)``.
    6. Return the connection.
    """
    raise NotImplementedError("Implement get_connection.")


def apply_pragmas(conn: sqlite3.Connection) -> None:
    """
    Apply the per-connection PRAGMA settings the project relies on.

    Parameters
    ----------
    conn : sqlite3.Connection
        A freshly opened connection.

    Returns
    -------
    None

    Raises
    ------
    sqlite3.Error
        If a PRAGMA statement fails.

    Notes
    -----
    Suggested settings:

    * ``PRAGMA foreign_keys = ON`` (required; enforces relationships).
    * ``PRAGMA journal_mode = WAL`` (optional; lets a dashboard read while
      the live poller writes; creates ``-wal`` and ``-shm`` sidecar files).
    * ``PRAGMA synchronous = NORMAL`` (optional; reasonable with WAL).

    TODO
    ----
    1. Execute each PRAGMA.
    2. Read back ``PRAGMA foreign_keys`` and confirm it returns 1.
    """
    raise NotImplementedError("Implement apply_pragmas.")


@contextmanager
def managed_connection(
    db_path: Path = DATABASE_PATH,
    read_only: bool = False,
) -> Iterator[sqlite3.Connection]:
    """
    Yield a connection that commits on success and rolls back on error.

    Parameters
    ----------
    db_path : Path
        Location of the database file.
    read_only : bool
        Passed through to :func:`get_connection`.

    Yields
    ------
    sqlite3.Connection
        An open, configured connection.

    Raises
    ------
    sqlite3.Error
        Re-raised after rollback if any statement inside the block fails.

    Examples
    --------
    >>> with managed_connection() as conn:  # doctest: +SKIP
    ...     insert_players(conn, players_df)

    Notes
    -----
    ``with sqlite3.connect(...) as conn`` commits or rolls back but does not
    close the connection. This helper should do both.

    TODO
    ----
    1. Open a connection with :func:`get_connection`.
    2. ``yield`` it inside ``try``.
    3. Commit if the block finished; roll back and re-raise on exception.
    4. Close the connection in ``finally``.
    """
    raise NotImplementedError("Implement managed_connection.")
    yield  # pragma: no cover  (makes this function a generator)


def initialize_schema(
    conn: sqlite3.Connection,
    schema_path: Path = SCHEMA_PATH,
) -> None:
    """
    Create all tables and indexes by executing ``schema.sql``.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection to the target database.
    schema_path : Path
        Path to the SQL file. Defaults to ``src/database/schema.sql``.

    Returns
    -------
    None

    Raises
    ------
    FileNotFoundError
        If ``schema_path`` does not exist.
    sqlite3.Error
        If any statement in the script fails.

    Notes
    -----
    Write every statement in ``schema.sql`` as
    ``CREATE TABLE IF NOT EXISTS`` / ``CREATE INDEX IF NOT EXISTS`` so this
    function is idempotent and safe to run repeatedly.

    TODO
    ----
    1. Read the SQL file as UTF-8 text.
    2. Run it with ``conn.executescript``.
    3. Commit.
    """
    raise NotImplementedError("Implement initialize_schema.")


def database_exists(db_path: Path = DATABASE_PATH) -> bool:
    """
    Report whether the database file exists, without creating it.

    Parameters
    ----------
    db_path : Path
        Location of the database file.

    Returns
    -------
    bool
        True if the file exists and is a regular file.

    Notes
    -----
    ``sqlite3.connect`` silently creates missing files, so call this before
    connecting whenever creating a new file would be a mistake.

    TODO
    ----
    1. Return ``db_path.is_file()``.
    """
    raise NotImplementedError("Implement database_exists.")


def list_tables(conn: sqlite3.Connection) -> list[str]:
    """
    List the user tables present in the database.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.

    Returns
    -------
    list of str
        Table names in alphabetical order, excluding ``sqlite_*`` internals.

    Raises
    ------
    sqlite3.Error
        If the catalog query fails.

    Notes
    -----
    Query ``sqlite_schema`` (named ``sqlite_master`` in older SQLite
    versions) where ``type = 'table'``.

    TODO
    ----
    1. Select names from the schema catalog.
    2. Exclude names starting with ``sqlite_``.
    3. Return them sorted.
    """
    raise NotImplementedError("Implement list_tables.")
