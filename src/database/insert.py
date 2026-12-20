"""
Write validated DataFrames into SQLite.

Every table gets a thin, explicitly named wrapper (``insert_players``,
``insert_player_game_logs``, ...) that checks the columns and then calls the
single generic :func:`upsert_dataframe`. Keeping the SQL in one place means
the conflict-handling logic is written and tested once.

Notes
-----
Inputs are expected to be *already cleaned and validated* by
``src.processing``. This module does not repair data; it refuses bad data.

Upserts use SQLite's ``INSERT ... ON CONFLICT (...) DO UPDATE SET ...``
syntax (SQLite >= 3.24), keyed on ``src.schemas.NATURAL_KEYS``. Re-running a
download therefore updates rows instead of duplicating them.

Callers own the transaction: wrap calls in
``src.database.connection.managed_connection`` so a failure part-way through
a season rolls back cleanly.

References
----------
* SQLite UPSERT: https://www.sqlite.org/lang_upsert.html
* ``sqlite3.Cursor.executemany``:
  https://docs.python.org/3/library/sqlite3.html#sqlite3.Cursor.executemany
"""

import sqlite3
from collections.abc import Sequence

import pandas as pd


def upsert_dataframe(
    conn: sqlite3.Connection,
    table: str,
    df: pd.DataFrame,
    conflict_columns: Sequence[str],
    update_columns: Sequence[str] | None = None,
) -> int:
    """
    Insert rows, updating existing rows that share the same natural key.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection. The caller commits.
    table : str
        Target table; must be in ``src.schemas.TABLE_NAMES``.
    df : pd.DataFrame
        Rows to write. Column names must be a subset of
        ``src.schemas.TABLE_COLUMNS[table]``.
    conflict_columns : Sequence[str]
        Columns of the UNIQUE or PRIMARY KEY constraint that defines a
        duplicate, usually ``src.schemas.NATURAL_KEYS[table]``.
    update_columns : Sequence[str], optional
        Columns to overwrite on conflict. None means every non-key column
        present in ``df``.

    Returns
    -------
    int
        Number of rows sent to the database.

    Raises
    ------
    ValueError
        If ``table`` is not allowed, ``df`` has unknown columns, or a
        conflict column is missing from ``df``.
    sqlite3.IntegrityError
        If a row violates a foreign key, NOT NULL, or CHECK constraint.

    Notes
    -----
    Convert pandas missing values (``NaN``, ``pd.NA``, ``NaT``) to ``None``
    before writing, otherwise SQLite stores the float NaN instead of NULL.

    TODO
    ----
    1. Validate ``table`` and the column names (identifiers cannot be bound
       as parameters, so this check is the SQL-injection guard).
    2. Return 0 early for an empty DataFrame.
    3. Build ``INSERT INTO t (cols) VALUES (?, ...) ON CONFLICT (keys)
       DO UPDATE SET col = excluded.col, ...``.
    4. Convert rows to tuples with missing values mapped to None.
    5. Run ``conn.executemany`` and return the row count.
    """
    raise NotImplementedError("Implement upsert_dataframe.")


def insert_players(conn: sqlite3.Connection, players: pd.DataFrame) -> int:
    """
    Upsert player biographical records.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    players : pd.DataFrame
        Cleaned rows with ``src.schemas.PLAYERS_COLUMNS``.

    Returns
    -------
    int
        Rows written.

    Raises
    ------
    ValueError
        If required columns are missing.
    sqlite3.IntegrityError
        On constraint violations.

    TODO
    ----
    1. Validate columns with ``src.processing.validation.validate_columns``.
    2. Delegate to :func:`upsert_dataframe` with ``NATURAL_KEYS['players']``.
    """
    raise NotImplementedError("Implement insert_players.")


def insert_teams(conn: sqlite3.Connection, teams: pd.DataFrame) -> int:
    """
    Upsert team records.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    teams : pd.DataFrame
        Cleaned rows with ``src.schemas.TEAMS_COLUMNS``.

    Returns
    -------
    int
        Rows written.

    Raises
    ------
    ValueError
        If required columns are missing.
    sqlite3.IntegrityError
        On constraint violations.

    TODO
    ----
    1. Validate columns, then delegate to :func:`upsert_dataframe`.
    """
    raise NotImplementedError("Implement insert_teams.")


def insert_games(conn: sqlite3.Connection, games: pd.DataFrame) -> int:
    """
    Upsert game records.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    games : pd.DataFrame
        Rows with ``src.schemas.GAMES_COLUMNS``. ``game_id`` must be a
        string column.

    Returns
    -------
    int
        Rows written.

    Raises
    ------
    ValueError
        If required columns are missing or ``game_id`` is not a string.
    sqlite3.IntegrityError
        If a team ID does not exist in ``teams``.

    Notes
    -----
    Insert teams before games and games before any per-game table, or the
    foreign-key checks fail.

    TODO
    ----
    1. Validate columns and the ``game_id`` dtype.
    2. Delegate to :func:`upsert_dataframe`.
    """
    raise NotImplementedError("Implement insert_games.")


def insert_player_game_logs(conn: sqlite3.Connection, logs: pd.DataFrame) -> int:
    """
    Upsert finalized player game logs.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    logs : pd.DataFrame
        Rows with ``src.schemas.PLAYER_GAME_LOGS_COLUMNS``.

    Returns
    -------
    int
        Rows written.

    Raises
    ------
    ValueError
        If required columns are missing or a game is not final.
    sqlite3.IntegrityError
        If a referenced game, player, or team is missing.

    Notes
    -----
    Only finalized statistics belong here. In-progress numbers go to
    ``live_snapshots`` via :func:`insert_live_snapshots`.

    TODO
    ----
    1. Validate columns.
    2. Optionally confirm every ``game_id`` has ``status = 'final'``.
    3. Delegate to :func:`upsert_dataframe`.
    """
    raise NotImplementedError("Implement insert_player_game_logs.")


def insert_team_game_logs(conn: sqlite3.Connection, logs: pd.DataFrame) -> int:
    """
    Upsert finalized team game logs.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    logs : pd.DataFrame
        Rows with ``src.schemas.TEAM_GAME_LOGS_COLUMNS``.

    Returns
    -------
    int
        Rows written.

    Raises
    ------
    ValueError
        If required columns are missing.
    sqlite3.IntegrityError
        On constraint violations.

    TODO
    ----
    1. Validate columns, then delegate to :func:`upsert_dataframe`.
    """
    raise NotImplementedError("Implement insert_team_game_logs.")


def insert_player_advanced_stats(
    conn: sqlite3.Connection,
    stats: pd.DataFrame,
) -> int:
    """
    Upsert per-game player advanced box score rows.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    stats : pd.DataFrame
        Rows with ``src.schemas.PLAYER_ADVANCED_STATS_COLUMNS``.

    Returns
    -------
    int
        Rows written.

    Raises
    ------
    ValueError
        If required columns are missing.
    sqlite3.IntegrityError
        On constraint violations.

    TODO
    ----
    1. Validate columns, then delegate to :func:`upsert_dataframe`.
    """
    raise NotImplementedError("Implement insert_player_advanced_stats.")


def insert_team_advanced_stats(
    conn: sqlite3.Connection,
    stats: pd.DataFrame,
) -> int:
    """
    Upsert per-game team advanced box score rows.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    stats : pd.DataFrame
        Rows with ``src.schemas.TEAM_ADVANCED_STATS_COLUMNS``.

    Returns
    -------
    int
        Rows written.

    Raises
    ------
    ValueError
        If required columns are missing.
    sqlite3.IntegrityError
        On constraint violations.

    TODO
    ----
    1. Validate columns, then delegate to :func:`upsert_dataframe`.
    """
    raise NotImplementedError("Implement insert_team_advanced_stats.")


def insert_play_by_play(conn: sqlite3.Connection, actions: pd.DataFrame) -> int:
    """
    Upsert play-by-play actions for one or more games.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    actions : pd.DataFrame
        Rows with ``src.schemas.PLAY_BY_PLAY_COLUMNS``.

    Returns
    -------
    int
        Rows written.

    Raises
    ------
    ValueError
        If required columns are missing or ``(game_id, action_number)`` is
        duplicated within the input.
    sqlite3.IntegrityError
        On constraint violations.

    Notes
    -----
    A season has roughly 1,230 regular-season games with several hundred
    actions each, so use ``executemany`` rather than one INSERT per row.

    TODO
    ----
    1. Validate columns and key uniqueness.
    2. Delegate to :func:`upsert_dataframe`.
    """
    raise NotImplementedError("Implement insert_play_by_play.")


def insert_player_stints(conn: sqlite3.Connection, stints: pd.DataFrame) -> int:
    """
    Write derived player stints, replacing earlier reconstructions.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    stints : pd.DataFrame
        Rows with ``src.schemas.PLAYER_STINTS_COLUMNS`` (``stint_id`` may be
        omitted; SQLite assigns it).

    Returns
    -------
    int
        Rows written.

    Raises
    ------
    ValueError
        If required columns are missing.
    sqlite3.IntegrityError
        On constraint violations.

    Notes
    -----
    Stints are derived data. When the reconstruction logic changes, delete
    the game's old stints and insert the new set in the same transaction.

    TODO
    ----
    1. Validate columns.
    2. Delete existing stints for the affected game IDs.
    3. Insert the new rows.
    """
    raise NotImplementedError("Implement insert_player_stints.")


def insert_possessions(conn: sqlite3.Connection, possessions: pd.DataFrame) -> int:
    """
    Write derived possessions, replacing earlier reconstructions.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    possessions : pd.DataFrame
        Rows with ``src.schemas.POSSESSIONS_COLUMNS``.

    Returns
    -------
    int
        Rows written.

    Raises
    ------
    ValueError
        If required columns are missing.
    sqlite3.IntegrityError
        On constraint violations.

    TODO
    ----
    1. Same delete-then-insert pattern as :func:`insert_player_stints`.
    """
    raise NotImplementedError("Implement insert_possessions.")


def insert_live_snapshots(conn: sqlite3.Connection, snapshot: pd.DataFrame) -> int:
    """
    Append one poll's worth of provisional in-game player statistics.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    snapshot : pd.DataFrame
        Rows with ``src.schemas.LIVE_SNAPSHOTS_COLUMNS`` sharing one
        ``captured_at_utc`` value.

    Returns
    -------
    int
        Rows written.

    Raises
    ------
    ValueError
        If required columns are missing or rows have different capture
        timestamps.
    sqlite3.IntegrityError
        If the game or a player is unknown (refresh ``players`` before a
        live session to include newly signed players).

    TODO
    ----
    1. Validate columns and the single capture timestamp.
    2. Insert, ignoring exact duplicates of ``(game_id, player_id,
       captured_at_utc)``.
    """
    raise NotImplementedError("Implement insert_live_snapshots.")


def insert_predictions(conn: sqlite3.Connection, predictions: pd.DataFrame) -> int:
    """
    Store model predictions together with their information cutoff.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    predictions : pd.DataFrame
        Rows with ``src.schemas.PREDICTIONS_COLUMNS``.

    Returns
    -------
    int
        Rows written.

    Raises
    ------
    ValueError
        If required columns are missing or any ``information_cutoff_utc`` is
        missing.
    sqlite3.IntegrityError
        On constraint violations.

    TODO
    ----
    1. Validate columns; reject rows without an information cutoff.
    2. Delegate to :func:`upsert_dataframe`.
    """
    raise NotImplementedError("Implement insert_predictions.")


def record_sync(
    conn: sqlite3.Connection,
    endpoint: str,
    status: str,
    started_at_utc: str,
    finished_at_utc: str | None = None,
    season: str | None = None,
    season_type: str | None = None,
    game_id: str | None = None,
    parameters_json: str | None = None,
    rows_received: int | None = None,
    rows_written: int | None = None,
    error_message: str | None = None,
) -> int:
    """
    Append one entry to ``sync_history``.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    endpoint : str
        nba_api endpoint class name, e.g. 'LeagueGameLog'.
    status : str
        One of ``src.schemas.SYNC_STATUSES``.
    started_at_utc : str
        UTC ISO 8601 timestamp when the request began.
    finished_at_utc : str, optional
        UTC ISO 8601 timestamp when processing ended.
    season, season_type, game_id : str, optional
        Scope of the request, whichever apply.
    parameters_json : str, optional
        JSON-encoded request parameters for exact reproduction.
    rows_received : int, optional
        Rows returned by the API.
    rows_written : int, optional
        Rows written to the database.
    error_message : str, optional
        Exception text when ``status`` is 'failed' or 'partial'.

    Returns
    -------
    int
        The new ``sync_id`` (``cursor.lastrowid``).

    Raises
    ------
    ValueError
        If ``status`` is not a valid sync status.
    sqlite3.Error
        If the insert fails.

    Notes
    -----
    Record failures too. A failed sync tells the updater what to retry.
    Store ``nba_api_version`` from
    ``src.utils.api_helpers.get_nba_api_version()``.

    TODO
    ----
    1. Validate ``status``.
    2. INSERT the row with bound parameters.
    3. Return ``cursor.lastrowid``.
    """
    raise NotImplementedError("Implement record_sync.")
