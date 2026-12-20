"""
Incremental database updates.

After the historical backfill, the database is kept current by requesting
only games played since the last successful sync, and by promoting games
from 'live' to 'final' once their official statistics are available.

Notes
-----
Recorded statistics are occasionally corrected after a game (stat
corrections). A rolling re-download window, e.g. the last 3 days on every
update, catches most of them. Upserts make re-downloading harmless.
"""

import sqlite3
from collections.abc import Sequence


def find_missing_game_dates(
    conn: sqlite3.Connection,
    season: str,
    season_type: str = "Regular Season",
    lookback_days: int = 3,
) -> tuple[str, str] | None:
    """
    Determine the date window that still needs to be downloaded.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    season : str
        Season being updated.
    season_type : str
        Competition type.
    lookback_days : int
        Days before the latest stored game to re-download, to pick up stat
        corrections.

    Returns
    -------
    tuple of (str, str) or None
        ``(date_from, date_to)`` as 'YYYY-MM-DD', or None if up to date.
        ``date_to`` is yesterday (US Eastern), because today's games are not
        final.

    Raises
    ------
    ValueError
        If ``lookback_days`` is negative.

    TODO
    ----
    1. ``queries.get_latest_game_date``.
    2. Subtract ``lookback_days``; clamp to the season start.
    3. Compute yesterday in US Eastern time with ``time_utils``.
    4. Return None if the window is empty.
    """
    raise NotImplementedError("Implement find_missing_game_dates.")


def update_game_logs(
    conn: sqlite3.Connection,
    season: str | None = None,
    season_type: str = "Regular Season",
) -> dict[str, int]:
    """
    Download and upsert game logs for the missing date window.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    season : str, optional
        Season to update. None means the current season.
    season_type : str
        Competition type.

    Returns
    -------
    dict of str to int
        Rows written per table.

    Raises
    ------
    src.processing.validation.DataValidationError
        If new data fails validation.

    TODO
    ----
    1. Get the window from :func:`find_missing_game_dates`.
    2. Fetch with ``game_logs.fetch_player_game_logs_by_date`` (and the team
       equivalent).
    3. Clean, validate, transform, upsert; record ``sync_history``.
    """
    raise NotImplementedError("Implement update_game_logs.")


def finalize_completed_games(conn: sqlite3.Connection) -> list[str]:
    """
    Promote games marked 'live' to 'final' once official stats exist.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.

    Returns
    -------
    list of str
        Game IDs whose status changed to 'final'.

    Notes
    -----
    This is the hand-off point between provisional and finalized data:
    ``live_snapshots`` rows stay as they are, and ``player_game_logs`` rows
    are inserted from the historical endpoint.

    TODO
    ----
    1. Select games with status 'live' (or 'scheduled' in the past).
    2. Check whether final logs are now available.
    3. Insert them and update ``games.status``.
    """
    raise NotImplementedError("Implement finalize_completed_games.")


def run_incremental_update(
    conn: sqlite3.Connection,
    seasons: Sequence[str] | None = None,
    include_play_by_play: bool = False,
) -> dict[str, int]:
    """
    Run every incremental update step in order.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection.
    seasons : Sequence of str, optional
        Seasons to update. None means the current season only.
    include_play_by_play : bool
        If True, also download play-by-play for newly final games.

    Returns
    -------
    dict of str to int
        Aggregated rows written per table.

    TODO
    ----
    1. Back up the database (``maintenance.backup_database``).
    2. :func:`update_game_logs` for each season and type.
    3. :func:`finalize_completed_games`.
    4. Optionally fetch play-by-play for new games.
    """
    raise NotImplementedError("Implement run_incremental_update.")
