"""
Tests for ``src.processing`` and ``src.utils.time_utils``.

These are pure functions; most tests need only a literal input and an
expected output. They are the best place to start test-driven development.
"""

import pytest

from src.processing import cleaning, lineups, possessions, transformation, validation  # noqa: F401
from src.utils import time_utils  # noqa: F401


@pytest.mark.skip(reason="TODO: implement time_utils.season_from_start_year")
@pytest.mark.parametrize(
    ("year", "expected"), [(2016, "2016-17"), (1999, "1999-00"), (2009, "2009-10")]
)
def test_season_from_start_year(year, expected):
    """Season strings are formatted correctly, including the century boundary."""


@pytest.mark.skip(reason="TODO: implement time_utils.season_range")
def test_season_range_inclusive():
    """('2016-17', '2018-19') -> ['2016-17', '2017-18', '2018-19']."""


@pytest.mark.skip(reason="TODO: implement time_utils.infer_current_season")
@pytest.mark.parametrize(
    ("iso_date", "expected"),
    [("2026-03-01", "2025-26"), ("2026-11-01", "2026-27"), ("2026-08-15", "2025-26")],
)
def test_infer_current_season(iso_date, expected):
    """The season rolls over in October."""


@pytest.mark.skip(reason="TODO: implement time_utils.parse_iso8601_duration")
@pytest.mark.parametrize(
    ("value", "seconds"), [("PT11M45.00S", 705.0), ("PT00M00.00S", 0.0), ("PT05M", 300.0)]
)
def test_parse_iso8601_duration(value, seconds):
    """NBA clock strings convert to seconds."""


@pytest.mark.skip(reason="TODO: implement time_utils.elapsed_game_seconds")
@pytest.mark.parametrize(
    ("period", "remaining", "elapsed"), [(1, 720.0, 0.0), (2, 720.0, 720.0), (5, 300.0, 2880.0)]
)
def test_elapsed_game_seconds(period, remaining, elapsed):
    """Regulation periods are 720 s and overtime periods 300 s."""


@pytest.mark.skip(reason="TODO: implement cleaning.to_snake_case")
@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("PLUS_MINUS", "plus_minus"),
        ("personId", "person_id"),
        ("fieldGoalsMade", "field_goals_made"),
        ("PIE", "pie"),
    ],
)
def test_to_snake_case(name, expected):
    """Both API naming styles convert to snake_case."""


@pytest.mark.skip(reason="TODO: implement cleaning.parse_minutes")
@pytest.mark.parametrize(
    ("value", "minutes"),
    [("34:30", 34.5), (34, 34.0), ("PT25M30.00S", 25.5), (None, None), ("", None)],
)
def test_parse_minutes(value, minutes):
    """Every minutes format becomes decimal minutes; missing stays missing."""


@pytest.mark.skip(reason="TODO: implement cleaning.parse_matchup")
@pytest.mark.parametrize(
    ("matchup", "expected"),
    [("BOS vs. NYK", ("BOS", "NYK", True)), ("NYK @ BOS", ("NYK", "BOS", False))],
)
def test_parse_matchup(matchup, expected):
    """Home games use 'vs.', away games use '@'."""


@pytest.mark.skip(reason="TODO: implement validation.validate_game_id")
def test_validate_game_id_rejects_integers():
    """An int game ID raises TypeError (leading zeros already lost)."""


@pytest.mark.skip(reason="TODO: implement validation.check_box_score_identities")
def test_box_score_identities_flag_bad_rows(synthetic_player_game_logs):
    """A SYNTHETIC row with fgm > fga is reported; valid rows are not."""


@pytest.mark.skip(reason="TODO: implement transformation.build_games_table")
def test_build_games_table_one_row_per_game(synthetic_player_game_logs):
    """Two team rows per game become one games row with home and away IDs."""


@pytest.mark.skip(reason="TODO: implement possessions.estimate_possessions")
def test_estimate_possessions_simple_case():
    """Hand-computed example: FGA=80, FTA=20, OREB=10, TOV=15 -> 93.8 with c=0.44."""


@pytest.mark.skip(reason="TODO: implement lineups.track_lineups")
def test_lineups_always_have_five_players(synthetic_play_by_play):
    """After every action each team has exactly five players on court."""
