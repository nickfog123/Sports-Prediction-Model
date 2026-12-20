"""
Out-of-sample evaluation of forecasts.

backtesting
    Walk-forward evaluation over historical dates.
metrics
    Scoring rules for point and distribution forecasts.
calibration
    Do predicted probabilities match observed frequencies?
historical_replay
    In-game forecasts on past games, using only information available at
    each moment.

Rules: evaluate only on data the model never saw during fitting, always
report the baseline's score next to the model's, and report uncertainty
(e.g. bootstrap intervals) for score differences.

Status: planned (Phase 12). Signatures and objectives only.
"""
