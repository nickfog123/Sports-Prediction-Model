"""
The simulated game state and its update rules.

Mathematical objective
----------------------
Define the minimal state :math:`S_t` such that the future of the game is
(approximately) conditionally independent of the past given :math:`S_t`
(the Markov property the simulator relies on): period, clock, score,
possession, on-court lineups, fouls, timeouts, and each player's
accumulated statistics and time on court.

Representation
--------------
A plain ``dict`` (alias ``GameState``) to start with, documented below.
If profiling in Phase 14 shows it is a bottleneck, switch to a dataclass or
to NumPy arrays indexed by player, without changing the function names.

Status: planned (Phase 11).
"""

from typing import Any

GameState = dict[str, Any]
"""Keys: ``game_id``, ``period``, ``seconds_remaining_period``,
``home_score``, ``away_score``, ``possession_team_id``, ``home_lineup``,
``away_lineup``, ``team_fouls``, ``player_fouls``, ``player_stats``,
``seconds_on_court``, ``is_final``."""


def create_initial_state(
    game_id: str, home_lineup: list[int], away_lineup: list[int], **context: Any
) -> GameState:
    """
    Build a pre-game state at tip-off.

    Parameters
    ----------
    game_id : str
        Ten-character game ID.
    home_lineup : list of int
        Five home starters.
    away_lineup : list of int
        Five away starters.
    **context : Any
        Rosters, availability, and other static information.

    Returns
    -------
    GameState
        State at 0 seconds elapsed.
    """
    raise NotImplementedError("Planned: create initial state.")


def state_from_snapshot(snapshot: dict[str, Any]) -> GameState:
    """
    Build a state from a live snapshot or a historical reconstruction.

    Parameters
    ----------
    snapshot : dict
        Output of ``processing.game_reconstruction.game_state_at`` or the
        live-feed equivalent.

    Returns
    -------
    GameState
        State ready for simulation.
    """
    raise NotImplementedError("Planned: state from snapshot.")


def apply_possession_outcome(state: GameState, outcome: dict[str, Any]) -> GameState:
    """
    Return a new state after one simulated possession.

    Parameters
    ----------
    state : GameState
        Current state (not mutated).
    outcome : dict
        Output of ``possession_engine.simulate_possession``.

    Returns
    -------
    GameState
        Updated state: clock, score, stats, fouls, possession.

    Notes
    -----
    Returning a new state (instead of mutating) keeps simulation runs
    independent. Measure the copying cost before optimizing it away.
    """
    raise NotImplementedError("Planned: apply possession outcome.")


def is_end_of_period(state: GameState) -> bool:
    """
    Report whether the period clock has run out.

    Parameters
    ----------
    state : GameState
        Current state.

    Returns
    -------
    bool
        True when ``seconds_remaining_period <= 0``.
    """
    raise NotImplementedError("Planned: end-of-period check.")
