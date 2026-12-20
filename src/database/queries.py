"""
Read-only query helpers.

Each function takes an open connection, runs one parameterized SELECT, and
returns a pandas DataFrame (or a small Python value). No function in this
module writes to the database.

Notes
-----
Two rules apply to every query:

1. Bind values with ``?`` placeholders, never with f-strings. Table and
   column names cannot be bound, so validate them against
   ``src.schemas.TABLE_NAMES`` / ``TABLE_COLUMNS`` before formatting.
2. Any query that feeds a model must support an information cutoff
   (``before_date``) and use a strict ``<`` comparison, so a prediction for
   a game on date *d* never sees statistics from date *d* or later.

References
----------
* ``pandas.read_sql_query``:
  https://pandas.pydata.org/docs/reference/api/pandas.read_sql_query.html
* SQLite query planner and indexes: https://www.sqlite.org/queryplanner.html
"""

import sqlite3

import pandas as pd


def get_player(conn: sqlite3.Connection, player_id: int) -> dict | None:
    """
    Fetch a single player's biographical record.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    player_id : int
        NBA ``PERSON_ID``.

    Returns
    -------
    dict or None
        Column name to value mapping for the player, or None if absent.

    Raises
    ------
    sqlite3.Error
        If the query fails.

    TODO
    ----
    1. ``SELECT * FROM players WHERE player_id = ?``.
    2. Convert the ``sqlite3.Row`` to ``dict`` or return None.
    """
    raise NotImplementedError("Implement get_player.")


def get_players(conn: sqlite3.Connection, active_only: bool = False) -> pd.DataFrame:
    """
    Fetch the players table.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    active_only : bool
        If True, return only rows with ``is_active = 1``.

    Returns
    -------
    pd.DataFrame
        Columns from ``src.schemas.PLAYERS_COLUMNS``.

    Raises
    ------
    sqlite3.Error
        If the query fails.

    TODO
    ----
    1. Build the SELECT with an optional WHERE clause.
    2. Run it with ``pd.read_sql_query``.
    """
    raise NotImplementedError("Implement get_players.")


def get_teams(conn: sqlite3.Connection) -> pd.DataFrame:
    """
    Fetch the teams table.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.

    Returns
    -------
    pd.DataFrame
        Columns from ``src.schemas.TEAMS_COLUMNS``, one row per franchise.

    Raises
    ------
    sqlite3.Error
        If the query fails.

    TODO
    ----
    1. ``SELECT * FROM teams ORDER BY team_id``.
    """
    raise NotImplementedError("Implement get_teams.")


def get_games(
    conn: sqlite3.Connection,
    season: str,
    season_type: str | None = None,
    status: str | None = None,
) -> pd.DataFrame:
    """
    Fetch games for a season, optionally filtered by type and status.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    season : str
        Season formatted as '2023-24'.
    season_type : str, optional
        For example 'Regular Season' or 'Playoffs'. None returns all types.
    status : str, optional
        One of ``src.schemas.GAME_STATUSES``. None returns all statuses.

    Returns
    -------
    pd.DataFrame
        Rows from ``games`` ordered by ``game_date`` then ``game_id``.
        ``game_id`` must remain a string column.

    Raises
    ------
    ValueError
        If ``status`` is not a valid game status.
    sqlite3.Error
        If the query fails.

    TODO
    ----
    1. Validate ``status``.
    2. Build WHERE clauses and a parameter list together.
    3. Pass ``dtype={"game_id": "string"}`` (or check the dtype afterwards)
       so IDs keep their leading zeros.
    """
    raise NotImplementedError("Implement get_games.")


def get_player_game_logs(
    conn: sqlite3.Connection,
    player_id: int,
    season: str | None = None,
    before_date: str | None = None,
) -> pd.DataFrame:
    """
    Fetch a player's finalized game logs, optionally up to a cutoff date.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    player_id : int
        NBA ``PERSON_ID``.
    season : str, optional
        Restrict to one season ('2023-24'). None returns the full career
        stored in the database.
    before_date : str, optional
        ISO date 'YYYY-MM-DD'. Only games with ``game_date < before_date``
        are returned. Use this for every model input.

    Returns
    -------
    pd.DataFrame
        Rows from ``player_game_logs`` ordered by ``game_date``. A traded
        player has rows with different ``team_id`` values.

    Raises
    ------
    sqlite3.Error
        If the query fails.

    Notes
    -----
    This reads only finalized statistics. Provisional in-game numbers live
    in ``live_snapshots`` and are fetched by :func:`get_live_snapshots`.

    TODO
    ----
    1. Build the SELECT with optional ``season`` and ``before_date`` filters.
    2. Use ``<`` (strict) for the date comparison.
    3. Order by ``game_date``.
    """
    raise NotImplementedError("Implement get_player_game_logs.")


def get_team_game_logs(
    conn: sqlite3.Connection,
    team_id: int,
    season: str | None = None,
    before_date: str | None = None,
) -> pd.DataFrame:
    """
    Fetch a team's finalized game logs, optionally up to a cutoff date.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    team_id : int
        NBA ``TEAM_ID``.
    season : str, optional
        Restrict to one season.
    before_date : str, optional
        ISO date; only games strictly before it are returned.

    Returns
    -------
    pd.DataFrame
        Rows from ``team_game_logs`` ordered by ``game_date``.

    Raises
    ------
    sqlite3.Error
        If the query fails.

    TODO
    ----
    1. Mirror :func:`get_player_game_logs` for the team table.
    """
    raise NotImplementedError("Implement get_team_game_logs.")


def get_existing_game_ids(
    conn: sqlite3.Connection,
    table: str,
    season: str | None = None,
) -> set[str]:
    """
    Return the game IDs that already have rows in a given table.

    Used by the updater to skip games that were already downloaded.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    table : str
        A table with a ``game_id`` column, e.g. 'player_game_logs' or
        'play_by_play'. Must be in ``src.schemas.TABLE_NAMES``.
    season : str, optional
        Restrict to games of one season (requires a join to ``games`` for
        tables without a ``season`` column).

    Returns
    -------
    set of str
        Distinct game IDs.

    Raises
    ------
    ValueError
        If ``table`` is not an allowed table name or has no ``game_id``.
    sqlite3.Error
        If the query fails.

    TODO
    ----
    1. Check ``table`` against the allow-list before formatting it into SQL.
    2. ``SELECT DISTINCT game_id``, joining ``games`` when filtering by
       season.
    3. Return a set of strings.
    """
    raise NotImplementedError("Implement get_existing_game_ids.")


def get_games_missing_data(
    conn: sqlite3.Connection,
    table: str,
    season: str,
    season_type: str | None = None,
) -> list[str]:
    """
    List final games that have no rows yet in a dependent table.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    table : str
        Dependent table, e.g. 'play_by_play' or 'player_advanced_stats'.
    season : str
        Season to inspect.
    season_type : str, optional
        Restrict to one competition type.

    Returns
    -------
    list of str
        Game IDs with ``status = 'final'`` in ``games`` and no matching rows
        in ``table``, ordered by game date.

    Raises
    ------
    ValueError
        If ``table`` is not an allowed table name.
    sqlite3.Error
        If the query fails.

    Notes
    -----
    A ``LEFT JOIN ... WHERE child.game_id IS NULL`` (anti-join) or
    ``NOT EXISTS`` subquery expresses "games without rows".

    TODO
    ----
    1. Validate ``table``.
    2. Write the anti-join.
    3. Return the IDs as a list of strings.
    """
    raise NotImplementedError("Implement get_games_missing_data.")


def get_latest_game_date(
    conn: sqlite3.Connection,
    season: str,
    season_type: str,
) -> str | None:
    """
    Return the most recent finalized game date stored for a season.

    The incremental updater requests only games after this date.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    season : str
        Season such as '2025-26'.
    season_type : str
        Competition type.

    Returns
    -------
    str or None
        ISO date 'YYYY-MM-DD', or None if no games are stored.

    Raises
    ------
    sqlite3.Error
        If the query fails.

    TODO
    ----
    1. ``SELECT MAX(game_date) FROM player_game_logs WHERE ...``.
    """
    raise NotImplementedError("Implement get_latest_game_date.")


def get_live_snapshots(
    conn: sqlite3.Connection,
    game_id: str,
    player_id: int | None = None,
) -> pd.DataFrame:
    """
    Fetch provisional in-game snapshots for one game.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    game_id : str
        Ten-character game ID.
    player_id : int, optional
        Restrict to one player.

    Returns
    -------
    pd.DataFrame
        Rows from ``live_snapshots`` ordered by ``captured_at_utc``.

    Raises
    ------
    sqlite3.Error
        If the query fails.

    TODO
    ----
    1. Build the SELECT with optional player filter.
    2. Order by capture time.
    """
    raise NotImplementedError("Implement get_live_snapshots.")


def get_predictions(
    conn: sqlite3.Connection,
    game_id: str | None = None,
    model_name: str | None = None,
    is_backtest: bool | None = None,
) -> pd.DataFrame:
    """
    Fetch stored predictions with optional filters.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    game_id : str, optional
        Restrict to one game.
    model_name : str, optional
        Restrict to one model.
    is_backtest : bool, optional
        True for backtest predictions, False for live ones, None for both.

    Returns
    -------
    pd.DataFrame
        Rows from ``predictions``.

    Raises
    ------
    sqlite3.Error
        If the query fails.

    TODO
    ----
    1. Build WHERE clauses from the non-None filters.
    """
    raise NotImplementedError("Implement get_predictions.")


def get_sync_history(
    conn: sqlite3.Connection,
    endpoint: str | None = None,
    limit: int = 50,
) -> pd.DataFrame:
    """
    Fetch the most recent synchronization records.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    endpoint : str, optional
        Restrict to one endpoint name, e.g. 'LeagueGameLog'.
    limit : int
        Maximum rows to return, newest first.

    Returns
    -------
    pd.DataFrame
        Rows from ``sync_history`` ordered by ``started_at_utc`` descending.

    Raises
    ------
    ValueError
        If ``limit`` is not positive.
    sqlite3.Error
        If the query fails.

    TODO
    ----
    1. Validate ``limit``; bind it as a parameter (``LIMIT ?``).
    """
    raise NotImplementedError("Implement get_sync_history.")
