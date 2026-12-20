r"""
Matchup features: how a specific opponent changes a player's expectation.

Mathematical objective
----------------------
Quantify the multiplicative (or additive) adjustment to a player's baseline
rates implied by the opponent's defense and the expected game pace, e.g.
:math:`\lambda_{\text{adj}} = \lambda_{\text{player}} \cdot
\frac{\text{opp allowed rate}}{\text{league rate}}`, and test whether the
adjustment improves predictions over the unadjusted baseline.

Status: planned (Phase 8).
"""

import pandas as pd


def opponent_allowed_rates(team_logs: pd.DataFrame, as_of_date: str) -> pd.DataFrame:
    """
    Statistics each team allows per possession, relative to league average.

    Parameters
    ----------
    team_logs : pd.DataFrame
        Team game logs with opponent statistics.
    as_of_date : str
        Cutoff date (strict).

    Returns
    -------
    pd.DataFrame
        One row per team with allowed-rate ratios (1.0 = league average).
    """
    raise NotImplementedError("Planned: opponent allowed rates.")


def expected_game_pace(home_pace: float, away_pace: float, league_pace: float) -> float:
    r"""
    Combine two teams' paces into an expected game pace.

    Parameters
    ----------
    home_pace : float
        Home team's pace.
    away_pace : float
        Away team's pace.
    league_pace : float
        League-average pace.

    Returns
    -------
    float
        Expected possessions per team for the game.

    Notes
    -----
    Candidate forms to compare: arithmetic mean, and the multiplicative
    form :math:`p_h p_a / p_{\text{league}}`. Choose by backtest error.
    """
    raise NotImplementedError("Planned: expected game pace.")


def build_matchup_features(
    player_features: pd.DataFrame,
    opponent_features: pd.DataFrame,
    game_pace: float,
) -> pd.DataFrame:
    """
    Join player features with the opponent's features for one game.

    Parameters
    ----------
    player_features : pd.DataFrame
        Output of ``player_features.build_player_feature_matrix``.
    opponent_features : pd.DataFrame
        Opponent row(s) from ``team_features.build_team_feature_matrix``.
    game_pace : float
        Output of :func:`expected_game_pace`.

    Returns
    -------
    pd.DataFrame
        Player rows with matchup-adjusted columns added.
    """
    raise NotImplementedError("Planned: matchup features.")
