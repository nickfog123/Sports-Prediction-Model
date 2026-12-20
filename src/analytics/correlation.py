"""
Dependence between statistics and players.

Mathematical objective
----------------------
Quantify dependence that matters for joint events: within a player (points
and minutes, points and assists), between teammates (competition for
usage implies negative correlation of shot attempts), and between
opponents (pace). Compare simulated correlations with historical ones as a
model check. Use rank correlation (Spearman) alongside Pearson because the
statistics are discrete and skewed.

Status: planned (Phase 11).
"""

from collections.abc import Sequence

import pandas as pd


def statistic_correlation_matrix(
    results: pd.DataFrame, stats: Sequence[str], method: str = "spearman"
) -> pd.DataFrame:
    """
    Correlation matrix between statistics across simulations or games.

    Parameters
    ----------
    results : pd.DataFrame
        One row per simulation (or historical game) per player.
    stats : Sequence of str
        Statistic columns.
    method : str
        'pearson' or 'spearman'.

    Returns
    -------
    pd.DataFrame
        Square correlation matrix.
    """
    raise NotImplementedError("Planned: statistic correlation matrix.")


def teammate_correlation(results: pd.DataFrame, player_a: int, player_b: int, stat: str) -> float:
    """
    Correlation of one statistic between two teammates.

    Parameters
    ----------
    results : pd.DataFrame
        Long-format results with a simulation (or game) index.
    player_a, player_b : int
        Player IDs.
    stat : str
        Statistic column.

    Returns
    -------
    float
        Correlation coefficient.
    """
    raise NotImplementedError("Planned: teammate correlation.")
