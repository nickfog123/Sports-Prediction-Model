"""
Calibration diagnostics.

Mathematical objective
----------------------
A forecaster is calibrated if events predicted with probability :math:`p`
happen a fraction :math:`p` of the time, and if the probability integral
transform (PIT) values :math:`F_i(y_i)` of the outcomes are uniform on
[0, 1]. For discrete statistics, use the randomized PIT. Interval coverage
(the share of outcomes inside the 80% interval) is a quick summary.

Status: planned (Phase 12).
"""

import numpy as np
import pandas as pd


def pit_values(
    samples: np.ndarray, observed: np.ndarray, rng: np.random.Generator | None = None
) -> np.ndarray:
    """
    Probability integral transform values for many forecasts.

    Parameters
    ----------
    samples : np.ndarray
        Shape ``(n_forecasts, n_samples)``.
    observed : np.ndarray
        Shape ``(n_forecasts,)``.
    rng : np.random.Generator, optional
        Needed for randomized PIT with discrete outcomes.

    Returns
    -------
    np.ndarray
        PIT values in [0, 1]; plot a histogram to judge calibration.
    """
    raise NotImplementedError("Planned: PIT values.")


def reliability_table(
    probabilities: np.ndarray, outcomes: np.ndarray, n_bins: int = 10
) -> pd.DataFrame:
    """
    Observed frequency versus forecast probability, by bin.

    Parameters
    ----------
    probabilities : np.ndarray
        Forecast probabilities.
    outcomes : np.ndarray
        Observed 0/1 outcomes.
    n_bins : int
        Number of probability bins.

    Returns
    -------
    pd.DataFrame
        One row per bin: mean forecast, observed frequency, count.
    """
    raise NotImplementedError("Planned: reliability table.")


def interval_coverage(lower: np.ndarray, upper: np.ndarray, observed: np.ndarray) -> float:
    """
    Share of outcomes inside their predicted intervals.

    Parameters
    ----------
    lower : np.ndarray
        Lower interval bounds.
    upper : np.ndarray
        Upper interval bounds.
    observed : np.ndarray
        Outcomes.

    Returns
    -------
    float
        Empirical coverage; compare with the nominal level.
    """
    raise NotImplementedError("Planned: interval coverage.")
