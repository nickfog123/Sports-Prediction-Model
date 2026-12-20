"""
Rebuild the state of a historical game at any moment.

Historical replay (``src.evaluation.historical_replay``) asks: "what would
the model have predicted at 6:00 of the 3rd quarter, knowing only what had
happened by then?" Answering that needs the score, clock, fouls, on-court
lineups, and each player's statistics *up to that instant and no further*.
This module produces exactly that, from stored play-by-play.

Notes
-----
This is the main defence against look-ahead leakage in backtests. Every
function takes an explicit cutoff and must ignore actions after it.
"""

from typing import Any

import pandas as pd


def accumulate_player_stats(actions: pd.DataFrame, up_to_elapsed_seconds: float) -> pd.DataFrame:
    """
    Compute each player's box-score line from actions up to a cutoff.

    Parameters
    ----------
    actions : pd.DataFrame
        Cleaned play-by-play for one game with ``elapsed_game_seconds``.
    up_to_elapsed_seconds : float
        Cutoff in seconds since tip-off. Actions at exactly the cutoff:
        decide and document whether they are included.

    Returns
    -------
    pd.DataFrame
        One row per player with ``pts``, ``fgm``, ``fga``, ``fg3m``,
        ``fg3a``, ``ftm``, ``fta``, ``reb``, ``ast``, ``tov``, ``pf``,
        ``stl``, ``blk`` accumulated to the cutoff.

    Raises
    ------
    ValueError
        If the cutoff is negative.

    Notes
    -----
    Assists, steals, and blocks may be attached to another player's action
    in V3 data (e.g. in the description text). Find out how before counting
    them.

    TODO
    ----
    1. Filter actions to the cutoff.
    2. Map action types to statistic increments.
    3. Group by player and sum.
    """
    raise NotImplementedError("Implement accumulate_player_stats.")


def game_state_at(
    actions: pd.DataFrame,
    lineup_actions: pd.DataFrame,
    elapsed_seconds: float,
) -> dict[str, Any]:
    """
    Return the full game state at a moment of a historical game.

    Parameters
    ----------
    actions : pd.DataFrame
        Cleaned play-by-play for one game.
    lineup_actions : pd.DataFrame
        Output of ``lineups.track_lineups`` for the same game.
    elapsed_seconds : float
        Seconds since tip-off.

    Returns
    -------
    dict
        Keys: ``game_id``, ``period``, ``seconds_remaining_period``,
        ``home_score``, ``away_score``, ``home_lineup``, ``away_lineup``,
        ``team_fouls``, ``player_fouls``, ``player_stats`` (DataFrame).
        The same structure ``src.simulation.game_state`` starts from.

    TODO
    ----
    1. Find the last action at or before the cutoff.
    2. Read the score, period, and lineups from it.
    3. Accumulate player stats and fouls to the cutoff.
    """
    raise NotImplementedError("Implement game_state_at.")


def reconstruct_game(
    game_id: str,
    actions: pd.DataFrame,
    box_score_players: pd.DataFrame,
) -> dict[str, pd.DataFrame]:
    """
    Run the full reconstruction pipeline for one game.

    Parameters
    ----------
    game_id : str
        Ten-character game ID.
    actions : pd.DataFrame
        Cleaned play-by-play.
    box_score_players : pd.DataFrame
        Cleaned traditional box score players (for starters and checks).

    Returns
    -------
    dict of str to pd.DataFrame
        ``{"lineup_actions": ..., "possessions": ..., "stints": ...,
        "final_stats": ...}``.

    Raises
    ------
    ValueError
        If the reconstruction fails a consistency check.

    TODO
    ----
    1. Starters -> lineups -> stints.
    2. Possessions.
    3. Final accumulated stats; compare with :func:`compare_with_box_score`.
    """
    raise NotImplementedError("Implement reconstruct_game.")


def compare_with_box_score(
    reconstructed: pd.DataFrame,
    box_score_players: pd.DataFrame,
) -> pd.DataFrame:
    """
    Measure how well reconstructed final stats match the official box score.

    Parameters
    ----------
    reconstructed : pd.DataFrame
        Output of :func:`accumulate_player_stats` at the final buzzer.
    box_score_players : pd.DataFrame
        Official player stats.

    Returns
    -------
    pd.DataFrame
        One row per player and statistic with official value, reconstructed
        value, and difference. Use it to measure reconstruction accuracy
        across many games.

    TODO
    ----
    1. Align on player ID.
    2. Compute differences per statistic, including minutes from stints.
    """
    raise NotImplementedError("Implement compare_with_box_score.")
