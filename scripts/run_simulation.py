"""
Simulate the remainder of one game and summarize player distributions.

Usage (from the project root, with the virtual environment active)::

    python -m scripts.run_simulation --game-id 0022300001
    python -m scripts.run_simulation --game-id 0022300001 --n-simulations 2000 --seed 7

Planned for Phase 11. Argument parsing is implemented; the work in
:func:`main` is yours.
"""

import argparse
from collections.abc import Sequence

from src.config import N_SIMULATIONS, RANDOM_SEED


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument(
        "--game-id", required=True, help="Ten-character game ID (keep leading zeros)."
    )
    parser.add_argument(
        "--player-id", type=int, action="append", dest="player_ids", help="Repeatable."
    )
    parser.add_argument("--n-simulations", type=int, default=N_SIMULATIONS)
    parser.add_argument("--seed", type=int, default=RANDOM_SEED)
    parser.add_argument(
        "--elapsed-seconds",
        type=float,
        default=0.0,
        help="Start from this game time (historical replay); 0 = pre-game.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    """
    Run a simulation and store its summary.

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
    1. Build the starting state (pre-game, live, or reconstructed).
    2. Load fitted model parameters from ``saved_models/``.
    3. ``simulation.monte_carlo.run_simulations``.
    4. Summarize and write to ``predictions`` and ``results/predictions``.
    """
    args = parse_args(argv)  # noqa: F841  (used once main is implemented)
    raise NotImplementedError("Implement scripts/run_simulation.py main().")


if __name__ == "__main__":
    raise SystemExit(main())
