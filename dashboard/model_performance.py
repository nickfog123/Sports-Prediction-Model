"""
Dashboard page: backtest metrics and calibration diagnostics.

Planned for Phase 13. Always shows the baseline next to each model.
"""

from pathlib import Path

import pandas as pd


def load_backtest_results(results_dir: Path) -> pd.DataFrame:
    """
    Load saved backtest outputs from ``results/backtests``.

    Parameters
    ----------
    results_dir : Path
        Folder with backtest files.

    Returns
    -------
    pd.DataFrame
        Per-forecast results for every model run.
    """
    raise NotImplementedError("Planned: load backtest results.")


def render_model_performance_page() -> None:
    """
    Draw metric tables, reliability diagrams, and PIT histograms.

    Returns
    -------
    None
    """
    raise NotImplementedError("Planned: render model performance page.")
