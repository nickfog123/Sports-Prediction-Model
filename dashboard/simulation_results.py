"""
Dashboard page: distributions and probabilities from a simulation run.

Planned for Phase 13.
"""

from pathlib import Path

import pandas as pd


def load_simulation_results(path: Path) -> pd.DataFrame:
    """
    Load saved simulation samples from ``results/predictions``.

    Parameters
    ----------
    path : Path
        A samples file written by ``scripts/run_simulation.py``.

    Returns
    -------
    pd.DataFrame
        Long-format samples (simulation, player, statistics).
    """
    raise NotImplementedError("Planned: load simulation results.")


def render_simulation_results_page() -> None:
    """
    Draw histograms, CDFs, and over/under probabilities for chosen lines.

    Returns
    -------
    None
    """
    raise NotImplementedError("Planned: render simulation results page.")
