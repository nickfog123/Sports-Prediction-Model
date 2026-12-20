-- =============================================================================
-- nba-live-prob SQLite schema
-- =============================================================================
--
-- Status: PLACEHOLDER. No SQL statements have been written yet.
--
-- This file is executed by src/database/connection.py::initialize_schema()
-- with sqlite3.Connection.executescript(). Because it contains only comments,
-- running it today creates nothing.
--
-- The full design (columns, types, keys, indexes, relationships) lives in
-- docs/database_design.md. Column names must also match the tuples in
-- src/schemas.py.
--
-- Rules for the statements you write here:
--   * Use CREATE TABLE IF NOT EXISTS and CREATE INDEX IF NOT EXISTS so the
--     script is idempotent.
--   * Create parent tables before child tables (order below already does).
--   * Game IDs are TEXT. Player and team IDs are INTEGER.
--   * Dates are TEXT 'YYYY-MM-DD'; timestamps are TEXT UTC ISO 8601.
--   * Booleans are INTEGER with CHECK (col IN (0, 1)).
--   * Consider STRICT tables (SQLite >= 3.37) to reject wrongly typed values.
--   * PRAGMA foreign_keys is per connection; it is set in connection.py,
--     not here.
--
-- References:
--   https://www.sqlite.org/lang_createtable.html
--   https://www.sqlite.org/lang_createindex.html
--   https://www.sqlite.org/stricttables.html
--   https://www.sqlite.org/lang_upsert.html
-- =============================================================================


-- -----------------------------------------------------------------------------
-- 1. players
-- -----------------------------------------------------------------------------
-- One row per NBA player (stable PERSON_ID). No team column: a player's team
-- is recorded per game in player_game_logs, which handles trades.
-- PK: player_id
-- TODO: CREATE TABLE IF NOT EXISTS players (...);


-- -----------------------------------------------------------------------------
-- 2. teams
-- -----------------------------------------------------------------------------
-- One row per franchise (stable TEAM_ID).
-- PK: team_id
-- TODO: CREATE TABLE IF NOT EXISTS teams (...);
-- TODO: CREATE UNIQUE INDEX on abbreviation (current abbreviations only).


-- -----------------------------------------------------------------------------
-- 3. games
-- -----------------------------------------------------------------------------
-- One row per game. status moves scheduled -> live -> final.
-- PK: game_id (TEXT)
-- FK: home_team_id, away_team_id -> teams(team_id)
-- CHECK: home_team_id <> away_team_id; status IN (...)
-- TODO: CREATE TABLE IF NOT EXISTS games (...);
-- TODO: indexes on (season, season_type), (game_date), (home_team_id),
--       (away_team_id).


-- -----------------------------------------------------------------------------
-- 4. player_game_logs   (FINAL statistics only)
-- -----------------------------------------------------------------------------
-- PK: (game_id, player_id)
-- FK: game_id -> games; player_id -> players; team_id, opponent_team_id -> teams
-- TODO: CREATE TABLE IF NOT EXISTS player_game_logs (...);
-- TODO: indexes on (player_id, game_date), (team_id, game_date),
--       (season, season_type).


-- -----------------------------------------------------------------------------
-- 5. team_game_logs   (FINAL statistics only)
-- -----------------------------------------------------------------------------
-- PK: (game_id, team_id)
-- FK: game_id -> games; team_id, opponent_team_id -> teams
-- TODO: CREATE TABLE IF NOT EXISTS team_game_logs (...);
-- TODO: indexes on (team_id, game_date), (season, season_type).


-- -----------------------------------------------------------------------------
-- 6. player_advanced_stats   (per game, from BoxScoreAdvancedV3)
-- -----------------------------------------------------------------------------
-- PK: (game_id, player_id)
-- FK: game_id -> games; player_id -> players; team_id -> teams
-- TODO: CREATE TABLE IF NOT EXISTS player_advanced_stats (...);
-- TODO: index on (player_id, game_id).


-- -----------------------------------------------------------------------------
-- 7. team_advanced_stats   (per game, from BoxScoreAdvancedV3)
-- -----------------------------------------------------------------------------
-- PK: (game_id, team_id)
-- FK: game_id -> games; team_id -> teams
-- TODO: CREATE TABLE IF NOT EXISTS team_advanced_stats (...);


-- -----------------------------------------------------------------------------
-- 8. play_by_play   (from PlayByPlayV3)
-- -----------------------------------------------------------------------------
-- PK: (game_id, action_number)  -- verify uniqueness in Phase 5
-- FK: game_id -> games; team_id -> teams (nullable); player_id -> players
--     (nullable)
-- TODO: CREATE TABLE IF NOT EXISTS play_by_play (...);
-- TODO: indexes on (game_id, period, elapsed_game_seconds), (player_id),
--       (game_id, action_type).


-- -----------------------------------------------------------------------------
-- 9. player_stints   (DERIVED from play_by_play)
-- -----------------------------------------------------------------------------
-- PK: stint_id INTEGER PRIMARY KEY
-- UNIQUE: (game_id, player_id, stint_number)
-- FK: game_id -> games; player_id -> players; team_id -> teams
-- CHECK: end_elapsed_seconds >= start_elapsed_seconds
-- TODO: CREATE TABLE IF NOT EXISTS player_stints (...);
-- TODO: index on (player_id, game_id).


-- -----------------------------------------------------------------------------
-- 10. possessions   (DERIVED from play_by_play)
-- -----------------------------------------------------------------------------
-- PK: possession_id INTEGER PRIMARY KEY
-- UNIQUE: (game_id, possession_number)
-- FK: game_id -> games; offense_team_id, defense_team_id -> teams
-- TODO: CREATE TABLE IF NOT EXISTS possessions (...);
-- TODO: indexes on (offense_team_id), (offense_lineup_key).


-- -----------------------------------------------------------------------------
-- 11. live_snapshots   (PROVISIONAL in-game statistics)
-- -----------------------------------------------------------------------------
-- Kept separate from player_game_logs. Never read by historical training code.
-- PK: snapshot_id INTEGER PRIMARY KEY
-- UNIQUE: (game_id, player_id, captured_at_utc)
-- FK: game_id -> games; player_id -> players; team_id -> teams
-- TODO: CREATE TABLE IF NOT EXISTS live_snapshots (...);
-- TODO: index on (game_id, captured_at_utc).


-- -----------------------------------------------------------------------------
-- 12. predictions
-- -----------------------------------------------------------------------------
-- PK: prediction_id INTEGER PRIMARY KEY
-- UNIQUE: (game_id, player_id, stat, model_name, model_version, is_backtest,
--          game_elapsed_seconds, information_cutoff_utc)
-- FK: game_id -> games; player_id -> players
-- CHECK: information_cutoff_utc <= created_at_utc for live predictions
-- TODO: CREATE TABLE IF NOT EXISTS predictions (...);
-- TODO: indexes on (game_id, player_id), (model_name, model_version).


-- -----------------------------------------------------------------------------
-- 13. sync_history
-- -----------------------------------------------------------------------------
-- Audit log of every download / update attempt.
-- PK: sync_id INTEGER PRIMARY KEY
-- FK: none (game_id is informational; the game may not exist yet)
-- TODO: CREATE TABLE IF NOT EXISTS sync_history (...);
-- TODO: indexes on (endpoint, season, season_type, status), (started_at_utc).


-- -----------------------------------------------------------------------------
-- 14. Views (optional)
-- -----------------------------------------------------------------------------
-- TODO: CREATE VIEW IF NOT EXISTS v_player_team_history AS
--       SELECT player_id, team_id, season, MIN(game_date), MAX(game_date) ...
--       FROM player_game_logs GROUP BY player_id, team_id, season;
