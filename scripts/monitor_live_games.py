"""
Poll today's games and store provisional live snapshots.

Usage (from the project root, with the virtual environment active)::

    python -m scripts.monitor_live_games
    python -m scripts.monitor_live_games --interval 60 --max-iterations 5

Stop with Ctrl+C. Argument parsing is implemented; the work in
:func:`main` is yours.
"""

import argparse
from collections.abc import Sequence

from src.config import LIVE_POLL_INTERVAL_SECONDS


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument(
        "--interval",
        type=int,
        default=LIVE_POLL_INTERVAL_SECONDS,
        help="Seconds between polls.",
    )
    parser.add_argument(
        "--max-iterations",
        type=int,
        default=None,
        help="Stop after this many polls (default: until no game is live).",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    """
    Run the live poller.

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
    1. Refresh ``players`` so new signings satisfy foreign keys.
    2. ``ingestion.live_feed.poll_live_games``.
    3. Catch ``KeyboardInterrupt`` and exit with 0.
    """
    args = parse_args(argv)  # noqa: F841  (used once main is implemented)
    raise NotImplementedError("Implement scripts/monitor_live_games.py main().")


if __name__ == "__main__":
    raise SystemExit(main())
