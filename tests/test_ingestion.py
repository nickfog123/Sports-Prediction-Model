"""
Tests for ``src.ingestion`` and ``src.utils.api_helpers``.

Unit tests here must not touch the network (blocked in ``conftest.py``).
Test request logic by replacing the nba_api endpoint with a fake object via
``monkeypatch``. Real-API checks, if you want them, go in tests marked
``@pytest.mark.network`` and are run deliberately with ``pytest -m network``.
"""

import pytest

from src.ingestion import game_logs, live_feed, play_by_play, players, teams  # noqa: F401
from src.utils import api_helpers  # noqa: F401


@pytest.mark.skip(reason="TODO: implement api_helpers.check_offline_mode")
def test_offline_mode_blocks_fetch():
    """``check_offline_mode(True)`` raises OfflineModeError."""


@pytest.mark.skip(reason="TODO: implement api_helpers.call_with_retries")
def test_call_with_retries_retries_transient_errors():
    """A fake that fails twice with Timeout then succeeds is called 3 times."""


@pytest.mark.skip(reason="TODO: implement api_helpers.call_with_retries")
def test_call_with_retries_does_not_retry_value_errors():
    """A non-transient error is raised after exactly one call."""


@pytest.mark.skip(reason="TODO: implement game_logs.fetch_player_game_logs")
def test_fetch_player_game_logs_passes_expected_parameters(monkeypatch):
    """With LeagueGameLog monkeypatched, the call receives season, season type, and 'P'."""


@pytest.mark.skip(reason="TODO: implement game_logs.game_log_file_path")
def test_game_log_file_path_format():
    """('2023-24', 'Regular Season', 'player') -> .../player_2023-24_regular_season.parquet."""


@pytest.mark.skip(reason="TODO: implement teams.get_static_teams")
def test_static_teams_has_thirty_unique_ids():
    """The bundled team list has 30 rows with unique IDs (no network)."""


@pytest.mark.skip(reason="TODO: implement live_feed.parse_scoreboard_games")
def test_parse_scoreboard_games_on_saved_payload():
    """A saved (or SYNTHETIC) scoreboard payload parses to one row per game."""
