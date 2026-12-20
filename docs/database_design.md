# Database design

Status: **proposed**. No SQL has been written yet. This document is the
specification for `src/database/schema.sql`; column names must also match
the tuples in `src/schemas.py`.

## Engine and location

- SQLite (version 3.50.4 ships with the project's Python 3.14 build; UPSERT
  needs 3.24+, STRICT tables need 3.37+).
- File: `data/database/nba.db` (`config.DATABASE_PATH`).
- `PRAGMA foreign_keys = ON` on every connection (it is off by default and
  is a per-connection setting).
- Optional `PRAGMA journal_mode = WAL` so the dashboard can read while the
  live poller writes. WAL creates `nba.db-wal` and `nba.db-shm` sidecar files
  (git-ignored).

## Conventions

| Concept | Storage | Example | Reason |
|---|---|---|---|
| Player ID | `INTEGER` | `201939` | NBA `PERSON_ID`, stable across teams and seasons |
| Team ID | `INTEGER` | `1610612738` | NBA `TEAM_ID`, stable across relocations and renames |
| Game ID | `TEXT` (10 chars) | `'0022300001'` | Leading zeros are significant |
| Season | `TEXT` | `'2023-24'` | Matches nba_api parameter format |
| Season type | `TEXT` | `'Regular Season'` | Matches nba_api parameter values |
| Date | `TEXT` ISO 8601 | `'2024-01-15'` | Sorts correctly; SQLite has no DATE type |
| Timestamp | `TEXT` UTC ISO 8601, suffix `_utc` | `'2024-01-16T01:30:00Z'` | Unambiguous across time zones |
| Boolean | `INTEGER` 0/1 + `CHECK (x IN (0, 1))` | `1` | SQLite has no BOOLEAN type |
| Minutes | `REAL` decimal minutes | `34.5667` | Sources mix 'MM:SS', ISO durations, whole minutes |

## Design decisions

1. **Players change teams.** `players` has no team column. The team a player
   played for is stored per game in `player_game_logs.team_id` (and in
   `player_stints`, `live_snapshots`). Career team history is a query
   (optional view `v_player_team_history`), not a table that can drift out
   of sync.
2. **Live versus final.** Provisional in-game numbers go only to
   `live_snapshots`. Finalized numbers go only to `player_game_logs`,
   `team_game_logs`, and the advanced tables, and only after the game's
   `status` is `'final'`. Historical models read only the finalized tables.
3. **Raw versus derived.** `play_by_play` stores source data. `player_stints`
   and `possessions` are derived from it and carry a `reconstruction_version`
   so they can be rebuilt when the reconstruction logic changes.
4. **Intentional denormalization.** `player_game_logs` and `team_game_logs`
   repeat `season`, `season_type`, `game_date`, and `opponent_team_id` from
   `games`. This makes the most common query ("a player's games before date
   d") a single-table indexed lookup. Validation must check that these
   copies agree with `games`.
5. **Per-game advanced stats.** `player_advanced_stats` and
   `team_advanced_stats` hold per-game rows from BoxScoreAdvancedV3, not
   season aggregates. Season aggregates fetched after the fact include
   future games and would leak information; compute them from per-game rows
   with a date cutoff instead.
6. **Natural keys for upserts.** Every table has a natural key (listed below
   and in `src/schemas.NATURAL_KEYS`) used as the `ON CONFLICT` target, so
   re-running a download updates rows instead of duplicating them.

## Entity relationships

```
teams 1---* games (home_team_id, away_team_id)
games 1---* player_game_logs *---1 players
games 1---* team_game_logs *---1 teams
games 1---* player_advanced_stats *---1 players
games 1---* team_advanced_stats *---1 teams
games 1---* play_by_play
games 1---* player_stints *---1 players          (derived from play_by_play)
games 1---* possessions                          (derived from play_by_play)
games 1---* live_snapshots *---1 players         (provisional)
games 1---* predictions *---1 players
sync_history                                     (audit log, no foreign keys)
```

Insert order required by foreign keys: `teams` -> `players` -> `games` ->
everything else.

---

## 1. players

**Purpose.** One row per NBA player: identity and biographical data.
Sources: `CommonPlayerInfo` (detailed), `CommonAllPlayers` or the static
nba_api list (ID, name, active flag).

| Column | Type | Constraints | Description |
|---|---|---|---|
| player_id | INTEGER | PRIMARY KEY | NBA `PERSON_ID` |
| full_name | TEXT | NOT NULL | Display name |
| first_name | TEXT | | |
| last_name | TEXT | | |
| birth_date | TEXT | | 'YYYY-MM-DD' |
| height_inches | INTEGER | CHECK > 0 | Parsed from '6-8' |
| weight_lbs | INTEGER | CHECK > 0 | |
| position | TEXT | | e.g. 'Guard', 'Forward-Center' |
| country | TEXT | | |
| draft_year | INTEGER | | NULL if undrafted |
| draft_round | INTEGER | | NULL if undrafted |
| draft_number | INTEGER | | NULL if undrafted |
| from_year | INTEGER | | First season start year |
| to_year | INTEGER | | Last season start year |
| is_active | INTEGER | NOT NULL, CHECK IN (0,1) | |
| updated_at_utc | TEXT | NOT NULL | Last refresh |

- **Primary key:** `player_id`
- **Foreign keys:** none
- **Unique constraints:** none beyond the primary key (names are not unique)
- **Indexes:** `(last_name, first_name)` for lookups by name
- **Relationships:** referenced by `player_game_logs`, `player_advanced_stats`,
  `play_by_play` (nullable), `player_stints`, `live_snapshots`, `predictions`

## 2. teams

**Purpose.** One row per franchise. Source: `nba_api.stats.static.teams`
(30 rows, no network request).

| Column | Type | Constraints | Description |
|---|---|---|---|
| team_id | INTEGER | PRIMARY KEY | NBA `TEAM_ID` |
| abbreviation | TEXT | NOT NULL | Current abbreviation, e.g. 'BOS' |
| nickname | TEXT | | 'Celtics' |
| city | TEXT | | 'Boston' |
| state | TEXT | | 'Massachusetts' |
| full_name | TEXT | NOT NULL | 'Boston Celtics' |
| year_founded | INTEGER | | |
| updated_at_utc | TEXT | NOT NULL | |

- **Primary key:** `team_id`
- **Foreign keys:** none
- **Unique constraints:** `UNIQUE (abbreviation)` (current abbreviations are unique)
- **Indexes:** the unique constraint creates one
- **Relationships:** referenced by `games` (twice), all per-game team columns
- **Note:** historical abbreviations in game logs may differ from current
  ones. Always join on `team_id`.

## 3. games

**Purpose.** One row per game; the parent of every per-game table. Built
from the two team-log rows of each game, later updated by the live poller
(`status`) and play-by-play (`num_periods`).

| Column | Type | Constraints | Description |
|---|---|---|---|
| game_id | TEXT | PRIMARY KEY, CHECK length = 10 | |
| season | TEXT | NOT NULL | '2023-24' |
| season_type | TEXT | NOT NULL | 'Regular Season', 'PlayIn', 'Playoffs', 'Pre Season' |
| game_date | TEXT | NOT NULL | US Eastern date |
| home_team_id | INTEGER | NOT NULL, FK | |
| away_team_id | INTEGER | NOT NULL, FK | |
| home_score | INTEGER | | NULL until final (or live) |
| away_score | INTEGER | | |
| num_periods | INTEGER | CHECK >= 4 | 4 = regulation, 5+ = overtime |
| status | TEXT | NOT NULL, CHECK IN ('scheduled','live','final','postponed') | |
| updated_at_utc | TEXT | NOT NULL | |

- **Primary key:** `game_id`
- **Foreign keys:** `home_team_id`, `away_team_id` -> `teams(team_id)`
- **Unique constraints:** none extra. Check `home_team_id <> away_team_id`.
- **Indexes:** `(season, season_type)`, `(game_date)`, `(home_team_id)`, `(away_team_id)`
- **Relationships:** parent of all per-game tables

## 4. player_game_logs

**Purpose.** Finalized traditional box-score line for each player in each
game. The main training table. Sources: `LeagueGameLog` (P mode) for the
backfill, `PlayerGameLogs` for incremental updates.

| Column | Type | Constraints | Description |
|---|---|---|---|
| game_id | TEXT | NOT NULL, FK | |
| player_id | INTEGER | NOT NULL, FK | |
| team_id | INTEGER | NOT NULL, FK | Team the player played for *in this game* |
| opponent_team_id | INTEGER | NOT NULL, FK | |
| season | TEXT | NOT NULL | Copy of `games.season` |
| season_type | TEXT | NOT NULL | Copy of `games.season_type` |
| game_date | TEXT | NOT NULL | Copy of `games.game_date` |
| is_home | INTEGER | NOT NULL, CHECK IN (0,1) | |
| win_loss | TEXT | CHECK IN ('W','L') | |
| minutes | REAL | CHECK >= 0 | Decimal minutes |
| fgm, fga, fg3m, fg3a, ftm, fta | INTEGER | CHECK >= 0 | |
| oreb, dreb, reb | INTEGER | CHECK >= 0 | |
| ast, stl, blk, tov, pf, pts | INTEGER | CHECK >= 0 | |
| plus_minus | INTEGER | | |
| source | TEXT | NOT NULL | Endpoint name, e.g. 'LeagueGameLog' |
| ingested_at_utc | TEXT | NOT NULL | |

- **Primary key:** `(game_id, player_id)`
- **Foreign keys:** `game_id` -> `games`; `player_id` -> `players`;
  `team_id`, `opponent_team_id` -> `teams`
- **Unique constraints:** the primary key (a player appears once per game)
- **Indexes:** `(player_id, game_date)` (point-in-time history),
  `(team_id, game_date)`, `(season, season_type)`
- **Relationships:** many-to-one to `games`, `players`, `teams`
- **Checks worth adding:** `fgm <= fga`, `fg3m <= fg3a`, `ftm <= fta`,
  `fg3m <= fgm`, `reb = oreb + dreb`
- **Open question:** whether game logs include players with 0 minutes (DNP).
  Box scores list them with a `comment`; verify for game logs in Phase 2.

## 5. team_game_logs

**Purpose.** Finalized team box-score line per game (two rows per game).
Source: `LeagueGameLog` (T mode).

| Column | Type | Constraints | Description |
|---|---|---|---|
| game_id | TEXT | NOT NULL, FK | |
| team_id | INTEGER | NOT NULL, FK | |
| opponent_team_id | INTEGER | NOT NULL, FK | |
| season, season_type, game_date | TEXT | NOT NULL | Copies from `games` |
| is_home | INTEGER | NOT NULL, CHECK IN (0,1) | |
| win_loss | TEXT | CHECK IN ('W','L') | |
| minutes | REAL | | 240 regulation, +25 per overtime |
| fgm ... pts | INTEGER | CHECK >= 0 | Same counting stats as players |
| plus_minus | INTEGER | | |
| source | TEXT | NOT NULL | |
| ingested_at_utc | TEXT | NOT NULL | |

- **Primary key:** `(game_id, team_id)`
- **Foreign keys:** `game_id` -> `games`; `team_id`, `opponent_team_id` -> `teams`
- **Unique constraints:** the primary key; at most one home row per game
  (enforce in validation)
- **Indexes:** `(team_id, game_date)`, `(season, season_type)`
- **Relationships:** many-to-one to `games` and `teams`

## 6. player_advanced_stats

**Purpose.** Per-game advanced box score for each player. Source:
`BoxScoreAdvancedV3` (`PlayerStats` data set).

| Column | Type | Constraints | Description |
|---|---|---|---|
| game_id | TEXT | NOT NULL, FK | |
| player_id | INTEGER | NOT NULL, FK | |
| team_id | INTEGER | NOT NULL, FK | |
| minutes | REAL | | |
| offensive_rating | REAL | | Points produced per 100 possessions |
| defensive_rating | REAL | | Points allowed per 100 possessions |
| net_rating | REAL | | |
| assist_percentage | REAL | | |
| assist_to_turnover | REAL | | |
| assist_ratio | REAL | | |
| offensive_rebound_percentage | REAL | | |
| defensive_rebound_percentage | REAL | | |
| rebound_percentage | REAL | | |
| turnover_ratio | REAL | | |
| effective_field_goal_percentage | REAL | | |
| true_shooting_percentage | REAL | | |
| usage_percentage | REAL | | |
| pace | REAL | | |
| possessions | REAL | | |
| pie | REAL | | Player Impact Estimate |
| source | TEXT | NOT NULL | |
| ingested_at_utc | TEXT | NOT NULL | |

- **Primary key:** `(game_id, player_id)`
- **Foreign keys:** `game_id` -> `games`; `player_id` -> `players`; `team_id` -> `teams`
- **Unique constraints:** the primary key
- **Indexes:** `(player_id, game_id)`
- **Relationships:** one-to-one with the matching `player_game_logs` row
- **Open question:** fraction (0.25) versus percent (25.0) scale; record it in
  `docs/data_dictionary.md`. The API also returns `estimated*` variants;
  decide whether to store them.

## 7. team_advanced_stats

**Purpose.** Per-game advanced box score for each team. Source:
`BoxScoreAdvancedV3` (`TeamStats`).

Columns: `game_id`, `team_id`, `minutes`, the same rate columns as
`player_advanced_stats` (`src.schemas.ADVANCED_RATE_STATS`), `source`,
`ingested_at_utc`.

- **Primary key:** `(game_id, team_id)`
- **Foreign keys:** `game_id` -> `games`; `team_id` -> `teams`
- **Unique constraints:** the primary key
- **Indexes:** `(team_id)`
- **Relationships:** one-to-one with the matching `team_game_logs` row

## 8. play_by_play

**Purpose.** Every recorded action of every historical game. Source:
`PlayByPlayV3`. Raw material for possessions, lineups, stints, and replay.

| Column | Type | Constraints | Description |
|---|---|---|---|
| game_id | TEXT | NOT NULL, FK | |
| action_number | INTEGER | NOT NULL | Event number within the game |
| action_id | INTEGER | | Secondary ordering field from V3 |
| period | INTEGER | NOT NULL, CHECK >= 1 | |
| clock | TEXT | NOT NULL | Raw clock, e.g. 'PT11M45.00S' |
| seconds_remaining_period | REAL | | Parsed clock |
| elapsed_game_seconds | REAL | | Seconds since tip-off |
| team_id | INTEGER | FK (nullable) | NULL for neutral events |
| player_id | INTEGER | FK (nullable) | NULL when no player (API sends 0) |
| action_type | TEXT | | e.g. 'Made Shot', 'Rebound', 'Substitution' (verify values) |
| sub_type | TEXT | | |
| description | TEXT | | |
| location | TEXT | | 'h' / 'v' (verify) |
| is_field_goal | INTEGER | CHECK IN (0,1) | |
| shot_value | INTEGER | | 2 or 3; derived (V3 has no such column) |
| shot_result | TEXT | | 'Made' / 'Missed' (verify) |
| shot_distance | REAL | | Feet |
| x_legacy, y_legacy | INTEGER | | Court coordinates |
| score_home, score_away | INTEGER | | NULL when not reported on the row |
| points_total | INTEGER | | |
| ingested_at_utc | TEXT | NOT NULL | |

- **Primary key:** `(game_id, action_number)`. Verify uniqueness on real data
  in Phase 5; if it fails, use `(game_id, action_id)`.
- **Foreign keys:** `game_id` -> `games`; `team_id` -> `teams`; `player_id` -> `players`
- **Unique constraints:** the primary key
- **Indexes:** `(game_id, period, elapsed_game_seconds)` (replay cutoffs),
  `(player_id)`, `(game_id, action_type)`
- **Relationships:** source for `player_stints` and `possessions`
- **Size:** the largest table (several hundred rows per game, about 1,230
  regular-season games per full season). Insert with `executemany` in one
  transaction per game or per batch.

## 9. player_stints

**Purpose.** Derived. One row per continuous stretch a player spends on the
court. Basis of minutes, rotation, and substitution models.

| Column | Type | Constraints | Description |
|---|---|---|---|
| stint_id | INTEGER | PRIMARY KEY | Surrogate key |
| game_id | TEXT | NOT NULL, FK | |
| player_id | INTEGER | NOT NULL, FK | |
| team_id | INTEGER | NOT NULL, FK | |
| stint_number | INTEGER | NOT NULL, CHECK >= 1 | 1, 2, ... within the game |
| start_period, end_period | INTEGER | NOT NULL | |
| start_elapsed_seconds | REAL | NOT NULL | |
| end_elapsed_seconds | REAL | NOT NULL, CHECK >= start | |
| duration_seconds | REAL | NOT NULL, CHECK >= 0 | |
| start_action_number, end_action_number | INTEGER | | Links to `play_by_play` |
| team_points_for | INTEGER | | Team points while on court |
| team_points_against | INTEGER | | Opponent points while on court |
| reconstruction_version | TEXT | NOT NULL | Rule set that produced the row |

- **Primary key:** `stint_id`
- **Foreign keys:** `game_id` -> `games`; `player_id` -> `players`; `team_id` -> `teams`
- **Unique constraints:** `(game_id, player_id, stint_number)`
- **Indexes:** `(player_id, game_id)`
- **Relationships:** derived from `play_by_play`; validated against
  `player_game_logs.minutes`

## 10. possessions

**Purpose.** Derived. One row per possession. Basis of pace, usage, and the
possession-level simulator.

| Column | Type | Constraints | Description |
|---|---|---|---|
| possession_id | INTEGER | PRIMARY KEY | Surrogate key |
| game_id | TEXT | NOT NULL, FK | |
| possession_number | INTEGER | NOT NULL, CHECK >= 1 | |
| period | INTEGER | NOT NULL | |
| offense_team_id | INTEGER | NOT NULL, FK | |
| defense_team_id | INTEGER | NOT NULL, FK | |
| start_action_number, end_action_number | INTEGER | | |
| start_elapsed_seconds, end_elapsed_seconds | REAL | | |
| duration_seconds | REAL | CHECK >= 0 | |
| points | INTEGER | NOT NULL, CHECK >= 0 | |
| end_reason | TEXT | | 'made_shot', 'defensive_rebound', 'turnover', 'free_throw', 'end_of_period', 'other' |
| offense_lineup_key | TEXT | | Sorted player IDs joined by '-' |
| defense_lineup_key | TEXT | | |
| score_margin_start | INTEGER | | Offense minus defense at start |
| reconstruction_version | TEXT | NOT NULL | |

- **Primary key:** `possession_id`
- **Foreign keys:** `game_id` -> `games`; `offense_team_id`, `defense_team_id` -> `teams`
- **Unique constraints:** `(game_id, possession_number)`
- **Indexes:** `(offense_team_id)`, `(offense_lineup_key)`
- **Relationships:** derived from `play_by_play`; points must sum to
  `games.home_score` / `away_score`

## 11. live_snapshots

**Purpose.** Provisional, in-progress statistics captured by the live poller.
One row per player per poll. Kept apart from finalized data and never used
to train historical models; used to evaluate live predictions after the
fact.

| Column | Type | Constraints | Description |
|---|---|---|---|
| snapshot_id | INTEGER | PRIMARY KEY | |
| game_id | TEXT | NOT NULL, FK | |
| captured_at_utc | TEXT | NOT NULL | Poll time |
| game_status | TEXT | NOT NULL | Live `gameStatus` text or code |
| period | INTEGER | | |
| game_clock | TEXT | | Raw clock |
| seconds_remaining_period | REAL | | |
| home_score, away_score | INTEGER | | |
| player_id | INTEGER | NOT NULL, FK | |
| team_id | INTEGER | NOT NULL, FK | |
| is_on_court | INTEGER | CHECK IN (0,1) | Live `oncourt` |
| is_starter | INTEGER | CHECK IN (0,1) | Live `starter` |
| minutes | REAL | | |
| fgm ... pts | INTEGER | | Counting stats so far |
| plus_minus | INTEGER | | |
| raw_payload_path | TEXT | | JSON file in `data/live/` this row came from |

- **Primary key:** `snapshot_id`
- **Foreign keys:** `game_id` -> `games`; `player_id` -> `players`; `team_id` -> `teams`
- **Unique constraints:** `(game_id, player_id, captured_at_utc)`
- **Indexes:** `(game_id, captured_at_utc)`
- **Relationships:** many-to-one to `games` and `players`
- **Trade-off:** game-level fields (score, clock) repeat on every player row
  of a poll. This avoids a fourteenth table at the cost of some storage.
- **Foreign-key risk:** a newly signed player may be missing from `players`.
  Refresh `players` before each live session.

## 12. predictions

**Purpose.** Every forecast the system produces, live or backtest, with
enough metadata to reproduce and audit it.

| Column | Type | Constraints | Description |
|---|---|---|---|
| prediction_id | INTEGER | PRIMARY KEY | |
| game_id | TEXT | NOT NULL, FK | |
| player_id | INTEGER | NOT NULL, FK | |
| stat | TEXT | NOT NULL | 'pts', 'reb', 'ast', 'pra', ... |
| created_at_utc | TEXT | NOT NULL | Wall-clock time the forecast was made |
| information_cutoff_utc | TEXT | NOT NULL | Latest information the forecast used (leakage audit) |
| game_elapsed_seconds | REAL | NOT NULL, DEFAULT 0 | 0 = pre-game |
| model_name | TEXT | NOT NULL | |
| model_version | TEXT | NOT NULL | |
| is_backtest | INTEGER | NOT NULL, CHECK IN (0,1) | |
| n_simulations | INTEGER | | |
| random_seed | INTEGER | | |
| mean, std | REAL | | |
| q10, q25, q50, q75, q90 | REAL | | Predictive quantiles |
| market_line | REAL | | Sportsbook line, if compared |
| prob_over, prob_under | REAL | CHECK BETWEEN 0 AND 1 | |
| sportsbook | TEXT | | |
| over_odds_american, under_odds_american | INTEGER | | |
| samples_path | TEXT | | Full samples file in `results/predictions/` |

- **Primary key:** `prediction_id`
- **Foreign keys:** `game_id` -> `games`; `player_id` -> `players`
- **Unique constraints:** `(game_id, player_id, stat, model_name,
  model_version, is_backtest, game_elapsed_seconds, information_cutoff_utc)`
- **Indexes:** `(game_id, player_id)`, `(model_name, model_version)`
- **Relationships:** evaluated by joining to `player_game_logs` on
  `(game_id, player_id)`. Actual outcomes are not copied into this table.

## 13. sync_history

**Purpose.** Audit log of every download or update attempt, successful or
not. The updater reads it to decide what to retry; you read it to debug.

| Column | Type | Constraints | Description |
|---|---|---|---|
| sync_id | INTEGER | PRIMARY KEY | |
| endpoint | TEXT | NOT NULL | nba_api class name |
| season | TEXT | | |
| season_type | TEXT | | |
| game_id | TEXT | | Informational only (no FK: the game may not exist yet) |
| parameters_json | TEXT | | Exact request parameters |
| started_at_utc | TEXT | NOT NULL | |
| finished_at_utc | TEXT | | |
| status | TEXT | NOT NULL, CHECK IN ('started','success','partial','failed') | |
| rows_received | INTEGER | | |
| rows_written | INTEGER | | |
| error_message | TEXT | | |
| nba_api_version | TEXT | | |

- **Primary key:** `sync_id`
- **Foreign keys:** none (deliberately, so failures can always be logged)
- **Unique constraints:** none (every attempt is a new row)
- **Indexes:** `(endpoint, season, season_type, status)`, `(started_at_utc)`
- **Relationships:** none enforced

---

## Optional view

```
v_player_team_history: player_id, team_id, season,
                       first_game_date, last_game_date, games_played
```

Derived from `player_game_logs` with `GROUP BY player_id, team_id, season`.
Shows trades without storing them twice.

## Open questions to settle in Phases 2-5

- Do game logs include DNP rows with 0 minutes?
- Exact `actionType` / `subType` vocabulary in PlayByPlayV3, and how
  substitutions are encoded.
- Is `actionNumber` unique per game?
- Percent scale of advanced stats.
- Whether to use STRICT tables (rejects wrongly typed values, at the cost
  of stricter input cleaning).
