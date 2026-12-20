r"""
Run many game simulations and collect the results.

Mathematical objective
----------------------
Approximate expectations under the predictive distribution by sample
averages over :math:`N` independent simulated games:
:math:`\hat{E}[g(Y)] = \frac{1}{N}\sum_{i=1}^{N} g(Y^{(i)})`. The Monte
Carlo standard error of an estimated probability :math:`\hat{p}` is
:math:`\sqrt{\hat{p}(1-\hat{p})/N}`; with :math:`N = 10{,}000` it is at
most 0.005. Report it alongside every probability.

Reproducibility
---------------
One seed produces one result. Derive independent streams for parallel
workers with ``np.random.SeedSequence(seed).spawn(n)`` rather than seeding
each worker with ``seed + i``.

Status: planned (Phase 11).
"""

from typing import Any

import numpy as np
import pandas as pd

from src.config import N_SIMULATIONS, RANDOM_SEED
from src.simulation.game_state import GameState


def make_rng(seed: int = RANDOM_SEED) -> np.random.Generator:
    """
    Create the project's random number generator.

    Parameters
    ----------
    seed : int
        Seed, default ``config.RANDOM_SEED``.

    Returns
    -------
    np.random.Generator
        A generator from ``np.random.default_rng``.
    """
    raise NotImplementedError("Planned: make RNG.")


def simulate_game(
    state: GameState, params: dict[str, Any], rng: np.random.Generator
) -> dict[str, Any]:
    """
    Simulate from ``state`` to the final buzzer once.

    Parameters
    ----------
    state : GameState
        Starting state (pre-game or in-game).
    params : dict
        All fitted component-model parameters.
    rng : np.random.Generator
        Seeded generator.

    Returns
    -------
    dict
        Final score, number of overtimes, and each player's final stats.
    """
    raise NotImplementedError("Planned: simulate one game.")


def run_simulations(
    state: GameState,
    params: dict[str, Any],
    n_simulations: int = N_SIMULATIONS,
    seed: int = RANDOM_SEED,
) -> pd.DataFrame:
    """
    Simulate the rest of a game ``n_simulations`` times.

    Parameters
    ----------
    state : GameState
        Starting state.
    params : dict
        Fitted parameters.
    n_simulations : int
        Number of runs, default ``config.N_SIMULATIONS`` (10,000).
    seed : int
        Seed for reproducibility.

    Returns
    -------
    pd.DataFrame
        Long format: one row per (simulation, player) with final stats.
        Keeping the simulation index preserves correlations between
        players and statistics.
    """
    raise NotImplementedError("Planned: run simulations.")
