"""
Tests for ``src.simulation``.

Simulation tests check invariants (scores never decrease, five players per
team on court, the game always ends) and reproducibility (same seed, same
result).
"""

import pytest

from src.simulation import distributions, game_state, monte_carlo, overtime  # noqa: F401


@pytest.mark.skip(reason="Planned (Phase 11): monte_carlo.run_simulations")
def test_same_seed_gives_identical_results():
    """Two runs with the same seed return identical DataFrames."""


@pytest.mark.skip(reason="Planned (Phase 11): monte_carlo.run_simulations")
def test_different_seeds_give_different_results():
    """Two runs with different seeds differ."""


@pytest.mark.skip(reason="Planned (Phase 11): monte_carlo.simulate_game")
def test_simulated_game_always_ends_with_a_winner(rng):
    """No simulated game ends tied; overtime resolves ties."""


@pytest.mark.skip(reason="Planned (Phase 11): distributions.summarize_samples")
def test_summarize_samples_on_known_array():
    """Quantiles of np.arange(101) are 10, 25, 50, 75, 90."""


@pytest.mark.skip(reason="Planned (Phase 11): overtime.needs_overtime")
def test_needs_overtime_only_when_tied():
    """Tied after period 4 -> True; leading -> False."""
