"""
Walk-forward backtest of a model against a baseline.

Usage (from the project root, with the virtual environment active)::

    python -m scripts.run_backtest --start-date 2024-01-01 --end-date 2024-03-31 --model baseline

Planned for Phase 12. Argument parsing is implemented; the work in
:func:`main` is yours.
"""

import argparse
from collections.abc import Sequence


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--start-date", required=True, help="First evaluation date, YYYY-MM-DD.")
    parser.add_argument("--end-date", required=True, help="Last evaluation date, YYYY-MM-DD.")
    parser.add_argument("--model", default="baseline", help="Model name to evaluate.")
    parser.add_argument("--baseline", default="season_average", help="Reference model.")
    parser.add_argument("--stat", default="pts", help="Statistic to forecast.")
    parser.add_argument("--refit-every-days", type=int, default=7)
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    """
    Run the backtest and write results.

    Parameters
    ----------
    argv : Sequence of str, optional
        Command-line arguments.

    Returns
    -------
    int
        Process exit code.

    TODO
    ----
    1. Open a read-only connection.
    2. Look up fit / predict functions for ``--model`` and ``--baseline``.
    3. ``evaluation.backtesting.run_backtest`` for both.
    4. ``compare_to_baseline``; save to ``results/backtests``.
    """
    args = parse_args(argv)  # noqa: F841  (used once main is implemented)
    raise NotImplementedError("Implement scripts/run_backtest.py main().")


if __name__ == "__main__":
    raise SystemExit(main())
