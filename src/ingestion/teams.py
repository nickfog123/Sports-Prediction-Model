"""
Load team reference data.

The 30 current franchises and their stable ``TEAM_ID`` values ship with
nba_api, so populating the ``teams`` table needs no network request.

Notes
-----
Team abbreviations in historical game logs are the abbreviation *at the
time*; the static list holds only current values. Always join on
``team_id``, never on abbreviation.
"""

import pandas as pd


def get_static_teams() -> pd.DataFrame:
    """
    Load the team list bundled with nba_api (no network request).

    Returns
    -------
    pd.DataFrame
        30 rows with columns ``id``, ``full_name``, ``abbreviation``,
        ``nickname``, ``city``, ``state``, ``year_founded``.

    Notes
    -----
    Intended data source: ``nba_api.stats.static.teams.get_teams()``.
    Verified offline against nba_api 1.12.0: returns 30 dicts with exactly
    those keys.

    TODO
    ----
    1. Call the static function.
    2. Convert the list of dicts to a DataFrame.
    3. Assert there are 30 unique ``id`` values.
    """
    raise NotImplementedError("Implement get_static_teams.")


def build_team_lookup(teams: pd.DataFrame) -> dict[str, int]:
    """
    Map current team abbreviations to team IDs.

    Parameters
    ----------
    teams : pd.DataFrame
        Output of :func:`get_static_teams` or the ``teams`` table.

    Returns
    -------
    dict of str to int
        For example ``{"BOS": 1610612738, ...}``.

    Raises
    ------
    ValueError
        If an abbreviation appears more than once.

    Notes
    -----
    Useful for parsing ``MATCHUP`` strings ('BOS vs. NYK') into opponent
    IDs. Historical abbreviations that no longer exist will not be in this
    mapping. Within each game the opponent's ``TEAM_ID`` is also available
    from the other team-log row, which is more reliable.

    TODO
    ----
    1. Check uniqueness.
    2. Build the dict.
    """
    raise NotImplementedError("Implement build_team_lookup.")
