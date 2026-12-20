"""
Tests for ``src.evaluation`` and ``src.analytics``.

Metric tests compare against values computed by hand or by a trusted
reference implementation on tiny inputs.
"""

import pytest

from src.analytics import odds_math, probability  # noqa: F401
from src.evaluation import backtesting, calibration, metrics  # noqa: F401


@pytest.mark.skip(reason="Planned (Phase 12): metrics.crps_from_samples")
def test_crps_of_point_mass_equals_absolute_error():
    """If every sample equals x, CRPS(x, y) == |x - y|."""


@pytest.mark.skip(reason="Planned (Phase 12): metrics.brier_score")
def test_brier_score_perfect_forecast_is_zero():
    """Probabilities equal to the 0/1 outcomes score 0."""


@pytest.mark.skip(reason="Planned (Phase 12): calibration.pit_values")
def test_pit_is_uniform_for_correct_model(rng):
    """Outcomes drawn from the forecast distribution give roughly uniform PIT values."""


@pytest.mark.skip(reason="Planned (Phase 12): backtesting.walk_forward_dates")
def test_walk_forward_never_trains_on_future():
    """Every yielded training cutoff is <= every date it predicts."""


@pytest.mark.skip(reason="Planned (Phase 12): odds_math.american_to_decimal")
@pytest.mark.parametrize(("american", "decimal"), [(-110, 1.9090909), (150, 2.5), (-200, 1.5)])
def test_american_to_decimal(american, decimal):
    """Standard conversions."""


@pytest.mark.skip(reason="Planned (Phase 12): odds_math.remove_vig")
def test_remove_vig_sums_to_one():
    """De-vigged probabilities of a two-way -110/-110 market are 0.5 and 0.5."""


@pytest.mark.skip(reason="Planned (Phase 11): probability.probability_over_under")
def test_over_under_push_sum_to_one():
    """over + under + push == 1 for integer and half-point lines."""
