"""
Download per-game traditional box scores.

Game logs already contain each player's box-score line, so traditional box
scores add two things the logs lack: players who were on the roster but did
not play (with the ``comment`` field, e.g. 'DNP - Coach's Decision'), and
starter / bench splits. Starters are needed to seed lineup reconstruction
from play-by-play.

Endpoint (verified against nba_api 1.12.0)
------------------------------------------
``nba_api.stats.endpoints.boxscoretraditionalv3.BoxScoreTraditionalV3``
    Data sets ``PlayerStats``, ``TeamStats``, ``TeamStarterBenchStats``.
    Columns are camelCase (``personId``, ``fieldGoalsMade``, ...).
"""

from collections.abc import Iterable
from pathlib import Path

import pandas as pd

from src.config import RAW_BOX_SCORES_DIR


def fetch_box_score_traditional(game_id: str) -> dict[str, pd.DataFrame]:
    """
    Retrieve the traditional box score for one game.

    Parameters
    ----------
    game_id : str
        Ten-character game ID, e.g. '0022300001'.

    Returns
    -------
    dict of str to pd.DataFrame
        Keys ``'PlayerStats'``, ``'TeamStats'``, ``'TeamStarterBenchStats'``
        mapped to the raw frames.

    Raises
    ------
    ValueError
        If ``game_id`` is malformed or the response has no player rows.
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.
    requests.exceptions.RequestException
        If the request still fails after retries.

    Notes
    -----
    Intended data source: ``BoxScoreTraditionalV3(game_id=game_id)``.
    Leave ``start_period``, ``end_period``, ``start_range``, ``end_range``,
    ``range_type`` at their defaults ('0') for the full game.

    ``minutes`` arrives as a string. Inspect real values to learn the format
    (e.g. 'MM:SS') before writing ``processing.cleaning.parse_minutes``.

    The V3 player frame has a ``position`` column that appears to be filled
    only for starters. Treat that as a hypothesis and verify it before using
    it to identify starters.

    TODO
    ----
    1. Validate ``game_id``; check offline mode.
    2. Request the endpoint.
    3. Map data-set names to frames (``get_data_frames()`` order matches
       ``expected_data``; confirm).
    4. Validate that both teams are present.
    """
    raise NotImplementedError("Implement fetch_box_score_traditional.")


def box_score_file_path(
    game_id: str,
    dataset: str,
    raw_dir: Path = RAW_BOX_SCORES_DIR,
) -> Path:
    """
    Build the raw file path for one data set of one game's box score.

    Parameters
    ----------
    game_id : str
        Ten-character game ID.
    dataset : str
        Data-set name, e.g. 'PlayerStats'.
    raw_dir : Path
        Base folder, default ``data/raw/box_scores``.

    Returns
    -------
    Path
        For example
        ``data/raw/box_scores/2023-24/0022300001_traditional_PlayerStats.parquet``.

    Notes
    -----
    One folder per season keeps directory listings manageable. Derive the
    season from the game ID (``game_id[3:5]`` is the season's start year).

    TODO
    ----
    1. Derive the season folder from ``game_id``.
    2. Assemble the file name.
    """
    raise NotImplementedError("Implement box_score_file_path.")


def save_raw_box_score(
    frames: dict[str, pd.DataFrame],
    game_id: str,
    overwrite: bool = False,
) -> list[Path]:
    """
    Save every data set of a traditional box score to disk.

    Parameters
    ----------
    frames : dict of str to pd.DataFrame
        Output of :func:`fetch_box_score_traditional`.
    game_id : str
        Ten-character game ID.
    overwrite : bool
        If False, refuse to replace existing files.

    Returns
    -------
    list of Path
        Written file paths.

    Raises
    ------
    FileExistsError
        If a file exists and ``overwrite`` is False.

    TODO
    ----
    1. Loop over the data sets and write each with ``file_manager``.
    """
    raise NotImplementedError("Implement save_raw_box_score.")


def fetch_box_scores_for_games(
    game_ids: Iterable[str],
    skip_existing: bool = True,
) -> list[str]:
    """
    Download and save traditional box scores for many games.

    Parameters
    ----------
    game_ids : Iterable of str
        Games to download.
    skip_existing : bool
        If True, skip games whose raw files already exist, so an
        interrupted run can resume.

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
    One request per game. A full 82-game regular season has 1,230 games,
    so it takes at least ``1230 * config.REQUEST_DELAY_SECONDS`` seconds.

    TODO
    ----
    1. Loop with ``tqdm``; skip existing files when asked.
    2. Fetch, save, and sleep between requests.
    3. Catch and record per-game failures; return them.
    """
    raise NotImplementedError("Implement fetch_box_scores_for_games.")
