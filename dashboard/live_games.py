"""
Dashboard page: games in progress and live player projections.

Planned for Phase 13. Reads ``games``, ``live_snapshots``, and
``predictions``; never calls the live API directly (the poller in
``scripts/monitor_live_games.py`` does that).
"""

import sqlite3

import pandas as pd


def load_live_games(conn: sqlite3.Connection) -> pd.DataFrame:
    """
    Load today's games with their latest snapshot.

    Parameters
    ----------
    conn : sqlite3.Connection
        Read-only connection.

    Returns
    -------
    pd.DataFrame
        One row per game: teams, score, period, clock, status.
    """
    raise NotImplementedError("Planned: load live games.")


def load_live_projections(conn: sqlite3.Connection, game_id: str) -> pd.DataFrame:
    """
    Load the most recent live predictions for one game.

    Parameters
    ----------
    conn : sqlite3.Connection
        Read-only connection.
    game_id : str
        Game to display.

    Returns
    -------
    pd.DataFrame
        One row per player and statistic with the current value and the
        projected distribution summary.
    """
    raise NotImplementedError("Planned: load live projections.")


def render_live_games_page() -> None:
    """
    Draw the live games page.

    Returns
    -------
    None
    """
    raise NotImplementedError("Planned: render live games page.")
