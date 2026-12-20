r"""
Minutes model: the distribution of a player's remaining minutes.

Mathematical objective
----------------------
Model the conditional distribution of remaining minutes
:math:`M_{\text{rem}} \mid \text{game state}, \text{player role}` (pre-game:
total minutes). Key effects: rotation role, foul trouble, score margin
(blowouts), overtime, and injury exits. Pre-game minutes are bounded in
[0, 48 + 5k] and often bimodal (normal role vs. early exit), so a single
normal distribution is a hypothesis to test, not an assumption.

Status: planned (Phases 9-10).
"""

from typing import Any

import numpy as np
import pandas as pd


def fit_minutes_model(training_data: pd.DataFrame, **options: Any) -> dict[str, Any]:
    """
    Fit a model of (remaining) minutes played.

    Parameters
    ----------
    training_data : pd.DataFrame
        One row per player-game (or per player-game-checkpoint for in-game
        models) with features and the observed minutes. Must contain only
        games before the evaluation period.
    **options : Any
        Model-specific settings.

    Returns
    -------
    dict
        Fitted parameters.
    """
    raise NotImplementedError("Planned: fit minutes model.")


def predict_minutes_distribution(params: dict[str, Any], features: pd.DataFrame) -> pd.DataFrame:
    """
    Predict the distribution of minutes for each player row.

    Parameters
    ----------
    params : dict
        Output of :func:`fit_minutes_model`.
    features : pd.DataFrame
        One row per player.

    Returns
    -------
    pd.DataFrame
        Distribution parameters (or quantiles) per player.
    """
    raise NotImplementedError("Planned: predict minutes distribution.")


def sample_minutes(
    params: dict[str, Any], features: pd.DataFrame, n_samples: int, rng: np.random.Generator
) -> np.ndarray:
    """
    Draw minutes samples for simulation.

    Parameters
    ----------
    params : dict
        Fitted parameters.
    features : pd.DataFrame
        One row per player.
    n_samples : int
        Draws per player.
    rng : np.random.Generator
        Seeded generator (never the global NumPy state).

    Returns
    -------
    np.ndarray
        Shape ``(n_players, n_samples)``.
    """
    raise NotImplementedError("Planned: sample minutes.")
