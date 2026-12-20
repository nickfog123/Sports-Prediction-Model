"""
Split play-by-play into possessions.

A possession is a continuous period in which one team has the ball. It ends
with one of: a made field goal (unless an and-one free throw follows), a
defensive rebound, a turnover, the last free throw of a trip that is made
(or missed and rebounded by the defense), or the end of a period.

Possessions are the natural time unit of the simulation engine, so their
count per game (pace) and their outcome distribution are central model
inputs.

Notes
-----
Edge cases to resolve on real data:

* And-ones: a made shot followed by a free throw is one possession.
* Offensive rebounds continue the same possession.
* Technical and flagrant free throws do not change possession by
  themselves.
* Team rebounds and jump balls.
* Period-ending heaves and end-of-period rows.

References
----------
* Oliver, D. (2004). *Basketball on Paper*. Potomac Books. (Possession
  definition and estimation.)
* Kubatko, J., Oliver, D., Pelton, K., & Rosenbaum, D. T. (2007). A starting
  point for analyzing basketball statistics. *Journal of Quantitative
  Analysis in Sports*, 3(3).
"""

import pandas as pd


def estimate_possessions(
    fga: float,
    fta: float,
    oreb: float,
    tov: float,
    fta_coefficient: float = 0.44,
) -> float:
    """
    Estimate possessions from box-score totals.

    Parameters
    ----------
    fga : float
        Field-goal attempts.
    fta : float
        Free-throw attempts.
    oreb : float
        Offensive rebounds.
    tov : float
        Turnovers.
    fta_coefficient : float
        Share of free-throw attempts that end a possession. 0.44 is the
        commonly cited value; treat it as a parameter, not a constant.

    Returns
    -------
    float
        Estimated possessions.

    Raises
    ------
    ValueError
        If any input is negative.

    Notes
    -----
    The standard estimate is
    ``possessions ~= FGA - OREB + TOV + c * FTA``. Derive why each term has
    its sign before implementing. Use this to sanity-check the play-by-play
    possession count from :func:`build_possessions`.

    TODO
    ----
    1. Validate inputs.
    2. Implement the estimate.
    3. Compare against ``possessions`` from BoxScoreAdvancedV3.
    """
    raise NotImplementedError("Implement estimate_possessions.")


def identify_possession_ends(actions: pd.DataFrame) -> pd.Series:
    """
    Flag the actions that end a possession.

    Parameters
    ----------
    actions : pd.DataFrame
        Cleaned play-by-play for one game, sorted by ``action_number``.

    Returns
    -------
    pd.Series
        Boolean series aligned with ``actions.index``; True where a
        possession ends.

    Raises
    ------
    ValueError
        If ``actions`` contains more than one game.

    Notes
    -----
    Build a table of ``(action_type, sub_type)`` pairs from real data
    before writing rules. List every pair you see and decide which ones end
    a possession.

    TODO
    ----
    1. Inventory action types in several games.
    2. Encode end-of-possession rules (see module notes for edge cases).
    3. Test on a hand-labelled game.
    """
    raise NotImplementedError("Implement identify_possession_ends.")


def assign_possession_numbers(actions: pd.DataFrame) -> pd.DataFrame:
    """
    Label every action with the number of the possession it belongs to.

    Parameters
    ----------
    actions : pd.DataFrame
        Cleaned play-by-play for one game.

    Returns
    -------
    pd.DataFrame
        Copy with ``possession_number`` (1, 2, ...) and
        ``offense_team_id`` columns.

    TODO
    ----
    1. Use :func:`identify_possession_ends`.
    2. Shift and cumulative-sum the end flags.
    3. Determine the offensive team of each possession.
    """
    raise NotImplementedError("Implement assign_possession_numbers.")


def build_possessions(
    actions: pd.DataFrame,
    lineups: pd.DataFrame | None = None,
    reconstruction_version: str = "v0",
) -> pd.DataFrame:
    """
    Aggregate numbered actions into one row per possession.

    Parameters
    ----------
    actions : pd.DataFrame
        Output of :func:`assign_possession_numbers`.
    lineups : pd.DataFrame, optional
        On-court players per action from ``lineups.track_lineups``. If
        given, lineup keys are added.
    reconstruction_version : str
        Tag identifying the rules used, stored with every row.

    Returns
    -------
    pd.DataFrame
        Columns ``src.schemas.POSSESSIONS_COLUMNS`` (except
        ``possession_id``).

    Raises
    ------
    ValueError
        If possessions overlap or points do not sum to the final score.

    TODO
    ----
    1. Group by ``possession_number``.
    2. Compute start/end times, points, end reason.
    3. Check that points per team sum to the final score.
    """
    raise NotImplementedError("Implement build_possessions.")
