"""
Clean raw API data: names, types, missing values, duplicates.

Cleaning fixes representation, not content. It converts strings to the
right types, normalizes column names, and drops exact duplicates. It never
invents values: a missing statistic stays missing (NULL), it is not
replaced by zero or a mean.

References
----------
* pandas missing data: https://pandas.pydata.org/docs/user_guide/missing_data.html
* pandas dtypes: https://pandas.pydata.org/docs/user_guide/basics.html#dtypes
"""

from collections.abc import Mapping, Sequence

import pandas as pd


def to_snake_case(name: str) -> str:
    """
    Convert an API column name to snake_case.

    Parameters
    ----------
    name : str
        A column name in UPPER_SNAKE (``'FG3_PCT'``) or camelCase
        (``'fieldGoalsMade'``).

    Returns
    -------
    str
        Lowercase snake_case, e.g. ``'fg3_pct'``, ``'field_goals_made'``.

    Examples
    --------
    >>> to_snake_case("PLUS_MINUS")  # doctest: +SKIP
    'plus_minus'
    >>> to_snake_case("personId")  # doctest: +SKIP
    'person_id'

    Notes
    -----
    Watch edge cases such as ``'PIE'``, ``'fieldGoalsPercentage'``, and
    names containing digits (``'FG3M'``, ``'pacePer40'``).

    TODO
    ----
    1. If the name is all uppercase, lowercase it.
    2. Otherwise insert '_' before each uppercase letter, then lowercase.
    3. Write tests for each edge case above first.
    """
    raise NotImplementedError("Implement to_snake_case.")


def standardize_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Rename every column of a raw frame to snake_case.

    Parameters
    ----------
    df : pd.DataFrame
        Raw frame from an ingestion function.

    Returns
    -------
    pd.DataFrame
        A copy with renamed columns.

    Raises
    ------
    ValueError
        If two columns map to the same snake_case name.

    TODO
    ----
    1. Apply :func:`to_snake_case` to every column.
    2. Check for collisions.
    """
    raise NotImplementedError("Implement standardize_column_names.")


def parse_minutes(value: object) -> float | None:
    """
    Convert a minutes-played value from any API format to decimal minutes.

    Parameters
    ----------
    value : object
        One of: a number (``34`` or ``34.57``), a 'MM:SS' string
        (``'34:34'``), an ISO 8601 duration (``'PT34M34.00S'``), an empty
        string, or None.

    Returns
    -------
    float or None
        Decimal minutes (``34.5667``), or None when the value is missing.

    Raises
    ------
    ValueError
        If the value is a string in an unrecognized format.

    Notes
    -----
    LeagueGameLog ``MIN`` values may be whole minutes, while box scores give
    seconds. Do not compare the two sources with exact equality.

    TODO
    ----
    1. Return None for None / NaN / ''.
    2. Return float(value) for numbers.
    3. Parse 'MM:SS'.
    4. Parse ISO durations with ``time_utils.parse_iso8601_duration``.
    """
    raise NotImplementedError("Implement parse_minutes.")


def parse_matchup(matchup: str) -> tuple[str, str, bool]:
    """
    Split a game-log MATCHUP string into team, opponent, and venue.

    Parameters
    ----------
    matchup : str
        For example ``'BOS vs. NYK'`` (home) or ``'NYK @ BOS'`` (away).

    Returns
    -------
    tuple of (str, str, bool)
        ``(team_abbreviation, opponent_abbreviation, is_home)``.

    Raises
    ------
    ValueError
        If the string contains neither ' vs. ' nor ' @ '.

    TODO
    ----
    1. Branch on the separator.
    2. Strip whitespace from both parts.
    """
    raise NotImplementedError("Implement parse_matchup.")


def coerce_types(df: pd.DataFrame, dtypes: Mapping[str, str]) -> pd.DataFrame:
    """
    Cast columns to target dtypes, keeping missing values as missing.

    Parameters
    ----------
    df : pd.DataFrame
        Frame to convert.
    dtypes : Mapping of str to str
        Column name to pandas dtype, e.g. ``{"player_id": "Int64",
        "game_id": "string", "pts": "Int64", "minutes": "Float64"}``.

    Returns
    -------
    pd.DataFrame
        A converted copy.

    Raises
    ------
    KeyError
        If a column in ``dtypes`` is missing from ``df``.
    ValueError
        If a value cannot be converted.

    Notes
    -----
    Use the nullable dtypes (``Int64``, ``Float64``, ``string``, ``boolean``
    with a capital letter). Plain ``int64`` cannot hold missing values and
    would force NaN to raise or become a float column.

    TODO
    ----
    1. Check that every column exists.
    2. ``df.astype(dtypes)``; consider ``pd.to_numeric(errors="raise")`` for
       numeric strings.
    """
    raise NotImplementedError("Implement coerce_types.")


def drop_duplicate_rows(
    df: pd.DataFrame,
    key_columns: Sequence[str],
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Remove exact duplicate rows and report key conflicts.

    Parameters
    ----------
    df : pd.DataFrame
        Frame to deduplicate.
    key_columns : Sequence of str
        Natural key, e.g. ``("game_id", "player_id")``.

    Returns
    -------
    tuple of (pd.DataFrame, pd.DataFrame)
        ``(deduplicated, conflicts)``. ``conflicts`` holds rows that share a
        key but differ in other columns; these need a human decision and
        are not resolved automatically.

    TODO
    ----
    1. Drop rows that are identical in every column.
    2. Find remaining rows with duplicated keys.
    """
    raise NotImplementedError("Implement drop_duplicate_rows.")


def clean_player_game_logs(raw: pd.DataFrame) -> pd.DataFrame:
    """
    Clean raw player game logs from LeagueGameLog or PlayerGameLogs.

    Parameters
    ----------
    raw : pd.DataFrame
        Raw frame with API column names.

    Returns
    -------
    pd.DataFrame
        Snake_case columns, correct dtypes, parsed ``game_date`` as
        'YYYY-MM-DD' strings, ``minutes`` as decimals, exact duplicates
        removed. Columns are not yet renamed to the database schema.

    Raises
    ------
    ValueError
        If required raw columns are missing.

    TODO
    ----
    1. Standardize names.
    2. Coerce types (``game_id`` string, IDs and counts ``Int64``).
    3. Parse minutes and dates.
    4. Drop duplicates on ``(game_id, player_id)``.
    """
    raise NotImplementedError("Implement clean_player_game_logs.")


def clean_team_game_logs(raw: pd.DataFrame) -> pd.DataFrame:
    """
    Clean raw team game logs from LeagueGameLog.

    Parameters
    ----------
    raw : pd.DataFrame
        Raw frame with API column names.

    Returns
    -------
    pd.DataFrame
        Cleaned frame, deduplicated on ``(game_id, team_id)``, with
        ``is_home`` parsed from ``MATCHUP``.

    Raises
    ------
    ValueError
        If required raw columns are missing.

    TODO
    ----
    1. Same steps as :func:`clean_player_game_logs`.
    2. Add ``is_home`` with :func:`parse_matchup`.
    """
    raise NotImplementedError("Implement clean_team_game_logs.")


def clean_play_by_play(raw: pd.DataFrame) -> pd.DataFrame:
    """
    Clean raw PlayByPlayV3 actions for one game.

    Parameters
    ----------
    raw : pd.DataFrame
        Raw frame with camelCase columns.

    Returns
    -------
    pd.DataFrame
        Snake_case columns; ``person_id`` / ``team_id`` of 0 converted to
        missing; scores converted to integers (empty strings to missing);
        ``seconds_remaining_period`` parsed from ``clock``; rows sorted by
        ``action_number``.

    Raises
    ------
    ValueError
        If required columns are missing or the frame mixes game IDs.

    Notes
    -----
    Do not forward-fill scores here. Forward-filling is a reconstruction
    decision and belongs in ``game_reconstruction``.

    TODO
    ----
    1. Standardize names; map 0 IDs to missing.
    2. Parse the clock with ``time_utils.parse_iso8601_duration``.
    3. Convert score strings to nullable integers.
    4. Sort by action number.
    """
    raise NotImplementedError("Implement clean_play_by_play.")
