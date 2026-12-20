"""
Orchestrate the full historical backfill.

This module contains no request or parsing logic of its own. It calls the
``fetch_*`` functions in the sibling modules, passes the results through
``src.processing`` (clean -> validate -> transform), and writes them with
``src.database.insert``, recording each step in ``sync_history``.

Recommended order for one season
--------------------------------
Foreign keys force parent rows to exist before child rows:

1. ``teams`` from the static list (once).
2. Team game logs -> ``games`` -> ``team_game_logs``.
3. Player game logs fetched; every ``PLAYER_ID`` in them inserted into
   ``players`` (at least ID and name).
4. ``player_game_logs``.
5. Later phases: box scores, advanced box scores, play-by-play.
"""

import sqlite3
from collections.abc import Sequence

import pandas as pd

from src.config import END_SEASON, SEASON_TYPES, START_SEASON


def download_season(
    conn: sqlite3.Connection,
    season: str,
    season_type: str = "Regular Season",
    use_cached_raw: bool = True,
) -> dict[str, int]:
    """
    Download, process, and store game logs for one season and type.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection. The function manages its own transaction per
        table so a failure leaves earlier tables intact.
    season : str
        Season formatted as '2023-24'.
    season_type : str
        Competition type.
    use_cached_raw : bool
        If True and a raw file already exists, load it instead of calling
        the API. Makes reprocessing free.

    Returns
    -------
    dict of str to int
        Rows written per table, e.g.
        ``{"games": 1230, "team_game_logs": 2460, "player_game_logs": ...}``.

    Raises
    ------
    ValueError
        If the season or season type is malformed.
    src.processing.validation.DataValidationError
        If downloaded data fails validation (nothing is inserted).

    TODO
    ----
    1. Fetch or load raw team logs; save raw if fetched.
    2. Fetch or load raw player logs; save raw if fetched.
    3. Clean, validate, and transform both.
    4. Build the games table from the team logs.
    5. Insert in foreign-key order: teams, players, games, team logs,
       player logs.
    6. Record a ``sync_history`` row per endpoint, including failures.
    """
    raise NotImplementedError("Implement download_season.")


def download_history(
    conn: sqlite3.Connection,
    start_season: str = START_SEASON,
    end_season: str | None = END_SEASON,
    season_types: Sequence[str] = SEASON_TYPES,
) -> pd.DataFrame:
    """
    Run :func:`download_season` for every season in a range.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    start_season : str
        First season, default ``config.START_SEASON`` ('2016-17').
    end_season : str, optional
        Last season. None means the current season from
        ``src.utils.time_utils.infer_current_season()``.
    season_types : Sequence of str
        Competition types to download for each season.

    Returns
    -------
    pd.DataFrame
        One row per (season, season_type) with rows written per table and a
        status column, suitable for printing as a summary.

    Raises
    ------
    ValueError
        If ``start_season`` is after ``end_season``.

    Notes
    -----
    One failed season should not stop the loop. Log it, record it in
    ``sync_history``, and continue.

    TODO
    ----
    1. Resolve ``end_season``.
    2. Build the list with ``time_utils.season_range``.
    3. Loop over seasons and types; collect summaries; catch per-season
       errors.
    """
    raise NotImplementedError("Implement download_history.")


def download_season_play_by_play(
    conn: sqlite3.Connection,
    season: str,
    season_type: str = "Regular Season",
) -> dict[str, int]:
    """
    Download and store play-by-play for every final game in a season.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection. ``games`` must already be populated.
    season : str
        Season formatted as '2023-24'.
    season_type : str
        Competition type.

    Returns
    -------
    dict of str to int
        ``{"downloaded": n, "skipped": n, "failed": n, "rows_written": n}``.

    Raises
    ------
    ValueError
        If no games are stored for the season.

    Notes
    -----
    Phase 5. Use ``queries.get_games_missing_data(conn, 'play_by_play', ...)``
    to find work, so the function resumes after interruptions.

    TODO
    ----
    1. List missing games.
    2. Call ``play_by_play.fetch_play_by_play_for_games``.
    3. Clean, transform, insert each saved file.
    """
    raise NotImplementedError("Implement download_season_play_by_play.")
