"""
Download advanced box scores, season dashboards, and shot charts.

Endpoints (verified against nba_api 1.12.0)
-------------------------------------------
``nba_api.stats.endpoints.boxscoreadvancedv3.BoxScoreAdvancedV3``
    Per-game ratings, usage, pace, possessions (``PlayerStats``,
    ``TeamStats``). Feeds ``player_advanced_stats`` / ``team_advanced_stats``.
``nba_api.stats.endpoints.leaguedashplayerstats.LeagueDashPlayerStats``
    Season-to-date player aggregates.
``nba_api.stats.endpoints.leaguedashteamstats.LeagueDashTeamStats``
    Season-to-date team aggregates.
``nba_api.stats.endpoints.shotchartdetail.ShotChartDetail``
    Shot locations and outcomes.

Notes
-----
Leakage warning: a season dashboard requested today includes every game of
the season, including games *after* any historical prediction date. For
model inputs, either compute aggregates yourself from per-game rows with a
date cutoff, or pass ``date_to_nullable`` so the dashboard stops before the
prediction date.
"""

from pathlib import Path

import pandas as pd

from src.config import RAW_ADVANCED_STATS_DIR


def fetch_box_score_advanced(game_id: str) -> dict[str, pd.DataFrame]:
    """
    Retrieve the advanced box score for one game.

    Parameters
    ----------
    game_id : str
        Ten-character game ID.

    Returns
    -------
    dict of str to pd.DataFrame
        Keys ``'PlayerStats'`` and ``'TeamStats'``. Columns include
        ``offensiveRating``, ``defensiveRating``, ``netRating``,
        ``usagePercentage``, ``trueShootingPercentage``, ``pace``,
        ``possessions``, ``PIE``, plus ``estimated*`` variants.

    Raises
    ------
    ValueError
        If ``game_id`` is malformed or the response is empty.
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.
    requests.exceptions.RequestException
        If the request still fails after retries.

    Notes
    -----
    Intended data source: ``BoxScoreAdvancedV3(game_id=game_id)``.
    Percentages may be fractions (0.25) rather than percents (25.0); check
    real values and document the convention in docs/data_dictionary.md.

    TODO
    ----
    1. Mirror ``box_scores.fetch_box_score_traditional``.
    2. Record which ``estimated*`` columns you keep and why.
    """
    raise NotImplementedError("Implement fetch_box_score_advanced.")


def fetch_league_player_stats(
    season: str,
    season_type: str = "Regular Season",
    measure_type: str = "Advanced",
    per_mode: str = "PerGame",
    date_to: str | None = None,
) -> pd.DataFrame:
    """
    Retrieve league-wide season-to-date player aggregates.

    Parameters
    ----------
    season : str
        Season formatted as '2025-26'.
    season_type : str
        Competition type.
    measure_type : str
        'Base', 'Advanced', 'Misc', 'Four Factors', 'Scoring', 'Opponent',
        'Usage', or 'Defense' (values from nba_api 1.12.0).
    per_mode : str
        'Totals', 'PerGame', 'Per36', 'Per100Possessions', ...
    date_to : str, optional
        Last date to include, 'YYYY-MM-DD'. Set it to the day before a
        prediction date to get a leakage-free snapshot.

    Returns
    -------
    pd.DataFrame
        One row per player. A traded player appears once with combined
        numbers (verify), so ``TEAM_ID`` is not a reliable per-game team.

    Raises
    ------
    ValueError
        If ``measure_type`` or ``per_mode`` is not recognized.
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.
    requests.exceptions.RequestException
        If the request still fails after retries.

    Notes
    -----
    Intended data source: ``LeagueDashPlayerStats`` with ``season``,
    ``season_type_all_star``, ``measure_type_detailed_defense``,
    ``per_mode_detailed``, ``date_to_nullable``.

    The installed nba_api lists only the 'Base' columns in
    ``expected_data``. The 'Advanced' columns could not be verified offline.

    TODO
    ----
    1. Validate options against ``nba_api.stats.library.parameters``.
    2. Request and return the first data frame.
    3. Inspect the 'Advanced' column names on the first real response.
    """
    raise NotImplementedError("Implement fetch_league_player_stats.")


def fetch_league_team_stats(
    season: str,
    season_type: str = "Regular Season",
    measure_type: str = "Advanced",
    per_mode: str = "PerGame",
    date_to: str | None = None,
) -> pd.DataFrame:
    """
    Retrieve league-wide season-to-date team aggregates.

    Parameters
    ----------
    season : str
        Season formatted as '2025-26'.
    season_type : str
        Competition type.
    measure_type : str
        Same options as :func:`fetch_league_player_stats`.
    per_mode : str
        Same options as :func:`fetch_league_player_stats`.
    date_to : str, optional
        Last date to include (leakage control).

    Returns
    -------
    pd.DataFrame
        One row per team (30 rows).

    Raises
    ------
    ValueError
        If an option is not recognized or the row count is not 30.
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.
    requests.exceptions.RequestException
        If the request still fails after retries.

    Notes
    -----
    Intended data source: ``LeagueDashTeamStats`` (same parameter names as
    the player version).

    TODO
    ----
    1. Mirror :func:`fetch_league_player_stats`.
    """
    raise NotImplementedError("Implement fetch_league_team_stats.")


def fetch_shot_chart(
    player_id: int,
    season: str,
    season_type: str = "Regular Season",
    team_id: int = 0,
) -> pd.DataFrame:
    """
    Retrieve every field-goal attempt for a player in a season.

    Parameters
    ----------
    player_id : int
        NBA ``PERSON_ID``.
    season : str
        Season formatted as '2025-26'.
    season_type : str
        Competition type.
    team_id : int
        0 for all teams (needed for traded players).

    Returns
    -------
    pd.DataFrame
        Raw ``Shot_Chart_Detail`` rows: ``GAME_ID``, ``GAME_EVENT_ID``,
        ``PERIOD``, ``MINUTES_REMAINING``, ``SECONDS_REMAINING``,
        ``ACTION_TYPE``, ``SHOT_TYPE``, ``SHOT_ZONE_BASIC``,
        ``SHOT_DISTANCE``, ``LOC_X``, ``LOC_Y``, ``SHOT_MADE_FLAG``, ...

    Raises
    ------
    RuntimeError
        If ``config.OFFLINE_MODE`` is True.
    requests.exceptions.RequestException
        If the request still fails after retries.

    Notes
    -----
    Intended data source: ``ShotChartDetail`` with ``team_id``,
    ``player_id``, ``season_nullable``, ``season_type_all_star``. The
    default ``context_measure_simple='PTS'`` may return made shots only;
    'FGA' is commonly used to get attempts too. Verify both on a real
    response.

    Not needed until shooting models (Phase 9+).

    TODO
    ----
    1. Determine which ``context_measure_simple`` returns misses.
    2. Request and return ``Shot_Chart_Detail``.
    """
    raise NotImplementedError("Implement fetch_shot_chart.")


def save_raw_advanced_stats(
    df: pd.DataFrame,
    name: str,
    raw_dir: Path = RAW_ADVANCED_STATS_DIR,
    overwrite: bool = False,
) -> Path:
    """
    Save an unmodified advanced-stats response.

    Parameters
    ----------
    df : pd.DataFrame
        Raw frame.
    name : str
        Descriptive file stem, e.g.
        ``'league_player_advanced_2023-24_regular_season_to_2024-01-15'`` or
        ``'2023-24/0022300001_advanced_PlayerStats'``.
    raw_dir : Path
        Base folder, default ``data/raw/advanced_stats``.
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

    Notes
    -----
    Put every request parameter that changes the result (season, type,
    measure, per mode, date cutoff) into ``name`` so files never collide.

    TODO
    ----
    1. Build the path, create parent folders, write with ``file_manager``.
    """
    raise NotImplementedError("Implement save_raw_advanced_stats.")
