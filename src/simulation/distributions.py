r"""
Summaries of simulated (or posterior) samples.

Mathematical objective
----------------------
Turn an array of samples :math:`y^{(1)}, \dots, y^{(N)}` into the
quantities the rest of the project consumes: mean, standard deviation,
quantiles, the empirical CDF, and the probability mass function for count
statistics.

Status: planned (Phase 11).
"""

from collections.abc import Sequence

import numpy as np


def summarize_samples(
    samples: np.ndarray, quantiles: Sequence[float] = (0.1, 0.25, 0.5, 0.75, 0.9)
) -> dict[str, float]:
    """
    Mean, standard deviation, and quantiles of a sample.

    Parameters
    ----------
    samples : np.ndarray
        One-dimensional samples.
    quantiles : Sequence of float
        Quantile levels.

    Returns
    -------
    dict
        ``{"mean": ..., "std": ..., "q10": ..., ...}`` matching the
        ``predictions`` table columns.
    """
    raise NotImplementedError("Planned: summarize samples.")


def empirical_cdf(samples: np.ndarray, x: np.ndarray) -> np.ndarray:
    r"""
    Evaluate the empirical CDF of ``samples`` at points ``x``.

    Parameters
    ----------
    samples : np.ndarray
        One-dimensional samples.
    x : np.ndarray
        Evaluation points.

    Returns
    -------
    np.ndarray
        :math:`\hat{F}(x) = \frac{1}{N}\#\{i : y^{(i)} \le x\}`.
    """
    raise NotImplementedError("Planned: empirical CDF.")


def empirical_pmf(samples: np.ndarray) -> dict[int, float]:
    """
    Probability mass function of integer-valued samples.

    Parameters
    ----------
    samples : np.ndarray
        Integer samples (points, rebounds, assists).

    Returns
    -------
    dict of int to float
        Value to relative frequency.
    """
    raise NotImplementedError("Planned: empirical PMF.")
