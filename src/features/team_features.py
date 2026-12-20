"""
Team-level features: pace, offensive and defensive efficiency.

Mathematical objective
----------------------
Estimate each team's expected possessions per game (pace) and points per
possession scored and allowed, as of a cutoff date, adjusted for the
strength of opponents faced if that improves out-of-sample accuracy.

Status: planned (Phase 8).
"""

import pandas as pd


def team_pace(
    team_logs: pd.DataFrame, as_of_date: str, window_games: int | None = None
) -> pd.DataFrame:
    r"""
    Estimate possessions per 48 minutes for each team.

    Parameters
    ----------
    team_logs : pd.DataFrame
        Team game logs (or advanced stats with ``possessions``).
    as_of_date : str
        Cutoff date (strict).
    window_games : int, optional
        Restrict to the last ``n`` games; None uses the season to date.

    Returns
    -------
    pd.DataFrame
        One row per team with ``pace``.

    Notes
    -----
    Objective: :math:`\text{pace} = 48 \cdot \text{poss} / (\text{team
    minutes} / 5)`. See ``src.processing.possessions.estimate_possessions``.
    """
    raise NotImplementedError("Planned: team pace.")


def team_efficiency(team_logs: pd.DataFrame, as_of_date: str) -> pd.DataFrame:
    """
    Offensive and defensive points per 100 possessions.

    Parameters
    ----------
    team_logs : pd.DataFrame
        Team game logs with opponent statistics joined.
    as_of_date : str
        Cutoff date (strict).

    Returns
    -------
    pd.DataFrame
        One row per team with ``off_rating``, ``def_rating``, ``net_rating``.
    """
    raise NotImplementedError("Planned: team efficiency.")


def build_team_feature_matrix(team_logs: pd.DataFrame, as_of_date: str) -> pd.DataFrame:
    """
    Assemble all team features at one cutoff.

    Parameters
    ----------
    team_logs : pd.DataFrame
        Team game logs.
    as_of_date : str
        Cutoff date (strict).

    Returns
    -------
    pd.DataFrame
        One row per team, one column per feature.
    """
    raise NotImplementedError("Planned: team feature matrix.")
