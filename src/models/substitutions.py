r"""
Substitution model: when players enter and leave the game.

Mathematical objective
----------------------
Model each player's on/off status as a stochastic process in game time,
e.g. a two-state (on / off court) semi-Markov process whose sojourn-time
distributions depend on the player's role, fatigue (time since entering),
fouls, score margin, and period. Survival analysis gives the natural
tools: the hazard of being subbed out, :math:`h(s) = f(s) / S(s)`, as a
function of stint length :math:`s`. The model must respect the constraint
that exactly five players per team are on court.

Status: planned (Phases 10-11).
"""

from collections.abc import Sequence
from typing import Any

import numpy as np
import pandas as pd


def fit_stint_durations(stints: pd.DataFrame, **options: Any) -> dict[str, Any]:
    """
    Fit on-court and off-court duration distributions by player role.

    Parameters
    ----------
    stints : pd.DataFrame
        Historical stints, before the evaluation period. Stints cut off by
        the end of a period or game are right-censored; treat them as such.
    **options : Any
        Conditioning and parametric-family choices.

    Returns
    -------
    dict
        Fitted duration parameters.
    """
    raise NotImplementedError("Planned: fit stint durations.")


def substitution_hazard(params: dict[str, Any], player_id: int, state: dict[str, Any]) -> float:
    """
    Instantaneous rate at which an on-court player is substituted out.

    Parameters
    ----------
    params : dict
        Output of :func:`fit_stint_durations`.
    player_id : int
        Player on court.
    state : dict
        Current game state (time on court, fouls, margin, period).

    Returns
    -------
    float
        Hazard per second.
    """
    raise NotImplementedError("Planned: substitution hazard.")


def sample_substitutions(
    params: dict[str, Any],
    state: dict[str, Any],
    roster: Sequence[int],
    rng: np.random.Generator,
) -> list[tuple[int, int]]:
    """
    Draw substitutions to apply at a dead ball in the simulation.

    Parameters
    ----------
    params : dict
        Fitted parameters.
    state : dict
        Current simulated game state.
    roster : Sequence of int
        Available players for one team.
    rng : np.random.Generator
        Seeded generator.

    Returns
    -------
    list of tuple of (int, int)
        ``(player_out, player_in)`` pairs keeping five players on court.
    """
    raise NotImplementedError("Planned: sample substitutions.")


def remaining_minutes_from_substitutions(
    stints: pd.DataFrame, state: dict[str, Any]
) -> pd.DataFrame:
    """
    Summarize simulated substitution paths as remaining minutes per player.

    Parameters
    ----------
    stints : pd.DataFrame
        Simulated stints from many simulation runs.
    state : dict
        Game state the simulations started from.

    Returns
    -------
    pd.DataFrame
        Remaining-minutes distribution summary per player; compare with
        ``minutes.predict_minutes_distribution``.
    """
    raise NotImplementedError("Planned: remaining minutes from substitutions.")
