"""
Rotation features: how coaches distribute minutes.

Mathematical objective
----------------------
Characterize each player's minutes distribution and on-court timing (when
stints start and end) from historical stints, so the minutes and
substitution models can condition on a player's typical role.

Status: planned (Phase 8). Requires ``player_stints`` (Phase 6).
"""

import pandas as pd


def minutes_distribution(
    logs: pd.DataFrame, as_of_date: str, window_games: int = 20
) -> pd.DataFrame:
    """
    Summarize each player's recent minutes distribution.

    Parameters
    ----------
    logs : pd.DataFrame
        Player game logs.
    as_of_date : str
        Cutoff date (strict).
    window_games : int
        Number of recent games to summarize.

    Returns
    -------
    pd.DataFrame
        One row per player: mean, standard deviation, quantiles of minutes,
        share of games started.
    """
    raise NotImplementedError("Planned: minutes distribution.")


def on_court_probability_by_time(
    stints: pd.DataFrame,
    as_of_date: str,
    bin_seconds: int = 60,
) -> pd.DataFrame:
    r"""
    Estimate P(player on court) as a function of game time.

    Parameters
    ----------
    stints : pd.DataFrame
        Player stints.
    as_of_date : str
        Cutoff date (strict).
    bin_seconds : int
        Width of game-time bins.

    Returns
    -------
    pd.DataFrame
        One row per (player, time bin) with the empirical on-court share.

    Notes
    -----
    Objective: :math:`\hat{p}_j(t) = \frac{\#\{\text{games on court at }
    t\}}{\#\{\text{games played}\}}`, a rotation "fingerprint".
    """
    raise NotImplementedError("Planned: on-court probability curve.")


def rotation_stability(stints: pd.DataFrame, team_id: int, as_of_date: str) -> float:
    """
    Measure how consistent a team's rotation has been recently.

    Parameters
    ----------
    stints : pd.DataFrame
        Player stints.
    team_id : int
        Team to evaluate.
    as_of_date : str
        Cutoff date (strict).

    Returns
    -------
    float
        A stability score; define it (e.g. average correlation of minute
        shares between consecutive games) before implementing.
    """
    raise NotImplementedError("Planned: rotation stability.")
