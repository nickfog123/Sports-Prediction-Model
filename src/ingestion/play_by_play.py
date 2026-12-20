"""
Download historical play-by-play data.

Play-by-play is the raw material for possessions, lineups, player stints,
and full game reconstruction (``src.processing``). It is also the largest
data set in the project, so downloads must be resumable.

Endpoint (verified against nba_api 1.12.0)
------------------------------------------
``nba_api.stats.endpoints.playbyplayv3.PlayByPlayV3``
    Parameters ``game_id``, ``start_period``, ``end_period``.
    Data sets ``PlayByPlay`` and ``AvailableVideo``. ``PlayByPlay`` columns:
    ``gameId``, ``actionNumber``, ``clock``, ``period``, ``teamId``,
    ``teamTricode``, ``personId``, ``playerName``, ``playerNameI``,
    ``xLegacy``, ``yLegacy``, ``shotDistance``, ``shotResult``,
    ``isFieldGoal``, ``scoreHome``, ``scoreAway``, ``pointsTotal``,
    ``location``, ``description``, ``actionType``, ``subType``,
    ``videoAvailable``, ``actionId``.

Notes
-----
Open questions to answer on real data before writing the processing code:

* Is ``actionNumber`` unique within a game? (The proposed primary key is
  ``(game_id, action_number)``; fall back to ``actionId`` if not.)
* How are substitutions represented: one row naming both players, or two
  rows (in / out)? V3 has a single ``personId`` column.
* Are ``scoreHome`` / ``scoreAway`` filled on every row or only on scoring
  rows (empty strings elsewhere)?
* What ``clock`` format is used (ISO 8601 duration such as 'PT11M45.00S')?
"""

from collections.abc import Iterable
from pathlib import Path

import pandas as pd

from src.config import RAW_PLAY_BY_PLAY_DIR


def fetch_play_by_play(game_id: str) -> pd.DataFrame:
    """
    Retrieve the complete play-by-play log for one game.

    Parameters
    ----------
    game_id : str
        Ten-character game ID, e.g. '0022300001'.

    Returns
    -------
    pd.DataFrame
        Raw ``PlayByPlay`` rows in API order (camelCase columns listed in
        the module docstring).

    Raises
    ------
    ValueError
        If ``game_id`` is malformed or the response has no actions.
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.
    requests.exceptions.RequestException
        If the request still fails after retries.

    Notes
    -----
    Intended data source: ``PlayByPlayV3(game_id=game_id)`` with the
    default ``start_period='0'`` / ``end_period='0'`` (all periods; verify).

    TODO
    ----
    1. Validate ``game_id``; check offline mode.
    2. Request the endpoint through ``api_helpers.call_with_retries``.
    3. Select the ``PlayByPlay`` data set.
    4. Check that ``gameId`` matches the request and that periods 1-4 are
       all present.
    """
    raise NotImplementedError("Implement fetch_play_by_play.")


def play_by_play_file_path(game_id: str, raw_dir: Path = RAW_PLAY_BY_PLAY_DIR) -> Path:
    """
    Build the raw file path for one game's play-by-play.

    Parameters
    ----------
    game_id : str
        Ten-character game ID.
    raw_dir : Path
        Base folder, default ``data/raw/play_by_play``.

    Returns
    -------
    Path
        For example ``data/raw/play_by_play/2023-24/0022300001.parquet``.

    TODO
    ----
    1. Derive the season folder from the game ID.
    2. Use ``config.TABULAR_FILE_FORMAT`` for the extension.
    """
    raise NotImplementedError("Implement play_by_play_file_path.")


def save_raw_play_by_play(
    df: pd.DataFrame,
    game_id: str,
    overwrite: bool = False,
) -> Path:
    """
    Save one game's unmodified play-by-play to disk.

    Parameters
    ----------
    df : pd.DataFrame
        Output of :func:`fetch_play_by_play`.
    game_id : str
        Ten-character game ID.
    overwrite : bool
        If False, refuse to replace an existing file.

    Returns
    -------
    Path
        Written file path.

    Raises
    ------
    FileExistsError
        If the file exists and ``overwrite`` is False.

    TODO
    ----
    1. Build the path, create the season folder, write the file.
    """
    raise NotImplementedError("Implement save_raw_play_by_play.")


def load_raw_play_by_play(game_id: str) -> pd.DataFrame:
    """
    Load one game's saved play-by-play without contacting the API.

    Parameters
    ----------
    game_id : str
        Ten-character game ID.

    Returns
    -------
    pd.DataFrame
        Raw play-by-play as saved.

    Raises
    ------
    FileNotFoundError
        If the game has not been downloaded.

    TODO
    ----
    1. Build the path and read it; keep ``gameId`` as a string.
    """
    raise NotImplementedError("Implement load_raw_play_by_play.")


def fetch_play_by_play_for_games(
    game_ids: Iterable[str],
    skip_existing: bool = True,
) -> list[str]:
    """
    Download and save play-by-play for many games, resumably.

    Parameters
    ----------
    game_ids : Iterable of str
        Games to download.
    skip_existing : bool
        If True, skip games whose raw file already exists.

    Returns
    -------
    list of str
        Game IDs that failed after all retries.

    Raises
    ------
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.

    Notes
    -----
    Record one ``sync_history`` row per game (or per batch) so a failed
    game can be retried later without re-downloading the rest.

    TODO
    ----
    1. Loop with ``tqdm``.
    2. Skip, fetch, save, sleep.
    3. Collect failures and return them.
    """
    raise NotImplementedError("Implement fetch_play_by_play_for_games.")
