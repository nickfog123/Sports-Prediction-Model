"""
Shared names, identifier formats, and table column contracts.

This module is the Python-side mirror of ``docs/database_design.md`` and
``src/database/schema.sql``. Cleaning, validation, and insert code import the
column tuples from here instead of retyping column names, so a rename only
has to happen in three places: the design document, the SQL file, and here.

The module contains constants only. It performs no I/O.

Notes
-----
Conventions used by every table:

* NBA ``PERSON_ID`` and ``TEAM_ID`` values are stored as ``INTEGER`` and used
  as stable primary keys.
* Game IDs are 10-character strings such as ``'0022300001'`` and are stored
  as ``TEXT`` so the leading zeros survive.
* Dates are ISO 8601 ``TEXT`` (``'YYYY-MM-DD'``); timestamps are UTC ISO 8601
  with a ``_utc`` suffix in the column name.
* Booleans are ``INTEGER`` 0/1 because SQLite has no boolean type.
"""

# ---------------------------------------------------------------------------
# Identifier and enumeration formats
# ---------------------------------------------------------------------------

#: Season strings look like '2016-17'.
SEASON_PATTERN: str = r"^\d{4}-\d{2}$"

#: Game IDs are exactly ten digits, e.g. '0022300001'.
GAME_ID_PATTERN: str = r"^\d{10}$"
GAME_ID_LENGTH: int = 10

#: First three characters of a game ID encode the competition type.
#: TODO: Confirm each prefix against real IDs in Phase 2 (see
#: docs/data_dictionary.md, "Game ID structure").
GAME_ID_TYPE_PREFIXES: dict[str, str] = {
    "001": "Pre Season",
    "002": "Regular Season",
    "003": "All Star",
    "004": "Playoffs",
    "005": "PlayIn",
}

#: Season types this project stores. Strings match nba_api parameter values.
VALID_SEASON_TYPES: tuple[str, ...] = (
    "Pre Season",
    "Regular Season",
    "PlayIn",
    "Playoffs",
)

#: Lifecycle of a row in the ``games`` table.
GAME_STATUSES: tuple[str, ...] = ("scheduled", "live", "final", "postponed")

#: Outcome of one entry in ``sync_history``.
SYNC_STATUSES: tuple[str, ...] = ("started", "success", "partial", "failed")

#: Box-score counting statistics shared by player and team logs.
COUNTING_STATS: tuple[str, ...] = (
    "fgm",
    "fga",
    "fg3m",
    "fg3a",
    "ftm",
    "fta",
    "oreb",
    "dreb",
    "reb",
    "ast",
    "stl",
    "blk",
    "tov",
    "pf",
    "pts",
)

# ---------------------------------------------------------------------------
# Table names
# ---------------------------------------------------------------------------

#: Allow-list of table names. SQL identifiers cannot be bound as query
#: parameters, so any function that accepts a table name must check it
#: against this tuple before formatting it into SQL.
TABLE_NAMES: tuple[str, ...] = (
    "players",
    "teams",
    "games",
    "player_game_logs",
    "team_game_logs",
    "player_advanced_stats",
    "team_advanced_stats",
    "play_by_play",
    "player_stints",
    "possessions",
    "live_snapshots",
    "predictions",
    "sync_history",
)

# ---------------------------------------------------------------------------
# Column contracts (keep in sync with docs/database_design.md)
# ---------------------------------------------------------------------------

PLAYERS_COLUMNS: tuple[str, ...] = (
    "player_id",
    "full_name",
    "first_name",
    "last_name",
    "birth_date",
    "height_inches",
    "weight_lbs",
    "position",
    "country",
    "draft_year",
    "draft_round",
    "draft_number",
    "from_year",
    "to_year",
    "is_active",
    "updated_at_utc",
)

TEAMS_COLUMNS: tuple[str, ...] = (
    "team_id",
    "abbreviation",
    "nickname",
    "city",
    "state",
    "full_name",
    "year_founded",
    "updated_at_utc",
)

GAMES_COLUMNS: tuple[str, ...] = (
    "game_id",
    "season",
    "season_type",
    "game_date",
    "home_team_id",
    "away_team_id",
    "home_score",
    "away_score",
    "num_periods",
    "status",
    "updated_at_utc",
)

PLAYER_GAME_LOGS_COLUMNS: tuple[str, ...] = (
    "game_id",
    "player_id",
    "team_id",
    "opponent_team_id",
    "season",
    "season_type",
    "game_date",
    "is_home",
    "win_loss",
    "minutes",
    *COUNTING_STATS,
    "plus_minus",
    "source",
    "ingested_at_utc",
)

TEAM_GAME_LOGS_COLUMNS: tuple[str, ...] = (
    "game_id",
    "team_id",
    "opponent_team_id",
    "season",
    "season_type",
    "game_date",
    "is_home",
    "win_loss",
    "minutes",
    *COUNTING_STATS,
    "plus_minus",
    "source",
    "ingested_at_utc",
)

#: Rate statistics shared by the per-game advanced tables.
ADVANCED_RATE_STATS: tuple[str, ...] = (
    "offensive_rating",
    "defensive_rating",
    "net_rating",
    "assist_percentage",
    "assist_to_turnover",
    "assist_ratio",
    "offensive_rebound_percentage",
    "defensive_rebound_percentage",
    "rebound_percentage",
    "turnover_ratio",
    "effective_field_goal_percentage",
    "true_shooting_percentage",
    "usage_percentage",
    "pace",
    "possessions",
    "pie",
)

PLAYER_ADVANCED_STATS_COLUMNS: tuple[str, ...] = (
    "game_id",
    "player_id",
    "team_id",
    "minutes",
    *ADVANCED_RATE_STATS,
    "source",
    "ingested_at_utc",
)

TEAM_ADVANCED_STATS_COLUMNS: tuple[str, ...] = (
    "game_id",
    "team_id",
    "minutes",
    *ADVANCED_RATE_STATS,
    "source",
    "ingested_at_utc",
)

PLAY_BY_PLAY_COLUMNS: tuple[str, ...] = (
    "game_id",
    "action_number",
    "action_id",
    "period",
    "clock",
    "seconds_remaining_period",
    "elapsed_game_seconds",
    "team_id",
    "player_id",
    "action_type",
    "sub_type",
    "description",
    "location",
    "is_field_goal",
    "shot_value",
    "shot_result",
    "shot_distance",
    "x_legacy",
    "y_legacy",
    "score_home",
    "score_away",
    "points_total",
    "ingested_at_utc",
)

PLAYER_STINTS_COLUMNS: tuple[str, ...] = (
    "stint_id",
    "game_id",
    "player_id",
    "team_id",
    "stint_number",
    "start_period",
    "end_period",
    "start_elapsed_seconds",
    "end_elapsed_seconds",
    "duration_seconds",
    "start_action_number",
    "end_action_number",
    "team_points_for",
    "team_points_against",
    "reconstruction_version",
)

POSSESSIONS_COLUMNS: tuple[str, ...] = (
    "possession_id",
    "game_id",
    "possession_number",
    "period",
    "offense_team_id",
    "defense_team_id",
    "start_action_number",
    "end_action_number",
    "start_elapsed_seconds",
    "end_elapsed_seconds",
    "duration_seconds",
    "points",
    "end_reason",
    "offense_lineup_key",
    "defense_lineup_key",
    "score_margin_start",
    "reconstruction_version",
)

LIVE_SNAPSHOTS_COLUMNS: tuple[str, ...] = (
    "snapshot_id",
    "game_id",
    "captured_at_utc",
    "game_status",
    "period",
    "game_clock",
    "seconds_remaining_period",
    "home_score",
    "away_score",
    "player_id",
    "team_id",
    "is_on_court",
    "is_starter",
    "minutes",
    *COUNTING_STATS,
    "plus_minus",
    "raw_payload_path",
)

PREDICTIONS_COLUMNS: tuple[str, ...] = (
    "prediction_id",
    "game_id",
    "player_id",
    "stat",
    "created_at_utc",
    "information_cutoff_utc",
    "game_elapsed_seconds",
    "model_name",
    "model_version",
    "is_backtest",
    "n_simulations",
    "random_seed",
    "mean",
    "std",
    "q10",
    "q25",
    "q50",
    "q75",
    "q90",
    "market_line",
    "prob_over",
    "prob_under",
    "sportsbook",
    "over_odds_american",
    "under_odds_american",
    "samples_path",
)

SYNC_HISTORY_COLUMNS: tuple[str, ...] = (
    "sync_id",
    "endpoint",
    "season",
    "season_type",
    "game_id",
    "parameters_json",
    "started_at_utc",
    "finished_at_utc",
    "status",
    "rows_received",
    "rows_written",
    "error_message",
    "nba_api_version",
)

#: Column tuple for every table, keyed by table name.
TABLE_COLUMNS: dict[str, tuple[str, ...]] = {
    "players": PLAYERS_COLUMNS,
    "teams": TEAMS_COLUMNS,
    "games": GAMES_COLUMNS,
    "player_game_logs": PLAYER_GAME_LOGS_COLUMNS,
    "team_game_logs": TEAM_GAME_LOGS_COLUMNS,
    "player_advanced_stats": PLAYER_ADVANCED_STATS_COLUMNS,
    "team_advanced_stats": TEAM_ADVANCED_STATS_COLUMNS,
    "play_by_play": PLAY_BY_PLAY_COLUMNS,
    "player_stints": PLAYER_STINTS_COLUMNS,
    "possessions": POSSESSIONS_COLUMNS,
    "live_snapshots": LIVE_SNAPSHOTS_COLUMNS,
    "predictions": PREDICTIONS_COLUMNS,
    "sync_history": SYNC_HISTORY_COLUMNS,
}

#: Natural key of every table: the columns that identify one row and that an
#: upsert should treat as the conflict target. Surrogate ``*_id`` integer keys
#: (``stint_id``, ``possession_id``, ...) are excluded on purpose.
NATURAL_KEYS: dict[str, tuple[str, ...]] = {
    "players": ("player_id",),
    "teams": ("team_id",),
    "games": ("game_id",),
    "player_game_logs": ("game_id", "player_id"),
    "team_game_logs": ("game_id", "team_id"),
    "player_advanced_stats": ("game_id", "player_id"),
    "team_advanced_stats": ("game_id", "team_id"),
    "play_by_play": ("game_id", "action_number"),
    "player_stints": ("game_id", "player_id", "stint_number"),
    "possessions": ("game_id", "possession_number"),
    "live_snapshots": ("game_id", "player_id", "captured_at_utc"),
    "predictions": (
        "game_id",
        "player_id",
        "stat",
        "model_name",
        "model_version",
        "is_backtest",
        "game_elapsed_seconds",
        "information_cutoff_utc",
    ),
    "sync_history": ("sync_id",),
}

# ---------------------------------------------------------------------------
# API -> database column mappings
# ---------------------------------------------------------------------------

#: Maps raw nba_api column names to database column names, per table.
#: TODO: Fill these in after inspecting real responses in Phase 2. Example
#: entry for player game logs: ``"PLAYER_ID": "player_id"``. Columns that do
#: not appear in a mapping should be dropped deliberately, not silently.
API_TO_DB_COLUMNS: dict[str, dict[str, str]] = {
    "players": {},
    "teams": {},
    "player_game_logs": {},
    "team_game_logs": {},
    "player_advanced_stats": {},
    "team_advanced_stats": {},
    "play_by_play": {},
    "live_snapshots": {},
}
