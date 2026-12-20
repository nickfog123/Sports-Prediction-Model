r"""
Usage model: the share of team possessions each player finishes.

Mathematical objective
----------------------
Estimate each player's usage share :math:`u_j` (possessions ended by a
shot attempt, trip to the line, or turnover while on court) and how it
depends on the other four players on court. Shares within a lineup must be
non-negative and sum to one, which suggests modelling them jointly, e.g.
:math:`P(\text{player } j \mid \text{lineup } L) = u_j / \sum_{k \in L} u_k`
(a Bradley-Terry / multinomial-logit style allocation), with Bayesian
shrinkage of :math:`u_j` toward a positional or league prior when the
sample is small.

Status: planned (Phases 9-10).
"""

from collections.abc import Sequence
from typing import Any

import pandas as pd


def fit_usage_model(possessions: pd.DataFrame, **options: Any) -> dict[str, Any]:
    """
    Estimate player usage parameters from historical possessions.

    Parameters
    ----------
    possessions : pd.DataFrame
        Possessions with the finishing player and the offensive lineup.
    **options : Any
        Prior strength, pooling level, etc.

    Returns
    -------
    dict
        Fitted usage parameters per player.
    """
    raise NotImplementedError("Planned: fit usage model.")


def lineup_usage_shares(params: dict[str, Any], lineup: Sequence[int]) -> dict[int, float]:
    """
    Probability that each on-court player finishes the next possession.

    Parameters
    ----------
    params : dict
        Output of :func:`fit_usage_model`.
    lineup : Sequence of int
        Five player IDs.

    Returns
    -------
    dict of int to float
        Player ID to share; values sum to 1.
    """
    raise NotImplementedError("Planned: lineup usage shares.")
