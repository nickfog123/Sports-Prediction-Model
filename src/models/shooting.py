r"""
Shooting model: make probabilities and shot mix.

Mathematical objective
----------------------
Estimate make probabilities for two-point, three-point, and free-throw
attempts, plus the mix of attempt types. A natural Bayesian starting point
is the Beta-Binomial model: with prior :math:`p \sim \text{Beta}(\alpha,
\beta)` and :math:`k` makes in :math:`n` attempts, the posterior is
:math:`\text{Beta}(\alpha + k, \beta + n - k)`. The prior can be fitted
empirically from the population (empirical Bayes). Free-throw percentage
stabilizes much faster than three-point percentage; the model should
reflect that.

Status: planned (Phases 9-10).
"""

from typing import Any

import pandas as pd


def fit_shooting_prior(population_logs: pd.DataFrame, shot_type: str) -> dict[str, float]:
    """
    Fit a population prior for one shot type (empirical Bayes).

    Parameters
    ----------
    population_logs : pd.DataFrame
        Attempts and makes for many players, before the evaluation period.
    shot_type : str
        'fg2', 'fg3', or 'ft'.

    Returns
    -------
    dict
        Prior parameters, e.g. ``{"alpha": ..., "beta": ...}``.
    """
    raise NotImplementedError("Planned: fit shooting prior.")


def posterior_make_probability(
    prior: dict[str, float], makes: int, attempts: int
) -> dict[str, float]:
    """
    Update a prior with a player's observed makes and attempts.

    Parameters
    ----------
    prior : dict
        Output of :func:`fit_shooting_prior`.
    makes : int
        Observed makes.
    attempts : int
        Observed attempts.

    Returns
    -------
    dict
        Posterior parameters and summaries (mean, credible interval).
    """
    raise NotImplementedError("Planned: posterior make probability.")


def fit_shot_mix(player_logs: pd.DataFrame, **options: Any) -> dict[str, Any]:
    """
    Estimate how a player's scoring attempts split across shot types.

    Parameters
    ----------
    player_logs : pd.DataFrame
        A player's history.
    **options : Any
        Smoothing settings.

    Returns
    -------
    dict
        Probabilities for {2PA, 3PA, FT trip, turnover} per used possession.
    """
    raise NotImplementedError("Planned: fit shot mix.")
