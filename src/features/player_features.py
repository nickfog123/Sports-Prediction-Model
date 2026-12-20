"""
Player-level features: recent form, rates, workload, and rest.

Mathematical objective
----------------------
Estimate each player's underlying per-minute (or per-possession) production
rates from a noisy, short history, as of a cutoff date. Choices to study:
window length vs. exponential decay, per-game vs. per-minute normalization,
and how much to shrink small samples toward a population mean.

Status: planned (Phase 8).
"""

from collections.abc import Sequence

import pandas as pd


def rolling_player_averages(
    logs: pd.DataFrame,
    stats: Sequence[str],
    windows: Sequence[int],
    as_of_date: str,
) -> pd.DataFrame:
    r"""
    Compute trailing means of statistics over the last ``k`` games.

    Parameters
    ----------
    logs : pd.DataFrame
        Player game logs (one or many players).
    stats : Sequence of str
        Columns to average, e.g. ``("pts", "minutes", "fga")``.
    windows : Sequence of int
        Window lengths in games, e.g. ``(5, 10, 20)``.
    as_of_date : str
        Cutoff 'YYYY-MM-DD'; only games strictly before it are used.

    Returns
    -------
    pd.DataFrame
        One row per player with columns like ``pts_mean_last10``.

    Notes
    -----
    Objective: :math:`\bar{x}_k = \frac{1}{k}\sum_{i=1}^{k} x_{t-i}`.
    Decide how to handle players with fewer than ``k`` games.
    """
    raise NotImplementedError("Planned: rolling player averages.")


def exponentially_weighted_rates(
    logs: pd.DataFrame,
    stats: Sequence[str],
    half_life_games: float,
    as_of_date: str,
    per_minute: bool = True,
) -> pd.DataFrame:
    r"""
    Compute exponentially weighted per-minute (or per-game) rates.

    Parameters
    ----------
    logs : pd.DataFrame
        Player game logs.
    stats : Sequence of str
        Columns to weight.
    half_life_games : float
        Number of games after which a game's weight halves.
    as_of_date : str
        Cutoff date (strict).
    per_minute : bool
        If True, return rates per minute played; otherwise per game.

    Returns
    -------
    pd.DataFrame
        One row per player with weighted rates.

    Notes
    -----
    Objective: weights :math:`w_i = 2^{-i/h}`. For a per-minute rate, weight
    the numerator and denominator separately
    (:math:`\sum w_i x_i / \sum w_i m_i`), not the per-game ratios.
    """
    raise NotImplementedError("Planned: exponentially weighted rates.")


def rest_and_schedule_features(logs: pd.DataFrame, as_of_date: str) -> pd.DataFrame:
    """
    Days of rest, back-to-backs, and recent workload.

    Parameters
    ----------
    logs : pd.DataFrame
        Player game logs.
    as_of_date : str
        Date of the game being predicted.

    Returns
    -------
    pd.DataFrame
        One row per player: ``days_rest``, ``is_back_to_back``,
        ``minutes_last_7_days``, ``games_missed_recent``.
    """
    raise NotImplementedError("Planned: rest and schedule features.")


def build_player_feature_matrix(
    logs: pd.DataFrame,
    player_ids: Sequence[int],
    as_of_date: str,
) -> pd.DataFrame:
    """
    Assemble all player features for a set of players at one cutoff.

    Parameters
    ----------
    logs : pd.DataFrame
        Player game logs.
    player_ids : Sequence of int
        Players to include.
    as_of_date : str
        Cutoff date (strict).

    Returns
    -------
    pd.DataFrame
        One row per player, one column per feature.
    """
    raise NotImplementedError("Planned: player feature matrix.")
