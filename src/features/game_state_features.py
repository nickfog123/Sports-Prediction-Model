"""
In-game features computed from the current game state.

Mathematical objective
----------------------
Represent the information available at a moment of a live (or replayed)
game that changes the remaining-game distribution: time remaining, score
margin (blowout risk), foul trouble, and the player's production so far.

Status: planned (Phase 8).
"""

from typing import Any

import pandas as pd


def time_remaining_seconds(period: int, seconds_remaining_in_period: float) -> float:
    """
    Seconds left in regulation (or in the current overtime).

    Parameters
    ----------
    period : int
        Current period.
    seconds_remaining_in_period : float
        Game clock in seconds.

    Returns
    -------
    float
        Seconds remaining in the game assuming no further overtime.
    """
    raise NotImplementedError("Planned: time remaining.")


def foul_trouble_indicator(
    personal_fouls: int, period: int, seconds_remaining_in_period: float
) -> bool:
    """
    Flag whether a player is in foul trouble.

    Parameters
    ----------
    personal_fouls : int
        Fouls so far (six disqualify).
    period : int
        Current period.
    seconds_remaining_in_period : float
        Game clock in seconds.

    Returns
    -------
    bool
        True if fouls exceed a time-dependent threshold.

    Notes
    -----
    A common coaching heuristic is "more than ``period`` fouls". Treat it
    as a hypothesis and estimate the actual effect on minutes from data.
    """
    raise NotImplementedError("Planned: foul trouble indicator.")


def blowout_indicator(score_margin: int, seconds_remaining: float) -> float:
    """
    Score how likely starters are to be rested because of the margin.

    Parameters
    ----------
    score_margin : int
        Absolute point difference.
    seconds_remaining : float
        Seconds left in regulation.

    Returns
    -------
    float
        A value in [0, 1]. Define the functional form from data, e.g. a
        logistic curve in ``margin / sqrt(seconds_remaining)``.
    """
    raise NotImplementedError("Planned: blowout indicator.")


def build_game_state_features(state: dict[str, Any]) -> pd.DataFrame:
    """
    Turn a game-state dictionary into one feature row per player.

    Parameters
    ----------
    state : dict
        Output of ``processing.game_reconstruction.game_state_at`` or a
        live equivalent.

    Returns
    -------
    pd.DataFrame
        One row per player with in-game features.
    """
    raise NotImplementedError("Planned: game state features.")
