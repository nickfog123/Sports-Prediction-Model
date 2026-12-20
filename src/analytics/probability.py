r"""
Event probabilities from simulated samples.

Mathematical objective
----------------------
Estimate :math:`P(Y > \ell)`, :math:`P(Y < \ell)`, and :math:`P(Y = \ell)`
for a line :math:`\ell` (pushes are possible when :math:`\ell` is an
integer), and joint probabilities such as :math:`P(Y_1 > \ell_1, Y_2 >
\ell_2)` from the same simulation runs so that correlation is respected.

Status: planned (Phase 11).
"""

from collections.abc import Sequence

import numpy as np


def probability_over_under(samples: np.ndarray, line: float) -> dict[str, float]:
    """
    Over, under, and push probabilities for one line.

    Parameters
    ----------
    samples : np.ndarray
        Simulated values of one statistic.
    line : float
        Sportsbook line, e.g. 24.5.

    Returns
    -------
    dict
        ``{"over": ..., "under": ..., "push": ..., "mc_se": ...}``.
    """
    raise NotImplementedError("Planned: over/under probability.")


def joint_probability(
    samples: np.ndarray, lines: Sequence[float], directions: Sequence[str]
) -> float:
    """
    Probability that several conditions hold in the same simulated game.

    Parameters
    ----------
    samples : np.ndarray
        Shape ``(n_simulations, n_statistics)``, rows from the same run.
    lines : Sequence of float
        One line per statistic.
    directions : Sequence of str
        'over' or 'under' per statistic.

    Returns
    -------
    float
        Joint probability. Compare with the product of marginals to see
        the effect of correlation.
    """
    raise NotImplementedError("Planned: joint probability.")
