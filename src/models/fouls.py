r"""
Foul model: personal-foul accumulation and its effect on minutes.

Mathematical objective
----------------------
Model the rate :math:`\lambda_j` at which player :math:`j` commits fouls
per minute on court, the probability of fouling out given current fouls
and time remaining, and how coaches react (benching in foul trouble). With
a constant rate, fouls in the remaining on-court time :math:`m` would be
:math:`\text{Poisson}(\lambda_j m)`, and
:math:`P(\text{foul out}) = P(\text{Poisson}(\lambda_j m) \ge 6 - f)`.
The benching reaction makes :math:`m` itself depend on :math:`f`; that
feedback is what the model has to capture.

Status: planned (Phases 9-10).
"""

from typing import Any

import pandas as pd


def fit_foul_rates(player_logs: pd.DataFrame, **options: Any) -> dict[str, Any]:
    """
    Estimate per-minute foul rates with shrinkage toward a population prior.

    Parameters
    ----------
    player_logs : pd.DataFrame
        Fouls and minutes per player-game, before the evaluation period.
    **options : Any
        Prior settings.

    Returns
    -------
    dict
        Player ID to fitted rate (and uncertainty).
    """
    raise NotImplementedError("Planned: fit foul rates.")


def foul_out_probability(
    rate_per_minute: float, current_fouls: int, minutes_remaining_on_court: float
) -> float:
    """
    Probability of reaching six fouls in the remaining playing time.

    Parameters
    ----------
    rate_per_minute : float
        Player's foul rate.
    current_fouls : int
        Fouls so far.
    minutes_remaining_on_court : float
        Expected remaining minutes.

    Returns
    -------
    float
        Probability in [0, 1].
    """
    raise NotImplementedError("Planned: foul-out probability.")


def fit_foul_trouble_benching(
    stints: pd.DataFrame, fouls: pd.DataFrame, **options: Any
) -> dict[str, Any]:
    """
    Estimate how foul trouble changes the probability of being benched.

    Parameters
    ----------
    stints : pd.DataFrame
        Player stints.
    fouls : pd.DataFrame
        Foul events with timestamps.
    **options : Any
        Model settings.

    Returns
    -------
    dict
        Fitted effect parameters.
    """
    raise NotImplementedError("Planned: foul-trouble benching model.")
