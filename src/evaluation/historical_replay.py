r"""
Replay past games as if they were live.

Mathematical objective
----------------------
Measure how in-game forecasts improve as information arrives. At chosen
checkpoints :math:`t_1 < t_2 < \dots` of a historical game, rebuild the
state from play-by-play strictly up to :math:`t_k`
(``processing.game_reconstruction.game_state_at``), produce a forecast, and
score it against the final outcome. Plotting score versus elapsed time
shows where the model adds value over a naive "current pace" projection.

Status: planned (Phase 12).
"""

import sqlite3
from collections.abc import Callable, Sequence
from typing import Any

import pandas as pd


def replay_game(
    conn: sqlite3.Connection,
    game_id: str,
    checkpoints_seconds: Sequence[float],
    forecast_fn: Callable[[dict[str, Any]], pd.DataFrame],
) -> pd.DataFrame:
    """
    Produce forecasts at several moments of one historical game.

    Parameters
    ----------
    conn : sqlite3.Connection
        Read-only connection.
    game_id : str
        Game to replay.
    checkpoints_seconds : Sequence of float
        Elapsed game times at which to forecast, e.g. every 6 minutes.
    forecast_fn : Callable
        Takes a game state, returns per-player forecasts.

    Returns
    -------
    pd.DataFrame
        One row per (checkpoint, player) with forecast summaries and the
        final observed values.
    """
    raise NotImplementedError("Planned: replay game.")


def naive_pace_projection(
    current_value: float, elapsed_seconds: float, total_seconds: float = 2880.0
) -> float:
    r"""
    Project a statistic by extrapolating the current per-second rate.

    Parameters
    ----------
    current_value : float
        Statistic so far.
    elapsed_seconds : float
        Game time elapsed.
    total_seconds : float
        Regulation length (2,880 s).

    Returns
    -------
    float
        :math:`x_t \cdot T / t`. A simple in-game baseline every in-game
        model must beat.
    """
    raise NotImplementedError("Planned: naive pace projection.")


def replay_many_games(
    conn: sqlite3.Connection,
    game_ids: Sequence[str],
    checkpoints_seconds: Sequence[float],
    forecast_fn: Callable[[dict[str, Any]], pd.DataFrame],
) -> pd.DataFrame:
    """
    Run :func:`replay_game` over many games and concatenate the results.

    Parameters
    ----------
    conn : sqlite3.Connection
        Read-only connection.
    game_ids : Sequence of str
        Games to replay.
    checkpoints_seconds : Sequence of float
        Checkpoints.
    forecast_fn : Callable
        Forecast function.

    Returns
    -------
    pd.DataFrame
        Combined replay results.
    """
    raise NotImplementedError("Planned: replay many games.")
