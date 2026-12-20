"""
Sportsbook price conversions and comparisons.

Mathematical objective
----------------------
Convert American odds to implied probabilities, remove the bookmaker's
margin (vig) so the two sides of a market sum to one, and compare the
de-vigged market probability with the model's probability. Expected value
of a unit stake at decimal odds :math:`d` with win probability :math:`p` is
:math:`p(d - 1) - (1 - p)`.

Several de-vig methods exist (multiplicative / proportional, additive,
power, Shin). They give different answers for lopsided markets; compare
them rather than picking one by default.

Status: planned (Phase 12). Purely analytical; no betting functionality.
"""

from collections.abc import Sequence


def american_to_decimal(american_odds: int) -> float:
    """
    Convert American odds to decimal odds.

    Parameters
    ----------
    american_odds : int
        For example -110 or +150. Zero is invalid.

    Returns
    -------
    float
        Decimal odds (total return per unit stake).
    """
    raise NotImplementedError("Planned: American to decimal odds.")


def implied_probability(american_odds: int) -> float:
    """
    Raw implied probability of American odds (includes the vig).

    Parameters
    ----------
    american_odds : int
        Price of one side.

    Returns
    -------
    float
        :math:`1 / d`.
    """
    raise NotImplementedError("Planned: implied probability.")


def remove_vig(
    implied_probabilities: Sequence[float], method: str = "multiplicative"
) -> list[float]:
    """
    Normalize the implied probabilities of a market to sum to one.

    Parameters
    ----------
    implied_probabilities : Sequence of float
        Raw implied probabilities of every outcome of one market.
    method : str
        'multiplicative', 'additive', 'power', or 'shin'.

    Returns
    -------
    list of float
        Fair probabilities.
    """
    raise NotImplementedError("Planned: remove vig.")


def expected_value(model_probability: float, american_odds: int) -> float:
    """
    Compute the expected profit per unit stake under the model's probability.

    Parameters
    ----------
    model_probability : float
        Model's probability of the outcome.
    american_odds : int
        Offered price.

    Returns
    -------
    float
        Expected value per unit staked.
    """
    raise NotImplementedError("Planned: expected value.")
