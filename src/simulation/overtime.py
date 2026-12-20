"""
Overtime handling.

Mathematical objective
----------------------
When regulation ends tied, continue the simulation with 5-minute periods
until a period ends with a leader. Overtime adds minutes and possessions
mostly for starters, which fattens the right tail of player statistics.
Check that the simulated overtime frequency matches the historical rate.

Status: planned (Phase 11).
"""

from typing import Any

import numpy as np

from src.simulation.game_state import GameState

OVERTIME_PERIOD_SECONDS: int = 5 * 60


def needs_overtime(state: GameState) -> bool:
    """
    Report whether regulation (or an overtime) ended tied.

    Parameters
    ----------
    state : GameState
        State at the end of a period of 4 or later.

    Returns
    -------
    bool
        True if the scores are equal.
    """
    raise NotImplementedError("Planned: overtime check.")


def start_overtime_period(
    state: GameState, params: dict[str, Any], rng: np.random.Generator
) -> GameState:
    """
    Reset the clock for an overtime period and choose lineups.

    Parameters
    ----------
    state : GameState
        Tied state at the end of a period.
    params : dict
        Substitution / lineup parameters.
    rng : np.random.Generator
        Seeded generator.

    Returns
    -------
    GameState
        State at the start of the next overtime period.
    """
    raise NotImplementedError("Planned: start overtime period.")
