r"""
Pace model: the number of possessions remaining in a game.

Mathematical objective
----------------------
Model the number of remaining possessions :math:`N_{\text{rem}}` given
time remaining :math:`\tau`, team paces, and game state. One candidate
treats possession starts as a point process with rate :math:`\lambda(t)`,
giving :math:`N_{\text{rem}} \sim \text{Poisson}(\int_t^{T} \lambda(s)\,ds)`
if possessions were independent. Possession lengths are not exponential in
practice (shot clock, end-of-game fouling), so compare against a renewal
process with an empirical possession-duration distribution.

Status: planned (Phases 9-11).
"""

from typing import Any

import numpy as np
import pandas as pd


def fit_possession_duration(possessions: pd.DataFrame, **options: Any) -> dict[str, Any]:
    """
    Fit the distribution of possession durations.

    Parameters
    ----------
    possessions : pd.DataFrame
        Historical possessions with ``duration_seconds`` and context.
    **options : Any
        Conditioning variables (score margin, period, time remaining).

    Returns
    -------
    dict
        Fitted duration distribution parameters.
    """
    raise NotImplementedError("Planned: fit possession duration.")


def expected_remaining_possessions(
    params: dict[str, Any], seconds_remaining: float, game_pace: float
) -> float:
    """
    Compute the expected number of possessions (per team) left in the game.

    Parameters
    ----------
    params : dict
        Output of :func:`fit_possession_duration`.
    seconds_remaining : float
        Seconds left in regulation.
    game_pace : float
        Expected possessions per 48 minutes for this matchup.

    Returns
    -------
    float
        Expected remaining possessions.
    """
    raise NotImplementedError("Planned: expected remaining possessions.")


def sample_possession_duration(
    params: dict[str, Any], context: dict[str, Any], rng: np.random.Generator
) -> float:
    """
    Draw one possession duration for the simulator.

    Parameters
    ----------
    params : dict
        Fitted duration parameters.
    context : dict
        Current game state summary.
    rng : np.random.Generator
        Seeded generator.

    Returns
    -------
    float
        Duration in seconds.
    """
    raise NotImplementedError("Planned: sample possession duration.")
