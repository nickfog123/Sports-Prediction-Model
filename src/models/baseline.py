r"""
Baseline forecasts.

Mathematical objective
----------------------
Provide the simplest defensible point and distribution forecasts of a
player statistic :math:`Y`, e.g. :math:`\hat{y} = \bar{y}_{\text{season}}`
or a trailing mean, with a simple predictive distribution (empirical, or
Poisson / negative binomial with matched moments). Every later model is
judged by how much it improves on these out of sample.

Status: planned (Phase 9).
"""

from typing import Any

import numpy as np
import pandas as pd


def season_average_baseline(logs: pd.DataFrame, stat: str, as_of_date: str) -> pd.DataFrame:
    r"""
    Predict each player's statistic as their season-to-date mean.

    Parameters
    ----------
    logs : pd.DataFrame
        Player game logs.
    stat : str
        Statistic to predict, e.g. 'pts'.
    as_of_date : str
        Cutoff date (strict).

    Returns
    -------
    pd.DataFrame
        One row per player with ``mean`` and ``n_games``.

    Notes
    -----
    Objective: :math:`\hat{y}_j = \frac{1}{n_j} \sum_{g < t} y_{jg}`.
    """
    raise NotImplementedError("Planned: season average baseline.")


def rolling_average_baseline(
    logs: pd.DataFrame, stat: str, as_of_date: str, window_games: int = 10
) -> pd.DataFrame:
    """
    Predict each player's statistic as a trailing mean over recent games.

    Parameters
    ----------
    logs : pd.DataFrame
        Player game logs.
    stat : str
        Statistic to predict.
    as_of_date : str
        Cutoff date (strict).
    window_games : int
        Number of recent games.

    Returns
    -------
    pd.DataFrame
        One row per player with ``mean`` and ``n_games``.
    """
    raise NotImplementedError("Planned: rolling average baseline.")


def fit_count_distribution(values: np.ndarray, family: str = "negative_binomial") -> dict[str, Any]:
    """
    Fit a simple count distribution to a player's history.

    Parameters
    ----------
    values : np.ndarray
        Observed counts (e.g. points per game).
    family : str
        'poisson' or 'negative_binomial'.

    Returns
    -------
    dict
        Fitted parameters, e.g. ``{"family": ..., "mean": ..., "dispersion": ...}``.

    Notes
    -----
    Method of moments for the negative binomial: with sample mean
    :math:`m` and variance :math:`v > m`, the dispersion follows from
    :math:`v = m + m^2 / r`. Check overdispersion before choosing.
    """
    raise NotImplementedError("Planned: count distribution fit.")


def baseline_quantiles(
    params: dict[str, Any], quantiles: tuple[float, ...] = (0.1, 0.25, 0.5, 0.75, 0.9)
) -> dict[float, float]:
    """
    Quantiles of a fitted baseline distribution.

    Parameters
    ----------
    params : dict
        Output of :func:`fit_count_distribution`.
    quantiles : tuple of float
        Probabilities in (0, 1).

    Returns
    -------
    dict of float to float
        Quantile level to value.
    """
    raise NotImplementedError("Planned: baseline quantiles.")
