"""
Interactive dashboard entry point.

Planned for Phase 13 with Streamlit (a *future* dependency, not installed
yet). Once Streamlit is added, run from the project root::

    streamlit run dashboard/app.py

Streamlit puts the script's folder (``dashboard/``) on ``sys.path``, not the
project root, so ``from src...`` imports will need the project root on the
path (e.g. ``pip install -e .`` or setting ``PYTHONPATH``). Decide on the
approach in Phase 13.

Dashboard code only *reads* the database and result files. It never
downloads data or fits models.

Pages
-----
live_games
    Today's games and live player projections.
player_analysis
    One player's history and predictive distributions.
simulation_results
    Distributions and event probabilities from a simulation run.
model_performance
    Backtest metrics and calibration plots.
"""


def main() -> None:
    """
    Build the page navigation and render the selected page.

    Returns
    -------
    None

    TODO
    ----
    1. Add Streamlit to requirements (Phase 13).
    2. Set the page config and a sidebar page selector.
    3. Call the selected page's ``render_*`` function.
    """
    raise NotImplementedError("Planned: dashboard entry point.")


if __name__ == "__main__":
    main()
