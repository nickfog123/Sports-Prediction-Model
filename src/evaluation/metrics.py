r"""
Scoring rules for point and probabilistic forecasts.

Mathematical objective
----------------------
Measure forecast quality with *proper* scoring rules, which are optimized
in expectation only by reporting the true predictive distribution:

* MAE / RMSE for point forecasts.
* CRPS for full distributions:
  :math:`\text{CRPS}(F, y) = \int (F(x) - \mathbb{1}\{x \ge y\})^2 dx`,
  estimated from samples as
  :math:`E|X - y| - \tfrac{1}{2} E|X - X'|`.
* Log score :math:`-\log p(y)` for discrete outcomes.
* Brier score :math:`(p - o)^2` for binary events (over / under a line).
* Pinball (quantile) loss for individual quantiles.

References
----------
Gneiting, T., & Raftery, A. E. (2007). Strictly proper scoring rules,
prediction, and estimation. *Journal of the American Statistical
Association*, 102(477), 359-378.

Status: planned (Phase 12).
"""

import numpy as np


def mean_absolute_error(predicted: np.ndarray, observed: np.ndarray) -> float:
    """
    Mean absolute error of point forecasts.

    Parameters
    ----------
    predicted : np.ndarray
        Point forecasts.
    observed : np.ndarray
        Outcomes, same shape.

    Returns
    -------
    float
        MAE.
    """
    raise NotImplementedError("Planned: MAE.")


def root_mean_squared_error(predicted: np.ndarray, observed: np.ndarray) -> float:
    """
    Root mean squared error of point forecasts.

    Parameters
    ----------
    predicted : np.ndarray
        Point forecasts.
    observed : np.ndarray
        Outcomes.

    Returns
    -------
    float
        RMSE.
    """
    raise NotImplementedError("Planned: RMSE.")


def crps_from_samples(samples: np.ndarray, observed: float) -> float:
    """
    Continuous ranked probability score estimated from samples.

    Parameters
    ----------
    samples : np.ndarray
        Predictive samples for one outcome.
    observed : float
        Realized value.

    Returns
    -------
    float
        CRPS (lower is better; same units as the statistic).
    """
    raise NotImplementedError("Planned: CRPS.")


def log_score(pmf: dict[int, float], observed: int, floor: float = 1e-12) -> float:
    r"""
    Negative log predictive probability of a discrete outcome.

    Parameters
    ----------
    pmf : dict of int to float
        Predicted probability mass function.
    observed : int
        Realized value.
    floor : float
        Minimum probability, to avoid infinite scores for unseen values.

    Returns
    -------
    float
        :math:`-\log p(y)`.
    """
    raise NotImplementedError("Planned: log score.")


def brier_score(probabilities: np.ndarray, outcomes: np.ndarray) -> float:
    """
    Mean squared error of binary-event probabilities.

    Parameters
    ----------
    probabilities : np.ndarray
        Forecast probabilities in [0, 1].
    outcomes : np.ndarray
        Observed 0/1 outcomes.

    Returns
    -------
    float
        Brier score.
    """
    raise NotImplementedError("Planned: Brier score.")


def pinball_loss(quantile_forecast: np.ndarray, observed: np.ndarray, level: float) -> float:
    """
    Quantile (pinball) loss for one quantile level.

    Parameters
    ----------
    quantile_forecast : np.ndarray
        Forecast quantiles at ``level``.
    observed : np.ndarray
        Outcomes.
    level : float
        Quantile level in (0, 1).

    Returns
    -------
    float
        Mean pinball loss.
    """
    raise NotImplementedError("Planned: pinball loss.")
