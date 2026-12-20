"""
Tests for ``src.models``.

Model tests check mathematical properties (probabilities sum to one,
posteriors move toward data as samples grow, parameters are recovered from
data simulated with known values) rather than exact numbers.
"""

import pytest

from src.models import baseline, fouls, minutes, shooting, usage  # noqa: F401


@pytest.mark.skip(reason="Planned (Phase 9): baseline.season_average_baseline")
def test_season_average_baseline_uses_only_past_games(synthetic_player_game_logs):
    """Output does not change when future games are appended."""


@pytest.mark.skip(reason="Planned (Phase 9): baseline.fit_count_distribution")
def test_negative_binomial_recovers_parameters(rng):
    """Fitting to SYNTHETIC draws with known (mean, dispersion) recovers them within tolerance."""


@pytest.mark.skip(reason="Planned (Phase 10): shooting.posterior_make_probability")
def test_beta_binomial_posterior_mean():
    """Beta(2, 2) prior with 7/10 makes gives posterior mean 9/14."""


@pytest.mark.skip(reason="Planned (Phase 10): usage.lineup_usage_shares")
def test_usage_shares_sum_to_one():
    """Shares for any five-player lineup are non-negative and sum to 1."""


@pytest.mark.skip(reason="Planned (Phase 10): fouls.foul_out_probability")
def test_foul_out_probability_is_monotone():
    """Probability increases with current fouls and with minutes remaining."""
