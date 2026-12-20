"""
Download player and team game logs.

Game logs are the backbone of the database: one row per player per game
(or per team per game) with the traditional box-score line. The team logs
also define the ``games`` table, because every game produces exactly two
team rows (home and away).

Endpoints (verified against nba_api 1.12.0, see docs/api_reference.md)
-----------------------------------------------------------------------
``nba_api.stats.endpoints.leaguegamelog.LeagueGameLog``
    Whole-league logs for one season in a single request.
    ``player_or_team_abbreviation='P'`` returns player rows, ``'T'`` team
    rows. Preferred for the historical backfill.
``nba_api.stats.endpoints.playergamelogs.PlayerGameLogs``
    Player logs with date filters (``date_from_nullable``,
    ``date_to_nullable``). Preferred for incremental updates.
"""

from pathlib import Path

import pandas as pd

from src.config import RAW_GAME_LOGS_DIR


def fetch_player_game_logs(
    season: str,
    season_type: str = "Regular Season",
) -> pd.DataFrame:
    """
    Retrieve individual NBA player game logs for a season.

    Parameters
    ----------
    season : str
        NBA season formatted as '2025-26'.
    season_type : str
        Competition type to retrieve: 'Regular Season', 'Playoffs',
        'Pre Season', or 'PlayIn'.

    Returns
    -------
    pd.DataFrame
        A dataframe containing individual player game logs, one row per
        player per game, with the raw API column names (``PLAYER_ID``,
        ``GAME_ID``, ``MATCHUP``, ``MIN``, ``PTS``, ...).

    Raises
    ------
    ValueError
        If ``season`` or ``season_type`` is malformed.
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.
    requests.exceptions.RequestException
        If the request still fails after the configured retries.

    Notes
    -----
    Intended data source:
    ``nba_api.stats.endpoints.leaguegamelog.LeagueGameLog`` with
    ``player_or_team_abbreviation='P'``, ``season=season``,
    ``season_type_all_star=season_type``.

    The installed nba_api documents only the team-mode columns for this
    endpoint. Confirm the player-mode columns (expected to add
    ``PLAYER_ID`` and ``PLAYER_NAME``) on your first real response.

    ``GAME_ID`` must stay a string. Check ``df["GAME_ID"].dtype`` after
    ``get_data_frames()`` and confirm the leading zeros are present.

    TODO
    ----
    1. Investigate the endpoint documentation.
    2. Determine the appropriate request parameters.
    3. Retrieve the requested season.
    4. Convert the response into a dataframe.
    5. Validate the returned columns.
    """
    raise NotImplementedError("Implement game log retrieval.")


def fetch_team_game_logs(
    season: str,
    season_type: str = "Regular Season",
) -> pd.DataFrame:
    """
    Retrieve team game logs for a season (two rows per game).

    Parameters
    ----------
    season : str
        NBA season formatted as '2025-26'.
    season_type : str
        Competition type to retrieve.

    Returns
    -------
    pd.DataFrame
        One row per team per game with raw API columns: ``SEASON_ID``,
        ``TEAM_ID``, ``TEAM_ABBREVIATION``, ``GAME_ID``, ``GAME_DATE``,
        ``MATCHUP``, ``WL``, ``MIN``, counting stats, ``PLUS_MINUS``.

    Raises
    ------
    ValueError
        If ``season`` or ``season_type`` is malformed.
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.
    requests.exceptions.RequestException
        If the request still fails after retries.

    Notes
    -----
    Intended data source: ``LeagueGameLog`` with
    ``player_or_team_abbreviation='T'``.

    ``MATCHUP`` reads ``'BOS vs. NYK'`` for the home team and
    ``'NYK @ BOS'`` for the away team. That string is how home/away is
    determined when building the ``games`` table
    (``src.processing.transformation.build_games_table``).

    TODO
    ----
    1. Reuse the request logic from :func:`fetch_player_game_logs`.
    2. Confirm every ``GAME_ID`` appears exactly twice.
    """
    raise NotImplementedError("Implement team game log retrieval.")


def fetch_player_game_logs_by_date(
    date_from: str,
    date_to: str,
    season: str,
    season_type: str = "Regular Season",
) -> pd.DataFrame:
    """
    Retrieve player game logs within a date window (incremental updates).

    Parameters
    ----------
    date_from : str
        First date to include, 'YYYY-MM-DD'. Convert to the format the
        endpoint expects (historically 'MM/DD/YYYY'; verify).
    date_to : str
        Last date to include, 'YYYY-MM-DD'.
    season : str
        Season containing the window, e.g. '2025-26'.
    season_type : str
        Competition type.

    Returns
    -------
    pd.DataFrame
        Player game logs for games in ``[date_from, date_to]``.

    Raises
    ------
    ValueError
        If ``date_from`` is after ``date_to`` or a date is malformed.
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.
    requests.exceptions.RequestException
        If the request still fails after retries.

    Notes
    -----
    Intended data source:
    ``nba_api.stats.endpoints.playergamelogs.PlayerGameLogs`` with
    ``season_nullable``, ``season_type_nullable``, ``date_from_nullable``,
    ``date_to_nullable``.

    Its columns differ from LeagueGameLog (``SEASON_YEAR`` instead of
    ``SEASON_ID``, extra ``*_RANK`` and fantasy columns). The cleaning step
    must map both shapes onto the same database columns.

    TODO
    ----
    1. Validate and convert the dates.
    2. Request the window.
    3. Compare the column set with LeagueGameLog's and document the mapping
       in ``src.schemas.API_TO_DB_COLUMNS``.
    """
    raise NotImplementedError("Implement date-window game log retrieval.")


def game_log_file_path(
    season: str,
    season_type: str,
    kind: str,
    raw_dir: Path = RAW_GAME_LOGS_DIR,
) -> Path:
    """
    Build the raw file path for one season of game logs.

    Parameters
    ----------
    season : str
        Season such as '2023-24'.
    season_type : str
        Competition type, e.g. 'Regular Season'.
    kind : str
        'player' or 'team'.
    raw_dir : Path
        Base folder, default ``data/raw/game_logs``.

    Returns
    -------
    Path
        For example
        ``data/raw/game_logs/player_2023-24_regular_season.parquet``.

    Raises
    ------
    ValueError
        If ``kind`` is not 'player' or 'team'.

    TODO
    ----
    1. Slugify ``season_type`` (lowercase, spaces to underscores).
    2. Use ``config.TABULAR_FILE_FORMAT`` for the extension.
    """
    raise NotImplementedError("Implement game_log_file_path.")


def save_raw_game_logs(
    df: pd.DataFrame,
    season: str,
    season_type: str,
    kind: str,
    overwrite: bool = False,
) -> Path:
    """
    Save an unmodified game-log response to ``data/raw/game_logs``.

    Parameters
    ----------
    df : pd.DataFrame
        Exactly what the fetch function returned.
    season : str
        Season of the data.
    season_type : str
        Competition type of the data.
    kind : str
        'player' or 'team'.
    overwrite : bool
        If False, refuse to replace an existing file.

    Returns
    -------
    Path
        Location of the written file.

    Raises
    ------
    FileExistsError
        If the file exists and ``overwrite`` is False.

    TODO
    ----
    1. Build the path with :func:`game_log_file_path`.
    2. Write with ``src.utils.file_manager.save_dataframe``.
    """
    raise NotImplementedError("Implement save_raw_game_logs.")


def load_raw_game_logs(season: str, season_type: str, kind: str) -> pd.DataFrame:
    """
    Load a previously saved raw game-log file without contacting the API.

    Parameters
    ----------
    season : str
        Season of the data.
    season_type : str
        Competition type of the data.
    kind : str
        'player' or 'team'.

    Returns
    -------
    pd.DataFrame
        The raw dataframe as saved.

    Raises
    ------
    FileNotFoundError
        If the season has not been downloaded.

    TODO
    ----
    1. Build the path and read it with ``file_manager.load_dataframe``.
    2. Make sure ``GAME_ID`` is read back as a string.
    """
    raise NotImplementedError("Implement load_raw_game_logs.")
