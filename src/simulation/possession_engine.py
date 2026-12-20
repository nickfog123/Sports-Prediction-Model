r"""
Simulate a single possession.

Mathematical objective
----------------------
Sample the outcome of one possession as a sequence of conditional draws:

1. duration :math:`D \sim f_D(\cdot \mid S_t)` (``models.pace``),
2. finishing player :math:`J \sim \text{Categorical}(u_L)`
   (``models.usage``),
3. action type (2PA, 3PA, free-throw trip, turnover) given :math:`J`
   (``models.shooting``),
4. result (make / miss), and on a miss the rebound, which may extend the
   possession,
5. fouls committed (``models.fouls``).

Each step's probabilities come from fitted models; this module only wires
them together.

Status: planned (Phase 11).
"""

from collections.abc import Mapping, Sequence
from typing import Any

import numpy as np

from src.simulation.game_state import GameState


def choose_finishing_player(usage_shares: Mapping[int, float], rng: np.random.Generator) -> int:
    """
    Sample which on-court player ends the possession.

    Parameters
    ----------
    usage_shares : Mapping of int to float
        Player ID to probability (sums to 1).
    rng : np.random.Generator
        Seeded generator.

    Returns
    -------
    int
        Chosen player ID.
    """
    raise NotImplementedError("Planned: choose finishing player.")


def sample_shot_outcome(
    player_params: dict[str, Any], shot_type: str, rng: np.random.Generator
) -> bool:
    """
    Sample whether an attempt is made.

    Parameters
    ----------
    player_params : dict
        The player's shooting parameters.
    shot_type : str
        'fg2', 'fg3', or 'ft'.
    rng : np.random.Generator
        Seeded generator.

    Returns
    -------
    bool
        True for a make.
    """
    raise NotImplementedError("Planned: sample shot outcome.")


def sample_rebound(
    offense_lineup: Sequence[int],
    defense_lineup: Sequence[int],
    params: dict[str, Any],
    rng: np.random.Generator,
) -> tuple[int, bool]:
    """
    Sample who rebounds a missed shot.

    Parameters
    ----------
    offense_lineup : Sequence of int
        Offensive players on court.
    defense_lineup : Sequence of int
        Defensive players on court.
    params : dict
        Rebounding parameters.
    rng : np.random.Generator
        Seeded generator.

    Returns
    -------
    tuple of (int, bool)
        ``(player_id, is_offensive_rebound)``.
    """
    raise NotImplementedError("Planned: sample rebound.")


def simulate_possession(
    state: GameState, params: dict[str, Any], rng: np.random.Generator
) -> dict[str, Any]:
    """
    Simulate one complete possession from the current state.

    Parameters
    ----------
    state : GameState
        Current game state.
    params : dict
        All fitted component-model parameters.
    rng : np.random.Generator
        Seeded generator.

    Returns
    -------
    dict
        Outcome: ``duration_seconds``, ``points``, per-player stat
        increments, fouls, and whether possession changes.
    """
    raise NotImplementedError("Planned: simulate possession.")
