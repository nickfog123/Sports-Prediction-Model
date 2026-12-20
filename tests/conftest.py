"""
Shared pytest fixtures.

Safety rules enforced here for every test:

* Network access is blocked unless a test is marked ``@pytest.mark.network``.
  Unit tests must run offline against synthetic data.
* Database tests use a throw-away file under pytest's ``tmp_path``, never
  ``data/database/nba.db``.

Synthetic data
--------------
Any fixture that fabricates statistics must say so in its name
(``synthetic_*``) and docstring. Synthetic values are for testing code
paths only and must never be presented as real NBA data.
"""

import socket
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from src.config import RANDOM_SEED


@pytest.fixture(autouse=True)
def block_network(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch) -> None:
    """Make any socket connection raise, except in tests marked ``network``."""
    if request.node.get_closest_marker("network") is not None:
        return

    def _blocked(*args: object, **kwargs: object) -> None:
        raise RuntimeError("Network access attempted in a test not marked 'network'.")

    monkeypatch.setattr(socket.socket, "connect", _blocked)
    monkeypatch.setattr(socket, "create_connection", _blocked)


@pytest.fixture
def tmp_db_path(tmp_path: Path) -> Path:
    """Path for a temporary SQLite database (the file is not created here)."""
    return tmp_path / "test_nba.db"


@pytest.fixture
def rng() -> np.random.Generator:
    """Seeded random generator so stochastic tests are reproducible."""
    return np.random.default_rng(RANDOM_SEED)


@pytest.fixture
def synthetic_player_game_logs() -> pd.DataFrame:
    """
    SYNTHETIC player game logs shaped like ``src.schemas.PLAYER_GAME_LOGS_COLUMNS``.

    TODO
    ----
    Build a handful of rows by hand (two teams, one game, a few players)
    whose numbers satisfy the box-score identities in
    ``src.processing.validation``. Add a ``# SYNTHETIC`` comment next to
    the data. Until then, tests that use this fixture are skipped.
    """
    pytest.skip("TODO: build the synthetic_player_game_logs fixture.")


@pytest.fixture
def synthetic_play_by_play() -> pd.DataFrame:
    """
    SYNTHETIC play-by-play for one short game segment.

    TODO
    ----
    Hand-write ~20 actions (jump ball, made and missed shots, a rebound, a
    turnover, a substitution, end of period) in the cleaned column layout.
    Until then, tests that use this fixture are skipped.
    """
    pytest.skip("TODO: build the synthetic_play_by_play fixture.")
