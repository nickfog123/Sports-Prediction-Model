"""
Quantifying uncertainty in estimates and comparisons.

Mathematical objective
----------------------
Separate three sources of uncertainty: inherent game randomness (the
predictive distribution itself), parameter uncertainty (posterior spread
of model parameters), and Monte Carlo error (finite simulations). Provide
credible intervals from samples and bootstrap intervals for evaluation
metrics, so "model A beats model B" claims come with error bars.

References
----------
Efron, B., & Tibshirani, R. J. (1993). *An Introduction to the Bootstrap*.
Chapman & Hall.

Status: planned (Phase 12).
"""

from collections.abc import Callable

import numpy as np


def credible_interval(samples: np.ndarray, level: float = 0.8) -> tuple[float, float]:
    """
    Equal-tailed interval containing ``level`` of the samples.

    Parameters
    ----------
    samples : np.ndarray
        Posterior or predictive samples.
    level : float
        Interval mass in (0, 1).

    Returns
    -------
    tuple of (float, float)
        Lower and upper bounds.
    """
    raise NotImplementedError("Planned: credible interval.")


def bootstrap_interval(
    data: np.ndarray,
    statistic: Callable[[np.ndarray], float],
    n_bootstrap: int,
    rng: np.random.Generator,
    level: float = 0.95,
) -> tuple[float, float]:
    """
    Percentile bootstrap interval for a statistic of the data.

    Parameters
    ----------
    data : np.ndarray
        Observations (e.g. per-game score differences between two models).
    statistic : Callable
        Function of a resampled array, e.g. ``np.mean``.
    n_bootstrap : int
        Number of resamples.
    rng : np.random.Generator
        Seeded generator.
    level : float
        Interval level.

    Returns
    -------
    tuple of (float, float)
        Lower and upper bounds.

    Notes
    -----
    Games within a night or a player's games are not independent. Consider
    resampling by date or by player (block bootstrap).
    """
    raise NotImplementedError("Planned: bootstrap interval.")


def monte_carlo_standard_error(samples: np.ndarray) -> float:
    r"""
    Compute the standard error of the mean of independent simulations.

    Parameters
    ----------
    samples : np.ndarray
        Simulated values.

    Returns
    -------
    float
        :math:`s / \sqrt{N}`.
    """
    raise NotImplementedError("Planned: Monte Carlo standard error.")
