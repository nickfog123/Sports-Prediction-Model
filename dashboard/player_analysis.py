"""
Dashboard page: one player's history and forecast distributions.

Planned for Phase 13.
"""

import sqlite3

import pandas as pd


def load_player_history(
    conn: sqlite3.Connection, player_id: int, season: str | None = None
) -> pd.DataFrame:
    """
    Load a player's finalized game logs.

    Parameters
    ----------
    conn : sqlite3.Connection
        Read-only connection.
    player_id : int
        Player to display.
    season : str, optional
        Restrict to one season.

    Returns
    -------
    pd.DataFrame
        Game logs ordered by date.
    """
    raise NotImplementedError("Planned: load player history.")


def render_player_analysis_page() -> None:
    """
    Draw the player analysis page (trend lines, distributions, splits).

    Returns
    -------
    None
    """
    raise NotImplementedError("Planned: render player analysis page.")
