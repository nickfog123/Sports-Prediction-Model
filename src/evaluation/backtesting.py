"""
Walk-forward backtesting.

Mathematical objective
----------------------
Estimate expected out-of-sample forecast error the way the system will be
used: for each evaluation date :math:`t`, fit on data before :math:`t`,
predict games on :math:`t`, score against outcomes, then move forward.
Random train/test splits are invalid here because they let the model learn
from the future.

Status: planned (Phase 12).
"""

import sqlite3
from collections.abc import Callable, Iterator
from typing import Any

import pandas as pd


def walk_forward_dates(
    game_dates: pd.Series,
    start_date: str,
    end_date: str,
    refit_every_days: int = 7,
) -> Iterator[tuple[str, list[str]]]:
    """
    Yield (training cutoff, evaluation dates) pairs in chronological order.

    Parameters
    ----------
    game_dates : pd.Series
        All game dates available.
    start_date : str
        First evaluation date.
    end_date : str
        Last evaluation date.
    refit_every_days : int
        How often the model is refitted.

    Yields
    ------
    tuple of (str, list of str)
        ``(train_cutoff, dates_to_predict)``; every predicted date is on or
        after ``train_cutoff``.
    """
    raise NotImplementedError("Planned: walk-forward dates.")


def run_backtest(
    conn: sqlite3.Connection,
    fit_fn: Callable[..., dict[str, Any]],
    predict_fn: Callable[..., pd.DataFrame],
    start_date: str,
    end_date: str,
    stat: str = "pts",
) -> pd.DataFrame:
    """
    Run a full walk-forward backtest for one model.

    Parameters
    ----------
    conn : sqlite3.Connection
        Read-only connection.
    fit_fn : Callable
        ``fit_fn(training_data) -> params``.
    predict_fn : Callable
        ``predict_fn(params, inputs) -> predictions DataFrame``.
    start_date, end_date : str
        Evaluation window.
    stat : str
        Statistic being forecast.

    Returns
    -------
    pd.DataFrame
        One row per (game, player) with prediction summaries, the observed
        value, and the information cutoff used.
    """
    raise NotImplementedError("Planned: run backtest.")


def compare_to_baseline(
    model_results: pd.DataFrame, baseline_results: pd.DataFrame, metric: str
) -> pd.DataFrame:
    """
    Paired comparison of a model against a baseline on the same rows.

    Parameters
    ----------
    model_results : pd.DataFrame
        Output of :func:`run_backtest` for the candidate model.
    baseline_results : pd.DataFrame
        Output for the baseline over the same games and players.
    metric : str
        Metric name from ``evaluation.metrics``.

    Returns
    -------
    pd.DataFrame
        Mean score for each, the mean difference, and a bootstrap interval
        for the difference.
    """
    raise NotImplementedError("Planned: compare to baseline.")
