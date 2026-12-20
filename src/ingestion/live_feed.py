"""
Collect provisional data from games in progress.

The live endpoints are static JSON files on ``cdn.nba.com`` that the NBA
overwrites as a game progresses. They return nested dictionaries, not
tabular data sets, and they only ever show the *current* state. Anything
not captured while the game is on cannot be recovered from them later, so
every poll's raw payload is saved to ``data/live`` before parsing.

Endpoints (verified against nba_api 1.12.0)
-------------------------------------------
``nba_api.live.nba.endpoints.scoreboard.ScoreBoard()``
    Today's games: ``gameId``, ``gameStatus``, ``period``, ``gameClock``,
    team scores. URL ``scoreboard/todaysScoreboard_00.json``.
``nba_api.live.nba.endpoints.boxscore.BoxScore(game_id)``
    Current box score with per-player ``statistics``, ``starter``,
    ``oncourt``, ``played`` flags.
``nba_api.live.nba.endpoints.playbyplay.PlayByPlay(game_id)``
    Every action so far, with richer fields than PlayByPlayV3 (e.g.
    ``possession``, ``assistPersonId``, ``foulPersonalTotal``).

Notes
-----
Live statistics are provisional. They are written only to
``live_snapshots`` and never to ``player_game_logs``. Final numbers come
from the historical endpoints after the game ends (see ``updater``).

``gameStatus`` 3 means final (verified in the nba_api sample payload).
1 = not started and 2 = in progress are widely used but were not verified
offline.
"""

import sqlite3
from pathlib import Path
from typing import Any

import pandas as pd

from src.config import LIVE_DATA_DIR, LIVE_POLL_INTERVAL_SECONDS


def fetch_scoreboard() -> dict[str, Any]:
    """
    Retrieve today's live scoreboard.

    Returns
    -------
    dict
        The full payload from ``ScoreBoard().get_dict()``, with keys
        ``'meta'`` and ``'scoreboard'``.

    Raises
    ------
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.
    requests.exceptions.RequestException
        If the request still fails after retries.

    Notes
    -----
    "Today" is defined by the NBA's file, which rolls over on US Eastern
    time, not your local date.

    TODO
    ----
    1. Check offline mode.
    2. Request ``ScoreBoard`` and return ``get_dict()``.
    """
    raise NotImplementedError("Implement fetch_scoreboard.")


def fetch_live_box_score(game_id: str) -> dict[str, Any]:
    """
    Retrieve the current box score of one game.

    Parameters
    ----------
    game_id : str
        Ten-character game ID from the scoreboard.

    Returns
    -------
    dict
        Payload from ``BoxScore(game_id).get_dict()``; the useful part is
        under ``'game'`` (``homeTeam`` / ``awayTeam`` -> ``players``).

    Raises
    ------
    ValueError
        If ``game_id`` is malformed.
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.
    requests.exceptions.RequestException
        If the request fails (the file does not exist before tip-off).

    TODO
    ----
    1. Validate ``game_id``; check offline mode.
    2. Request and return the dict.
    """
    raise NotImplementedError("Implement fetch_live_box_score.")


def fetch_live_play_by_play(game_id: str) -> dict[str, Any]:
    """
    Retrieve all play-by-play actions so far in one game.

    Parameters
    ----------
    game_id : str
        Ten-character game ID.

    Returns
    -------
    dict
        Payload from ``PlayByPlay(game_id).get_dict()``; actions are under
        ``['game']['actions']``.

    Raises
    ------
    ValueError
        If ``game_id`` is malformed.
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.
    requests.exceptions.RequestException
        If the request fails.

    TODO
    ----
    1. Validate; check offline mode; request; return the dict.
    """
    raise NotImplementedError("Implement fetch_live_play_by_play.")


def save_live_payload(
    payload: dict[str, Any],
    kind: str,
    captured_at_utc: str,
    game_id: str | None = None,
    live_dir: Path = LIVE_DATA_DIR,
) -> Path:
    """
    Save one raw live payload as JSON before parsing it.

    Parameters
    ----------
    payload : dict
        Raw dictionary from a ``fetch_*`` function.
    kind : str
        'scoreboard', 'boxscore', or 'playbyplay'.
    captured_at_utc : str
        UTC timestamp of the request, ISO 8601.
    game_id : str, optional
        Required for 'boxscore' and 'playbyplay'.
    live_dir : Path
        Base folder, default ``data/live``.

    Returns
    -------
    Path
        For example
        ``data/live/2026-01-15/0022500601/boxscore_20260116T013000Z.json``.

    Raises
    ------
    ValueError
        If ``kind`` is unknown or ``game_id`` is missing when required.

    Notes
    -----
    Colons are not allowed in Windows file names, so format timestamps in
    file names as ``YYYYMMDDTHHMMSSZ``.

    TODO
    ----
    1. Build the path; create folders.
    2. Write with ``file_manager.save_json``.
    """
    raise NotImplementedError("Implement save_live_payload.")


def parse_scoreboard_games(scoreboard: dict[str, Any]) -> pd.DataFrame:
    """
    Flatten the scoreboard payload into one row per game.

    Parameters
    ----------
    scoreboard : dict
        Output of :func:`fetch_scoreboard`.

    Returns
    -------
    pd.DataFrame
        Columns: ``game_id``, ``game_status`` (int), ``game_status_text``,
        ``period``, ``game_clock``, ``home_team_id``, ``away_team_id``,
        ``home_score``, ``away_score``, ``game_time_utc``.

    Raises
    ------
    KeyError
        If the payload is missing expected keys.

    TODO
    ----
    1. Iterate ``scoreboard['scoreboard']['games']``.
    2. Pull the fields above into a list of dicts.
    """
    raise NotImplementedError("Implement parse_scoreboard_games.")


def parse_live_player_stats(
    box_score: dict[str, Any],
    captured_at_utc: str,
) -> pd.DataFrame:
    """
    Flatten a live box score into rows shaped like ``live_snapshots``.

    Parameters
    ----------
    box_score : dict
        Output of :func:`fetch_live_box_score`.
    captured_at_utc : str
        Timestamp to stamp on every row.

    Returns
    -------
    pd.DataFrame
        Columns from ``src.schemas.LIVE_SNAPSHOTS_COLUMNS`` (except
        ``snapshot_id``), one row per player on either roster.

    Raises
    ------
    KeyError
        If the payload is missing expected keys.

    Notes
    -----
    In the nba_api sample payload ``starter``, ``oncourt``, and ``played``
    are the strings '0' / '1', and ``minutes`` is an ISO 8601 duration such
    as 'PT25M01.00S'. Convert with ``src.utils.time_utils``.

    TODO
    ----
    1. Loop over home and away ``players``.
    2. Map ``statistics`` keys to snapshot columns.
    3. Add game-level fields (period, clock, score) to every row.
    """
    raise NotImplementedError("Implement parse_live_player_stats.")


def poll_live_games(
    conn: sqlite3.Connection,
    interval_seconds: int = LIVE_POLL_INTERVAL_SECONDS,
    max_iterations: int | None = None,
) -> None:
    """
    Repeatedly capture snapshots of every game in progress.

    Parameters
    ----------
    conn : sqlite3.Connection
        Open connection for writing ``games`` and ``live_snapshots``.
    interval_seconds : int
        Pause between polls.
    max_iterations : int, optional
        Stop after this many polls. None runs until no games remain live.

    Returns
    -------
    None

    Raises
    ------
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.

    Notes
    -----
    Must survive transient failures: log and continue on a failed request
    instead of exiting mid-game. Stop cleanly on ``KeyboardInterrupt``.

    TODO
    ----
    1. Fetch the scoreboard; find games with status 2.
    2. For each, fetch the box score, save the raw payload, parse, insert.
    3. Update ``games.status``; when a game turns final, mark it for the
       updater to download finalized statistics.
    4. Sleep ``interval_seconds``; repeat.
    """
    raise NotImplementedError("Implement poll_live_games.")
