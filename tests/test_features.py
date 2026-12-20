"""
Tests for ``src.features``.

The most important property to test is the absence of look-ahead leakage:
a feature computed as of date *d* must not change when games on or after
*d* are added to the input.
"""

import pytest

from src.features import game_state_features, player_features, team_features  # noqa: F401


@pytest.mark.skip(reason="Planned (Phase 8): player_features.rolling_player_averages")
def test_rolling_average_ignores_future_games(synthetic_player_game_logs):
    """Appending games dated on/after ``as_of_date`` leaves the output unchanged."""


@pytest.mark.skip(reason="Planned (Phase 8): player_features.rolling_player_averages")
def test_rolling_average_matches_hand_calculation(synthetic_player_game_logs):
    """A 3-game window on SYNTHETIC data equals the hand-computed mean."""


@pytest.mark.skip(reason="Planned (Phase 8): player_features.exponentially_weighted_rates")
def test_ewm_per_minute_weights_numerator_and_denominator():
    """Per-minute EWM rate equals sum(w*x)/sum(w*m), not the mean of ratios."""


@pytest.mark.skip(reason="Planned (Phase 8): game_state_features.time_remaining_seconds")
def test_time_remaining_at_tipoff_is_2880():
    """Period 1 with 720 s on the clock -> 2880 s remaining."""
