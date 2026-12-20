"""
Reshape cleaned data into the exact column layout of each database table.

Input: cleaned frames from ``cleaning`` (snake_case, typed).
Output: frames whose columns equal ``src.schemas.<TABLE>_COLUMNS``.

The mapping from API names to database names belongs in
``src.schemas.API_TO_DB_COLUMNS`` so it is written down once.
"""

import pandas as pd


def to_player_records(players_raw: pd.DataFrame, updated_at_utc: str) -> pd.DataFrame:
    """
    Build ``players`` rows from CommonPlayerInfo (or static) data.

    Parameters
    ----------
    players_raw : pd.DataFrame
        Cleaned CommonPlayerInfo rows (or a static list for ID and name).
    updated_at_utc : str
        Timestamp stamped on every row.

    Returns
    -------
    pd.DataFrame
        Columns ``src.schemas.PLAYERS_COLUMNS``.

    Raises
    ------
    ValueError
        If ``player_id`` or ``full_name`` is missing for any row.

    Notes
    -----
    ``HEIGHT`` arrives as feet-inches text ('6-8'); store total inches.
    'Undrafted' draft fields become missing.

    TODO
    ----
    1. Rename via ``API_TO_DB_COLUMNS['players']``.
    2. Convert height; clean draft fields; add ``updated_at_utc``.
    3. Reorder to the schema tuple.
    """
    raise NotImplementedError("Implement to_player_records.")


def to_team_records(teams_raw: pd.DataFrame, updated_at_utc: str) -> pd.DataFrame:
    """
    Build ``teams`` rows from the static team list.

    Parameters
    ----------
    teams_raw : pd.DataFrame
        Output of ``ingestion.teams.get_static_teams``.
    updated_at_utc : str
        Timestamp stamped on every row.

    Returns
    -------
    pd.DataFrame
        Columns ``src.schemas.TEAMS_COLUMNS``.

    TODO
    ----
    1. Rename ``id`` to ``team_id``; add the timestamp; reorder.
    """
    raise NotImplementedError("Implement to_team_records.")


def build_games_table(team_logs: pd.DataFrame, updated_at_utc: str) -> pd.DataFrame:
    """
    Derive one ``games`` row per game from the two team-log rows.

    Parameters
    ----------
    team_logs : pd.DataFrame
        Cleaned team logs with ``game_id``, ``team_id``, ``is_home``,
        ``pts``, ``game_date``, ``season``, ``season_type``.
    updated_at_utc : str
        Timestamp stamped on every row.

    Returns
    -------
    pd.DataFrame
        Columns ``src.schemas.GAMES_COLUMNS`` with ``status='final'``.
        ``num_periods`` is left missing until play-by-play is available, or
        inferred from team minutes (240 regulation, +25 per overtime).

    Raises
    ------
    src.processing.validation.DataValidationError
        If a game does not have exactly one home and one away row.

    TODO
    ----
    1. Split into home and away frames.
    2. Merge on ``game_id``.
    3. Pick and rename columns.
    """
    raise NotImplementedError("Implement build_games_table.")


def to_player_game_log_records(
    clean_logs: pd.DataFrame,
    games: pd.DataFrame,
    source: str,
    ingested_at_utc: str,
) -> pd.DataFrame:
    """
    Build ``player_game_logs`` rows from cleaned player logs.

    Parameters
    ----------
    clean_logs : pd.DataFrame
        Output of ``cleaning.clean_player_game_logs``.
    games : pd.DataFrame
        Output of :func:`build_games_table`, used to attach
        ``opponent_team_id`` and ``is_home`` reliably by team ID.
    source : str
        Endpoint name, e.g. 'LeagueGameLog'.
    ingested_at_utc : str
        Timestamp stamped on every row.

    Returns
    -------
    pd.DataFrame
        Columns ``src.schemas.PLAYER_GAME_LOGS_COLUMNS``.

    Raises
    ------
    ValueError
        If a log references a game missing from ``games``.

    TODO
    ----
    1. Merge with ``games`` on ``game_id``.
    2. Derive ``opponent_team_id`` and ``is_home`` from team IDs.
    3. Rename, add metadata columns, reorder.
    """
    raise NotImplementedError("Implement to_player_game_log_records.")


def to_team_game_log_records(
    clean_logs: pd.DataFrame,
    games: pd.DataFrame,
    source: str,
    ingested_at_utc: str,
) -> pd.DataFrame:
    """
    Build ``team_game_logs`` rows from cleaned team logs.

    Parameters
    ----------
    clean_logs : pd.DataFrame
        Output of ``cleaning.clean_team_game_logs``.
    games : pd.DataFrame
        Output of :func:`build_games_table`.
    source : str
        Endpoint name.
    ingested_at_utc : str
        Timestamp stamped on every row.

    Returns
    -------
    pd.DataFrame
        Columns ``src.schemas.TEAM_GAME_LOGS_COLUMNS``.

    TODO
    ----
    1. Mirror :func:`to_player_game_log_records`.
    """
    raise NotImplementedError("Implement to_team_game_log_records.")


def to_advanced_stats_records(
    frames: dict[str, pd.DataFrame],
    ingested_at_utc: str,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Build per-game advanced rows from a BoxScoreAdvancedV3 response.

    Parameters
    ----------
    frames : dict of str to pd.DataFrame
        Cleaned ``PlayerStats`` and ``TeamStats`` frames.
    ingested_at_utc : str
        Timestamp stamped on every row.

    Returns
    -------
    tuple of (pd.DataFrame, pd.DataFrame)
        Rows for ``player_advanced_stats`` and ``team_advanced_stats``.

    TODO
    ----
    1. Map camelCase names to ``src.schemas.ADVANCED_RATE_STATS``.
    2. Decide whether to keep ``estimated*`` variants.
    """
    raise NotImplementedError("Implement to_advanced_stats_records.")


def to_play_by_play_records(clean_actions: pd.DataFrame, ingested_at_utc: str) -> pd.DataFrame:
    """
    Build ``play_by_play`` rows, adding elapsed game time.

    Parameters
    ----------
    clean_actions : pd.DataFrame
        Output of ``cleaning.clean_play_by_play``.
    ingested_at_utc : str
        Timestamp stamped on every row.

    Returns
    -------
    pd.DataFrame
        Columns ``src.schemas.PLAY_BY_PLAY_COLUMNS``.

    TODO
    ----
    1. Compute ``elapsed_game_seconds`` with
       ``time_utils.elapsed_game_seconds``.
    2. Rename, add metadata, reorder.
    """
    raise NotImplementedError("Implement to_play_by_play_records.")
