"""
Track which ten players are on the court and derive player stints.

Starting from the five starters per team and applying every substitution in
order gives the on-court lineup at each action. A *stint* is one continuous
stretch a player spends on the court.

Notes
-----
Play-by-play does not record substitutions made during the break between
periods. A player can therefore appear in the second quarter without a
"sub in" row. Common remedy: infer each period's starters from the players
who record any action in that period before being substituted out. This is
a known hard problem; test it against box-score minutes.
"""

from collections.abc import Iterable

import pandas as pd


def lineup_key(player_ids: Iterable[int]) -> str:
    """
    Build an order-independent identifier for a set of players.

    Parameters
    ----------
    player_ids : Iterable of int
        Usually five player IDs.

    Returns
    -------
    str
        Sorted IDs joined by '-', e.g. ``'201939-203110-1626172-...'``.

    Raises
    ------
    ValueError
        If IDs repeat.

    TODO
    ----
    1. Check uniqueness, sort, join.
    """
    raise NotImplementedError("Implement lineup_key.")


def get_game_starters(box_score_players: pd.DataFrame) -> dict[int, list[int]]:
    """
    Identify the five starters of each team from a traditional box score.

    Parameters
    ----------
    box_score_players : pd.DataFrame
        Cleaned ``PlayerStats`` from BoxScoreTraditionalV3 for one game.

    Returns
    -------
    dict of int to list of int
        Team ID to five starter player IDs.

    Raises
    ------
    ValueError
        If a team does not have exactly five starters.

    Notes
    -----
    Determine on real data which column marks starters (a filled
    ``position`` is one hypothesis). Verify before relying on it.

    TODO
    ----
    1. Find the starter indicator.
    2. Group by team; check counts.
    """
    raise NotImplementedError("Implement get_game_starters.")


def infer_period_starters(actions: pd.DataFrame, period: int, team_id: int) -> list[int]:
    """
    Infer the five players a team had on court at the start of a period.

    Parameters
    ----------
    actions : pd.DataFrame
        Cleaned play-by-play for one game.
    period : int
        Period number (1-4 regulation, 5+ overtime).
    team_id : int
        Team to infer.

    Returns
    -------
    list of int
        Five player IDs.

    Raises
    ------
    ValueError
        If five players cannot be determined from the period's actions.

    Notes
    -----
    A player who records an action in the period before any substitution
    involving them was on court at the start. A player who is subbed *in*
    first was not. Some players play a whole period without recording an
    action, which is why this can fail.

    TODO
    ----
    1. Scan the period's actions in order.
    2. Classify players as starters / non-starters by first appearance.
    3. Handle fewer than five found (fallback: previous period's lineup).
    """
    raise NotImplementedError("Implement infer_period_starters.")


def track_lineups(actions: pd.DataFrame, starters: dict[int, list[int]]) -> pd.DataFrame:
    """
    Attach the on-court lineup of both teams to every action.

    Parameters
    ----------
    actions : pd.DataFrame
        Cleaned play-by-play for one game, sorted.
    starters : dict of int to list of int
        Output of :func:`get_game_starters`.

    Returns
    -------
    pd.DataFrame
        ``actions`` plus ``home_lineup_key`` and ``away_lineup_key``.

    Raises
    ------
    ValueError
        If a substitution removes a player who is not on court, or a lineup
        does not have five players.

    TODO
    ----
    1. Start from ``starters``.
    2. At each period start, reset with :func:`infer_period_starters`.
    3. Apply substitutions in order.
    4. Assert five players per team after every change.
    """
    raise NotImplementedError("Implement track_lineups.")


def build_player_stints(
    lineup_actions: pd.DataFrame,
    reconstruction_version: str = "v0",
) -> pd.DataFrame:
    """
    Convert per-action lineups into one row per player stint.

    Parameters
    ----------
    lineup_actions : pd.DataFrame
        Output of :func:`track_lineups`.
    reconstruction_version : str
        Tag identifying the rules used.

    Returns
    -------
    pd.DataFrame
        Columns ``src.schemas.PLAYER_STINTS_COLUMNS`` (except ``stint_id``).

    Notes
    -----
    Validation: summed stint durations per player should match box-score
    minutes within a small tolerance. Report the distribution of
    differences, not just the mean.

    TODO
    ----
    1. Detect entry and exit times for each player.
    2. Compute duration and points for / against during the stint.
    3. Number stints per player.
    """
    raise NotImplementedError("Implement build_player_stints.")
